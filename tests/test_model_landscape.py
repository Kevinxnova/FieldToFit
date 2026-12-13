import copy
import json
from pathlib import Path
import pytest
from test_knowledge import client
from backend.knowledge import model_landscape as charts


def test_public_snapshot_has_reproducible_independent_metrics(client):
    response = client.get('/api/v1/platform/model-landscape')
    assert response.status_code == 200
    body = response.json
    assert [len(s['points']) for s in body['sources']] == [161, 99]
    aa, arena = body['sources']
    assert aa['price_unit'] == 'usd_per_task'
    assert arena['source_updated_at'] == '2026-10-22'
    assert aa['source_updated_at'] is None
    assert arena['points'][0]['score_low'] < arena['points'][0]['score'] < arena['points'][0]['score_high']
    assert 'v5.0.2' in aa['score_label']
    assert '2026-12-15' in aa['note'] and '2026-12-15' in aa['note_en']
    assert aa['checked_at'] == '2026-12-13' and arena['checked_at'] == '2026-10-26'
    assert 'Style Control' in arena['score_label']
    assert aa['coverage']['released_2026'] == 417 and arena['coverage']['released_2026'] == 113
    assert len(aa['not_plotted']) == 256 and len(arena['not_plotted']) == 14
    assert len(arena['undated']) == 183
    assert aa['coverage']['source_models'] == 800
    assert all(p['release_date'].startswith('2026-') for s in body['sources'] for p in s['points'])
    assert set(p['organization'] for p in aa['points']) == set(body['companies'])


def test_december_13_review_preserves_gaps_and_existing_ids():
    aa = charts.snapshot()['sources'][0]
    missing = {p['configuration_en']: p for p in aa['not_plotted']}
    for name, score in [('Nex N3-Flash-Preview (max)', 30.3212922),
                        ('Beam 2.0 (Pre-RL Checkpoint)', 31.4192550)]:
        row = missing[name]
        assert row['score'] == pytest.approx(score)
        assert row['price'] is None and row['missing'] == ['missing_price']
        assert row['release_date'] == '2026-12-11'
    nex = next(p for p in aa['not_plotted'] if p['id'] == 'nex-n2-pro')
    assert nex['source_organization'] == 'Shanghai Innovation Institute'
    previous = [p for p in aa['points'] if p['configuration_en'].startswith('GPT-6.2 Astra (')]
    assert len(previous) == 5 and all(p['deprecated'] for p in previous)


@pytest.mark.parametrize('mutate', [
    lambda d: d['sources'][0]['points'][0].update(price=0),
    lambda d: d['sources'][0]['points'][0].update(date_url='https://huggingface.co.evil.example/model'),
    lambda d: d['sources'][0]['points'][0].update(date_url='https://user@huggingface.co/model'),
    lambda d: d['sources'][0]['points'][0].update(score=float('nan')),
    lambda d: d['sources'][0]['points'][0].update(score_url='https://127.0.0.1/private'),
    lambda d: d['sources'][0].update(source_updated_at='2099-01-01'),
    lambda d: d['sources'][1]['points'][0].update(score_low=2000),
    lambda d: d['sources'][0]['points'][0].update(release_date='2025-12-31'),
    lambda d: d['sources'][0]['points'][0].update(release_date=None),
    lambda d: d['sources'][0]['points'][0].update(organization='Unknown'),
    lambda d: d['sources'][0]['coverage'].update(released_2026=999),
    lambda d: d['sources'][0]['not_plotted'][0].update(missing=[]),
    lambda d: d['sources'][1]['undated'][0].update(release_date='2026-01-01'),
])
def test_invalid_data_not_published(tmp_path, monkeypatch, mutate):
    data=copy.deepcopy(charts.snapshot());mutate(data)
    path=tmp_path/'charts.json';path.write_text(json.dumps(data));monkeypatch.setattr(charts,'CONTENT_PATH',path)
    with pytest.raises((AssertionError,ValueError)):
        charts.snapshot()


def test_source_checks_do_not_publish_or_refresh_dates(monkeypatch):
    original=charts.CONTENT_PATH.read_bytes()
    class Response:
        def __init__(self,url): self.status_code=403 if 'arena.ai' in url else 200
        def __enter__(self): return self
        def __exit__(self,*args): pass
        def iter_bytes(self): yield b'<html>intelligence</html>'
    seen=[]
    def fetch(method,url,**kwargs):
        seen.append(url);assert kwargs['follow_redirects'] is False;assert 'Authorization' not in kwargs['headers'];return Response(url)
    monkeypatch.setattr(charts.httpx,'stream',fetch)
    result=charts.check_sources(record=False)
    assert result['status']=='partial'
    assert any(r.get('http_status')==403 for r in result['results'])
    assert any(r['status']=='available_review_required' for r in result['results'])
    assert len(seen)==2
    assert charts.CONTENT_PATH.read_bytes()==original


def test_source_names_and_missing_coordinates_remain_explicit():
    aa, arena = charts.snapshot()['sources']
    assert any(p['name'] == 'DeepSeek V4.1 Flash 1017 (max)' for p in aa['points'])
    assert any(p['id'] == 'gpt-5.5-instant' and p['name'] == 'GPT-5.5 Instant' and p['release_date'] == '2026-05-05' for p in arena['points'])
    assert any(p['organization'] == 'Kimi' and p['source_organization'] == 'Moonshot' for p in arena['points'])
    for source in (aa, arena):
        for point in source['not_plotted']:
            assert point['score'] is None or point['price'] is None or point['price'] <= 0
        assert all(p['release_date'] is None for p in source['undated'])


def test_candidate_parser_and_company_aliases_do_not_invent_numbers():
    from scripts.maintenance.prepare_model_landscape import objects, number, company
    stream = '1:' + json.dumps({'name':'original-name', 'price':'$undefined'}) + '\n'
    html = '<script>self.__next_f.push(' + json.dumps([1, stream]) + ')</script>'
    assert objects(html) == [{'name':'original-name', 'price':'$undefined'}]
    assert number('$undefined') is None and number(float('nan')) is None and number(True) is None
    assert number(0) == 0  # kept as missing log coordinate, never changed to a tiny fake cost
    assert [company(x) for x in ['Moonshot', 'SpaceXAI', 'Z AI', 'Alibaba', 'Xiaomi', 'NVIDIA']] == ['Kimi', 'xAI', 'GLM', 'Qwen', 'MIMO', '其他']


def test_flagships_are_reviewed_series_not_per_company_score_winners():
    aa, arena = charts.snapshot()['sources']
    assert len(aa['points']) == 161 and len(arena['points']) == 99
    assert sum(m['status']=='plotted' for m in aa['flagship']['models']) == 11
    assert sum(m['status']=='plotted' for m in arena['flagship']['models']) == 4
    chosen = {m['company']:m for m in arena['flagship']['models']}
    assert chosen['GLM']['status']=='not_listed' and chosen['GLM']['family']=='GLM-5.4'
    glm = next(m for m in aa['flagship']['models'] if m['company']=='GLM')
    assert glm['family']=='GLM-5.4' and glm['status']=='plotted'
    assert next(m for m in aa['flagship']['models'] if m['company']=='MiniMax')['family']=='MiniMax-M4'
    assert chosen['OpenAI']['status']=='not_listed' and chosen['OpenAI']['family']=='GPT-6.3 Astra'
    openai = next(m for m in aa['flagship']['models'] if m['company']=='OpenAI')
    astra = {p['configuration_en']: p for p in aa['points'] if p['configuration_en'].startswith('GPT-6.3 Astra (')}
    assert len(astra) == 6 and openai['id'] == astra['GPT-6.3 Astra (Max)']['id']
    assert astra['GPT-6.3 Astra (Persistent)']['price'] == pytest.approx(18.53398)
    assert all(p['release_date'] == '2026-12-11' for p in astra.values())
    assert chosen['Meta']['status']=='plotted' and chosen['Meta']['id']=='muse-wonder'
    assert chosen['Kimi']['status']=='not_listed'
    assert chosen['Google']['status']=='not_listed' and chosen['Google']['family']=='Gemini 4 Carbon'
    # New selected flagship series remains selected even when an older model scored higher.
    assert chosen['Anthropic']['status']=='not_listed' and chosen['Anthropic']['family']=='Claude Fable 5.2'
    assert chosen['Qwen']['status']=='not_listed' and chosen['Qwen']['family']=='Qwen4 Max'
    assert chosen['xAI']['status']=='plotted' and chosen['xAI']['family']=='Grok 4.7'
    assert len({m['company'] for m in aa['flagship']['models']}) == 11


@pytest.mark.parametrize('value,expected', [
    (1.0564, 1.0564), ({'cost': {'total': .071}}, .071),
    (0, 0), (None, None), (True, None), (float('nan'), None),
    ('$undefined', None), ({'cost': None}, None), ({'cost': {}}, None),
    ({'price1mInputTokens': 2}, None),
])
def test_task_cost_handles_both_source_formats_without_token_price_substitution(value, expected):
    from scripts.maintenance.prepare_model_landscape import task_cost
    assert task_cost(value) == expected


def test_source_release_mapping_and_missing_metrics_are_not_guessed():
    from scripts.maintenance.prepare_model_landscape import build
    def html(obj):
        return '<script>self.__next_f.push('+json.dumps([1,'1:'+json.dumps(obj)+'\n'])+')</script>'
    releases=[dict(slug='release',name='Family',releaseDate='2026-01-01',creator={'name':'Google'})]
    configs=[dict(slug='variant-'+str(i),name='Config '+str(i),releaseSlug='release') for i in range(202)]
    metrics=[dict(slug=c['slug'],name=c['name'],shortName=c['name'],modelCreatorName='Google',intelligenceIndex=10,intelligenceIndexCostPerTask=1) for c in configs[:-1]]
    arena=html(dict(leaderboardSlug='overall',params={'styleControl':True},entries=[],voteCutoffISOString='2026-01-01T00:00:00Z'))
    result=build(html([*releases,*configs,*metrics]),arena,{},'2026-10-02')['sources'][0]
    assert result['coverage']['source_models']==202
    assert len(result['points'])==201 and len(result['not_plotted'])==1
    assert all(p['release_date']=='2026-01-01' and p['date_basis']=='matched_model_release' for p in result['points'])
    missing=result['not_plotted'][0]
    assert missing['id']=='variant-201' and missing['price'] is None and missing['score'] is None
    assert missing['missing']==['missing_score','missing_price']
    assert result['points'][0]['configuration'].startswith('Config ')
    configs[0]['releaseSlug']='unknown-release'
    with pytest.raises(ValueError,match='Missing AA release metadata'):
        build(html([*releases,*configs,*metrics]),arena,{},'2026-10-02')


@pytest.mark.parametrize('url', [
    'https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/',
    'https://www.anthropic.com/claude-sonnet-5-5',
    'https://research.meta.ai/blog/muse-wonder',
    'https://reflection.ai/blog/introducing-beam',
    'https://mistral.ai/news/mistral-large-4/',
])
def test_official_launch_dates_accept_exact_reviewed_hosts(url):
    data=copy.deepcopy(charts.snapshot())
    data['sources'][1]['points'][0].update(date_url=url,date_basis='official_release')
    assert charts.build_snapshot(data,None)['sources'][1]['points'][0]['date_url']==url


@pytest.mark.parametrize('url', [
    'https://blog.google.evil.example/launch',
    'https://research.meta.ai.evil.example/launch',
    'https://user@reflection.ai/launch',
    'http://mistral.ai/launch',
    'https://www.anthropic.com.evil.example/launch',
    'https://user@blog.google/launch',
    'http://www.anthropic.com/launch',
    'https://blog.google:8443/launch',
])
def test_official_launch_date_hosts_do_not_accept_lookalikes_or_unsafe_urls(url):
    data=copy.deepcopy(charts.snapshot())
    data['sources'][1]['points'][0]['date_url']=url
    with pytest.raises(AssertionError):charts.build_snapshot(data,None)


def test_complete_aa_manifest_keeps_historical_models_and_rejects_partial_input():
    from scripts.maintenance.prepare_model_landscape import build
    def html(obj):
        return '<script>self.__next_f.push('+json.dumps([1,'1:'+json.dumps(obj)+'\n'])+')</script>'
    release = dict(slug='family', name='Family', releaseDate='2026-01-01', creator={'name':'OpenAI'})
    configs = [dict(slug='config-'+str(i), name='Config '+str(i), releaseSlug='family') for i in range(202)]
    metrics = [dict(slug=x['slug'], name=x['name'], shortName=x['name'], modelCreatorName='OpenAI',
                    intelligenceIndex=20, intelligenceIndexCostPerTask=1, deprecated=i>0) for i,x in enumerate(configs)]
    aa = html([release, *configs, {'initialModels':metrics[:1], 'manifest':{'path':'/data/reviewed.txt'}}])
    arena = html(dict(leaderboardSlug='overall',params={'styleControl':True},entries=[],voteCutoffISOString='2026-10-22T22:00:00Z'))
    with pytest.raises(ValueError, match='current-model subset'):
        build(aa,arena,{},'2026-10-26')
    with pytest.raises(ValueError, match='Incomplete AA'):
        build(aa,arena,{},'2026-10-26',metrics[:1])
    source = build(aa,arena,{},'2026-10-26',metrics,'a'*64)['sources'][0]
    assert len(source['points'])==202 and sum(p['deprecated'] for p in source['points'])==201
    assert source['source_models_sha256']=='a'*64
    assert source['source_data_url']=='https://artificialanalysis.ai/data/reviewed.txt'
    with pytest.raises(ValueError, match='Duplicate AA'):
        build(aa,arena,{},'2026-10-26',metrics+metrics[:1])


def test_new_models_and_real_missing_values_are_retained():
    aa,arena=charts.snapshot()['sources']
    a={p['id']:p for p in aa['points']+aa['not_plotted']}
    b={p['id']:p for p in arena['points']+arena['not_plotted']}
    assert a['kimi-k3-1-pro']['release_date']=='2026-10-23'
    assert a['muse-wonder-full']['missing']==['missing_price']
    assert a['gemini-3-7-flash']['price'] is None
    assert b['muse-wonder']['price']==20 and b['muse-wonder']['release_date']=='2026-10-12'
    assert any(p['name']=='GPT-6.1 Sol (Max)' and p['price']==10 for p in arena['points'])


@pytest.mark.parametrize('index_identity', [
    {'slug': 'artificial-analysis-intelligence-index'},
    {'href': '/evaluations/artificial-analysis-intelligence-index'},
])
@pytest.mark.parametrize('index_version', ['v5.0.1', 'v5.0.2'])
def test_uuid_source_preserves_exact_identity_and_never_reuses_old_scores(index_identity, index_version):
    from scripts.maintenance.prepare_model_landscape import build
    def html(obj):
        return '<script>self.__next_f.push('+json.dumps([1,'1:'+json.dumps(obj)+'\n'])+')</script>'
    metrics=[dict(id='uuid-'+str(i),release={'slug':'family'},name='Config '+str(i),shortName='Config '+str(i),modelCreatorName='Google',intelligenceIndex=None if i==0 else 25,intelligenceIndexCostPerTask=None if i==0 else .5) for i in range(202)]
    metrics[1].update(id='19496b81-9f41-4214-a77a-1df803b3c5ae', name='GLM-5.3-Flash (Max)', modelCreatorName='Z AI')
    release=dict(slug='family',name='Family',releaseDate='2026-01-01',creator={'name':'Google'},modelNames=[m['name'] for m in metrics])
    index=dict(index_identity,name='Artificial Analysis Intelligence Index '+index_version)
    source=html([index,release,{'initialModels':metrics[:1],'manifest':{'path':'/data/reviewed.txt'}}])
    arena=html(dict(leaderboardSlug='overall',params={'styleControl':True},entries=[],voteCutoffISOString='2026-10-22T22:00:00Z'))
    previous={'points':[dict(id='stable-public-id',configuration_en='Config 0',source_organization='Google',score=80,price=2)]}
    aa=build(source,arena,{},'2026-11-16',metrics,'a'*64,previous)['sources'][0]
    missing=aa['not_plotted'][0]
    assert missing['id']=='stable-public-id' and missing['score'] is None and missing['price'] is None
    assert missing['missing']==['missing_score','missing_price']
    assert missing['date_url']=='https://artificialanalysis.ai/models/family'
    assert next(p for p in aa['points'] if p['configuration_en']=='Config 2')['id']=='family--uuid-2'
    renamed = next(p for p in aa['points'] if p['configuration_en']=='GLM-5.3-Flash (Max)')
    assert renamed['id']=='glm-5-3-flash' and renamed['score']==25
    with pytest.raises(ValueError,match='Incomplete AA'):
        build(source,arena,{},'2026-11-16',metrics[:-1],'a'*64,previous)
    with pytest.raises(ValueError,match='Unreviewed AA index'):
        build(source.replace(index_version,'v6.0'),arena,{},'2026-11-16',metrics,'a'*64,previous)
    with pytest.raises(ValueError,match='Duplicate AA'):
        build(source,arena,{},'2026-11-16',metrics+metrics[:1],'a'*64,previous)
