"""Private morning handoff. Pure checks on supplied evidence, no reads from the live site."""
from collections import defaultdict
from datetime import date, datetime, timedelta
import hashlib
import json
import re
from zoneinfo import ZoneInfo

from backend.knowledge.briefing_review import OUTCOMES
from backend.knowledge.store import canonical_url

TZ = ZoneInfo('Asia/Shanghai')
SCHEMA = 'fieldtofit.briefing.v1'
SECTIONS = {
    'news': '今日动态', 'openai': 'OpenAI 更新', 'anthropic': 'Anthropic 更新',
    'science': 'AI科学研究日报', 'reports': '技术报告精选与分析', 'cards': '热点信息卡｜今日推荐与旧卡维护',
}
# A starting checklist, not a claim that any URL was actually checked.
SOURCES = {
    'news': ('https://news.ycombinator.com/', 'https://huggingface.co/models'),
    'openai': ('https://openai.com/news/', 'https://help.openai.com/en/articles/6825453-chatgpt-release-notes',
               'https://developers.openai.com/api/docs/changelog', 'https://github.com/openai/codex/releases'),
    'anthropic': ('https://www.anthropic.com/news', 'https://platform.claude.com/docs/en/release-notes/overview',
                  'https://github.com/anthropics/claude-code/releases'),
    'science': ('https://openai.com/research/', 'https://www.anthropic.com/research', 'https://deepmind.google/science/'),
    'reports': ('https://export.arxiv.org/api/query',),
    'cards': ('https://fieldtofit.top/api/v1/platform/news',),
}


class HandoffError(ValueError):
    """Safe for CLI diagnostics without logging private input."""


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def fingerprint(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False))


def required(record, field):
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        raise HandoffError('Missing ' + field)
    return value.strip()


def instant(value, day, now):
    stamp = datetime.fromisoformat(value)
    if not stamp.tzinfo or stamp > now or stamp.astimezone(TZ).date().isoformat() != day:
        raise HandoffError('Expected an actual timestamp on this Beijing briefing date')
    return stamp.astimezone(TZ)


def tasks(day, history):
    """A failed weekly check stays due until the whole window was actually read."""
    today = date.fromisoformat(day)
    recent = set()
    for ledger in history:
        prepared = ledger['prepared']
        if not 1 <= (today - date.fromisoformat(prepared['day'])).days <= 6:
            continue
        for source in prepared['sources']:
            if source['days'] == 30 and source['status'] == 'checked':
                recent.add((source['section'], canonical_url(source['url'])))
    result = []
    for section, urls in SOURCES.items():
        for url in urls:
            weekly = section in ('openai', 'anthropic', 'science') and (section, canonical_url(url)) not in recent
            days = 30 if weekly or section == 'reports' else 7 if section != 'cards' else 1
            result.append({'section': section, 'url': url, 'days': days,
                           'since': (today - timedelta(days=days-1)).isoformat(), 'attempts': []})
    return result


def plan(day, history=()):
    return {'day': day, 'thread': '', 'sources': tasks(day, history), 'events': [],
            'notes': {key: '' for key in SECTIONS}}


def check_sources(data, history, prior, now):
    day = data['day']
    def key(row):
        return row['section'], canonical_url(row['url'])

    expected = {key(row): row for row in tasks(day, history)}
    old = {key(row): row for row in prior.get('sources', [])}
    rows = {}
    for source in data['sources']:
        section, url = key(source)
        if section not in SECTIONS or (section, url) in rows:
            raise HandoffError('Duplicate source or invalid section')
        scheduled = old.get((section, url)) or expected.get((section, url))
        if scheduled and any(source[k] != scheduled[k] for k in ('days', 'since')):
            raise HandoffError('Check window does not match the planned source')
        days = source['days']
        if type(days) is not int or days < 1 or date.fromisoformat(source['since']) != date.fromisoformat(day) - timedelta(days=days-1):
            raise HandoffError('Invalid source window')
        attempts = source['attempts']
        saved = old.get((section, url), {}).get('attempts', [])
        if not isinstance(attempts, list) or attempts[:len(saved)] != saved:
            raise HandoffError('Preserve previous attempts and append any recheck')
        last = success = None
        for attempt in attempts:
            if set(attempt) != {'checked_at', 'status', 'note'}:
                raise HandoffError('Use only checked_at, status and note in an attempt')
            checked = instant(attempt['checked_at'], day, now)
            if (last and checked <= last) or attempt['status'] not in ('checked', 'failed'):
                raise HandoffError('Expected a later, actual check or failure')
            required(attempt, 'note')
            if attempt['status'] == 'checked':
                success = attempt['checked_at']
            last = checked
        rows[section, url] = {'section': section, 'url': source['url'], 'days': days, 'since': source['since'],
                              'attempts': [dict(a) for a in attempts], 'status': attempts[-1]['status'] if attempts else 'unchecked',
                              'last_success': success}
    if (expected.keys() | old.keys()) - rows.keys():
        raise HandoffError('Missing planned source, leave unchecked tasks on the list')
    return rows


def reviewed_leads(selection, day):
    """Consume the existing all-pages selection export, including its evidence-bound decisions."""
    if (selection.get('day') != day or selection.get('ready') is not True or selection.get('unreviewed') != 0
            or selection.get('next_offset') is not None or selection.get('total') != len(selection['items'])
            or len({item['ref'] for item in selection['items']}) != len(selection['items'])):
        raise HandoffError('Incomplete or stale briefing selection')
    leads = {}
    for item in selection['items']:
        if not item['required']:
            continue
        review = item.get('review') or {}
        if (review.get('ref') != item['ref'] or review.get('outcome') not in OUTCOMES
                or review.get('evidence_fingerprint') != required(item, 'evidence_fingerprint')):
            raise HandoffError('Missing or outdated important lead review')
        required(review, 'reason')
        leads[item['ref']] = {'outcome': review['outcome'], 'reason': review['reason'], 'sources': list(review['sources']),
                              'evidence_fingerprint': review['evidence_fingerprint'], 'url': required(item, 'url'),
                              'signals': list(item.get('reasons', []))}
    if len(leads) != selection['required']:
        raise HandoffError('Incorrect count of required leads')
    return leads


def event_history(news, history):
    if (news.get('topic') or news.get('reading_summary') or news.get('total', len(news['items'])) != len(news['items'])
            or len({item['id'] for item in news['items']}) != len(news['items'])):
        raise HandoffError('Provide the full reviewed news collection')
    index = defaultdict(list)
    for item in news['items']:
        if item.get('state', 'published') != 'published':
            continue
        for source in item['sources']:
            index[canonical_url(source['url'])].append({
                'id': item['id'], 'date': item.get('event_date') or item.get('source_published_at'),
                'card': bool(item.get('hot_card')), 'report': bool(item.get('technical_map'))})
    for ledger in history:
        previous = ledger['prepared']
        delivered = delivered_sections(ledger)
        for event in previous['events']:
            if event['section'] in delivered and event['outcome'] == 'recommend':
                index[event['event_url']].append({'id': 'brief-' + previous['day'], 'date': event['event_date'],
                    'event_version': event['event_version'], 'card': event['section']=='cards',
                    'report': event['section']=='reports'})
    return index


def review_events(data, sources, leads, index):
    events, linked = {}, set()
    for entry in data['events']:
        section = entry['section']
        primary = canonical_url(required(entry, 'event_url'))
        version = required(entry, 'event_version')
        date_key = date.fromisoformat(entry['event_date']).isoformat()
        outcome = entry['outcome']
        if section not in SECTIONS or outcome not in OUTCOMES or date_key > data['day']:
            raise HandoffError('Invalid event section, date or editorial outcome')
        urls = sorted(set(map(canonical_url, entry['sources'])))
        if not urls or any((section, url) not in sources for url in urls):
            raise HandoffError('Event must refer to its actual source checks')
        if outcome == 'recommend' and any(sources.get((section, url), {}).get('status') != 'checked'
                                          for url in [primary, *urls]):
            raise HandoffError('Recommendations require checked sources')
        if outcome == 'recommend' and primary not in urls:
            urls = sorted([primary, *urls])
        reason = required(entry, 'reason')
        copy = required(entry, 'copy') if outcome in ('recommend', 'investigate') else ''
        refs = entry.get('refs', [])
        if not isinstance(refs, list) or any(ref not in leads or leads[ref]['outcome'] != outcome for ref in refs):
            raise HandoffError('Important lead must keep its reviewed outcome')
        for ref in refs:
            lead = leads[ref]
            if not {primary, *urls}.intersection(map(canonical_url, [lead['url'], *lead['sources']])):
                raise HandoffError('Important lead does not match event sources')
        linked.update(refs)
        # A release, a report and an information card have independent owner decisions.
        kind = section if section in ('cards', 'reports', 'science') else 'news'
        key = (kind, primary, version)
        if key in events:
            existing = events[key]
            if (existing['section'], existing['event_date'], existing['outcome'], existing['copy']) != (section, date_key, outcome, copy):
                raise HandoffError('Conflicting event, distinguish different developments with event_version')
            existing['sources'] = sorted(set(existing['sources'] + urls))
            existing['refs'] = sorted(set(existing['refs'] + refs))
            if existing['advance'] != entry.get('advance', '').strip():
                raise HandoffError('Conflicting development for this event')
            if reason not in existing['reasons']:
                existing['reasons'].append(reason)
            continue
        matches = index.get(primary, [])
        covered = [m for m in matches if (m['card'] if kind == 'cards' else m['report'] if kind == 'reports' else True)]
        duplicate = any(m.get('event_version') == version for m in covered)
        advance = entry.get('advance', '').strip()
        if outcome == 'recommend' and (duplicate or covered and not advance):
            raise HandoffError('Already covered event, provide distinct progress or record already_covered')
        events[key] = {'section': section, 'event_url': primary, 'event_version': version, 'event_date': date_key,
                       'outcome': outcome, 'sources': urls, 'refs': list(refs), 'reasons': [reason], 'copy': copy,
                       'history': matches, 'advance': advance}
    if any(ref not in linked and lead['outcome'] in ('recommend', 'investigate') for ref, lead in leads.items()):
        raise HandoffError('Important lead missing from briefing')
    return list(events.values())


def render(section, day, sources, events, note, selection_error):
    found = [e for e in events if e['section'] == section]
    checks = [s for s in sources if s['section'] == section]
    gaps = [('检查失败' if s['status'] == 'failed' else '未检查') + ' · ' + s['url'] + ' · 自 ' + s['since']
            + (' · ' + s['attempts'][-1]['note'] if s['attempts'] else '') for s in checks if s['status'] != 'checked']
    if section == 'news' and selection_error:
        gaps.append('选题清单未读取 · ' + selection_error)
    count = sum(e['outcome'] == 'recommend' for e in found)
    total = str(len(found)) if not gaps else ('至少 ' + str(len(found)) if found else '未知')
    lines = [f"## {SECTIONS[section]} · {day}", f"发现 {total} 项，推荐 {count} 项。"]
    if not count:
        lines.append('已核实范围内今日无推荐，仍有待补查来源。' if gaps else '今日无推荐。')
    lines.extend(gaps)
    if note:
        lines.append(note)
    for event in found:
        if event['copy']:
            label = '推荐' if event['outcome'] == 'recommend' else '待核验'
            lines.extend([event['copy'], label + '理由 · ' + ' / '.join(event['reasons']),
                          event['event_date'] + ' · ' + event['event_url']])
            if event['advance']:
                lines.append('新进展 · ' + event['advance'])
    return {'status': 'partial' if gaps else 'checked', 'discovered': len(found) if found or not gaps else None,
            'recommended': count, 'body': '\n'.join(lines).strip()}


def prepare(data, selection, news, history=(), previous=None, now=None):
    now = now or datetime.now(TZ)
    day = data['day']
    if day != now.astimezone(TZ).date().isoformat():
        raise HandoffError('Prepare only the current Beijing edition')
    if previous and previous['receipts']:
        raise HandoffError('Preserve delivered sections and supplement only the missing ones')
    prior = previous['prepared'] if previous else {}
    thread = required(data, 'thread')
    if prior and (prior['day'] != day or prior['thread'] != thread):
        raise HandoffError('Briefing identity changed')
    sources = check_sources(data, history, prior, now)
    error = required(data, 'selection_error') if selection is None else ''
    leads = reviewed_leads(selection, day) if selection is not None else {}
    events = review_events(data, sources, leads, event_history(news, history))
    notes = {key: data['notes'][key].strip() for key in SECTIONS}
    if selection and selection['backlog']:
        notes['news'] = (f"另有 {selection['backlog']} 条积压线索尚未核验。\n" + notes['news']).strip()
    sections = {key: render(key, day, sources.values(), events, notes[key], error) for key in SECTIONS}
    prepared = {'day': day, 'thread': thread, 'sources': list(sources.values()), 'events': events, 'sections': sections,
                'selection_error': error, 'reviews': leads, 'backlog': selection['backlog'] if selection else None,
                'news_revision': news.get('revision') or fingerprint(news)}
    if prior and {**prepared, 'prepared_at': prior['prepared_at']} == prior:
        return previous
    prepared['prepared_at'] = now.astimezone(TZ).isoformat()
    return {'schema': SCHEMA, 'prepared': prepared, 'prepared_hash': fingerprint(prepared), 'receipts': []}


def delivered_sections(ledger):
    return {key for receipt in ledger['receipts'] for key in receipt['sections']}


def pending(ledger):
    delivered = delivered_sections(ledger)
    return [key for key in SECTIONS if key not in delivered]


def pending_body(ledger):
    return '\n\n'.join(ledger['prepared']['sections'][key]['body'] for key in pending(ledger))


def record(ledger, receipt, message, now=None):
    """Record the exact read-back, never infer delivery from a prepared file or a timer."""
    now = now or datetime.now(TZ)
    prepared = ledger['prepared']
    day = prepared['day']
    message_id = required(receipt, 'message_id')
    if (receipt.get('state') != 'delivered' or receipt.get('confirmed') is not True or receipt.get('day') != day
            or receipt.get('thread') != prepared['thread'] or receipt.get('prepared_hash') != ledger['prepared_hash']
            or ledger['prepared_hash'] != fingerprint(prepared) or receipt.get('body_hash') != digest(message)):
        raise HandoffError('Actual delivery receipt does not match the prepared briefing or message')
    sent = instant(receipt['sent_at'], day, now)
    checked = instant(receipt['checked_at'], day, now)
    if not datetime.fromisoformat(prepared['prepared_at']) <= sent <= checked:
        raise HandoffError('Delivery must follow preparation and precede read-back')
    saved = {'message_id': message_id, 'body_hash': receipt['body_hash'], 'sent_at': sent.isoformat(),
             'confirmed': True, 'prepared_hash': ledger['prepared_hash']}
    for existing in ledger['receipts']:
        if existing['message_id'] == message_id:
            if any(existing[k] != v for k, v in saved.items()):
                raise HandoffError('Conflicting delivery receipt')
            return ledger
    headings = '|'.join(re.escape(row['body'].splitlines()[0]) for row in prepared['sections'].values())
    blocks = [part.strip() for part in re.split(r'(?m)(?=^(?:' + headings + r')$)', message.strip())]
    matched = [key for key, value in prepared['sections'].items() if value['body'] in blocks]
    if any(blocks.count(prepared['sections'][key]['body']) > 1 for key in matched):
        raise HandoffError('Duplicate briefing section in message')
    if not matched or set(matched) - set(pending(ledger)):
        raise HandoffError('Record only the current missing sections')
    saved.update(checked_at=checked.isoformat(), sections=matched, missing=[k for k in pending(ledger) if k not in matched])
    return {**ledger, 'receipts': [*ledger['receipts'], saved]}
