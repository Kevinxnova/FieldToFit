#!/usr/bin/env python3
"""Prepare one or both sources from saved public files. Never fetch or publish.

Use --checked-at or separate --aa-checked-at and --arena-checked-at dates.
A year other than the reviewed year produces a preview only. See
docs/product/model-landscape.md for examples and partial failure handling.
"""
import argparse
from datetime import date, datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
import math
from pathlib import Path
import re
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / 'backend/knowledge/content'
AA = 'https://artificialanalysis.ai/leaderboards/models?status=all'
ARENA = 'https://arena.ai/leaderboard/chat/text'
AA_UNIT = 'usd_per_task'
ARENA_UNIT = 'usd_per_million_output_tokens'
DATE_HOSTS = {
    'matched_model_release': {'artificialanalysis.ai'},
    'source_version_date': {'arena.ai', 'help.aliyun.com'},
    'official_release': {'openai.com', 'ernie.baidu.com', 'huggingface.co', 'blog.google',
                         'www.anthropic.com', 'research.meta.ai', 'reflection.ai', 'mistral.ai'},
}
COMPANIES = ['OpenAI', 'Anthropic', 'Google', 'xAI', 'Meta', 'Kimi', 'GLM', 'Qwen', 'MIMO', 'MiniMax', 'DeepSeek', '其他']
# Same public source UUID before/after the 2026-11-30 configuration-label correction.
REVIEWED_AA_RENAMES = {
    ('19496b81-9f41-4214-a77a-1df803b3c5ae', 'Z AI', 'GLM-5.3-Flash (Max)'): 'glm-5-3-flash',
}


def company(name):
    return {'SpaceXAI':'xAI', 'xAI':'xAI', 'Z AI':'GLM', 'Z.ai':'GLM', 'Zhipu AI':'GLM', 'Alibaba':'Qwen', 'Xiaomi':'MIMO', 'Moonshot AI':'Kimi', 'Moonshot':'Kimi'}.get(name, name if name in COMPANIES else '其他')


class Scripts(HTMLParser):
    def __init__(self):
        super().__init__(); self.inside = False; self.body = ''; self.chunks = []
        self.canonicals = []
    def handle_starttag(self, tag, attrs):
        if tag == 'script': self.inside = True; self.body = ''
        if tag == 'link' and dict(attrs).get('rel') == 'canonical':
            self.canonicals.append(dict(attrs).get('href'))
    def handle_data(self, data):
        if self.inside: self.body += data
    def handle_endtag(self, tag):
        if tag != 'script': return
        self.inside = False
        prefix = 'self.__next_f.push('
        if self.body.startswith(prefix):
            try:
                value = json.loads(self.body[len(prefix):].rstrip(';')[:-1])
                if isinstance(value, list) and len(value) > 1 and isinstance(value[1], str): self.chunks.append(value[1])
            except (ValueError, IndexError): pass


def objects(html, expected_url=None):
    parser = Scripts(); parser.feed(html); roots = []
    if expected_url and any(url not in {expected_url, expected_url.split('?')[0]} for url in parser.canonicals):
        raise ValueError('Unexpected canonical source URL')
    for line in ''.join(parser.chunks).splitlines():
        try: roots.append(json.loads(line.partition(':')[2]))
        except ValueError: pass
    def walk(value):
        if isinstance(value, dict):
            yield value
            for child in value.values(): yield from walk(child)
        elif isinstance(value, list):
            for child in value: yield from walk(child)
    return list(walk(roots))


def number(value):
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) else None


def task_cost(value, *, strict=False):
    """Keep the tolerant reader for callers, reject malformed values on import."""
    if isinstance(value, dict):
        if strict and ('cost' not in value or value.get('unit', AA_UNIT) != AA_UNIT):
            raise ValueError('Invalid AA task cost unit or structure')
        cost = value.get('cost')
        if strict and cost is not None and (not isinstance(cost, dict) or cost.get('unit', AA_UNIT) != AA_UNIT):
            raise ValueError('Invalid AA task cost structure')
        value = cost.get('total') if isinstance(cost, dict) else None
    return metric(value, 'intelligenceIndexCostPerTask') if strict else number(value)


def calendar_date(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        raise ValueError('Expected a YYYY-MM-DD date')
    return date.fromisoformat(value)


def checked_date(value):
    day = calendar_date(value)
    if day > datetime.now(ZoneInfo('Asia/Shanghai')).date():
        raise ValueError('Future date requires review')
    return day


def text_field(row, key):
    value = row[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Invalid configuration field: ' + key)
    return value


def validate_origin(row, url, unit):
    for key in ('source_url', 'sourceUrl', 'score_url', 'price_url'):
        if row.get(key, url) != url:
            raise ValueError('Unexpected source URL')
    for key in ('price_unit', 'priceUnit'):
        if row.get(key, unit) != unit:
            raise ValueError('Unexpected price unit')


def metric(value, name, *, required=False):
    if not required and value in (None, '$undefined'):
        return None
    if number(value) is None or value < 0:
        raise ValueError('Invalid numeric field: ' + name)
    return value


def classify(source, rows, html, year):
    """Validate every release, including years which will not be plotted."""
    checked = checked_date(source['checked_at'])
    released = f'released_{year}'
    coverage = {'source_models': len(rows), released: 0, 'outside_year': 0}
    source.update(points=[], not_plotted=[], undated=[], coverage=coverage,
                  source_sha256=hashlib.sha256(html.encode()).hexdigest())
    if len({p['id'] for p in rows}) != len(rows):
        raise ValueError('Duplicate model configurations')
    for p in rows:
        if p['release_date'] is None and source['id'] == 'arena':
            source['undated'].append(p)
            continue
        day = calendar_date(p['release_date'])
        if day > checked:
            raise ValueError('Release is later than verification date')
        if day.year != year:
            coverage['outside_year'] += 1
            continue
        coverage[released] += 1
        reasons = []
        if p['score'] is None: reasons.append('missing_score')
        if p['price'] is None: reasons.append('missing_price')
        elif p['price'] <= 0: reasons.append('nonpositive_price')
        if reasons:
            p['missing'] = reasons
            source['not_plotted'].append(p)
        else:
            source['points'].append(p)
    source['points'].sort(key=lambda p: (-p['score'], p['name']))
    coverage.update(plotted=len(source['points']), missing_coordinates=len(source['not_plotted']),
                    unconfirmed_date=len(source['undated']))
    return source


def build_aa(aa_html, checked_at, year, aa_models=None, aa_models_sha256=None, previous_aa=None):
    aa_objects = objects(aa_html, AA)
    manifests = [o['manifest'] for o in aa_objects if 'initialModels' in o and 'manifest' in o]
    manifest = manifests[0] if manifests else None
    if any(m != manifest or not isinstance(m, dict) for m in manifests):
        raise ValueError('Conflicting or invalid AA manifests')
    index_names = set()
    for item in aa_objects:
        if (item.get('slug') == 'artificial-analysis-intelligence-index'
                or item.get('href') == '/evaluations/artificial-analysis-intelligence-index'):
            validate_origin(item, AA, AA_UNIT)
            if 'name' in item:
                index_names.add(text_field(item, 'name'))
    if len(index_names) > 1:
        raise ValueError('Conflicting AA index versions')
    index_name = next(iter(index_names), 'Artificial Analysis Intelligence Index v4.3')
    if index_name not in {'Artificial Analysis Intelligence Index v4.3', 'Artificial Analysis Intelligence Index v5.0.1', 'Artificial Analysis Intelligence Index v5.0.2'}:
        raise ValueError('Unreviewed AA index version: ' + index_name)
    if manifest is not None:
        validate_origin(manifest, AA, AA_UNIT)
        path = manifest.get('path', '')
        if not re.fullmatch(r'/data/[a-zA-Z0-9_./-]+', path) or '..' in path:
            raise ValueError('Unexpected AA public data path')
        if aa_models is None:
            raise ValueError('AA HTML contains only the current-model subset; provide the complete public model data with --aa-models-json')
    if aa_models is not None:
        if isinstance(aa_models, list) and aa_models and all(isinstance(o, dict) and 'id' in o and 'release' in o for o in aa_models):
            if index_name not in {'Artificial Analysis Intelligence Index v5.0.1', 'Artificial Analysis Intelligence Index v5.0.2'}:
                raise ValueError('AA UUID data requires an explicit reviewed index version')
            if len({o['id'] for o in aa_models}) != len(aa_models):
                raise ValueError('Duplicate AA model configurations')
            full = {o['id']: o for o in aa_models}
            for initial in aa_objects:
                if not {'id', 'release', 'intelligenceIndex'}.issubset(initial):
                    continue
                if initial['id'] not in full:
                    raise ValueError('Incomplete AA model data')
                matched = full[initial['id']]
                if (initial['release']['slug'] != matched['release']['slug'] or
                        any(initial[k] != matched.get(k) for k in ('name', 'modelCreatorName') if k in initial)):
                    raise ValueError('Mismatched AA model configuration')
            catalog_names = {(o['slug'], name) for o in aa_objects if 'releaseDate' in o and 'modelNames' in o for name in o['modelNames']}
            if not catalog_names.issubset({(o['release'].get('slug'), o.get('name')) for o in aa_models}):
                raise ValueError('Incomplete AA model data; release configurations are missing')
            # Preserve exact-name IDs or explicitly reviewed UUID label corrections.
            # New configurations use the source UUID; never infer a reasoning level.
            aliases = {}
            for group in ('points', 'not_plotted', 'undated'):
                for row in (previous_aa or {}).get(group, []):
                    key = (row['configuration_en'].removesuffix(' · Source estimate'), row['source_organization'])
                    if key in aliases:
                        raise ValueError('Ambiguous previous AA configuration')
                    aliases[key] = row['id']
            normalized = []
            for row in aa_models:
                release_slug = row['release'].get('slug')
                if not release_slug or not row.get('id') or not row.get('name'):
                    raise ValueError('Invalid AA release/configuration identity')
                reviewed = REVIEWED_AA_RENAMES.get((row['id'], row['modelCreatorName'], row['name']))
                ident = aliases.get((row['name'], row['modelCreatorName']), reviewed or release_slug + '--' + row['id'])
                normalized.append(dict(row, slug=ident))
                aa_objects.append(dict(slug=ident, name=row['name'], releaseSlug=release_slug))
            aa_models = normalized
        if not isinstance(aa_models, list) or not aa_models or any(not isinstance(o, dict) or not o.get('slug') for o in aa_models):
            raise ValueError('Invalid complete AA model data')
        if len({o['slug'] for o in aa_models}) != len(aa_models):
            raise ValueError('Duplicate AA model configurations')
        required = {'slug', 'name', 'shortName', 'modelCreatorName', 'intelligenceIndex'}
        if any(not required.issubset(o) for o in aa_models):
            raise ValueError('AA model data is missing metric fields')
        aa_objects += aa_models
    dates = {}
    for item in aa_objects:
        if 'releaseDate' in item and 'slug' in item:
            slug = text_field(item, 'slug')
            if not re.fullmatch(r'[a-zA-Z0-9_.-]+', slug) or '..' in slug:
                raise ValueError('Invalid AA release slug')
            if slug in dates and item['releaseDate'] != dates[slug]['releaseDate']:
                raise ValueError('Conflicting AA release dates')
            dates[slug] = item
    models = {}
    configurations = {}
    for item in aa_objects:
        if 'slug' not in item:
            continue
        slug = item['slug']
        if 'intelligenceIndex' in item and 'shortName' in item:
            if slug in models and any(item.get(k) != models[slug].get(k) for k in
                                      ('name', 'modelCreatorName', 'intelligenceIndex', 'intelligenceIndexCostPerTask')):
                raise ValueError('Conflicting AA metrics for ' + slug)
            models[slug] = item
        if 'releaseSlug' in item:
            if slug in configurations and item['releaseSlug'] != configurations[slug]['releaseSlug']:
                raise ValueError('Conflicting AA release configurations')
            configurations[slug] = item
    if aa_models is not None and not set(configurations).issubset({o['slug'] for o in aa_models}):
        raise ValueError('Incomplete AA model data; historical configurations must not disappear')
    # The source catalog can list a configuration before publishing metrics.
    # Keep it in the explicit missing-coordinate inventory, without borrowed values.
    for slug, config in configurations.items():
        if slug not in models:
            release = dates.get(config['releaseSlug'])
            if release is None:
                raise ValueError('Missing AA release metadata for ' + slug)
            models[slug] = dict(slug=slug, name=config['name'], shortName=config['name'],
                                modelCreatorName=release['creator']['name'], intelligenceIndex=None,
                                intelligenceIndexCostPerTask=None, deprecated=release.get('deprecated', False))
    if len(models) <= 200:
        raise ValueError('Incomplete AA model data')
    aa = dict(id='artificial-analysis', name='Artificial Analysis', source_url=AA, source_updated_at=None, checked_at=checked_at,
              score_label=index_name.removeprefix('Artificial Analysis '), price_label='每项评测任务成本（美元）', price_label_en='USD per benchmark task', price_unit=AA_UNIT,
              note=f'{year} 年发布的模型配置；综合能力指数 × 每项评测任务加权成本。名称、配置与数值沿用来源，空心点为来源估计分。',
              note_en=f'Model configurations released in {year}: intelligence index × weighted cost per benchmark task. Original source names and values; hollow dots indicate estimated scores.')
    if index_name.endswith('v5.0.1'):
        aa['note'] = f'{year} 年发布的模型配置；Intelligence Index v5.0.1 × 每项评测任务加权成本。与旧版 v4.3 的分数及任务成本不可直接比较；未提供新版数值的配置列入缺项，不沿用旧值。'
        aa['note_en'] = f'Model configurations released in {year}: Intelligence Index v5.0.1 × weighted cost per benchmark task. Scores and task costs are not directly comparable with v4.3. Configurations without current-version values remain explicitly missing; old values are not reused.'
    elif index_name.endswith('v5.0.2'):
        aa['note'] = f'{year} 年配置；Intelligence Index v5.0.2 × 每项评测任务加权成本。Terminal-Bench 4.1 与 FrontierCode-AA 2.0 重新评分；不能将与 v5.0.1 的差异视为模型能力进步，也不与 v4.3 直接比较。缺项不沿用旧值。'
        aa['note_en'] = f'{year} configurations: Intelligence Index v5.0.2 × weighted cost per benchmark task. Terminal-Bench 4.1 and FrontierCode-AA 2.0 regrading means differences from v5.0.1 do not establish model improvements; scores are also not directly comparable with v4.3. Missing values are not filled from older snapshots.'
    if manifest and aa_models_sha256:
        if not re.fullmatch(r'[a-f0-9]{64}', aa_models_sha256):
            raise ValueError('Invalid AA models digest')
        aa.update(source_data_url='https://artificialanalysis.ai'+path, source_models_sha256=aa_models_sha256)
    rows = []
    for slug, r in models.items():
        validate_origin(r, AA, AA_UNIT)
        config = configurations.get(slug, {})
        validate_origin(config, AA, AA_UNIT)
        release_slug = config.get('releaseSlug', slug)
        d = dates.get(release_slug)
        if d is None:
            raise ValueError('Missing AA release metadata for ' + slug + ': ' + release_slug)
        validate_origin(d, AA, AA_UNIT)
        name = text_field(r, 'name')
        creator = text_field(r, 'modelCreatorName')
        if config.get('name', name) != name:
            raise ValueError('Inconsistent AA configuration name')
        for key in ('intelligenceIndexIsEstimated', 'deprecated'):
            if key in r and r[key] not in (None, '$undefined') and not isinstance(r[key], bool):
                raise ValueError('Invalid AA configuration: ' + key)
        estimated = r.get('intelligenceIndexIsEstimated') is True
        rows.append(dict(id=text_field(r, 'slug'), name=text_field(r, 'shortName'),
                         organization=company(creator), source_organization=creator,
                         score=metric(r['intelligenceIndex'], 'intelligenceIndex'),
                         price=task_cost(r.get('intelligenceIndexCostPerTask'), strict=True), score_url=AA, price_url=AA,
                         release_date=d['releaseDate'], date_basis='source_release_date' if release_slug == slug else 'matched_model_release',
                         date_url='https://artificialanalysis.ai/models/'+release_slug,
                         configuration=name + (' · 来源估计分' if estimated else ''),
                         configuration_en=name + (' · Source estimate' if estimated else ''),
                         estimated=estimated, deprecated=r.get('deprecated') is True))
    return classify(aa, rows, aa_html, year)


def build_arena(arena_html, ledger, checked_at, year):
    boards = [o for o in objects(arena_html, ARENA) if o.get('leaderboardSlug') == 'overall'
              and o.get('params', {}).get('styleControl') is True and 'entries' in o]
    if len(boards) != 1 or not isinstance(boards[0]['entries'], list):
        raise ValueError('Expected one Arena Overall board with Style Control')
    board = boards[0]
    validate_origin(board, ARENA, ARENA_UNIT)
    timestamp = text_field(board, 'voteCutoffISOString')
    cutoff = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
    if 'T' not in timestamp or cutoff.tzinfo is None:
        raise ValueError('Arena vote cutoff must include a timezone')
    updated = cutoff.astimezone(timezone.utc).date()
    if updated > checked_date(checked_at):
        raise ValueError('Arena vote cutoff is later than verification date')
    arena = dict(id='arena', name='Arena', source_url=ARENA, source_updated_at=updated.isoformat(), checked_at=checked_at,
                 score_label='Text Arena · Overall · Style Control', price_label='输出价格（美元 / 百万 token）',
                 price_label_en='USD per million output tokens', price_unit=ARENA_UNIT,
                 note=f'{year} 年模型 / 版本；用户偏好评分 × 输出 token 单价。竖线为来源评分区间，发布日期另行核对；评分不与 AA 换算。',
                 note_en=f'{year} models / versions: preference score × output token price. Vertical lines are source score intervals. Release dates are checked separately; scores are not converted to AA scores.')
    rows = []
    for r in board['entries']:
        validate_origin(r, ARENA, ARENA_UNIT)
        key = text_field(r, 'modelKey')
        # Arena sometimes explicitly leaves the organization empty ("其他").
        creator = r['modelOrganization']
        if not isinstance(creator, str):
            raise ValueError('Invalid Arena organization')
        if r.get('modelUrl') is not None:
            model_url = urlsplit(text_field(r, 'modelUrl'))
            if (model_url.scheme not in ('http', 'https') or not model_url.hostname
                    or model_url.username is not None or model_url.password is not None):
                raise ValueError('Invalid Arena model URL')
        evidence = ledger.get(key, {})
        if key in ledger:
            url = urlsplit(text_field(evidence, 'date_url'))
            if (url.scheme != 'https' or url.hostname not in DATE_HOSTS.get(evidence['date_basis'], set())
                    or url.username is not None or url.password is not None or url.port not in (None, 443)):
                raise ValueError('Invalid Arena date evidence for ' + key)
            text_field(evidence, 'release_date')
        low, score, high = [metric(r[k], k, required=True) for k in ('ratingLower', 'rating', 'ratingUpper')]
        if not low <= score <= high:
            raise ValueError('Invalid Arena rating interval')
        votes = r['votes']
        if type(votes) is not int or votes < 0:
            raise ValueError('Invalid Arena vote count')
        rows.append(dict(id=key, name=text_field(r, 'modelDisplayName'), organization=company(creator),
                         source_organization=creator, score=score, score_low=low, score_high=high,
                         price=metric(r.get('outputPricePerMillion'), 'outputPricePerMillion'),
                         score_url=ARENA, price_url=ARENA, release_date=evidence.get('release_date'),
                         date_basis=evidence.get('date_basis'), date_url=evidence.get('date_url'),
                         model_url=r.get('modelUrl'), configuration=f'Text Overall · Style Control；{votes} 票；评分区间不代表名次差异显著。',
                         configuration_en=f'Text Overall · Style Control; {votes} votes; score intervals do not imply statistically distinct ranks.', votes=votes))
    return classify(arena, rows, arena_html, year)


def build(aa_html, arena_html, ledger, checked_at, aa_models=None, aa_models_sha256=None, previous_aa=None):
    """Compatibility entry point for callers supplying both sources together."""
    year = checked_date(checked_at).year
    aa = build_aa(aa_html, checked_at, year, aa_models, aa_models_sha256, previous_aa)
    arena = build_arena(arena_html, ledger, checked_at, year)
    return dict(schema_version='fieldtofit.model-landscape.v1', revision=checked_at+'.2', year=year,
                interval_days=1, companies=COMPANIES, sources=[aa, arena])


def by_id(source):
    return {p['id']: p for group in ('points', 'not_plotted', 'undated') for p in source[group]}


def validate_refresh(source, reviewed, flagships, preview):
    if source['checked_at'] < reviewed['checked_at']:
        raise ValueError('Verification date predates the reviewed snapshot')
    if reviewed['source_updated_at'] and source['source_updated_at'] < reviewed['source_updated_at']:
        raise ValueError('Arena vote cutoff predates the reviewed snapshot')
    if source['id'] == 'artificial-analysis':
        def version(item):
            return tuple(int(n) for n in item['score_label'].split(' v')[-1].split('.'))
        if version(source) < version(reviewed):
            raise ValueError('AA index version predates the reviewed snapshot')
    if source['coverage']['source_models'] < reviewed['coverage']['source_models']:
        raise ValueError('Incomplete source inventory')
    if preview:
        return  # Previous-year IDs must never be added to fill a different year.
    if not source['points']:
        raise ValueError('No plottable configurations')
    rows = by_id(source)
    for model in flagships['models']:
        selected = model['ids'][source['id']]
        if selected is not None and (selected not in rows or rows[selected]['organization'] != model['company']):
            raise ValueError('Missing or changed flagship: ' + model['company'])
    for key, old in by_id(reviewed).items():
        row = rows.get(key)
        if not row:
            raise ValueError('Missing historical configuration: ' + key)
        if old['source_organization'] != row['source_organization']:
            raise ValueError('Changed source organization: ' + key)
        if old['release_date'] and row['release_date'] != old['release_date']:
            raise ValueError('Changed release date: ' + key)
        if source['id'] == 'arena':
            if row['name'] != old['name']:
                raise ValueError('Changed Arena configuration: ' + key)
        else:
            suffix = ' · Source estimate'
            if row['configuration_en'].removesuffix(suffix) != old['configuration_en'].removesuffix(suffix):
                raise ValueError('Changed AA configuration: ' + key)


def prepare(args, reviewed, flagships):
    """A failed or omitted source never supplies new measurements or dates."""
    year = args.year if args.year is not None else reviewed['year']
    preview = year != reviewed['year']
    results = {}
    sources = []
    for old in reviewed['sources']:
        ident = old['id']
        is_aa = ident == 'artificial-analysis'
        path = args.aa_html if is_aa else args.arena_html
        checked_at = args.aa_checked_at if is_aa else args.arena_checked_at
        if checked_at is None:
            checked_at = args.checked_at
        status = {'status': 'not_requested', 'checked_at': old['checked_at'], 'source_updated_at': old['source_updated_at']}
        results[ident] = status
        if path is not None:
            try:
                html = path.read_bytes().decode('utf-8')
                if is_aa:
                    raw = args.aa_models_json.read_bytes() if args.aa_models_json else None
                    source = build_aa(html, checked_at, year, json.loads(raw) if raw is not None else None,
                                      hashlib.sha256(raw).hexdigest() if raw is not None else None, old)
                else:
                    ledger = json.loads((args.arena_dates_json or CONTENT/'model-landscape-arena-dates.json').read_text())
                    source = build_arena(html, ledger, checked_at, year)
                validate_refresh(source, old, flagships, preview)
            except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError) as exc:
                status.update(status='failed', error=str(exc))
            else:
                status.update(status='candidate', checked_at=checked_at, source_updated_at=source['source_updated_at'],
                              coverage=source['coverage'])
                sources.append(source)
                continue
        if not preview:
            sources.append(old)
    report = dict(year=year, preview_only=preview, reviewed_revision=reviewed['revision'], results=results)
    if not any(r['status'] == 'candidate' for r in results.values()):
        return None, report
    if preview:
        return dict(schema_version='fieldtofit.model-landscape.preview.v1', **report, sources=sources), report
    fingerprint = hashlib.sha256(json.dumps(sources, sort_keys=True, allow_nan=False).encode()).hexdigest()
    return dict(reviewed, revision='candidate-' + fingerprint[:16], sources=sources), report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--aa-html', type=Path)
    parser.add_argument('--arena-html', type=Path)
    parser.add_argument('--aa-models-json', type=Path, help='Complete public AA model data decoded using the page manifest')
    parser.add_argument('--arena-dates-json', type=Path, help='Optional local copy of the Arena date ledger')
    parser.add_argument('--checked-at', help='Common verification date, YYYY-MM-DD')
    parser.add_argument('--aa-checked-at')
    parser.add_argument('--arena-checked-at')
    parser.add_argument('--year', type=int, help='Other years generate a separate, non-publishable preview')
    parser.add_argument('--output', type=Path, required=True, help='New file outside the reviewed content directory')
    args = parser.parse_args(argv)
    if not args.aa_html and not args.arena_html:
        parser.error('Provide --aa-html, --arena-html or both')
    if not args.aa_html and (args.aa_models_json or args.aa_checked_at):
        parser.error('AA options require --aa-html')
    if not args.arena_html and (args.arena_dates_json or args.arena_checked_at):
        parser.error('Arena options require --arena-html')
    if args.year is not None and not 1000 <= args.year <= 9999:
        parser.error('Expected a four-digit year')
    if args.output.resolve().is_relative_to(CONTENT.resolve()) or args.output.exists() or args.output.is_symlink():
        parser.error('Use a new candidate file outside the published content directory')
    reviewed = json.loads((CONTENT/'model-landscape.json').read_text())
    flagships = json.loads((CONTENT/'model-landscape-flagships.json').read_text())
    candidate, report = prepare(args, reviewed, flagships)
    if candidate is not None:
        encoded = json.dumps(candidate, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
        with args.output.open('x', encoding='utf-8') as out:
            out.write(encoded)
    print(json.dumps(report, ensure_ascii=False))
    return int(any(r['status'] == 'failed' for r in report['results'].values()))


if __name__ == '__main__':
    raise SystemExit(main())
