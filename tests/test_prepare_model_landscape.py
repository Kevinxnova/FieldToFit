"""Offline model candidates. Reconstruct source formats from the reviewed public rows."""
import hashlib
import json

import pytest

from backend.knowledge.model_landscape import build_snapshot
from scripts.maintenance import prepare_model_landscape as charts


def html(data):
    stream = '1:' + json.dumps(data) + '\n'
    return '<script>self.__next_f.push(' + json.dumps([1, stream]) + ')</script>'


def read(path):
    return json.loads(path.read_text())


def fingerprints():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in charts.CONTENT.glob('model-landscape*.json')}


@pytest.fixture
def sources(tmp_path):
    before = fingerprints()
    reviewed = read(charts.CONTENT / 'model-landscape.json')
    aa, arena = reviewed['sources']
    releases = {}
    metrics = []
    for i, row in enumerate(charts.by_id(aa).values()):
        slug = row['date_url'].split('/')[-1]
        release = releases.setdefault(slug, dict(slug=slug, releaseDate=row['release_date'], modelNames=[]))
        name = row['configuration_en'].removesuffix(' · Source estimate')
        release['modelNames'].append(name)
        metrics.append(dict(id=f'fixture-{i}', release={'slug': slug}, name=name, shortName=row['name'],
                            modelCreatorName=row['source_organization'], deprecated=row['deprecated'],
                            intelligenceIndex=row['score'], intelligenceIndexIsEstimated=row['estimated'],
                            intelligenceIndexCostPerTask=row['price']))
    # The seed records counts only for other years, so use synthetic out-of-scope records.
    for i in range(aa['coverage']['outside_year']):
        slug = f'older-{i}'
        releases[slug] = dict(slug=slug, releaseDate='2025-01-01', modelNames=[slug])
        metrics.append(dict(id=slug, release={'slug': slug}, name=slug, shortName=slug, modelCreatorName='Google',
                            intelligenceIndex=5, intelligenceIndexCostPerTask=1))
    index = dict(slug='artificial-analysis-intelligence-index', name='Artificial Analysis ' + aa['score_label'])
    manifest = dict(initialModels=metrics[:1], manifest={'path': '/data/fixture.txt'})
    (tmp_path / 'aa.html').write_text(html([index, *releases.values(), manifest]))
    (tmp_path / 'aa.json').write_text(json.dumps(metrics))

    entries = [dict(modelKey=p['id'], modelDisplayName=p['name'], modelOrganization=p['source_organization'],
                    rating=p['score'], ratingLower=p['score_low'], ratingUpper=p['score_high'],
                    outputPricePerMillion=p['price'], votes=p['votes'], modelUrl=p.get('model_url'))
               for p in charts.by_id(arena).values()]
    evidence = read(charts.CONTENT / 'model-landscape-arena-dates.json')
    other = [key for key, item in evidence.items() if not item['release_date'].startswith('2026-')]
    for key in other[:arena['coverage']['outside_year']]:
        entries.append(dict(entries[0], modelKey=key))
    board = dict(leaderboardSlug='overall', params={'styleControl': True}, entries=entries,
                 voteCutoffISOString='2026-11-02T01:00:00+08:00')
    (tmp_path / 'arena.html').write_text(html(board))
    yield reviewed
    assert fingerprints() == before


def run(tmp_path, capsys, *names, options=(), code=0):
    output = tmp_path / 'candidate.json'
    args = ['--output', str(output), '--checked-at', '2026-12-13', *options]
    if 'aa' in names:
        args += ['--aa-html', str(tmp_path / 'aa.html'), '--aa-models-json', str(tmp_path / 'aa.json')]
    if 'arena' in names:
        args += ['--arena-html', str(tmp_path / 'arena.html')]
    assert charts.main(args) == code
    return read(output) if output.exists() else None, json.loads(capsys.readouterr().out)


@pytest.mark.parametrize('selected', [('aa',), ('arena',), ('aa', 'arena')])
def test_single_or_both_sources_preserve_reviewed_ids_and_separate_dates(tmp_path, capsys, sources, selected):
    options = ['--arena-checked-at', '2026-11-03'] if 'arena' in selected else []
    result, report = run(tmp_path, capsys, *selected, options=options)
    public = build_snapshot(result, None)
    assert report['reviewed_revision'] == sources['revision'] != result['revision']
    for name, source, old, projected in zip(('aa', 'arena'), result['sources'], sources['sources'], public['sources']):
        status = report['results'][source['id']]['status']
        if name not in selected:
            assert status == 'not_requested' and source == old
            continue
        assert status == 'candidate'
        assert source['coverage'] == old['coverage']
        assert source['price_unit'] == old['price_unit']
        assert source['source_url'] == old['source_url']
        assert set(charts.by_id(source)) == set(charts.by_id(old))
        assert len(projected['flagship']['models']) == 11
        assert source['source_sha256'] == hashlib.sha256((tmp_path / f'{name}.html').read_bytes()).hexdigest()
        if name == 'arena':
            assert source['checked_at'] == '2026-11-03' and source['source_updated_at'] == '2026-11-01'
        else:
            assert source['checked_at'] == '2026-12-13' and source['source_updated_at'] is None
            assert source['source_models_sha256'] == hashlib.sha256((tmp_path / 'aa.json').read_bytes()).hexdigest()


@pytest.mark.parametrize('bad', ['arena.html', 'aa.json', 'aa.html'])
def test_one_source_fails_other_candidate_survives(tmp_path, capsys, sources, bad):
    (tmp_path / bad).write_text('unavailable')
    result, report = run(tmp_path, capsys, 'aa', 'arena', code=1)
    build_snapshot(result, None)
    index = int(bad.startswith('arena'))
    retained = result['sources'][index]
    assert retained == sources['sources'][index]
    status = report['results'][retained['id']]
    assert status['status'] == 'failed' and status['error']
    assert status['checked_at'] == retained['checked_at']
    assert status['source_updated_at'] == retained['source_updated_at']
    assert report['results'][result['sources'][1-index]['id']]['status'] == 'candidate'


def test_unavailable_sources_write_nothing(tmp_path, capsys):
    result, report = run(tmp_path, capsys, 'aa', 'arena', code=1)
    assert result is None and all(r['status'] == 'failed' for r in report['results'].values())


@pytest.mark.parametrize('year,expected', [('2025', 383), ('2027', 0)])
def test_year_preview_does_not_mix_annual_inventories(tmp_path, capsys, sources, year, expected):
    result, report = run(tmp_path, capsys, 'aa', options=['--year', year])
    assert result['schema_version'] == 'fieldtofit.model-landscape.preview.v1'
    assert result['preview_only'] and report['preview_only']
    assert result['reviewed_revision'] == sources['revision']
    assert len(result['sources']) == 1
    aa = result['sources'][0]
    assert aa['coverage'][f'released_{year}'] == len(aa['points']) == expected
    assert 'released_2026' not in aa['coverage'] and year in aa['note']
    assert aa['checked_at'] == sources['sources'][0]['checked_at']
    with pytest.raises(AssertionError):
        build_snapshot(result, None)


@pytest.mark.parametrize('field,value', [
    ('intelligenceIndex', True), ('intelligenceIndex', float('nan')), ('intelligenceIndexCostPerTask', -1),
    ('intelligenceIndexCostPerTask', {'price1mInputTokens': 5}), ('price_unit', charts.ARENA_UNIT),
    ('source_url', charts.ARENA), ('name', 'A different configuration'), ('modelCreatorName', 'Unexpected'),
])
def test_aa_format_or_configuration_error_fails_closed(tmp_path, capsys, sources, field, value):
    path = tmp_path / 'aa.json'
    models = read(path)
    models[1][field] = value
    path.write_text(json.dumps(models))
    result, report = run(tmp_path, capsys, 'aa', code=1)
    assert result is None and report['results']['artificial-analysis']['error']


@pytest.mark.parametrize('day', ['2026-12-12', '2026-02-29', '20261213', '2099-01-01'])
def test_bad_checked_date_does_not_change_other_source(tmp_path, capsys, sources, day):
    result, report = run(tmp_path, capsys, 'aa', 'arena', options=['--aa-checked-at', day], code=1)
    assert result['sources'][0] == sources['sources'][0]
    assert report['results']['arena']['status'] == 'candidate'


def arena_row():
    return dict(modelKey='x', modelDisplayName='X', modelOrganization='Google', votes=42,
                rating=5, ratingLower=4, ratingUpper=6, outputPricePerMillion=3)


def arena_source(row, evidence=None, **changes):
    board = dict(leaderboardSlug='overall', params={'styleControl': True}, entries=[row],
                 voteCutoffISOString='2026-11-01T00:00:00Z')
    return charts.build_arena(html(board | changes), evidence or {}, '2026-11-03', 2026)


@pytest.mark.parametrize('entry,board', [
    ({'rating': '5'}, {}), ({'ratingUpper': 4}, {}), ({'ratingLower': float('inf')}, {}),
    ({'votes': False}, {}), ({'outputPricePerMillion': -1}, {}), ({'source_url': charts.AA}, {}),
    ({'modelUrl': 'javascript:unexpected'}, {}), ({}, {'price_unit': charts.AA_UNIT}),
    ({}, {'params': {'styleControl': False}}), ({}, {'leaderboardSlug': 'coding'}),
    ({}, {'voteCutoffISOString': '2026-11-04T00:00:00Z'}), ({}, {'voteCutoffISOString': '2026-11-02'}),
    ({}, {'entries': [arena_row(), arena_row()]}),
])
def test_arena_rejects_wrong_board_interval_units_and_identity(entry, board):
    with pytest.raises(ValueError):
        arena_source(arena_row() | entry, **board)


@pytest.mark.parametrize('bad', [
    {'release_date': '2026-11-04'}, {'release_date': '2026-02-29'}, {'date_basis': 'inferred'},
    {'date_url': 'https://arena.ai.example.invalid/'}, {'date_url': 'https://user@arena.ai/'},
    {'date_url': 'http://arena.ai/'}, {'date_url': charts.AA},
])
def test_arena_requires_valid_dated_evidence(bad):
    evidence = dict(release_date='2026-11-01', date_basis='source_version_date', date_url=charts.ARENA)
    with pytest.raises(ValueError):
        arena_source(arena_row(), {'x': evidence | bad})


def test_arena_unknown_date_and_zero_price_remain_gaps():
    row = arena_row() | {'outputPricePerMillion': 0}
    assert arena_source(row)['undated'][0]['release_date'] is None
    dated = arena_source(row, {'x': dict(release_date='2026-11-01', date_basis='source_version_date', date_url=charts.ARENA)})
    assert dated['not_plotted'][0]['missing'] == ['nonpositive_price']


def test_output_is_always_separate_and_exclusive(tmp_path):
    before = fingerprints()
    target = charts.CONTENT / 'model-landscape.json'
    link = tmp_path / 'indirect.json'
    link.symlink_to(target)
    for output in [target, link, charts.CONTENT / 'new-candidate.json', charts.CONTENT / 'model-landscape-arena-dates.json']:
        with pytest.raises(SystemExit, match='2'):
            charts.main(['--output', str(output), '--arena-html', str(tmp_path / 'arena.html')])
    assert fingerprints() == before


@pytest.mark.parametrize('corrupt', ['canonical', 'manifest', 'date', 'index'])
def test_bad_aa_page_does_not_block_arena(tmp_path, capsys, sources, corrupt):
    file = tmp_path / 'aa.html'
    body = file.read_text()
    if corrupt == 'canonical':
        body = f'<link rel="canonical" href="{charts.ARENA}">' + body
    elif corrupt == 'manifest':
        body = body.replace('/data/fixture.txt', '/data/../fixture.txt')
    elif corrupt == 'date':
        body = body.replace('2025-01-01', '2025-02-29', 1)
    else:
        body = body.replace('v5.0.2', 'v5.0.1')
    file.write_text(body)
    result, report = run(tmp_path, capsys, 'aa', 'arena', code=1)
    assert report['results']['arena']['status'] == 'candidate'
    assert result['sources'][0] == sources['sources'][0]


@pytest.mark.parametrize('change', ['date', 'id', 'flagship', 'outdated'])
def test_refuse_loss_or_reassignment_of_reviewed_history(tmp_path, capsys, sources, change):
    old = sources['sources'][1]
    options = []
    if change == 'date':
        ledger = read(charts.CONTENT / 'model-landscape-arena-dates.json')
        ledger[old['points'][0]['id']]['release_date'] = '2026-01-01'
        working = tmp_path / 'ledger.json'
        working.write_text(json.dumps(ledger))
        options = ['--arena-dates-json', str(working)]
    else:
        file = tmp_path / 'arena.html'
        key = {'id': old['points'][0]['id'], 'flagship': 'muse-wonder', 'outdated': '2026-11-02'}[change]
        file.write_text(file.read_text().replace(key, '2026-10-01' if change == 'outdated' else 'not-reviewed', 1))
    result, report = run(tmp_path, capsys, 'arena', options=options, code=1)
    assert result is None
    assert report['results']['arena']['checked_at'] == old['checked_at']
    assert {'date': 'release date', 'id': 'historical', 'flagship': 'flagship', 'outdated': 'cutoff'}[change] in report['results']['arena']['error']


def test_partial_cross_year_preview_cannot_include_prior_measurements(tmp_path, capsys, sources):
    (tmp_path / 'aa.html').write_text('failed')
    result, report = run(tmp_path, capsys, 'aa', 'arena', options=['--year', '2027'], code=1)
    assert result['results']['artificial-analysis']['status'] == 'failed'
    assert [s['id'] for s in result['sources']] == ['arena']
    arena = result['sources'][0]
    assert arena['points'] == arena['not_plotted'] == []
    assert arena['coverage']['unconfirmed_date'] == len(sources['sources'][1]['undated'])
    assert report['results']['arena']['source_updated_at'] == '2026-11-01'
