"""Exercise the homepage read path locally, including simulated remote roundtrips."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import json
from threading import Barrier, Event, local

import httpx
import pytest

from backend import db
from backend.daily_briefing import home
from backend.knowledge import reading
from test_content_workspace import migrate
from test_daily_journal import issue
from test_daily_preview import frozen_publication
from test_knowledge import client
from test_platform_updates import selected

PATH = '/api/v1/platform/reading'


def test_remote_homepage_roundtrips_and_timings(client, issue, monkeypatch):
    migrate(client)
    selected('batched')
    frozen_publication(issue, home.clock()['today'])
    batches = []

    class Remote(db.TursoConnection):
        def __init__(self, connection):
            self.local = connection

        def atomic_statements(self, statements, read_only=False):
            assert read_only
            batches.append([sql for sql, args in statements])
            self.local.execute('BEGIN')
            return [self.local.execute(sql, args) for sql, args in statements]

        def execute(self, *args):
            raise AssertionError('Extra remote request')

    @contextmanager
    def remote():
        with db.get_db() as connection:
            yield Remote(connection)

    monkeypatch.setattr(reading, 'get_db', remote)
    page = client.get(PATH + '?lang=en&view=home')
    assert page.status_code == 200 and page.json['daily']['issue']
    # Check, fetch all required bodies (including translations and daily), recheck.
    assert list(map(len, batches)) == [6, 3, 6]
    assert all('sqlite_master' not in sql for batch in batches for sql in batch)
    assert batches[0] == batches[2]
    assert page.headers['Server-Timing'].count('reading_revision;dur=') == 2
    batches.clear()
    warm = client.get(PATH + '?lang=en&view=home')
    assert warm.json == page.json
    assert list(map(len, batches)) == [6]
    for metric in ('reading_revision', 'reading_manifest', 'reading_digest'):
        assert warm.headers['Server-Timing'].count(metric + ';dur=') == 1
    assert 'reading_database' not in warm.headers['Server-Timing']


def test_legacy_schema_is_rechecked_after_migration(client):
    with db.get_db() as conn:
        conn.execute('DROP TABLE fieldtofit_daily_publications')
        conn.execute('DROP TABLE fieldtofit_daily_issues')
    revision, legacy = reading.dependencies()
    assert 'daily' not in legacy and 'sets' in legacy
    db.init_db()
    current, complete = reading.dependencies()
    assert 'daily' in complete and revision != current


@pytest.mark.parametrize('table', ['fieldtofit_content_sets', 'knowledge_selections', 'fieldtofit_steward_aliases'])
def test_partial_migration_cannot_restore_an_older_publication(client, table):
    migrate(client)
    initial = client.get(PATH).json
    with db.get_db() as conn:
        conn.execute('DROP TABLE ' + table)
    response = client.get(PATH, query_string={'after': initial['revision']})
    assert response.status_code == 503 and response.json['code'] == 'reading_unavailable'
    assert 'items' not in response.json and table not in response.text


@pytest.mark.parametrize('fault', ['connection lost', 'no such table: fieldtofit_content_sets'])
def test_transport_error_or_unconfirmed_missing_table_cannot_authorize_cached_hit(client, monkeypatch, fault):
    initial = client.get(PATH).json
    real = reading.batch
    calls = []

    def fail(queries):
        calls.append(tuple(queries))
        if 'schema' in queries:
            return real(queries)
        raise RuntimeError(fault)

    monkeypatch.setattr(reading, 'batch', fail)
    response = client.get(PATH, query_string={'after': initial['revision']})
    assert response.status_code == 503 and response.json['code'] == 'reading_unavailable'
    assert fault not in response.text and 'items' not in response.json
    assert len(calls) == (2 if 'table' in fault else 1)


def test_concurrent_alias_change_rechecks_before_publishing_cache_entry(client, monkeypatch):
    first_snapshot = Event()
    changed = Event()
    real = reading.build
    revisions = []

    def paused(revision, dep):
        revisions.append(revision)
        if len(revisions) == 1:
            first_snapshot.set()
            assert changed.wait(10)
        return real(revision, dep)

    def read():
        with client.application.test_request_context(PATH):
            return reading.overview()

    monkeypatch.setattr(reading, 'build', paused)
    with ThreadPoolExecutor(max_workers=1) as pool:
        pending = pool.submit(read)
        try:
            assert first_snapshot.wait(10)
            with db.get_db() as conn:
                conn.execute('INSERT INTO fieldtofit_steward_aliases VALUES(?,?,?)', ('D-999', 'D-01', 'test'))
        finally:
            changed.set()
        result = pending.result()
    assert len(revisions) == 2 and revisions[0] != revisions[1] == result['revision']
    assert result['safety']['aliases'][0]['source_id'] == 'D-999'
    assert (revisions[0], False) not in reading._CACHE
    assert read() == result and len(revisions) == 2


@pytest.fixture
def transports(monkeypatch):
    """No real connections. Each mock HTTP client records all requests it carries."""
    monkeypatch.setattr(db, '_READ_HTTP', local())
    monkeypatch.setattr(db, 'TURSO_URL', 'libsql://fixture.invalid')
    monkeypatch.setattr(db, 'TURSO_TOKEN', 'fixture')
    original = httpx.Client
    clients = []

    def create(**kwargs):
        requests = []

        def respond(request):
            requests.append(request)
            data = json.loads(request.content)
            assert 'baton' not in data and data['requests'][-1] == {'type': 'close'}
            assert 'cookie' not in request.headers
            statement = data['requests'][0]['batch']['steps'][1]['stmt']['sql']
            if statement == 'SELECT expired':
                raise httpx.RemoteProtocolError('Expired read transport')
            batch = {'step_results': [{}, {'cols': [], 'rows': []}, {}, None], 'step_errors': []}
            return httpx.Response(200, headers={'set-cookie': 'session=ignored'},
                                  json={'results': [{'type': 'ok', 'response': {'result': batch}}]})

        client = original(transport=httpx.MockTransport(respond), **kwargs)
        clients.append((client, requests))
        return client

    monkeypatch.setattr(httpx, 'Client', create)
    yield clients
    for client, _ in clients:
        client.close()


def execute(sql='SELECT 1', read_only=True):
    with db.get_db() as conn:
        conn.atomic_statements([(sql, ())], read_only=read_only)


def test_only_reuse_healthy_same_identity_read_transports(transports, monkeypatch):
    execute()
    execute()
    assert len(transports) == 1 and len(transports[0][1]) == 2
    execute(read_only=False)
    assert len(transports) == 2 and transports[1][0].is_closed
    monkeypatch.setattr(db, 'TURSO_TOKEN', 'rotated')
    execute()
    assert len(transports) == 3 and transports[0][0].is_closed
    assert transports[2][1][0].headers['Authorization'] == 'Bearer rotated'
    monkeypatch.setattr(db, 'TURSO_URL', 'libsql://second.invalid')
    execute()
    assert len(transports) == 4 and transports[2][0].is_closed
    with pytest.raises(httpx.RemoteProtocolError):
        execute('SELECT expired')
    assert len(transports) == 4 and transports[3][0].is_closed
    execute()
    assert len(transports) == 5


def test_concurrent_workers_have_independent_clients(transports):
    barrier = Barrier(2)

    def worker():
        execute()
        barrier.wait(timeout=5)
        execute()

    with ThreadPoolExecutor(max_workers=2) as pool:
        workers = [pool.submit(worker) for _ in range(2)]
        for future in workers:
            future.result()
    assert [len(requests) for _, requests in transports] == [2, 2]
