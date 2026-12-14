"""Replay public records and actual isolated CMS transactions. No remote reads."""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from backend.knowledge import content_workspace as ws
from public_readback_helpers import LocalReader
from scripts.maintenance.verify_publication import verify
from test_content_workspace import call, migrate, publish
from test_knowledge import client


@pytest.fixture
def published(client, monkeypatch):
    from backend.api import main
    monkeypatch.setattr(main, 'CLIENT_DIST', Path('frontend/public').resolve())
    migrate(client)

    def run(ident):
        kind = 'watch' if ident.startswith('CW-') else 'news'
        result = publish(client, kind, ident)
        receipt = result['public_receipt']
        assert receipt['id'] == ident and receipt['kind'] == kind
        assert set(receipt) == {'kind', 'id', 'revision', 'changed_ids', 'items'}
        return receipt

    return run


@pytest.mark.parametrize('ident', ['D-343', 'D-346', 'D-326', 'CW-T01'])
def test_published_pair_matches_actual_http_mcp_html_and_assets(client, published, ident):
    receipt = published(ident)
    reader = LocalReader(client)
    result = verify(reader, receipt, [ident])
    assert result['state'] == 'verified', result['checks']
    assert len(result['checks']) == 2 and {c['lang'] for c in result['checks']} == {'en', 'zh'}
    if ident == 'D-343':
        assert all(len(c['images']) == 1 for c in result['checks'])
    if ident == 'D-346':
        assert all(c['map_revision'] and c['images'] for c in result['checks'])
    assert all('admin' not in path for path, _ in reader.calls)


def test_scope_is_checked_before_network_and_stale_receipts_fail(client, published):
    receipt = published('D-326')
    reader = LocalReader(client)
    for ids in ([], ['D-325'], ['D-326', 'D-325']):
        with pytest.raises(ValueError, match='scope'):
            verify(reader, receipt, ids)
    bad = deepcopy(receipt)
    bad['changed_ids'].append('D-326')
    with pytest.raises(ValueError, match='scope'):
        verify(reader, bad, ['D-326'])
    assert not reader.calls
    entry = ws.detail('news', 'D-326')
    call(client, '/content/news/D-326/withdraw',
         {'draft_version': entry['draft_version'], 'confirmed': True, 'reason': 'Isolated withdrawal'})
    assert verify(reader, receipt, ['D-326'])['state'] == 'blocked'


def test_external_images_require_separate_review(client, published):
    reader = LocalReader(client)
    result = verify(reader, published('D-72'), ['D-72'])
    assert result['state'] == 'partial'
    assert all(row['external_images_unchecked'] > 0 for row in result['checks'])
    assert all(path.startswith('/') and '://' not in path for path, _ in reader.calls)


def test_wrong_language_broken_image_and_mcp_fragment_are_localized(client, published):
    receipt = published('D-343')
    reader = LocalReader(client)
    fetch = reader.fetch
    cache = {}

    def damaged(path, message=None):
        key = (path, json.dumps(message, sort_keys=True))
        if key not in cache:
            cache[key] = fetch(path, message)
        raw = cache[key]
        if problem == 'page' and path == '/en/news/D-343':
            return raw.replace(b'lang="en"', b'lang="zh-CN"')
        if problem == 'card' and path.endswith('-en.png'):
            return b'wrong image'
        if problem == 'http-mcp' and message and message['params']['arguments']['lang'] == 'en':
            body = json.loads(raw)
            item = body['result']['structuredContent']
            item['offset'] += 1
            body['result']['content'][0]['text'] = json.dumps(item)
            return json.dumps(body).encode()
        return raw

    reader.fetch = damaged
    for problem in ('page', 'card', 'http-mcp'):
        result = verify(reader, receipt, ['D-343'])
        assert result['state'] == 'blocked'
        assert result['checks'][0]['state'] == 'verified'
        assert result['checks'][1]['step'] == problem
    problem = None
    assert verify(reader, receipt, ['D-343'])['state'] == 'verified'


def test_incoming_links_are_private_preview_context_only(client):
    migrate(client)
    preview = ws.preview('watch', 'CW-M03')
    assert preview['ready']
    assert any(x['id'] == 'D-343' for x in preview['linked_news'])
    assert all(set(x) == {'id', 'title'} for x in preview['linked_news'])
    for key in ('preview', 'preview_en'):
        assert 'linked_news' not in preview[key]
    assert 'linked_news' not in client.get('/api/v1/platform/watch?id=CW-M03').json
    current = ws.detail('news', 'D-343')
    ws.publish('news', 'D-343', {'draft_version': current['draft_version'], 'reason': 'Test removal'}, withdraw=True)
    assert all(x['id'] != 'D-343' for x in ws.preview('watch', 'CW-M03')['linked_news'])
