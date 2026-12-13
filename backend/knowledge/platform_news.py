"""Reviewed news shared by web and MCP; workspace publications override released seed files."""
import hashlib
import json
import re
from pathlib import Path
from datetime import date, datetime
from urllib.parse import urlsplit
from backend.knowledge.platform import PlatformError, text

CONTENT_PATH = Path(__file__).parent / 'content' / 'news.json'


MEDIA_FIELDS = ('url', 'full_url', 'alt', 'caption', 'source_url', 'credit', 'reuse_basis', 'version', 'reviewed_at', 'fit')
NEWS_CATEGORIES = ('model', 'agent', 'tool', 'skill', 'harness', 'research', 'industry', 'other')


def reading_fields(item):
    """Optional reviewed media; nothing is scraped or fetched during publication."""
    result = {}
    from backend.knowledge.ai_science import metadata as science_metadata
    science = science_metadata(item)
    if science:
        result["ai_science"] = science
    from backend.knowledge.source_reading import metadata as source_metadata
    original = source_metadata(item)
    if original:
        result['source_reading'] = original
    from backend.knowledge.hot_cards import metadata as card_metadata
    card = card_metadata(item)
    if card and not original:
        result['hot_card'] = card
    from backend.knowledge.technical_maps import metadata as map_metadata
    graph = map_metadata(item)
    if graph:
        result['technical_map'] = graph
    from backend.knowledge.codex_progress import metadata
    topic = metadata(item)
    if topic:
        result['codex_28_days'] = topic
    if 'category' in item:
        if item['category'] not in NEWS_CATEGORIES:
            raise ValueError('Invalid news category')
        result['category'] = item['category']
    if item.get('media') is not None and not original:
        media = item['media']
        if not isinstance(media, dict):
            raise ValueError('Media must be an object')
        for key in MEDIA_FIELDS:
            text(media.get(key), 'media.' + key, 2000)
        for key in ('url', 'full_url', 'source_url'):
            parsed = urlsplit(media[key])
            if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
                raise ValueError('Media requires public HTTPS URLs')
            import ipaddress
            host = parsed.hostname.lower()
            if host == 'localhost' or host.endswith(('.localhost', '.local')):
                raise ValueError('Media cannot use local hosts')
            try:
                address = ipaddress.ip_address(host)
            except ValueError:
                address = None
            if address and not address.is_global:
                raise ValueError('Media cannot use private addresses')
        if media['fit'] not in ('contain', 'cover'):
            raise ValueError('Media fit must be contain or cover')
        date.fromisoformat(media['reviewed_at'])
        result['media'] = {key: media[key] for key in MEDIA_FIELDS}
    if item.get('publication') is not None:
        pub = item['publication']
        if not isinstance(pub, dict):
            raise ValueError('Invalid publication dates')
        result['publication'] = {}
        for key in ('first_published_at', 'updated_at', 'report_selected_at', 'hot_card_first_published_at', 'hot_card_selected_at'):
            if key not in ('first_published_at', 'updated_at') and key not in pub:
                continue
            value = pub.get(key)
            if value is not None:
                parsed = datetime.fromisoformat(value)
                if parsed.tzinfo is None:
                    raise ValueError('Publication timestamp requires a timezone')
            result['publication'][key] = value
    return result


def validate(data):
    """Keep the editorial validation API while readers reuse the normalized fields."""
    _validated_fields(data)
    return data


def _validated_fields(data):
    """Validate the entire collection before filtering, even for a single-item read."""
    if data.get('schema_version') != 'fieldtofit.news.v1' or not isinstance(data.get('items'), list):
        raise ValueError('Invalid news collection')
    for key in ('edition', 'title', 'reviewed_at'):
        text(data[key], key, 200)
    date.fromisoformat(data['reviewed_at'])
    from backend.knowledge.hot_cards import validate_selection
    validate_selection(data['items'])
    ids, topic_keys, map_slugs, map_questions = set(), set(), set(), set()
    fields = {}
    from backend.knowledge.platform_lookup import aliases
    for item in data['items']:
        if not re.fullmatch(r'D-\d{2,}', item['id']) or item['id'] in ids:
            raise ValueError('Duplicate or invalid news identity')
        ids.add(item['id'])
        if item['state'] not in ('draft', 'published', 'withdrawn'):
            raise ValueError('Invalid news publication state')
        if item['state'] != 'published':
            continue
        optional = reading_fields(item)
        graph = optional.get('technical_map')
        if graph:
            question = graph['question'].strip().casefold()
            if graph['slug'] in map_slugs or question in map_questions:
                raise ValueError('此技术问题已有地图，请更新已有条目')
            map_slugs.add(graph['slug']); map_questions.add(question)
        topic = optional.get('codex_28_days')
        if topic:
            if topic['event_key'] in topic_keys:
                raise ValueError('专题事件重复，请复用已有动态')
            topic_keys.add(topic['event_key'])
        names = aliases(item.get('aliases', []))
        if names:
            optional['aliases'] = names
        fields[item['id']] = optional
        if not isinstance(item['highlight'], bool) or not isinstance(item['note'], str) or not isinstance(item['related'], list):
            raise ValueError('Invalid public news fields')
        for source in item['sources']:
            for key in ('id', 'title', 'url', 'coverage'):
                text(source[key], key, 1600)
        for ref in item['related']:
            for key in ('id', 'name', 'url'):
                text(ref[key], key, 1600)
        for key in ('name', 'organization', 'title', 'summary', 'editor'):
            text(item[key], key, 1000)
        for key in ('checked_at', 'source_published_at', 'event_date'):
            if item.get(key):
                date.fromisoformat(item[key])
        if not item.get('checked_at') or (not item.get('interpretation') and not optional.get('source_reading')) or not item.get('sources'):
            raise ValueError('Published news needs sources, review date and interpretation or original excerpts')
        sources = {s['id'] for s in item['sources']}
        if len(sources) != len(item['sources']):
            raise ValueError('Duplicate source identity')
        for source in item['sources'] + item.get('related', []):
            parsed = urlsplit(source['url'])
            if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
                raise ValueError('Sources must be public HTTPS links')
        if any(s.get('coverage') != 'link_only' for s in item['sources']):
            raise ValueError('Release-file sources must declare link-only coverage')
        for point in item['interpretation']:
            for key in ('title', 'text', 'locator'):
                text(point[key], key, 1600)
            if not point.get('source_ids') or not set(point['source_ids']) <= sources:
                raise ValueError('Each interpretation point needs a registered source')
    for item in data['items']:
        roundup = (item.get('codex_28_days') or {}).get('roundup') if item['state'] == 'published' else None
        if roundup and any(s['news_id'] not in ids for s in roundup['steps']):
            raise ValueError('官方小结引用的日志编号不存在')
    return fields


def news(q='', id='', revision='', _data=None, company='', topic='', since=''):
    from backend.knowledge.company_updates import metadata as company_metadata, projection as company_projection, COMPANIES
    if company and company not in COMPANIES:
        raise PlatformError('Unknown company topic', 'invalid_company', 400)
    if topic not in ('', 'ai-science') or (since and not topic):
        raise PlatformError('Use topic=ai-science for research date filters')
    requested_id=id
    if id and _data is None:
        from backend.knowledge.stewardship import resolve
        id=resolve(id)
    q, id = text(q, 'q', 200, False).casefold(), text(id, 'id', 100, False)
    try:
        from backend.knowledge.content_workspace import load_published
        data = _data if _data is not None else load_published('news', CONTENT_PATH)
        validated = _validated_fields(data)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise PlatformError('News collection is temporarily unavailable', 'news_unavailable', 503) from exc
    fields = ('id', 'name', 'organization', 'title', 'summary', 'source_published_at', 'event_date',
              'checked_at', 'interpretation', 'sources', 'related', 'note', 'editor', 'highlight')
    published = []
    for item in data['items']:
        if item['state'] != 'published':
            continue
        obj = {k: item[k] for k in fields}
        obj.update(validated[item['id']])
        company_topic = company_metadata(item)
        if company_topic:
            obj['company_update'] = company_topic
        obj['interpretation'] = [{k: point[k] for k in ('title', 'text', 'source_ids', 'locator')} for point in item['interpretation']]
        if obj.get('source_reading'):
            obj['interpretation'] = []
            obj['note'] = ''
        obj['sources'] = [{k: source[k] for k in ('id', 'title', 'url', 'coverage')} for source in item['sources']]
        obj['related'] = [{k: ref[k] for k in ('id', 'name', 'url')} for ref in item['related']]
        from backend.knowledge.content_materials import manifest
        obj.update(manifest(item))
        published.append(obj)
    from backend.knowledge.ai_science import ordered as science_ordered
    science_ids = {i['id'] for i in science_ordered(published)}
    for obj in published:
        science = obj.get('ai_science')
        if science and science['previous_id'] not in science_ids:
            science['previous_id'] = ''
    from backend.knowledge.report_selection import selection
    report_selection = selection(published)
    from backend.knowledge.hot_cards import selection as card_selection
    hot_card_selection = card_selection(published)
    from backend.knowledge.codex_progress import projection
    codex_projection = projection(published)
    from backend.knowledge.locale import review_fingerprint
    translations = {i['id']: reviewed for i in data['items']
                    if i['state'] == 'published' and (reviewed := review_fingerprint(i))}
    fingerprint = hashlib.sha256(json.dumps({'items': published, 'report_selection': report_selection, 'hot_card_selection': hot_card_selection, 'codex_progress': codex_projection, **({'english':translations} if translations else {}), **{k: data[k] for k in ('schema_version', 'edition', 'title', 'reviewed_at')}}, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    if revision and revision != fingerprint:
        raise PlatformError('News revision changed; read the current collection', 'news_revision_changed', 409)
    from backend.knowledge.locale import searchable
    entries = [item for item in published if (not company or (item.get('company_update') or {}).get('company') == company) and (not id or item['id'] == id) and
               (not q or q in ' '.join(str(v) for k,v in searchable({'id':item['id'],**{k:item[k] for k in ('title','name','organization','summary')},'hot_card':{k:(item.get('hot_card') or {}).get(k,'') for k in ('headline','scope')}}).items() if k!='id').casefold())]
    if company:
        from backend.knowledge.company_updates import ordered
        entries = ordered(entries, company)
    if topic:
        entries = science_ordered(entries, since)
    if id and not entries:
        raise PlatformError('News item not found or withdrawn', 'not_found', 404)
    from backend.knowledge.stewardship import decorate
    if topic == 'ai-science':
        return {'schema_version':data['schema_version'], 'topic':topic, 'revision':fingerprint,
                'total':len(entries), 'items':entries if _data is not None else decorate(entries)}
    if company or q or id:
        codex_projection = projection(entries, roundup_items=published)
    return {'schema_version': data['schema_version'], 'edition': data['edition'], 'title': data['title'],
            'reviewed_at': data['reviewed_at'], 'revision': fingerprint, 'total': len(entries),
            'scope': 'reviewed release news; source links and optional reviewed materials have explicit coverage; source_reading contains attributed excerpts and labelled translations; legacy interpretation is FieldToFit editorial',
            'company_topics': company_projection(entries), 'report_selection': report_selection, 'hot_card_selection': hot_card_selection, 'items': entries if _data is not None else decorate(entries), 'codex_progress': codex_projection,
            **({'resolved_from':requested_id,'canonical_id':id} if requested_id and requested_id!=id else {})}
