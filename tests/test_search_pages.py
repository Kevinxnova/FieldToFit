"""Search HTML, publication boundaries and metadata; isolated SQLite, no search submissions."""
import copy
import html
import json
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
from test_knowledge import client
from test_content_workspace import migrate, make, valid, publish, call
from backend.db import get_db
from backend import seo


@pytest.fixture
def site(client, tmp_path, monkeypatch):
    import backend.api.main as main
    dist = tmp_path / 'dist'
    dist.mkdir()
    (dist / 'index.html').write_text(Path('frontend/index.html').read_text())
    monkeypatch.setattr(main, 'CLIENT_DIST', dist)
    monkeypatch.delenv('VERCEL_ENV', raising=False)
    return client


def get(site, path):
    return site.get(path, base_url=seo.ORIGIN)


def urls(site):
    response = get(site, '/sitemap.xml')
    assert response.status_code == 200
    assert response.mimetype == 'application/xml'
    ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    root = ET.fromstring(response.data)
    return {node.find('s:loc', ns).text: node.findtext('s:lastmod', namespaces=ns) for node in root}


@pytest.mark.parametrize('path', seo.PAGES)
def test_main_copy_and_one_canonical(site, path):
    response = get(site, path)
    assert response.status_code == 200
    copy = seo.PAGES[path]
    assert '<h1>' + html.escape(copy['heading'][0]) + '</h1>' in response.text
    assert html.escape(copy['description'][0]) in response.text
    assert response.text.count('rel="canonical"') == 1
    assert response.text.count('property="og:title"') == 1
    assert '<title>' + copy['title'][0] + '</title>' in response.text
    assert f'href="{seo.ORIGIN}{path}"' in response.text
    assert 'X-Robots-Tag' not in response.headers
    assert response.headers['Cache-Control'] == 'no-store'


@pytest.mark.parametrize('kind', ['news', 'watch'])
def test_every_published_detail_html_matches_public_api(site, kind):
    collection = site.get('/api/v1/platform/'+kind).json
    for item in collection['items']:
        response = get(site, seo.detail_url(item['id']))
        assert response.status_code == 200, item['id']
        assert f'data-public-revision="{collection["revision"]}"' in response.text
        assert html.escape(item.get('title', item['name'])) in response.text
        assert html.escape(item.get('summary', item.get('introduction', ''))) in response.text
        for point in item['interpretation']:
            assert html.escape(point['title']) in response.text
            assert str(seo.inline(point['text'])) in response.text
        for block in item.get('blocks', []):
            for text in ([block['text']] if block['kind']=='paragraph' else [cell for row in block['rows'] for cell in row]):
                assert str(seo.inline(text)) in response.text
        for source in item['sources']:
            assert html.escape(source['url'], quote=True) in response.text


def test_sitemap_exact_public_set_and_real_dates(site):
    expected = {seo.ORIGIN+p for p in seo.PAGES} | {seo.ORIGIN+'/maps'}
    expected.update(seo.ORIGIN+m['path'] for m in site.get('/api/v1/platform/maps').json['items'])
    for kind in ('news', 'watch'):
        expected.update(seo.ORIGIN+seo.detail_url(item['id']) for item in site.get('/api/v1/platform/'+kind).json['items'])
    from backend.llm_evolution import sitemap_entries as evolution_entries
    topic_dates = {seo.ORIGIN+p:date for p,date in evolution_entries()}
    expected.update(topic_dates)
    actual = urls(site)
    expected.update(seo.ORIGIN+'/en'+url.removeprefix(seo.ORIGIN) for url in list(expected))
    assert set(actual) == expected
    topic_dates.update({seo.ORIGIN+'/en'+url.removeprefix(seo.ORIGIN):date for url,date in list(topic_dates.items())})
    assert all(date == topic_dates.get(url) for url,date in actual.items())  # only editorial changes supply dates
    for url in actual:
        response = get(site, url.removeprefix(seo.ORIGIN))
        assert response.status_code == 200, (url, response.status_code)
    migrate(site)
    assert urls(site) == actual  # importing unchanged content doesn't manufacture freshness


@pytest.mark.parametrize('kind', ['news', 'watch'])
def test_draft_publish_edit_withdraw_no_cached_body(site, kind):
    migrate(site)
    ident, _ = make(site, kind)
    draft = valid(site, kind, ident)
    path = seo.detail_url(ident)
    assert get(site, path).status_code == 404
    assert seo.ORIGIN+path not in urls(site)
    publish(site, kind, ident)
    assert get(site, path).status_code == 200
    for prefix in ('', '/en'):
        index = get(site, prefix + '/for-your-ai')
        assert f'href="{prefix}{path}"' in index.text and 'INTERNAL-SECRET' not in index.text
    date = urls(site)[seo.ORIGIN+path]
    assert date and 'T' in date
    publish(site, kind, ident)
    assert urls(site)[seo.ORIGIN+path] == date  # no-op publication is not a content update
    draft = call(site, f'/content/{kind}/{ident}', method='get').json
    draft['draft']['title' if kind == 'news' else 'name'] = 'UNPUBLISHED-SECRET'
    assert call(site, f'/content/{kind}/{ident}', draft, 'patch').status_code == 200
    assert 'UNPUBLISHED-SECRET' not in get(site, path).text
    assert 'INTERNAL-SECRET' not in get(site, path).text
    assert urls(site)[seo.ORIGIN+path] == date
    publish(site, kind, ident)
    assert 'UNPUBLISHED-SECRET' in get(site, path).text
    d = call(site, f'/content/{kind}/{ident}', method='get').json
    response = call(site, f'/content/{kind}/{ident}/withdraw', {'draft_version':d['draft_version'], 'reason':'isolation test', 'confirmed':True})
    assert response.status_code == 200, response.json
    page = get(site, path)
    assert page.status_code == 404 and 'UNPUBLISHED-SECRET' not in page.text
    for prefix in ('', '/en'):
        index = get(site, prefix + '/for-your-ai')
        assert index.status_code == 200 and f'href="{prefix}{path}"' not in index.text
    assert seo.ORIGIN+path not in urls(site)
    assert '<script ' not in page.text and page.headers['Cache-Control'] == 'no-store'


def test_merge_redirect_checks_public_destination(site):
    migrate(site)
    with get_db() as db:
        db.execute('INSERT INTO fieldtofit_steward_aliases VALUES(?,?,?)', ('D-999','D-01','test'))
    response = get(site, '/news/D-999')
    assert response.status_code == 308 and response.headers['Location'] == '/news/D-01'
    assert response.headers['Cache-Control'] == 'no-store'
    with get_db() as db:
        row = db.execute("SELECT published_json FROM fieldtofit_content_sets WHERE kind='news'").fetchone()
        data = json.loads(row[0])
        next(i for i in data['items'] if i['id']=='D-01')['state'] = 'withdrawn'
        db.execute("UPDATE fieldtofit_content_sets SET published_json=? WHERE kind='news'", (json.dumps(data),))
    response = get(site, '/news/D-999')
    assert response.status_code == 404 and 'Location' not in response.headers


def test_robots_preview_errors_and_private_routes(site, monkeypatch):
    r = get(site, '/robots.txt')
    assert r.mimetype == 'text/plain' and 'Sitemap: '+seo.ORIGIN+'/sitemap.xml' in r.text
    assert 'Disallow:' not in r.text  # crawlers must be able to read noindex headers
    assert get(site, '/api/v1/platform/news').headers['X-Robots-Tag'] == 'noindex'
    for path in ('/admin', '/collection', '/account', '/feedback'):
        response = get(site, path)
        assert response.status_code == 200 and response.headers['X-Robots-Tag'] == 'noindex'
    for path in ('/news/D-9999', '/watch/CW-M9999', '/unknown', '/news/bad'):
        response = get(site, path)
        assert response.status_code == 404 and response.headers['X-Robots-Tag'] == 'noindex'
    assert get(site, '/api/v1/admin/workspace/status').status_code == 401
    assert get(site, '/api/v1/platform/news').headers['Cache-Control'] == 'no-store'
    monkeypatch.setenv('VERCEL_ENV', 'preview')
    assert 'Disallow: /\n' in get(site, '/robots.txt').text
    assert 'noindex' in get(site, '/for-you').headers['X-Robots-Tag']
    assert 'name="robots" content="noindex"' in get(site, '/for-you').text


def test_redirects_query_canonical_and_failure(site, monkeypatch):
    response = get(site, '/?utm_source=demo')
    assert response.status_code == 308 and response.headers['Location'] == '/for-you?utm_source=demo'
    assert get(site, '/connect').headers['Location'] == '/for-your-ai'
    assert get(site, '/for-you?object=legacy').headers['X-Robots-Tag'] == 'noindex'
    assert get(site, '/news/D-01/').headers['Location'] == '/news/D-01'
    assert f'rel="canonical" href="{seo.ORIGIN}/for-you"' in get(site, '/for-you?q=test').text
    def broken(*args, **kwargs):
        raise RuntimeError('SECRET database credentials')
    from backend.knowledge import reading
    monkeypatch.setattr(reading, 'dependencies', broken)
    monkeypatch.setattr(seo, 'news', broken)
    monkeypatch.setattr(seo, 'sitemap_entries', broken)
    for path in ('/for-you', '/for-your-ai', '/en/for-your-ai', '/news/D-01', '/sitemap.xml'):
        response = get(site, path)
        assert response.status_code == 503 and 'SECRET' not in response.text
        assert response.headers['Cache-Control'] == 'no-store'


def test_escaped_markup_and_metadata(site, monkeypatch):
    data = copy.deepcopy(site.get('/api/v1/platform/news?id=D-01').json)
    data['items'][0].update(title='Title <script>alert(1)</script>', summary='"/><script>unsafe</script>')
    monkeypatch.setattr(seo, 'news', lambda **kw: data)
    response = get(site, '/news/D-01')
    assert response.status_code == 200 and '<script>alert(1)' not in response.text
    assert '&lt;script&gt;alert(1)' in response.text
    assert '<a' not in str(seo.inline('[bad](javascript:alert)'))
    assert '<img' not in str(seo.inline('<img src=x> **<script>**'))


def test_sitemap_uses_public_snapshot_without_maintenance_reads(site, monkeypatch):
    from backend.knowledge import stewardship
    expected = urls(site)
    migrate(site)
    def unavailable(*args, **kwargs):
        raise RuntimeError('Material health unavailable')
    monkeypatch.setattr(stewardship, 'decorate', unavailable)
    assert urls(site) == expected
    with get_db() as db:
        db.execute('INSERT INTO fieldtofit_steward_aliases VALUES(?,?,?)', ('D-01','D-02','test'))
        db.execute('INSERT INTO fieldtofit_steward_aliases VALUES(?,?,?)', ('D-02','D-03','test'))
    actual = urls(site)
    assert seo.ORIGIN+'/news/D-01' not in actual
    assert seo.ORIGIN+'/news/D-02' not in actual
    assert seo.ORIGIN+'/news/D-03' in actual
    assert set(actual) == set(expected) - {seo.ORIGIN+prefix+'/news/'+ident for prefix in ('','/en') for ident in ('D-01','D-02')}


def test_remote_sitemap_reads_one_atomic_snapshot(site, monkeypatch):
    from contextlib import contextmanager
    import backend.db as database
    migrate(site)
    expected = urls(site)
    batches = []
    original_get_db = database.get_db
    class Remote(database.TursoConnection):
        def __init__(self, local):
            self.local = local
        def atomic_statements(self, statements, read_only=False):
            assert read_only
            batches.append(statements)
            return [self.local.execute(sql, args) for sql, args in statements]
        def execute(self, *args):
            raise AssertionError('Sitemap must not perform extra remote reads')
    @contextmanager
    def remote_db():
        with original_get_db() as local:
            yield Remote(local)
    monkeypatch.setattr(database, 'get_db', remote_db)
    assert urls(site) == expected
    assert len(batches) == 1
    assert len(batches[0]) == 4  # Daily archive joins the same atomic read snapshot.


@pytest.mark.parametrize('language', ['zh', 'en'])
def test_ai_index_reads_a_single_public_pair(site, language, monkeypatch):
    import sqlite3
    migrate(site)
    prefix = '/en' if language == 'en' else ''
    expected = []
    for kind in ('news', 'watch'):
        entries = site.get('/api/v1/platform/' + kind + '?lang=' + language).json['items']
        expected.extend((prefix + '/' + kind + '/' + row['id'], row.get('title') or row['name']) for row in entries)
    queries = []
    connect = sqlite3.connect

    def count(*args, **kwargs):
        db = connect(*args, **kwargs)
        db.set_trace_callback(lambda sql: queries.append(sql) if sql.startswith('SELECT') else None)
        return db

    monkeypatch.setattr(sqlite3, 'connect', count)
    page = get(site, prefix + '/for-your-ai?q=missing')
    assert page.status_code == 200 and page.headers['Cache-Control'] == 'no-store'
    assert len(queries) == 1 and 'published_json' in queries[0]
    from bs4 import BeautifulSoup
    doc = BeautifulSoup(page.data, 'html.parser', from_encoding='utf-8')
    assert [(a['href'], a.text) for a in doc.select('main article > h3 > a')] == expected
    assert doc.find(id='fieldtofit-reading') is None


@pytest.mark.parametrize('language', ['zh', 'en'])
def test_ai_setup_without_javascript_keeps_all_client_paths(site, language):
    path = '/en/for-your-ai' if language == 'en' else '/for-your-ai'
    response = get(site, path)
    assert response.status_code == 200
    setup = response.text.split('id="ai-connect"', 1)[1].split('id="ai-codex-sync"', 1)[0]
    for name in ('Codex', 'Claude', 'OpenClaw', 'Pi'):
        assert f'<h3>{name}</h3>' in setup
    for command in ('codex mcp add fieldtofit --url', 'claude mcp add --transport http fieldtofit',
                    'openclaw mcp add fieldtofit --url', 'pi mcp add fieldtofit --url'):
        assert command in setup
    assert '{endpoint}' not in setup
    assert seo.ORIGIN+'/api/mcp/curated' in setup
    assert 'https://pi.dev/docs/latest/mcp' in setup
    assert seo.AI_CLIENTS['checked_at'] in setup
    assert 'id="ai-first-read"' in setup
    if language == 'en':
        assert 'lang=&#34;en&#34;' in setup or 'lang="en"' in setup
        assert 'A website service check does not verify client setup.' in setup
        import re
        assert not re.search('[\u3400-\u9fff]', setup)
    else:
        assert '网页服务检查不代表客户端接入成功' in setup
