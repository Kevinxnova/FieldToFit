"""Exercise the deployment probes through Flask with disposable data only."""
from copy import deepcopy
from pathlib import Path

import pytest

from deployment_check import CURATED, verify, verify_tools
from test_knowledge import client, MCP
from test_search_pages import site
from test_content_workspace import migrate
from test_platform_updates import selected, edition_for
from test_daily_journal import issue, publish
from test_daily_event_first import event_first


def test_deployment_probes_run_offline(site, issue):
    migrate(site)
    for n in range(27):
        publication, material_id, _ = selected(f'check-{n}')
        if n < 2:
            edition_for(publication, material_id)
    # A reviewed layout 4 may have no distributable market rows.
    event_first(issue)
    issue['withheld_tickers'] = [row['ticker'] for market in issue['markets'] for row in market['rows']]
    issue['markets'] = []
    issue.pop('market_overview')
    publish(issue)

    def read(path, data=None):
        if path == '/brand/logo-horizontal-ink.svg':
            return Path('frontend/public' + path).read_bytes()
        response = site.get(path) if data is None else site.post(path, json=data, headers=MCP)
        assert response.status_code == 200, (path, response.status_code)
        return response.data

    verify(read)


def test_tool_contract_detects_drift_at_unchanged_count(client):
    message = {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/list'}
    listing = client.post(CURATED, json=message, headers=MCP).json['result']['tools']
    verify_tools(listing)
    by_name = {tool['name']: tool for tool in listing}
    assert 'layout_version=4' in by_name['curated_daily']['description']
    assert 'ai-science' in by_name['curated_news']['inputSchema']['properties']['topic']['enum']
    assert 'ai-science' in by_name['curated_changes']['inputSchema']['properties']['scope']['enum']
    assert by_name['curated_material']['inputSchema']['required'] == ['id', 'material_id']
    for change in (
        lambda tools: tools['curated_lookup'].update(name='curated_unknown'),
        lambda tools: tools['curated_lookup'].update(name='curated_watch'),
        lambda tools: tools['curated_lookup']['inputSchema'].update(required=[]),
        lambda tools: tools['curated_news']['inputSchema']['properties'].pop('response_cursor'),
        lambda tools: tools['curated_news']['annotations'].update(readOnlyHint=False),
        lambda tools: tools['curated_daily'].update(description='Current layout_version=3'),
    ):
        damaged = deepcopy(by_name)
        change(damaged)
        with pytest.raises(AssertionError):
            verify_tools(list(damaged.values()))
