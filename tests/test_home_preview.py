"""Homepage boundaries, live publication identity, and new reading routes."""
import copy
import json
import re
from bs4 import BeautifulSoup
from werkzeug.datastructures import MultiDict

from test_knowledge import client
from test_search_pages import site
from backend.knowledge.home_preview import project
from backend.seo.for_you import news_archive

PATH = '/api/v1/platform/reading'


def test_home_contains_only_bounded_previews_and_real_chart_metadata(client):
    full = client.get(PATH).json
    response = client.get(PATH+'?view=home')
    assert response.status_code == 200
    home = response.json
    preview = home['home_preview']
    assert preview['highlights'] == [i['id'] for i in full['news']['items'] if i.get('highlight')][:3]
    assert preview['reports'] == full['news']['report_selection']['ids'][:4]
    assert len(preview['hot_cards']) <= 3 and len(preview['codex']) <= 3
    assert len(home['watch']['items']) <= 3
    assert home['watch']['groups'] == full['watch']['groups']
    assert home['watch']['total'] == full['watch']['total']
    assert home['news']['total'] == full['news']['total']
    assert home['charts']['sources'] == [] and home['projects']['items'] == []
    assert 'codex_progress' not in home['news']
    assert all('source_posts' not in i.get('codex_28_days', {}) and not i['interpretation'] for i in home['news']['items'])
    originals = {i['id']:i for i in full['news']['items']}
    for item in home['news']['items']:
        assert item['title'] == originals[item['id']]['title']
        if 'hot_card' in item:
            assert item['hot_card'] == originals[item['id']]['hot_card']
    for source, preview in zip(full['charts']['sources'], home['chart_previews']):
        assert preview['coverage'] == source['coverage']
        for key in ('source_url','source_updated_at','checked_at','score_label','price_label','price_label_en'):
            assert preview[key] == source[key]
        assert 'points' not in preview and preview['image'].startswith('data:image/svg+xml;base64,')
        expected = [{k:p[k] for k in ('id','name','organization','score','price','score_low','score_high','estimated') if k in p} for p in source['points']]
        assert preview['plot_points'] == expected
        assert len(preview['plot_points']) == source['coverage']['plotted']
    assert len(response.data) < len(client.get(PATH).data)*.45
    assert home['safety'] == full['safety']
    assert client.get(PATH).json == full  # A lightweight view cannot mutate full public reads.


def test_section_views_keep_complete_column_and_omit_unrelated_bodies(client):
    full = client.get(PATH).json
    for view in ('news','watch','models','hot-cards','codex'):
        response = client.get(PATH+'?view='+view)
        assert response.status_code == 200
        data = response.json
        assert data['safety'] == full['safety']
        if view == 'models':
            assert data['charts'] == full['charts'] and not data['news']['items']
        else:
            assert not data['charts']['sources']
        if view == 'watch':
            assert data['watch'] == full['watch']
            ids = {i['id'] for i in data['watch']['items']}
            assert all(any(r['id'] in ids for r in i['related']) for i in data['news']['items'])
            assert {i['id'] for i in full['news']['items'] if i.get('technical_map') and any(r['id'] in ids for r in i['related'])} <= {i['id'] for i in data['news']['items']}
        else:
            assert not data['watch']['items']
        if view == 'codex':
            assert data['news']['codex_progress'] == full['news']['codex_progress']
            assert data['news']['items'] == [i for i in full['news']['items'] if i.get('codex_28_days')]
        else:
            assert 'codex_progress' not in data['news']
        if view == 'hot-cards':
            assert {i['id'] for i in data['news']['items']} == {i['id'] for i in full['news']['items'] if i.get('hot_card')}
            assert data['news']['total'] == len(data['news']['items'])
    assert client.get(PATH+'?view=unknown').status_code == 400
    assert client.get(PATH+'?view=home&after='+full['revision']).json['unchanged'] is True


def test_no_events_means_no_invented_watch_updates_or_filled_slots(client):
    full = client.get(PATH).json
    original = copy.deepcopy(full)
    for item in full['news']['items']:
        item['event_date'] = item['source_published_at'] = None
        item['highlight'] = False
        item.pop('codex_28_days', None)
        item.pop('hot_card', None)
        item.pop('company_update', None)
    full['news']['report_selection']['ids'] = []
    home = project(full, 'home')
    assert not home['watch']['items']
    assert home['home_preview'] == {'ai_science':[], 'companies':{'openai':[],'anthropic':[]}, 'codex_total':98, 'highlights':[], 'hot_cards':[], 'reports':[], 'codex':[], 'watch_events':[]}
    assert home['watch']['groups'] == original['watch']['groups']


def test_public_pages_bootstrap_same_projection_and_reading_groups(site):
    order = ['daily-preview','recent-news','hot-information-cards','technical-evolution-maps','ai-science','llm-evolution','openai-updates','anthropic-updates','model-landscape','resource-dossiers','historical-topics','news-codex-28-days','developer-projects']
    for prefix, lang in (('', 'zh'),('/en','en')):
        for view in ('home','news','hot-cards','codex','models','watch','openai','anthropic','ai-science'):
            path = '/for-you'+('' if view == 'home' else '/'+view)
            response = site.get(prefix+path)
            assert response.status_code == 200, (path,response.text[:200])
            boot = json.loads(re.search(r'id="fieldtofit-reading">(.*?)</script>', response.text, re.S)[1])
            assert boot['view'] == view and boot['language'] == lang
            assert boot['data'] == site.get(PATH+'?view='+view+'&lang='+lang).json
            assert response.text.count('rel="canonical"') == 1
            assert 'https://fieldtofit.top'+prefix+path+'"' in response.text
            if view == 'home':
                positions = [response.text.index('id="'+anchor+'"') for anchor in order]
                assert positions == sorted(positions)
                for target in ('daily-preview', 'technical-evolution-maps', 'openai-updates', 'historical-topics'):
                    assert f'href="#{target}"' in response.text
                assert 'codex-month-grid' not in response.text
                assert 'class="watch-table"' not in response.text
                for slug in ('news','models','watch','hot-cards','codex'):
                    assert 'href="'+prefix+'/for-you/'+slug in response.text


def test_ai_onboarding_destinations_and_research_link_without_scripts(site):
    for prefix in ('', '/en'):
        response = site.get(prefix+'/for-your-ai')
        assert response.status_code == 200
        page = BeautifulSoup(response.text, 'html.parser')
        targets = ['ai-connect', 'ai-materials', 'ai-analysis', 'ai-tracking']
        assert [a['href'] for a in page.select('nav a[href^="#ai-"]')] == ['#'+x for x in targets]
        for target in targets:
            assert len(page.select('#'+target)) == 1
        assert page.select_one('#ai-materials #ai-lookup')
        assert page.select_one('#ai-analysis #ai-technical-maps a')['href'] == prefix+'/maps'
        assert page.select_one('#ai-tracking #ai-science-agent a')['href'] == prefix+'/for-you/ai-science'


def test_watch_search_still_matches_complete_profile_body(client):
    for query in ('runtime','Docker','GPT','部署'):
        expected=client.get('/api/v1/platform/watch',query_string={'q':query}).json
        actual=client.get(PATH,query_string={'view':'watch','q':query}).json
        assert [i['id'] for i in actual['watch']['items']] == [i['id'] for i in expected['items']]


def test_shared_archive_filters_work_without_scripts(site):
    query = {'news_range':'all', 'news_q':'Codex', 'news_page':'2'}
    response = site.get('/for-you/news', query_string=query)
    soup = BeautifulSoup(response.text, 'html.parser')
    cards = soup.select('#news-releases article')
    assert len(cards) == 10
    originals = {i['id']:i for i in site.get(PATH).json['news']['items']}
    ids = {c.select_one('a')['href'].split('/')[-1] for c in cards}
    for ident in ids:
        item = originals[ident]
        # Related dossier names are searchable even when absent from the visible title.
        searchable = [item['title'],item['name'],item['summary'],item['organization']]+[r['name'] for r in item['related']]
        assert any('codex' in text.lower() for text in searchable)
    first = BeautifulSoup(site.get('/for-you/news?news_range=all&news_q=Codex').text, 'html.parser')
    assert ids.isdisjoint(c['href'].split('/')[-1] for c in first.select('#news-releases article h3 a'))
    assert 'news_q=Codex' in soup.select_one('#news-releases nav a')['href']
    empty = BeautifulSoup(site.get('/for-you/news?news_range=all&news_q=no-such-record-xyz').text, 'html.parser')
    assert not empty.select('#news-releases article')
    assert '当前筛选没有匹配条目' in empty.select_one('#news-releases').text
    archive_ids=set()
    path='/for-you/hot-cards'
    while path:
        page=BeautifulSoup(site.get(path).text,'html.parser')
        archive_ids.update(a['href'].split('/')[-1] for a in page.select('#news-releases article h3 a'))
        following=next((a for a in page.select('#news-releases nav a') if a.text == '下一页动态'), None)
        path='/for-you/hot-cards'+following['href'] if following else None
    assert archive_ids == {i['id'] for i in originals.values() if i.get('hot_card')}


def test_archive_date_basis_category_and_invalid_page():
    records = [dict(id=f'D-{n}', title='Agent news', summary='', name='Example', organization='Org',
                    event_date='2020-01-01', related=[{'id':'CW-A01','name':'Example'}],
                    publication={'updated_at':f'2020-01-{n:02d}T16:30:00Z'}) for n in range(1,13)]
    args = MultiDict({'news_range':'all','news_type':'agent','news_sort':'updated','news_page':'bad'})
    result = news_archive(records, args)
    assert result['total'] == 12 and result['page'] == 1
    assert result['items'][0]['id'] == 'D-12'
    args['news_type'] = 'model'
    assert not news_archive(records, args)['items']


def test_home_plot_follows_reviewed_changes_without_mutating_source(client):
    full = client.get(PATH).json
    source = full['charts']['sources'][0]
    source['points'][0].update(name='Reviewed <model> & configuration', score=42, price=1.25)
    source['checked_at'] = '2026-10-16'
    original = copy.deepcopy(full)
    preview = project(copy.deepcopy(full), 'home')['chart_previews'][0]
    assert preview['plot_points'][0]['name'] == 'Reviewed <model> & configuration'
    assert preview['plot_points'][0]['score'] == 42 and preview['plot_points'][0]['price'] == 1.25
    assert preview['checked_at'] == '2026-10-16'
    assert full == original
    source['points'] = []
    preview = project(full, 'home')['chart_previews'][0]
    assert preview['plot_points'] == [] and preview['image'] is None


def test_home_only_critical_styles_and_current_build_english_hint(site):
    from backend.api import main
    # Use one synthetic production shell to check link order independent of build hashes.
    shell = main.CLIENT_DIST / 'index.html'
    shell.write_text(shell.read_text().replace('</head>', '''
      <link rel="stylesheet" crossorigin href="/assets/index-fixture.css">
      <style id="home-critical">.home-lead{display:flex}</style>
      <!--english-entry:/assets/en-fixture.js--></head>'''))
    for prefix in ('', '/en'):
        home = BeautifulSoup(site.get(prefix+'/for-you').text, 'html.parser')
        assert home.select_one('head link[rel=preload][as=image]')['href'] == home.select_one('.for-you-scene-poster')['src']
        assert home.select_one('head link[rel=preload][as=style]')['href'] == home.select_one('body > link[rel=stylesheet]')['href']
        assert not home.select_one('head link[rel=stylesheet]')
        assert bool(home.select_one('link[rel=modulepreload][href="/assets/en-fixture.js"]')) == bool(prefix)
        boot = json.loads(home.select_one('#fieldtofit-reading').string)['data']
        assert boot['daily']['issue'] is None
        first = boot['home_preview']['highlights'][0]
        assert home.select_one('.home-lead a')['href'] == prefix+'/news/'+first
        section = BeautifulSoup(site.get(prefix+'/for-you/news').text, 'html.parser')
        assert not section.select_one('.home-lead, link[as=image]')
        assert section.select_one('head link[rel=stylesheet]')
