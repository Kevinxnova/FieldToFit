"""Private checklists and message read-back on isolated data, without sending anything."""
import copy
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pytest

from backend.knowledge import briefing_handoff as handoff
from backend.knowledge import briefing_review, editorial_batches
from scripts.maintenance import briefing_selection as cli
from test_briefing_selection import URL, jev, record
from test_knowledge import client

NOW = datetime(2026, 12, 13, 7, 54, tzinfo=handoff.TZ)
DAY = NOW.date().isoformat()
READ = NOW + timedelta(minutes=10)
EMPTY = dict(day=DAY, total=0, required=0, ready=True, unreviewed=0, backlog=0, items=[])
NEWS = {'revision': 'baseline', 'items': []}


def attempt(status='checked', minutes=0, note='Evidence inspected'):
    return {'checked_at': (NOW - timedelta(minutes=minutes)).isoformat(), 'status': status, 'note': note}


def checklist():
    plan = handoff.plan(DAY)
    plan['thread'] = 'fixture-thread'
    for row in plan['sources']:
        row['attempts'] = [attempt(minutes=12)]
    plan['sources'].extend([
        dict(section='science', url='https://example.org/paper', attempts=[attempt()], since=DAY, days=1),
        dict(section='news', url=URL, attempts=[attempt()], since=DAY, days=1),
    ])
    return plan


def study(data, **changes):
    links = [s['url'] for s in data['sources'] if s['section'] == 'science']
    return dict(dict(section='science', event_url='https://example.org/paper', event_version='preprint-v1',
                     event_date='2026-12-11', sources=links[:1], reason='A checkable new result under explicit conditions',
                     outcome='recommend', copy='科研 A · Fixture paper · Equation 14'), **changes)


def receipt(ledger, message, ident='message-1'):
    return {'day': DAY, 'thread': 'fixture-thread', 'state': 'delivered', 'confirmed': True,
            'message_id': ident, 'sent_at': READ.replace(minute=0).isoformat(), 'checked_at': READ.isoformat(),
            'body_hash': handoff.digest(message), 'prepared_hash': ledger['prepared_hash']}


def test_checked_empty_failed_unchecked_retry_and_weekly_coverage():
    data = checklist()
    a, b, c = [s for s in data['sources'] if s['section'] == 'science'][:3]
    a['attempts'].append(attempt('failed', 5, 'HTTP 429'))
    b['attempts'] = []
    result = handoff.prepare(data, EMPTY, NEWS, now=NOW)
    science = result['prepared']['sections']['science']
    assert science['discovered'] is None and '发现 0' not in science['body']
    assert 'HTTP 429' in science['body'] and '未检查' in science['body']
    assert result['prepared']['sections']['reports']['discovered'] == 0
    source = next(s for s in result['prepared']['sources'] if s['url'] == a['url'])
    assert source['last_success'] == a['attempts'][0]['checked_at']
    tomorrow = (NOW + timedelta(days=1)).date().isoformat()
    planned = {s['url']: s for s in handoff.tasks(tomorrow, [result])}
    assert planned[a['url']]['days'] == planned[b['url']]['days'] == 30
    assert planned[c['url']]['days'] == 7
    altered = copy.deepcopy(data)
    next(s for s in altered['sources'] if s['url'] == a['url'])['attempts'].pop()
    with pytest.raises(ValueError, match='Preserve'):
        handoff.prepare(altered, EMPTY, NEWS, previous=result, now=NOW)
    a['attempts'].append(attempt())
    b['attempts'].append(attempt())
    final = handoff.prepare(data, EMPTY, NEWS, previous=result, now=NOW)
    science = final['prepared']['sections']['science']
    assert science['status'] == 'checked' and '发现 0 项，推荐 0 项' in science['body'] and '今日无推荐' in science['body']
    assert handoff.prepare(data, EMPTY, NEWS, previous=final, now=READ) == final


def test_source_evidence_and_selection_failure_cannot_count_as_full_coverage():
    data = checklist()
    data['selection_error'] = 'Selection snapshot unavailable'
    result = handoff.prepare(data, None, NEWS, now=NOW)
    news = result['prepared']['sections']['news']
    assert news['discovered'] is None and 'Selection snapshot unavailable' in news['body']
    data['events'] = [study(data)]
    source = next(row for row in data['sources'] if row['section']=='science')
    source['attempts'] = [attempt('failed', 1, 'Unavailable')]
    with pytest.raises(ValueError, match='checked sources'):
        handoff.prepare(data, EMPTY, NEWS, now=NOW)
    source['attempts'] = [attempt(minutes=-1)]
    with pytest.raises(ValueError, match='timestamp'):
        handoff.prepare(data, EMPTY, NEWS, now=NOW)
    data['sources'].remove(source)
    with pytest.raises(ValueError, match='Missing planned'):
        handoff.prepare(data, EMPTY, NEWS, now=NOW)


def test_merge_same_event_and_preserve_distinct_progress_across_delivered_editions():
    data = checklist()
    entry = study(data)
    second = [s['url'] for s in data['sources'] if s['section'] == 'science'][1]
    data['events'] = [entry, study(data, event_url=entry['event_url']+'?utm_source=other',
                                    sources=[second], reason='Co-author methods')]
    result = handoff.prepare(data, EMPTY, NEWS, now=NOW)
    assert len(result['prepared']['events']) == 1
    merged = result['prepared']['events'][0]
    assert len(merged['sources']) == 3 and len(merged['reasons']) == 2
    assert result['prepared']['sections']['science']['body'].count('科研 A') == 1
    message = handoff.pending_body(result)
    delivered = handoff.record(result, receipt(result, message), message, READ)
    tomorrow = NOW + timedelta(days=1)
    next_plan = handoff.plan(tomorrow.date().isoformat(), [delivered])
    next_plan.update(thread='fixture-thread', events=[entry])
    next_plan['sources'].append(dict(section='science', url=entry['event_url'], since=next_plan['day'], days=1))
    for source in next_plan['sources']:
        source['attempts'] = [{**attempt(), 'checked_at': tomorrow.isoformat()}]
    selection = {**EMPTY, 'day': next_plan['day']}
    with pytest.raises(ValueError, match='Already covered'):
        handoff.prepare(next_plan, selection, NEWS, [delivered], now=tomorrow)
    next_plan['events'] = [{**entry, 'outcome': 'already_covered'},
                           {**entry, 'event_version': 'paper-v2', 'advance': 'New independent proof',
                            'event_date': next_plan['day'], 'copy': '科研 A · New proof verification'}]
    ready = handoff.prepare(next_plan, selection, NEWS, [delivered], now=tomorrow)
    assert len(ready['prepared']['events']) == 2
    assert ready['prepared']['sections']['science']['recommended'] == 1
    assert 'paper · Equation 14' not in handoff.pending_body(ready)
    assert 'New independent proof' in handoff.pending_body(ready)


def test_jev_reviewed_history_and_missed_priority_lead(client):
    # The September missed lead and reviewed D-25 are public project fixtures.
    jev(1784, 472)
    batch = editorial_batches.create({})['id']
    item = briefing_review.preflight(batch)['items'][0]
    assert item['urgent'] and item['required']
    record(batch, item, outcome='recommend', reason='Strong community signal and primary evidence', sources=[URL])
    selection = dict(briefing_review.preflight(batch), day=DAY)
    data = checklist()
    with pytest.raises(ValueError, match='Important lead missing'):
        handoff.prepare(data, selection, NEWS, now=NOW)
    candidate = dict(section='news', event_url=URL, event_version='introduction', event_date='2026-09-15',
                     refs=[item['ref']], sources=[data['sources'][0]['url']], outcome='recommend',
                     copy='Jev fixture', reason='Substantial attention to a new approach')
    data['events'] = [candidate]
    assert handoff.prepare(data, selection, NEWS, now=NOW)['prepared']['sections']['news']['recommended'] == 1
    history = json.loads((Path(__file__).parents[1]/'backend/knowledge/content/news.json').read_text())
    assert any(i['id']=='D-25' and i['state']=='published' for i in history['items'])
    with pytest.raises(ValueError, match='Already covered'):
        handoff.prepare(data, selection, history, now=NOW)
    record(batch, item, outcome='already_covered', reason='Same event as D-25', sources=[URL])
    candidate['outcome'] = 'already_covered'
    selection.update(briefing_review.preflight(batch))
    result = handoff.prepare(data, selection, history, now=NOW)
    assert any(match['id']=='D-25' for match in result['prepared']['events'][0]['history'])
    assert 'Jev fixture' not in handoff.pending_body(result)
    assert editorial_batches.detail(batch)['items'] == []
    selection['items'][0]['evidence_fingerprint'] = 'updated'
    with pytest.raises(ValueError, match='outdated'):
        handoff.prepare(data, selection, NEWS, now=NOW)


def test_exact_receipts_and_supplement_only_missing_science():
    initial = handoff.prepare(checklist(), EMPTY, NEWS, now=NOW)
    body = handoff.pending_body(initial)
    science = initial['prepared']['sections']['science']['body']
    omitted = body.replace(science, '')
    initial_message = receipt(initial, omitted)
    partial = handoff.record(initial, initial_message, omitted, READ)
    assert handoff.pending(partial) == ['science']
    assert handoff.pending_body(partial) == science
    assert handoff.record(partial, initial_message, omitted, READ) == partial
    with pytest.raises(ValueError, match='Preserve delivered'):
        handoff.prepare(checklist(), EMPTY, NEWS, previous=partial, now=NOW)
    with pytest.raises(ValueError, match='Conflicting'):
        handoff.record(partial, receipt(partial, science), science, READ)
    with pytest.raises(ValueError, match='missing sections'):
        handoff.record(partial, receipt(partial, body, 'again'), body, READ)
    for fragment in (science.splitlines()[0], science.replace('今日无推荐。', ''), science.replace('推荐 0', '推荐 1')):
        with pytest.raises(ValueError, match='missing sections'):
            handoff.record(partial, receipt(partial, fragment, 'too-short'), fragment, READ)
    delivered = handoff.record(partial, receipt(partial, science, 'science-supplement'), science, READ)
    assert not handoff.pending(delivered) and len(delivered['receipts']) == 2
    assert delivered['receipts'][0]['missing'] == ['science']
    assert handoff.pending_body(delivered) == ''


def test_backlog_and_multiline_copy_survive_readback_but_duplicate_sections_are_rejected():
    data = checklist()
    data['events'] = [study(data, copy='科研 A · Methods\n## Reproduction\nCheck section 2')]
    result = handoff.prepare(data, {**EMPTY, 'backlog': 3}, NEWS, now=NOW)
    body = handoff.pending_body(result)
    assert '3 条积压' in body
    duplicate = body + '\n\n' + result['prepared']['sections']['science']['body']
    with pytest.raises(ValueError, match='Duplicate briefing section'):
        handoff.record(result, receipt(result, duplicate), duplicate, READ)
    assert not handoff.pending(handoff.record(result, receipt(result, body), body, READ))


@pytest.mark.parametrize('change', [
    {'confirmed': False}, {'state': 'prepared'}, {'thread': 'other'}, {'day': '2026-12-12'},
    {'sent_at': '2026-12-12T15:59:00+00:00'}, {'checked_at': '2026-12-13T08:30:00+08:00'},
    {'sent_at': '2026-12-13T07:00:00+08:00'}, {'checked_at': '2026-12-13T07:55:00+08:00'},
    {'body_hash': 'wrong'}, {'prepared_hash': 'wrong'}, {'message_id': ''},
])
def test_mismatched_receipt_is_not_delivery(change):
    ledger = handoff.prepare(checklist(), EMPTY, NEWS, now=NOW)
    text = handoff.pending_body(ledger)
    with pytest.raises(ValueError):
        handoff.record(ledger, {**receipt(ledger, text), **change}, text, READ)
    assert not ledger['receipts']


def test_offline_cli_full_delivery_no_admin_or_network(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cli.requests, 'request', lambda *a, **kw: pytest.fail('Unexpected network call'))
    monkeypatch.setattr(cli, 'dotenv_values', lambda *a, **kw: pytest.fail('Unexpected credential read'))
    # Exercise the CLI itself and all file writes on a disposable date directory.
    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return READ if (tmp_path/DAY/'ledger.json').exists() else NOW
    monkeypatch.setattr(cli, 'datetime', Clock)
    def run(phase, **args):
        argv = ['briefing_selection.py', '--phase', phase, '--day', DAY, '--directory', str(tmp_path)]
        for key, value in args.items():
            argv += ['--'+key, str(value)]
        monkeypatch.setattr(sys, 'argv', argv)
        cli.main()
        output = capsys.readouterr().out
        assert 'fixture-thread' not in output and '今日无推荐' not in output
        return json.loads(output)
    folder = tmp_path / DAY
    assert run('plan')['state'] == 'planned'
    plan = folder / 'plan.json'
    assert plan.stat().st_mode & 0o777 == 0o600
    plan.write_text(json.dumps(checklist()))
    news, selection = tmp_path/'news.json', tmp_path/'selection.json'
    news.write_text(json.dumps(NEWS))
    selection.write_text(json.dumps(EMPTY))
    prepared = run('prepare', selection=selection, news=news)
    assert prepared['state']=='prepared' and len(prepared['missing']) == 6
    message = folder/'actual.md'
    message.write_bytes((folder/'pending.md').read_bytes())
    proof = folder/'receipt.json'
    proof.write_text(json.dumps(receipt(prepared, message.read_text())))
    assert run('record', receipt=proof, message=message)['state'] == 'delivered'
    assert run('record', receipt=proof, message=message)['receipts'] == 1
    assert not (folder/'pending.md').read_bytes()
    assert run('status')['missing'] == []
    ledger = folder/'ledger.json'
    altered = json.loads(ledger.read_text())
    altered['receipts'][0]['sections'] = []
    ledger.write_text(json.dumps(altered))
    with pytest.raises(handoff.HandoffError, match='ledger'):
        cli.local('status', DAY, tmp_path, now=READ)
