"""Bounded, revision-checked public reading projections; never a publication store."""
import copy
import hashlib
import json
import re
import sqlite3
import time
from collections import OrderedDict
from pathlib import Path
from threading import RLock

from flask import g, has_request_context
from backend import __version__
from backend.db import get_db, TursoConnection
from backend.knowledge.platform import PlatformError

_CACHE = OrderedDict()
_LOCK = RLock()
MAX_BYTES = 24 * 1024 * 1024
TABLES = {'fieldtofit_steward_aliases': 'source_id', 'fieldtofit_steward_links': 'id',
          'fieldtofit_steward_checks': 'object_id,material_id'}
LIBRARY_JOIN = """FROM knowledge_publications p JOIN knowledge_selections s
    ON s.record_id=p.record_id AND s.state='published' AND s.revision=p.seq"""


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def timed(name, started):
    if has_request_context():
        if not hasattr(g, 'reading_timings'): g.reading_timings = []
        g.reading_timings.append((name, (time.perf_counter() - started) * 1000))


def batch(queries):
    """Read named queries from one consistent view, one roundtrip on Turso."""
    if not queries:
        return {}
    with get_db() as db:
        if isinstance(db, TursoConnection):
            cursors = db.atomic_statements(list(queries.values()), read_only=True)
        else:
            db.execute('BEGIN')
            cursors = [db.execute(sql, args) for sql, args in queries.values()]
        return {key: [dict(row) for row in cur.fetchall()]
                for key, cur in zip(queries, cursors, strict=True)}


def current_dependencies():
    from backend.daily_briefing.home import MANIFEST_SQL
    queries = {
        'sets': ('SELECT kind,revision FROM fieldtofit_content_sets ORDER BY kind', ()),
        **{table: (f'SELECT * FROM {table} ORDER BY {order}', ()) for table, order in TABLES.items()},
        'library': (f'SELECT p.seq {LIBRARY_JOIN} ORDER BY p.seq', ()),
        'daily': (MANIFEST_SQL, ()),
    }
    try:
        return batch(queries)
    except (sqlite3.OperationalError, RuntimeError) as exc:
        # Source-only installations may predate optional tables. Only a confirmed
        # missing table can select that compatibility path, never a transport error.
        tables = {
            'sets': {'fieldtofit_content_sets'},
            **{table: {table} for table in TABLES},
            'library': {'knowledge_publications', 'knowledge_selections'},
            'daily': {'fieldtofit_daily_issues', 'fieldtofit_daily_publications'},
        }
        match = re.search(r'no such table: (?:main\.)?(\w+)', str(exc), re.I)
        if not match or match[1] not in set().union(*tables.values()):
            raise
        schema = ("SELECT name FROM sqlite_master WHERE type='table'", ())
        names = {row['name'] for row in batch({'schema': schema})['schema']}
        if match[1] in names or ('fieldtofit_content_items' in names and 'fieldtofit_content_sets' not in names):
            raise
        # Half-migrated permission and alias tables cannot establish visibility.
        for required in (tables['library'], set(TABLES)):
            if names & required and not required <= names:
                raise
        # Re-check capabilities in the same snapshot so a concurrent migration
        # cannot be missed. Never retain a partial schema across requests.
        available = {key: value for key, value in queries.items() if tables[key] <= names}
        subset = batch({'schema': schema, **available})
        if names != {row['name'] for row in subset.pop('schema')}:
            raise
        return subset


def dependencies():
    """Always read current shared state. Failure never authorizes a stale cache hit."""
    started = time.perf_counter()
    from backend.daily_briefing.home import clock
    dep = current_dependencies()
    timed('reading_manifest', started)
    hashing = time.perf_counter()
    dep['daily_clock'] = clock()
    # Source deployments and tests may use released files before a content migration.
    files = []
    for path in sorted(Path(__file__).parent.joinpath('content').rglob('*.json')):
        stat = path.stat()
        files.append((str(path), stat.st_mtime_ns, stat.st_size))
    from backend import config, db as database
    identity = [str(config.DB_PATH), database.TURSO_URL, digest(database.TURSO_TOKEN)]
    revision = digest([__version__, identity, files, dep])
    timed('reading_digest', hashing)
    timed('reading_revision', started)
    return revision, dep


def prepare(dep):
    from backend.daily_briefing import home
    from backend.knowledge import locale
    started = time.perf_counter()
    english = locale.is_english()
    timing = dep['daily_clock']
    selected = next((row for row in dep.get('daily', []) if row['day'] <= timing['today']), None)
    queries = {}
    if 'sets' in dep:
        queries['sets'] = ('SELECT kind,published_json FROM fieldtofit_content_sets', ())
    if english and dep.get('library'):
        queries['library'] = (f'SELECT p.snapshot {LIBRARY_JOIN}', ())
    if selected is not None:
        queries['daily'] = home.snapshot_query(selected)
    try:
        bodies = batch(queries)
    except Exception as exc:
        raise PlatformError('Current publication state is unavailable', 'reading_unavailable', 503) from exc
    raw = {row['kind']: json.loads(row['published_json']) for row in bodies.get('sets', [])}
    from backend.knowledge.content_workspace import CONTENT
    for kind in ('news', 'watch'):
        if kind not in raw: raw[kind] = json.loads((CONTENT/(kind+'.json')).read_text())
    raw.setdefault('charts', None)
    g.reading_raw = raw
    g.reading_tables = {t: dep.get(t, []) for t in TABLES}
    g.reading_library = bodies.get('library', [])
    daily = home.preview(selected, timing, bodies.get('daily', []), 'en' if english else 'zh')
    timed('reading_database', started)
    return raw, daily


def slim_news(collection):
    items = []
    for original in collection['items']:
        item = {k: v for k, v in original.items() if k not in ('materials', 'materials_revision', 'maintenance')}
        if not item.get('codex_28_days'):
            item['interpretation'] = item['interpretation'][:1] if item.get('highlight') else []
            item['reading_summary'] = True
        graph = item.get('technical_map')
        if graph:
            # The first reviewed illustration is all the card needs.
            figures = [b for f in (graph.get('reading') or {}).get('findings', []) for b in f['blocks'] if b['kind']=='figure']
            item['technical_map'] = {k: graph[k] for k in ('slug','focus','question','takeaway','caution','change_summary','reports')}
            item['technical_map']['reading'] = {'findings': [{'blocks':figures[:1]}]}
        items.append(item)
    return copy.deepcopy({**collection, 'items': items, 'reading_summary': True})


def slim_watch(collection):
    items = []
    omit = ('materials', 'materials_revision', 'blocks', 'milestones', 'events')
    for original in collection['items']:
        item = {k: v for k, v in original.items() if k not in omit}
        item['materials_count'] = len(original.get('materials', []))
        item['interpretation'] = item['interpretation'][:2]
        item['reading_summary'] = True
        items.append(item)
    return copy.deepcopy({**collection, 'items': items, 'reading_summary': True})


def safety(raw, dep):
    # Changes in readable material availability and reviewed translation validity
    # invalidate old bodies even if a reader has deferred ordinary additions.
    from backend.knowledge.locale import source_hash, baseline
    values = []
    for kind in ('news', 'watch'):
        for item in raw[kind]['items']:
            if item['state'] != 'published': continue
            en = item.get('translations', {}).get('en', {})
            fingerprint = source_hash(kind, item)
            translated = (en.get('state') == 'reviewed' and en.get('source_hash') == fingerprint) or (not en and fingerprint in baseline().get(kind+':'+item['id'], []))
            values.append([item['id'], translated, [(m['id'], m['url'], m['coverage']) for m in item.get('reading_materials', [])], [key for key in ('technical_map','hot_card','ai_science') if item.get(key)]])
    return {'items': values, 'aliases': dep.get('fieldtofit_steward_aliases', []),
            'daily': [row['day'] for row in dep.get('daily', [])]}


def build(revision, dep):
    raw, daily = prepare(dep)
    started = time.perf_counter()
    from backend.knowledge.platform_news import news
    from backend.knowledge.platform_watch import watch
    from backend.knowledge.model_landscape import snapshot
    from backend.knowledge import locale
    n = news()
    g.reading_news = n
    w = watch()
    fields = locale.public_fields() if locale.is_english() else None
    project = lambda value: locale.project(value, fields) if fields is not None else value
    n, w, chart = project(n), project(w), project(snapshot())
    # Index the already translated full profile before dropping its heavy fields.
    search = {i['id']: json.dumps({k:v for k,v in i.items() if k!='maintenance'}, ensure_ascii=False).casefold() for i in w['items']}
    result = {'revision': revision, 'safety': safety(raw, dep), 'news': slim_news(n), 'watch': slim_watch(w), 'charts': chart, 'daily': daily}
    timed('reading_projection', started)
    return result, search


def overview(q='', type='', after='', view='full'):
    from backend.knowledge import locale
    from backend.knowledge.platform import text
    from backend.knowledge.home_preview import VIEWS, project
    if view not in VIEWS:
        raise PlatformError('Unknown reading view', 'invalid_view', 400)
    q, type = text(q, 'q', 200, False), text(type, 'type', 200, False)
    if type not in ('', 'model', 'agent', 'tool', 'skill', 'harness'):
        raise PlatformError('Unknown watch type', 'invalid_type', 400)
    for attempt in range(2):
        try: revision, dep = dependencies()
        except Exception as exc: raise PlatformError('Current publication state is unavailable', 'reading_unavailable', 503) from exc
        if after == revision: return {'revision': revision, 'unchanged': True}
        key = (revision, locale.is_english())
        with _LOCK:
            cached = _CACHE.get(key)
            if cached: _CACHE.move_to_end(key)
        if cached:
            result, search, _ = cached
        else:
            result, search = build(revision, dep)
            try: current, _ = dependencies()
            except Exception as exc: raise PlatformError('Current publication state is unavailable', 'reading_unavailable', 503) from exc
            if current != revision:
                # Discard all request-local projections before a consistent retry.
                for name in ('reading_raw','reading_tables','reading_news','english_published_fields','public_read_memo','reading_library'):
                    g.pop(name, None)
                continue
            size = len(json.dumps([result, search], ensure_ascii=False).encode())
            if size <= MAX_BYTES:
                with _LOCK:
                    _CACHE[key] = (result, search, size)
                    while len(_CACHE)>4 or sum(v[2] for v in _CACHE.values())>MAX_BYTES: _CACHE.popitem(last=False)
        # Shape the view on fresh containers. Only copy the retained nested data,
        # so neither the projection nor its consumer can mutate the shared cache.
        out = {**result, 'news': result['news'].copy(), 'watch': result['watch'].copy()}
        all_items = out['watch']['items']
        out['projects'] = {**out['watch'], 'origin':'developer_submission', 'items':[i for i in all_items if i.get('origin')=='developer_submission']}
        out['projects']['total'] = len(out['projects']['items'])
        out['watch']['items'] = [i for i in all_items if (not type or i['type']==type) and (not q or q.casefold() in search[i['id']])]
        out['watch']['total'] = len(out['watch']['items'])
        out['watch']['groups'] = [{**group,'count':sum(i['type']==group['id'] for i in out['watch']['items'])} for group in out['watch']['groups']]
        return copy.deepcopy(project(out, view))
    raise PlatformError('Published content changed during reading; retry', 'reading_changed', 503)
