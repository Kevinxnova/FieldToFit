#!/usr/bin/env python3
"""Check a CMS publication receipt against anonymous public reads. Never publish or repair."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.maintenance.public_readback import BASE, PublicReader

ASSETS = ROOT / 'frontend' / 'public'
FINGERPRINT = re.compile(r'[0-9a-f]{64}')


def scope(receipt, approved):
    kind = receipt.get('kind')
    pattern = {'news': r'D-\d{2,}', 'watch': r'CW-[MATSH]\d{2,}'}.get(kind)
    ids = receipt.get('changed_ids')
    if (not pattern or not isinstance(ids, list) or not ids
            or not all(isinstance(key, str) and re.fullmatch(pattern, key) for key in ids)
            or len(set(ids)) != len(ids) or receipt.get('id') not in ids
            or set(ids) != set(approved) or set(ids) != set(receipt.get('items', {}))):
        raise ValueError('Changed objects differ from approved scope')
    if not FINGERPRINT.fullmatch(receipt.get('revision', '')):
        raise ValueError('Missing publication revision')
    for hashes in receipt['items'].values():
        if (set(hashes) not in ({'zh', 'en'}, {'zh', 'en', 'map_revision'})
                or not all(FINGERPRINT.fullmatch(h) for h in hashes.values())):
            raise ValueError('Missing publication fingerprints')
    return ids


def check_asset(reader, url, expected=None):
    if not re.fullmatch(r'/(?:hot-cards|report-figures)/[a-z0-9-]+\.(?:png|svg)', url):
        raise ValueError('Unexpected image path')
    local = (ASSETS / url[1:]).read_bytes()
    fingerprint = hashlib.sha256(local).hexdigest()
    if expected is not None and expected != fingerprint:
        raise ValueError('Local image differs from the approved asset')
    if hashlib.sha256(reader.fetch(url)).hexdigest() != fingerprint:
        raise ValueError('Published image bytes differ')
    return fingerprint


def illustrations(item):
    for block in (item.get('source_reading') or {}).get('blocks', []):
        if block.get('display') == 'embedded':
            yield block['image_url']
    for finding in (item.get('reading') or {}).get('findings', []):
        for block in finding['blocks']:
            if block.get('kind') == 'figure':
                yield block['image_url']


def check_page(reader, lang, path, revision, title):
    page = reader.page(('/en' if lang == 'en' else '') + path, lang).main
    if page.get('data-public-revision') != revision or page.h1.get_text() != title:
        raise ValueError('Page heading or revision differs')
    return page


def verify_one(reader, receipt, ident, lang, result):
    kind, revision = receipt['kind'], receipt['revision']
    hashes = receipt['items'][ident]
    result['step'] = 'http-mcp'
    row = reader.collection(kind, lang, revision, id=ident)
    # Material health and links can change independently of a CMS publication.
    body = {k: v for k, v in row.items() if k != 'maintenance'}
    digest = hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()).hexdigest()
    if body['id'] != ident or digest != hashes[lang]:
        raise ValueError('Public item differs from the approved publication')
    result['sha256'] = digest
    result['step'] = 'page'
    page = check_page(reader, lang, f'/{kind}/{ident}', revision, row.get('title') or row['name'])
    if any(not page.find('a', href=s['url']) for s in row['sources']):
        raise ValueError('Published source link missing')
    images = {}
    card = row.get('hot_card')
    if card:
        result['step'] = 'card'
        section = page.find(id='hot-information-card')
        if not section or card['headline'] not in section.get_text() or card['scope'] not in section.get_text():
            raise ValueError('Card copy missing')
        if card.get('share'):
            asset = card['share'][lang]
            if not section.find('a', href=asset['url'], download=True):
                raise ValueError('Reviewed share image link missing')
            images[asset['url']] = check_asset(reader, asset['url'], asset['sha256'])
        elif section.find('a', download=True):
            raise ValueError('Unexpected card download')
    pages = [(row, page)]
    if bool(row.get('technical_map')) != ('map_revision' in hashes):
        raise ValueError('Map scope mismatch')
    if row.get('technical_map'):
        result['step'] = 'report'
        graph = row['technical_map']
        rev = hashes['map_revision']
        report = reader.collection('maps', lang, rev, slug=graph['slug'])
        if (report['id'] != ident or report['revision'] != rev or report['sources'] != row['sources']
                or any(report.get(k) != v for k, v in graph.items())):
            raise ValueError('Report differs from news projection')
        path = '/maps/' + graph['slug']
        detail = check_page(reader, lang, path, rev, graph['question'])
        if not page.find('a', href=('/en' if lang == 'en' else '') + path):
            raise ValueError('Related report link missing')
        pages.append((report, detail))
        result['map_revision'] = rev
    result['step'] = 'images'
    for obj, doc in pages:
        for url in illustrations(obj):
            if not doc.find('img', src=url):
                raise ValueError('Reviewed illustration missing')
            images[url] = check_asset(reader, url)
    # External media are never fetched. Only same-site, reviewed assets are read.
    external = set()
    for key in ('url', 'full_url'):
        url = (row.get('media') or {}).get(key)
        if url:
            if urlsplit(url).netloc == urlsplit(BASE).netloc:
                path = urlsplit(url).path
                images[path] = check_asset(reader, path)
            else:
                external.add(url)
    result.update(state='partial' if external else 'verified', step='complete',
                  images=images, external_images_unchecked=len(external))


def verify(reader, receipt, approved):
    ids = scope(receipt, approved)
    checks = []
    for ident in ids:
        for lang in ('zh', 'en'):
            result = {'id': ident, 'lang': lang, 'state': 'blocked'}
            try:
                verify_one(reader, receipt, ident, lang, result)
            except (ValueError, RuntimeError, KeyError, TypeError, AttributeError, OSError) as exc:
                # Never echo an untrusted response body, editor inputs or credentials.
                result['error'] = type(exc).__name__
            checks.append(result)
    states = {row['state'] for row in checks}
    status = 'blocked' if 'blocked' in states else 'partial' if 'partial' in states else 'verified'
    return {'state': status, 'revision': receipt['revision'], 'checks': checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', required=True, type=Path)
    parser.add_argument('--approved-id', required=True, action='append')
    args = parser.parse_args()
    try:
        result = verify(PublicReader(), json.loads(args.receipt.read_text()), args.approved_id)
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        result = {'state': 'blocked', 'step': 'receipt-or-scope', 'error': type(exc).__name__}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result['state'] == 'verified' else 1


if __name__ == '__main__':
    sys.exit(main())
