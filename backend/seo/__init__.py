"""Public search pages read the same reviewed publications as HTTP and MCP.

No crawler-specific rendering. Reading projections are revision-checked on every
request; a withdrawal takes effect on the next read, including sitemap and errors.
"""
import html
import json
import os
import re
import shlex
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from backend.knowledge.codex_progress import calendar_month, calendar_rows
from xml.etree import ElementTree as ET

from flask import Blueprint, Response, redirect, render_template, request, g
from markupsafe import Markup

from backend.knowledge.platform import PlatformError
from backend.knowledge.platform_news import news
from backend.knowledge.platform_watch import watch

ROOT = Path(__file__).parent
ORIGIN = 'https://fieldtofit.top'
PAGES = json.loads((ROOT / 'pages.json').read_text())
AI_CLIENTS = json.loads((ROOT / 'ai_clients.json').read_text())
bp = Blueprint('search', __name__, template_folder='templates')
DETAIL = re.compile(r'^/(news/D-\d{2,}|watch/CW-[MATSH]\d{2,}|maps/[a-z][a-z0-9]*(?:-[a-z0-9]+)*)$')
LEGACY = {'/information', '/apps', '/legacy/information', '/legacy/apps', '/tasks',
          '/briefs', '/collection', '/compare', '/cases', '/account', '/feedback',
          '/admin', '/admin/curation', '/discover', '/daily-news'}


def detail_url(ident):
    return ('/news/' if ident.startswith('D-') else '/watch/') + ident


def public_link(value):
    match = re.fullmatch(r'/for-you#(?:news|watch)-((?:d-\d+|cw-[matsh]\d+))', value, re.I)
    return detail_url(match[1].upper()) if match else value


def inline(value):
    """Same limited reviewed Markdown as WatchText; escape before adding tags."""
    pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*|`([^`]+)`')
    parts, end = [], 0
    for match in pattern.finditer(value):
        parts.append(html.escape(value[end:match.start()]))
        label, url, bold, code = match.groups()
        if url:
            url = public_link(url)
            parts.append(f'<a href="{html.escape(url, quote=True)}">{html.escape(label)}</a>'
                         if url.startswith(('https://', '/watch/', '/news/', '/en/watch/', '/en/news/', '/maps/', '/en/maps/')) else html.escape(label))
        elif bold:
            parts.append('<strong>' + html.escape(bold) + '</strong>')
        else:
            parts.append('<code>' + html.escape(code) + '</code>')
        end = match.end()
    parts.append(html.escape(value[end:]))
    return Markup(''.join(parts))


bp.add_app_template_filter(inline, 'search_inline')
bp.add_app_template_filter(public_link, 'search_link')
bp.add_app_template_filter(lambda value: datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(ZoneInfo('Asia/Shanghai')).strftime('%Y-%m-%d %H:%M'), 'codex_beijing')


def preview():
    return os.getenv('VERCEL_ENV') == 'preview' or request.host != 'fieldtofit.top'


@bp.after_app_request
def search_headers(response):
    if hasattr(g, 'reading_timings'):
        response.headers['Server-Timing'] = ', '.join(f'{name};dur={elapsed:.2f}' for name, elapsed in g.reading_timings)
    if request.path.startswith('/en') or request.path in ('/api/v1/platform/news', '/api/v1/platform/watch', '/api/v1/platform/maps', '/', '/connect') or request.path.rstrip('/') in PAGES or request.path.startswith(('/news/', '/watch/', '/maps')):
        response.headers['Cache-Control'] = 'no-store'
    if preview() or request.path.startswith('/api/') or request.path in LEGACY or request.path.startswith('/records/') or response.status_code >= 400:
        response.headers['X-Robots-Tag'] = 'noindex, nofollow' if preview() else 'noindex'
    return response


@bp.get('/robots.txt')
def robots():
    body = ('User-agent: *\nDisallow: /\n' if preview() else
            'User-agent: *\nAllow: /\nSitemap: ' + ORIGIN + '/sitemap.xml\n')
    return Response(body, content_type='text/plain; charset=utf-8', headers={'Cache-Control': 'no-store'})


def published_dates_query():
    # Never use mutable draft timestamps, migration dates or reachability checks.
    # Compare only public fields; unchanged publications don't manufacture freshness.
    fields = ('state','name','organization','title','summary','introduction','type',
              'source_published_at','event_date','checked_at','interpretation','blocks',
              'sources','related','note','editor','highlight','attention','origin',
              'submission','reading_materials','aliases','source_reading','ai_science','technical_map','hot_card','publication.updated_at')
    projection = 'json_array(' + ','.join("json_extract(snapshot,'$."+key+"')" for key in fields) + ')'
    return f"""WITH revisions AS (
        SELECT kind,item_id,action,created_at,{projection} body,
          LAG({projection}) OVER (PARTITION BY kind,item_id ORDER BY seq) previous
        FROM fieldtofit_content_history
        WHERE kind IN ('news','watch') AND item_id!='*'
          AND action IN ('import','publish','withdraw','merge_source','restore_draft'))
        SELECT kind,item_id,MAX(created_at) changed FROM revisions
        WHERE action='publish' AND (previous IS NULL OR body!=previous)
        GROUP BY kind,item_id"""


def sitemap_entries():
    """One fresh public snapshot; omit unrelated material-health/relationship reads."""
    from backend.db import get_db, TursoConnection
    from backend.knowledge import content_workspace as workspace
    from backend.knowledge.stewardship import resolve

    queries = [("SELECT kind,published_json FROM fieldtofit_content_sets WHERE kind IN ('news','watch')", ()),
               ('SELECT source_id,target_id FROM fieldtofit_steward_aliases', ()),
               (published_dates_query(), ()),
               ("SELECT i.day,p.published_at FROM fieldtofit_daily_issues i JOIN fieldtofit_daily_publications p ON p.day=i.day AND p.revision=i.published_revision WHERE i.state='published'", ())]
    with get_db() as db:
        if isinstance(db, TursoConnection):
            rows = [cursor.fetchall() for cursor in db.atomic_statements(queries, read_only=True)]
        else:
            db.execute('BEGIN')
            rows = [db.execute(sql, params).fetchall() for sql, params in queries]
        raw = {row['kind']: json.loads(row['published_json']) for row in rows[0]}
        dates = {(row['kind'], row['item_id']): row['changed'] for row in rows[2]}
        entries = []
        for kind in ('news', 'watch'):
            data = raw.get(kind)
            if data is None:
                data = json.loads((workspace.CONTENT / (kind + '.json')).read_text())
            # Reuse the public validator/projection, without fetching maintenance
            # decorations. Reviewed aliases come from the same database snapshot.
            for item in workspace.render(kind, data)['items']:
                if resolve(item['id'], db, rows[1]) == item['id']:
                    entries.append((detail_url(item['id']), dates.get((kind, item['id']))))
                    if item.get('technical_map'):
                        entries.append(('/maps/'+item['technical_map']['slug'], dates.get((kind,item['id']))))
        if rows[3]:entries.extend([('/for-you/daily',None),('/for-you/daily/archive',None)]+[('/for-you/daily/'+r['day'],r['published_at']) for r in rows[3]])
        return entries


@bp.get('/sitemap.xml')
def sitemap():
    try:
        entries = sitemap_entries()
        namespace = 'http://www.sitemaps.org/schemas/sitemap/0.9'
        ET.register_namespace('', namespace)
        root = ET.Element('{'+namespace+'}urlset')
        def add(path, changed=None):
            node = ET.SubElement(root, 'url')
            ET.SubElement(node, 'loc').text = ORIGIN + path
            translated=ET.SubElement(root, 'url');ET.SubElement(translated,'loc').text=ORIGIN+'/en'+path
            if changed:ET.SubElement(translated,'lastmod').text=changed
            if changed:
                ET.SubElement(node, 'lastmod').text = changed
        add('/maps')
        for path in PAGES:
            add(path)
        from backend.llm_evolution import sitemap_entries as evolution_entries
        for path, changed in evolution_entries():
            add(path, changed)
        for path, changed in entries:
            add(path, changed)
        return Response(ET.tostring(root, encoding='utf-8', xml_declaration=True),
                        content_type='application/xml; charset=utf-8', headers={'Cache-Control': 'no-store'})
    except Exception:
        return Response('Sitemap temporarily unavailable', status=503,
                        content_type='text/plain; charset=utf-8', headers={'Cache-Control': 'no-store'})


def shell_path(dist):
    return dist / 'index.html' if (dist / 'index.html').exists() else ROOT / 'client.html'


def document(dist, title, description, path, body='', status=200, index=True, bootstrap=None):
    english=request.path=='/en' or request.path.startswith('/en/')
    if english:
        from backend.knowledge import locale
        from backend.seo.locale import english_html
        title=locale.text(title);description=locale.text(description);body=english_html(body)
    clean=path.removeprefix('/en') or '/for-you'
    path=('/en'+clean) if english else clean
    source = shell_path(dist)
    if not source.exists():
        return Response('Frontend build unavailable', status=503, headers={'Cache-Control': 'no-store'})
    content = source.read_text()
    content = re.sub(r'<!--english-entry:(/assets/[\w.-]+\.js)-->',
                     r'<link rel="modulepreload" crossorigin href="\1">' if english and status == 200 else '', content)
    if clean == '/for-you' and status == 200 and bootstrap and 'id="home-critical"' in content:
        # Let the browser paint the already styled lead while fetching the rest
        # of the CSS. The real stylesheet stays outside React's replaceable root.
        styles = re.findall(r'<link rel="stylesheet"[^>]*>', content)
        for style in styles:
            content = content.replace(style, style.replace('rel="stylesheet"', 'rel="preload" as="style"'), 1)
        content = content.replace('</body>', ''.join(styles) + '</body>')
        content = content.replace('</head>', render_template('home_shell.html') + '<link rel="preload" as="image" fetchpriority="high" '
                                  'href="/assets/for-you-scene/poster.webp"></head>')
    content=re.sub(r'<html[^>]*>', '<html lang="'+('en' if english else 'zh-CN')+'">',content,count=1)
    # Replace, never append conflicting canonical or Open Graph tags.
    content = re.sub(r'<title>.*?</title>', '', content, flags=re.S)
    content = re.sub(r'<meta\s+(?:name="(?:description|robots)"|property="og:(?:title|description|url)")[^>]*>', '', content)
    content = re.sub(r'<link\s+rel="canonical"[^>]*>', '', content)
    escape = lambda s: html.escape(s, quote=True)
    url = ORIGIN + path
    meta = (f'<title>{escape(title)}</title><meta name="description" content="{escape(description)}">'
            f'<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}">'
            f'<meta property="og:url" content="{escape(url)}"><link rel="canonical" href="{escape(url)}">'
            f'<meta name="robots" content="{"index, follow" if index and not preview() else "noindex"}">')
    meta+=f'<link rel="alternate" hreflang="zh-CN" href="{ORIGIN+clean}"><link rel="alternate" hreflang="en" href="{ORIGIN+"/en"+clean}">'
    content = content.replace('</head>', meta + '</head>')
    content = content.replace('<div id="root"></div>', '<div id="root">' + body + '</div>')
    if bootstrap is not None and status == 200:
        # JSON is data, escaped against script termination; never translated as HTML.
        encoded = json.dumps(bootstrap, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
        content = content.replace('</body>', '<script type="application/json" id="fieldtofit-reading">'+encoded+'</script></body>')
    if status >= 400:
        # Do not turn an actual 404/503 into a cached client success or leak a stale body.
        content = re.sub(r'<script\b[^>]*>.*?</script>', '', content, flags=re.S)
    return Response(content, status=status, content_type='text/html; charset=utf-8',
                    headers={'Cache-Control': 'no-store', **({'X-Robots-Tag': 'noindex'} if not index else {})})


def ai_index(english):
    """Read both indexes at one instant. Never cache published bodies across requests."""
    from backend.db import get_db
    from backend.knowledge import locale
    from backend.knowledge.content_workspace import CONTENT

    try:
        with get_db() as db:
            rows = db.execute("SELECT kind,published_json FROM fieldtofit_content_sets WHERE kind IN ('news','watch')").fetchall()
    except Exception as exc:
        # Source-only installations prior to workspace migration use released files.
        if 'no such table: fieldtofit_content_sets' not in str(exc):
            raise
        rows = []
    raw = {row['kind']: json.loads(row['published_json']) for row in rows}
    for kind in ('news', 'watch'):
        if kind not in raw:
            raw[kind] = json.loads((CONTENT / (kind + '.json')).read_text())

    # The template needs neither stewardship decorations nor the material library.
    # Reuse the same validated events for profile enrichment and the Codex calendar.
    events = g.reading_news = news(_data=raw['news'])
    profiles = watch(_data=raw['watch'])
    fields = ('id', 'title', 'summary', 'hot_card', 'publication', 'technical_map', 'codex_28_days', 'sources')
    collections = {
        'news': {'codex_progress': events['codex_progress'], 'report_selection': events['report_selection'],
                 'items': [{k: row[k] for k in fields if k in row} for row in events['items']]},
        'watch': {'items': [{k: row[k] for k in ('id', 'name', 'introduction')} for row in profiles['items']]},
    }
    if not english:
        return collections
    translations = {key: value for kind, data in raw.items()
                    for key, value in locale.reviewed_fields(kind, data['items']).items()}
    return locale.project(collections, {'__objects__': translations})


def page(path, dist):
    english=path=='/en' or path.startswith('/en/')
    if english:path=path.removeprefix('/en') or '/'
    prefix='/en' if english else ''
    def localized(value):
        # Empty optional sections have no text to translate. In particular, a
        # cached homepage must not reload publication bodies for None / [].
        if not english or not value:return value
        from backend.knowledge import locale
        return locale.project(value,locale.public_fields())
    if path == '/for-you/evolution' or path.startswith('/for-you/evolution/'):
        from backend.llm_evolution import page as evolution_page
        return evolution_page(path, dist, english)
    if path == '/for-you/daily' or path.startswith('/for-you/daily/'):
        from backend.daily_briefing.seo import page as daily_page
        return daily_page(path, dist, english)
    if path == '/':
        return redirect(prefix+'/for-you' + ('?' + request.query_string.decode('utf-8', errors='replace') if request.query_string else ''), 308)
    if path == '/connect':
        return redirect(prefix+'/for-your-ai', 308)
    if path.endswith('/') and (path.rstrip('/') in PAGES or path.rstrip('/') == '/maps' or DETAIL.fullmatch(path.rstrip('/'))):
        return redirect(prefix+path.rstrip('/'), 308)
    if path not in PAGES and path != '/maps' and not DETAIL.fullmatch(path):
        return None
    if (path == '/for-you' and not request.args.get('object')) or path in ('/for-you/news','/for-you/hot-cards','/for-you/codex','/for-you/models','/for-you/watch','/for-you/openai','/for-you/anthropic','/for-you/ai-science'):
        from backend.seo.for_you import page as for_you_page
        return for_you_page(path, dist, english)
    try:
        item = None
        collections = {}
        catalog = None
        revision = ''
        reading = None
        if path == '/changelog':
            from backend.site_changelog import history
            info = PAGES[path]
            body = render_template('changelog.html', data=history('en' if english else 'zh'), english=english,
                                   heading=info['heading'][int(english)], description=info['description'][int(english)])
            return document(dist, info['title'][int(english)], info['description'][int(english)], path, body)
        if path == '/for-you' and request.args.get('object'):
            return document(dist, PAGES[path]['title'][0], PAGES[path]['description'][0], path, index=False)
        if path == '/maps' or path.startswith('/maps/'):
            from backend.knowledge.technical_maps import maps
            collection = maps(slug=path.split('/')[-1] if path != '/maps' else '', archive=request.args.get('archive','all'), q=request.args.get('q',''))
            collection=localized(collection)
            obj = collection['items'][0] if path != '/maps' else None
            title = (obj['question'] if obj else '技术报告精选&分析')+' · FieldToFit'
            description = obj['takeaway'] if obj else '精选原始报告，读懂核心结论、证据和适用边界。'
            body = render_template('technical_maps.html', maps=collection, item=obj, english=english)
            return document(dist,title,description,path,body)
        if path in PAGES:
            info = PAGES[path]
            title, description, heading = info['title'][int(english)], info['description'][int(english)], info['heading'][int(english)]
            if path == '/for-you':
                from backend.knowledge.api import read_allowed
                if not read_allowed():
                    return document(dist, title, description, path, status=401, index=False)
                from backend.knowledge.reading import overview
                reading = overview(q=request.args.get('q',''), type=request.args.get('type',''))
                collections = {'news':reading['news'], 'watch':reading['watch']}
            elif path == '/for-your-ai':
                collections = ai_index(english)
            elif path == '/community':
                collections = localized({'watch': watch(origin='developer_submission')})
            elif path == '/sources':
                from backend.knowledge.source_catalog import registry
                catalog = registry()
        else:
            kind, ident = path.strip('/').split('/')
            collection = (news if kind == 'news' else watch)(id=ident)
            collection=localized(collection)
            item = collection['items'][0]
            if item['id'] != ident:
                return redirect(prefix+detail_url(item['id']), 308)
            revision = collection['revision']
            title = item.get('title', item['name']) + ' · FieldToFit'
            heading = item.get('title', item['name'])
            description = item.get('summary', item.get('introduction', ''))
        related_maps = []
        if item:
            from backend.knowledge.technical_maps import maps
            related_maps = [m for m in maps()['items'] if m['id']==item['id'] or any(r['id']==item['id'] for r in m['related'])]
        catalog=localized(catalog);related_maps=localized(related_maps)
        topic = collections.get('news', {}).get('codex_progress', {})
        month = topic.get('days', [{}])[0].get('date', '')[:7] if topic.get('days') else ''
        calendar_cells = calendar_month(*map(int, month.split('-')), topic) if month else []
        calendar_title = month if english else month.replace('-', '年') + '月' if month else ''
        calendar_items = {entry['id']: entry for entry in collections.get('news', {}).get('items', [])}
        body = render_template('search.html', pages=PAGES, path=path, heading=heading,
                               description=description, item=item, collections=collections, ai_clients=AI_CLIENTS, ai_endpoint=request.url_root.rstrip('/')+'/api/mcp/curated', ai_command_endpoint=shlex.quote(request.url_root.rstrip('/')+'/api/mcp/curated'),
                               catalog=catalog, revision=revision, related_maps=related_maps, calendar_cells=calendar_cells, calendar_rows=calendar_rows(calendar_cells),
                               calendar_title=calendar_title, calendar_items=calendar_items, english=english,
                               daily_preview=reading['daily'] if reading else None)
        boot = {'language':'en' if english else 'zh', 'q':request.args.get('q',''), 'type':request.args.get('type',''), 'data':reading} if reading else None
        return document(dist, title, description, path, body, bootstrap=boot)
    except PlatformError as exc:
        status = exc.status if exc.status in (400, 404) else 503
    except Exception:
        status = 503
    heading = '资料不存在或已下架' if status == 404 else '资料暂时无法读取'
    body = render_template('search.html', pages=PAGES, path=path, heading=heading,
                           description='', item=None, collections={}, catalog=None, revision='')
    return document(dist, 'FieldToFit · '+heading, '', path, body, status, False)
