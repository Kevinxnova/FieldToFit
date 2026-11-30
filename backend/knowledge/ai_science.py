"""Reviewed science metadata on existing news publications."""
import json
import re
from datetime import date, datetime
from zoneinfo import ZoneInfo

from backend.knowledge.platform import PlatformError, integer, text

FIELDS = ('math', 'physics')
ORGANIZATIONS = ('OpenAI', 'Anthropic', 'Google DeepMind')
TEXT_FIELDS = ('question', 'contribution', 'method', 'verification', 'limits', 'status', 'locator')


def metadata(item):
    raw = item.get('ai_science')
    if raw is None:
        return None
    if not isinstance(raw, dict) or raw.get('field') not in FIELDS:
        raise ValueError('科研条目需要数学或物理学科')
    if item.get('organization') not in ORGANIZATIONS or not item.get('source_published_at'):
        raise ValueError('科研条目需要来源发布日期和已核实的发布机构')
    if not isinstance(raw.get('source_id'), str) or raw['source_id'] not in {s['id'] for s in item['sources']}:
        raise ValueError('科研证据必须指向已登记的原始来源')
    previous = raw.get('previous_id') or ''
    if not isinstance(previous, str) or previous and (not re.fullmatch(r'D-\d{2,}', previous) or previous == item['id']):
        raise ValueError('科研前作需要一个不同的 D-编号')
    result = {key: text(raw.get(key), key, 1600) for key in TEXT_FIELDS}
    return {**result, 'field':raw['field'], 'source_id':raw['source_id'], 'previous_id':previous}


def ordered(items, since=''):
    if since:
        try:
            if date.fromisoformat(since).isoformat() != since:
                raise ValueError
        except (ValueError, TypeError):
            raise PlatformError('Use an ISO date for since')
    today = datetime.now(ZoneInfo('Asia/Shanghai')).date().isoformat()
    found = (i for i in items if i.get('ai_science') and since <= i['source_published_at'] <= today)
    return sorted(found, key=lambda i:(i['source_published_at'], int(i['id'][2:])), reverse=True)


def changes(limit=20, cursor=None):
    """A client checkpoint stores public identities and hashes, never article bodies."""
    from backend.db import get_db
    from backend.knowledge import platform_updates as pages
    from backend.knowledge.codex_feed import digest
    from backend.knowledge.platform_news import CONTENT_PATH, news
    from backend.knowledge.locale import is_english, review_fingerprint
    limit = integer(limit, 'limit', 1, 100)
    query = {'limit':limit, 'lang':'en' if is_english() else 'zh'}
    with get_db() as db:
        row = db.execute("SELECT published_json FROM fieldtofit_content_sets WHERE kind='news'").fetchone()
        raw = json.loads(row[0]) if row else json.loads(CONTENT_PATH.read_text())
        public = news(_data=raw, topic='ai-science')
        translations = {i['id']:review_fingerprint(i) for i in raw['items'] if i.get('ai_science')}
        live = {i['id']:digest([i, translations.get(i['id'])]) for i in public['items']}
        snapshot, offset, old = None, 0, {}
        mode = 'full'
        if cursor:
            snapshot, offset = pages._resume(db, cursor, 'ai-science', query)
            if offset == len(snapshot['data']['items']):
                old = snapshot['data']['baseline']
                snapshot, offset, mode = None, 0, 'delta'
            elif snapshot['data']['baseline'] != live:
                raise PlatformError('Topic changed during paging. Restart a full sync before replacing the cache.',
                                    'science_snapshot_changed', 409)
        if snapshot is None:
            ids = [ident for ident in live if live[ident] != old.get(ident)]
            ids.extend(sorted(old.keys() - live.keys()))
            snapshot = pages._snapshot(db, 'ai-science', query, {
                'items':[{'id':ident, 'kind':'removed' if ident not in live else 'updated' if ident in old else 'added'} for ident in ids],
                'baseline':live, 'mode':mode})
        result = pages._page(snapshot, offset, limit)
        events = []
        for entry in snapshot['data']['items'][offset:offset+limit]:
            ident = entry['id']
            if ident not in live:
                events.append({'id':ident, 'kind':'removed'})
            else:
                events.append({'id':ident, 'kind':'updated' if entry['kind']=='removed' else entry['kind'],
                               'content_revision':live[ident], 'reading':{'tool':'curated_news','arguments':{
                                   'id':ident,'revision':public['revision'],'topic':'ai-science','lang':query['lang'],'response_mode':'chunk'}}})
        return {**result,'items':events,'mode':snapshot['data']['mode'],'topic':'ai-science',
                'resume_cursor':None if result['has_more'] else f"{snapshot['id']}:{offset+len(events)}"}
