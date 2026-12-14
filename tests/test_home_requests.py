"""Homepage policy, account hints and immutable asset boundaries."""
import json

import pytest

from test_knowledge import client
from test_search_pages import site


@pytest.mark.parametrize('path', ['/for-you', '/en/for-you'])
def test_anonymous_hint_never_contains_account_information(site, path):
    page = site.get(path)
    assert page.status_code == 200 and 'data-anonymous' in page.text
    assert page.headers['Cache-Control'] == 'no-store'
    # A Strict cookie may be withheld on cross-site navigation, then available
    # on the account request made by the loaded page.
    assert 'data-anonymous' not in site.get(path, headers={'Sec-Fetch-Site': 'cross-site'}).text
    site.set_cookie('metis_session', 'test-old-session', httponly=True)
    page = site.get(path)
    assert 'data-anonymous' not in page.text and 'test-old-session' not in page.text
    assert page.headers['Cache-Control'] == 'no-store'


@pytest.mark.parametrize('enabled,details', [(False, False), (True, False), (True, True)])
def test_collection_policy_requires_no_database_read(client, monkeypatch, enabled, details):
    from backend import analytics
    monkeypatch.setenv('FIELDTOFIT_ANALYTICS_ENABLED', str(int(enabled)))
    monkeypatch.setenv('FIELDTOFIT_ANALYTICS_DETAILS', str(int(details)))
    monkeypatch.setattr(analytics, 'get_db', lambda: pytest.fail('queried visit totals'))
    response = client.get('/api/analytics/config')
    assert response.headers['Cache-Control'] == 'private, no-store'
    assert response.json['collection_enabled'] is enabled
    assert response.json['enabled'] is details
    assert 'total' not in response.json


def test_cache_only_generated_versioned_files(client, tmp_path, monkeypatch):
    from backend.api import main
    monkeypatch.setattr(main, 'CLIENT_DIST', tmp_path)
    directory = tmp_path / 'assets'
    directory.mkdir()
    manifest = tmp_path / '.vite' / 'manifest.json'
    manifest.parent.mkdir()
    current = 'index-Bh03_2-f.js'
    css = 'index-T4nNc7Z9.css'
    fixed = ['client.js', 'user-20261214.css', 'logo-ABCDabcd.webp', 'for-you-scene/poster.webp']
    for name in [current, css, *fixed]:
        asset = directory / name
        asset.parent.mkdir(exist_ok=True)
        asset.write_bytes(b'asset')

    def get(name):
        return client.get('/assets/' + name)

    assert 'immutable' not in get(current).headers['Cache-Control']
    manifest.write_text('incomplete')
    assert 'immutable' not in get(current).headers['Cache-Control']
    manifest.write_text(json.dumps({
        'index.html': {'file': 'assets/' + current, 'css': ['assets/' + css]},
        'fixed': {'file': 'assets/client.js'},
        'missing': {'file': 'assets/nope-ABCD1234.js'},
    }))
    for name in [current, css]:
        response = get(name)
        assert response.status_code == 200
        assert response.headers['Cache-Control'] == 'public, max-age=31536000, immutable'
        cached = client.get('/assets/' + name, headers={'If-None-Match': response.headers['ETag']})
        assert cached.status_code == 304
        assert cached.headers['Cache-Control'] == response.headers['Cache-Control']
    for name in fixed:
        assert 'immutable' not in get(name).headers['Cache-Control']
    missing = get('nope-ABCD1234.js')
    assert missing.status_code == 404 and 'immutable' not in missing.headers.get('Cache-Control', '')


@pytest.mark.parametrize('legacy', [True, False])
def test_previous_open_tabs_can_load_their_chunks(client, tmp_path, monkeypatch, legacy):
    from backend.api import main
    from scripts.maintenance.retain_frontend_assets import retain

    previous, staged = tmp_path / 'old', tmp_path / 'staged'
    monkeypatch.setattr(main, 'CLIENT_DIST', staged)
    for dist, entry in [(previous, 'view-Old123ab.js'), (staged, 'view-New123ab.js')]:
        (dist / 'assets').mkdir(parents=True)
        (dist / 'index.html').write_text(entry)
        (dist / 'assets' / entry).write_text(entry)
        (dist / 'assets/theme-aBCd1234.css').write_text('shared')
        if dist == staged or not legacy:
            (dist / '.vite').mkdir()
            (dist / '.vite/manifest.json').write_text(json.dumps({
                'entry': {'file': 'assets/' + entry, 'css': ['assets/theme-aBCd1234.css']},
            }))
    (previous / 'assets/fixed.js').write_text('public but not versioned')
    assert retain(previous, staged) == ['view-Old123ab.js']
    assert retain(previous, staged) == []
    assert (staged / 'index.html').read_text() == 'view-New123ab.js'
    assert not (staged / 'assets/fixed.js').exists()
    old = client.get('/assets/view-Old123ab.js')
    assert old.text == 'view-Old123ab.js' and 'immutable' not in old.headers['Cache-Control']
    assert 'immutable' in client.get('/assets/view-New123ab.js').headers['Cache-Control']
    (previous / 'assets/theme-aBCd1234.css').write_text('collision')
    with pytest.raises(ValueError, match='Conflicting'):
        retain(previous, staged)
    assert (staged / 'assets/theme-aBCd1234.css').read_text() == 'shared'
