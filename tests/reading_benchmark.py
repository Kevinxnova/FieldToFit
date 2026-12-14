"""Isolated HTML benchmark. Run once per path in a fresh process.

python tests/reading_benchmark.py /absolute/repo /en/for-you/ai-science --sample
Uses disposable SQLite with local seeds. No production credentials or network timing.
"""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import statistics
import sys
import tempfile
import time


def add_sample(db):
    """Four fixed studies in the temporary snapshot so the research page isn't empty."""
    with db.get_db() as connection:
        news = json.loads(connection.execute(
            "SELECT published_json FROM fieldtofit_content_sets WHERE kind='news'"
        ).fetchone()[0])
        for n in range(1, 5):
            day = f'2025-02-0{n}'
            news['items'].append({
                'id': f'D-9990{n}', 'state': 'published', 'name': f'Isolated study {n}',
                'organization': 'OpenAI', 'title': f'Sample {n}', 'summary': 'Isolated data',
                'source_published_at': day, 'event_date': day, 'checked_at': day,
                'interpretation': [{'title': 'Test', 'text': 'Test', 'locator': 'Page 2', 'source_ids': ['S1']}],
                'sources': [{'id': 'S1', 'title': 'Sample', 'url': f'https://example.org/{n}', 'coverage': 'link_only'}],
                'related': [], 'note': '', 'editor': 'Fixture', 'highlight': False,
                'ai_science': {
                    'field': 'math', 'question': 'Question?', 'contribution': 'Sample', 'method': 'Example',
                    'verification': 'Sample', 'limits': 'Synthetic', 'status': 'Preprint', 'source_id': 'S1',
                    'locator': 'Page 2', 'previous_id': f'D-9990{n-1}' if n > 1 else ''
                }
            })
        connection.execute("UPDATE fieldtofit_content_sets SET published_json=?,revision=revision+1 WHERE kind='news'",
                           (json.dumps(news),))


def benchmark(repo, root, path, sample):
    sys.path.insert(0, str(repo))
    os.chdir(repo)
    os.environ.update(PYTHON_DOTENV_DISABLED='1', FIELDTOFIT_DATA_DIR=str(root),
                      ADMIN_PASSWORD='fixture-only', FIELDTOFIT_READ_TOKEN='', FIELDTOFIT_ANALYTICS_ENABLED='0',
                      TURSO_DATABASE_URL='', TURSO_AUTH_TOKEN='')
    import backend.db as db
    from backend.api import main
    from backend.knowledge import content_workspace as ws
    db.init_db()
    ws.migrate()
    if sample:
        add_sample(db)
    dist = root / 'dist'
    dist.mkdir()
    (dist / 'index.html').write_text((repo / 'frontend/index.html').read_text())
    main.CLIENT_DIST = dist
    client = main.app.test_client()
    original = db.sqlite3.connect
    queries, connections = [], []

    def connect(*args, **kwargs):
        conn = original(*args, **kwargs)
        connections.append(True)
        # Only retain query counts. Never log expanded SQL or editorial bodies.
        def trace(sql):
            if sql.lstrip().upper().startswith('SELECT'):
                queries.append('sqlite_master' in sql.lower())
        conn.set_trace_callback(trace)
        return conn

    db.sqlite3.connect = connect

    def measure(url):
        queries.clear()
        connections.clear()
        start = time.perf_counter()
        response = client.get(url)
        elapsed = (time.perf_counter() - start) * 1000
        assert response.status_code == 200, response.text[:200]
        metrics = re.findall(r'(reading_\w+);dur=([\d.]+)', response.headers.get('Server-Timing', ''))
        # A rebuild checks the revision twice. Include both in the per-page sum.
        totals = {}
        for name, duration in metrics:
            totals[name] = round(totals.get(name, 0) + float(duration), 2)
        return response.data, {'ms': round(elapsed, 2), 'selects': len(queries), 'connections': len(connections),
                               'schema_probes': sum(queries), 'server_ms': totals,
                               'revision_checks': sum(name == 'reading_revision' for name, _ in metrics),
                               'bytes': len(response.data), 'gzip': len(gzip.compress(response.data))}

    rows = []
    for _ in range(6):
        page, row = measure(path)
        rows.append(row)
    extra = []
    if path.endswith('/for-your-ai'):
        # Compare only the server-rendered main content. Hashes of build assets
        # and the client-side requests of the separate reading page are irrelevant.
        main_content = page.split(b'<main', 1)[1].split(b'</main>', 1)[0]
        return {'path': path, 'html': rows, 'cold_ms': rows[0]['ms'],
                'warm_median_ms': statistics.median(row['ms'] for row in rows[1:]),
                'main_sha256': hashlib.sha256(main_content).hexdigest()}
    if b'id="fieldtofit-reading"' not in page:
        for kind in ('news', 'watch', 'model-landscape', 'watch?origin=developer_submission'):
            _, row = measure('/api/v1/platform/' + kind)
            extra.append({'path': kind, **row})
    news = client.get('/api/v1/platform/news').json
    return {'path': path, 'html': rows, 'cold_ms': rows[0]['ms'],
            'warm_median_ms': statistics.median(row['ms'] for row in rows[1:]),
            'initial_extra': extra, 'initial_bytes': len(page) + sum(r['bytes'] for r in extra),
            'initial_gzip': rows[0]['gzip'] + sum(r['gzip'] for r in extra),
            'news': news['total'], 'news_revision': news['revision'],
            'science': sum('ai_science' in item for item in news['items']),
            'watch': client.get('/api/v1/platform/watch').json['total']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path)
    parser.add_argument('path', nargs='?', default='/for-you',
                        choices=['/for-you', '/en/for-you', '/for-you/ai-science', '/en/for-you/ai-science',
                                 '/for-your-ai', '/en/for-your-ai'])
    parser.add_argument('--sample', action='store_true', help='Add four isolated science records')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='fieldtofit-reading-bench-') as temporary:
        print(json.dumps(benchmark(args.repo.resolve(), Path(temporary), args.path, args.sample), indent=2))
