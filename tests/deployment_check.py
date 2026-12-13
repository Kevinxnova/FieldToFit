"""Read public HTTP and MCP endpoints from the manual deployment workflow."""
import hashlib
import json
import os
from pathlib import Path
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
if __name__ == '__main__':
    sys.path.insert(0, str(ROOT))

from backend import __version__
from backend.knowledge.mcp_contract import CODEX_TOOL, TOOLS, VERSIONS

CURATED = '/api/mcp/curated'
PUBLIC = {t['name']: t for t in TOOLS if t['name'].startswith('curated_')}


def reader(base):
    base = base.rstrip('/')
    if base not in ('https://fieldtofit.top', 'https://fieldtofit-kevinnova-projects.vercel.app'):
        raise ValueError('Use a known FieldToFit deployment origin')

    def read(path, data=None):
        headers = {'User-Agent': 'FieldToFit-release-check', 'Accept': 'application/json, text/event-stream'}
        if data is not None:
            headers['Content-Type'] = 'application/json'
        req = urllib.request.Request(base + path, data=json.dumps(data).encode() if data else None, headers=headers)
        with urllib.request.urlopen(req, timeout=45) as response:
            return response.read()
    return read


def verify_tools(listing):
    received = {tool['name']: tool for tool in listing}
    assert len(received) == len(listing), 'Duplicate MCP tool'
    assert received.keys() == PUBLIC.keys(), f'MCP tool mismatch: {received.keys() ^ PUBLIC.keys()}'
    for name, definition in PUBLIC.items():
        tool = received[name]
        assert tool['inputSchema'] == definition['inputSchema'], f'{name} parameter mismatch'
        assert tool['annotations'] == definition['annotations'], f'{name} annotation mismatch'
        assert tool['annotations']['readOnlyHint'] is True and tool['annotations']['destructiveHint'] is False
        assert tool['description'] == definition['description'], f'{name} description mismatch'


def verify(read):
    def get(path):
        return json.loads(read('/api/v1/' + path))

    def rpc(method, params, endpoint=CURATED):
        message = {'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params}
        reply = json.loads(read(endpoint, message))
        assert reply['jsonrpc'] == '2.0' and reply['id'] == message['id'] and 'result' in reply, method
        return reply['result']

    exercised = set()

    def call(name, expected_error=None, **args):
        result = rpc('tools/call', {'name': name, 'arguments': args})
        payload = result.get('structuredContent', {})
        if expected_error:
            assert result.get('isError') and payload.get('code') == expected_error, name
        else:
            assert result.get('isError') is False, (name, payload.get('code'))
        exercised.add(name)
        return payload

    assert b'FieldToFit' in read('/about') and b'FieldToFit' in read('/community')
    assert b'<svg' in read('/brand/logo-horizontal-ink.svg')
    assert json.loads(read('/api/health'))['version'] == 'v' + __version__
    for endpoint, name in [('/api/mcp', 'fieldtofit'), (CURATED, 'fieldtofit'), ('/api/mcp/codex', 'fieldtofit-codex')]:
        for protocol in VERSIONS if endpoint == CURATED else VERSIONS[:1]:
            init = rpc('initialize', {'protocolVersion': protocol, 'capabilities': {},
                       'clientInfo': {'name': 'FieldToFit-release-check', 'version': __version__}}, endpoint)
            assert init['serverInfo'] == {'name': name, 'version': __version__}, endpoint
            assert init['protocolVersion'] == protocol, (endpoint, protocol)
    verify_tools(rpc('tools/list', {})['tools'])
    assert rpc('tools/list', {}, '/api/mcp/codex')['tools'] == [CODEX_TOOL]
    print('Health, brand assets, MCP versions and tool schemas passed', flush=True)

    objects = get('platform/objects?limit=20')
    assert objects['total'] >= 27
    assert call('curated_lookup', q='GPT', limit=1)['items']
    item = call('curated_search', limit=1)['items'][0]
    obj = item['object']
    ref = {'id': obj['id'], 'revision': item['revision']}
    material = next(m for m in obj['materials'] if m['access_state'] == 'readable')
    text = call('curated_material', **ref, material_id=material['id'], limit=500)
    assert text['body'] and text['revision'] == item['revision']
    assert call('curated_object', **ref)['revision'] == ref['revision']
    assert call('curated_export', **ref)['revision'] == ref['revision']
    assert call('curated_history', **ref, limit=2)['items']
    assert call('curated_changes', limit=2)['items']
    assert call('curated_sources')['items']
    editions = call('curated_editions', limit=10)['items']
    assert len(editions) >= 2
    assert call('curated_edition', id=editions[0]['id'], revision=editions[0]['revision'])['entries']
    assert call('curated_bundle', objects=[ref], max_characters=500)['coverage']['included_characters'] > 0
    print('Library, original text, editions and bundle passed', flush=True)

    collections = {}
    for kind in ('news', 'watch'):
        public = get('platform/' + kind)
        assert call('curated_' + kind) == public, kind
        seed = json.loads((ROOT / 'backend/knowledge/content' / (kind + '.json')).read_text())
        expected = sum(i['state'] == 'published' for i in seed['items'])
        assert public['total'] >= expected, (kind, public['total'], expected)
        collections[kind] = public
    projects = get('platform/watch?origin=developer_submission')
    assert projects['origin'] == 'developer_submission' and all(i['origin'] == projects['origin'] for i in projects['items'])
    assert call('curated_watch', origin='developer_submission') == projects
    charts = get('platform/model-landscape')
    assert [s['id'] for s in charts['sources']] == ['artificial-analysis', 'arena']

    watch, material = next((w, m) for w in collections['watch']['items']
                           for m in w.get('materials', []) if m['coverage'] in ('excerpt', 'full_text'))
    ident = watch['id']
    locations = call('curated_locations', id=ident, material_id=material['id'], content_revision=watch['materials_revision'])
    assert locations['content_hash'] == material['content_hash'] and locations['coverage'] == material['coverage']
    assert call('curated_corrections', id=ident) == get(f'platform/content/{ident}/corrections')
    history = call('curated_revisions', id=ident, limit=2)
    assert history == get(f'platform/content/{ident}/revisions?limit=2')
    if history['total'] >= 2:
        assert call('curated_revision_compare', id=ident) == get(f'platform/content/{ident}/compare')
    else:
        call('curated_revision_compare', id=ident, expected_error='history_unavailable')
        print('Only one public revision for', ident, 'checked unavailable comparison', flush=True)

    reports = get('platform/maps')
    summary = call('curated_maps', response_mode='summary', page_size=1)
    canonical = json.dumps(reports, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    assert summary['content_hash'] == hashlib.sha256(canonical).hexdigest()
    assert summary['items'][0]['id'] == reports['items'][0]['id']
    reference = summary['items'][0]['reading']
    assert reference['tool'] == 'curated_maps'
    args = reference['arguments']
    chunk = call('curated_maps', **args)
    assert chunk['offset'] == 0 and chunk['text']
    if chunk['has_more']:
        following = call('curated_maps', **args, response_cursor=chunk['next_cursor'])
        assert following['offset'] == len(chunk['text']) and following['content_hash'] == chunk['content_hash']
    science = get('platform/news?topic=ai-science&lang=en')
    assert science == call('curated_news', topic='ai-science', lang='en')
    assert call('curated_changes', scope='ai-science', limit=1, lang='en')['total'] == science['total']

    archive = call('curated_daily', limit=1)
    assert archive == get('daily?limit=1')
    latest = archive['items'][0]
    for lang in ('zh', 'en'):
        daily = call('curated_daily', day=latest['date'], revision=latest['revision'], lang=lang)
        assert daily == get(f"daily/{latest['date']}?revision={latest['revision']}&lang={lang}")
        assert daily['publication']['content_hash'] == latest['content_hash']
    assert exercised == PUBLIC.keys(), f'Untested MCP tools: {PUBLIC.keys() - exercised}'
    print('Checked', len(exercised), 'curated MCP tools and both chart sources')


if __name__ == '__main__':
    verify(reader(os.environ['BASE_URL']))
