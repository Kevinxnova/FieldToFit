#!/usr/bin/env python3
"""Local Codex handoff; no model API, direct database write, or cloud cron."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys

import requests
from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from backend.daily_briefing import service
from backend.daily_briefing.schema import TZ, day_key, digest, project, validate
from backend.daily_briefing.schedule import PUBLISH_AT, local_time
from backend.daily_briefing.editorial import research_plan, validate_editorial, validate_source_checks

from scripts.maintenance.public_readback import BASE, PublicReader


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False))
    temp.chmod(0o600)
    temp.replace(path)


@contextmanager
def locked(directory):
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / '.lock').open('a') as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('Another local journal phase is running') from None
        yield


class Website:
    def __init__(self, env_file):
        password = dotenv_values(env_file).get('ADMIN_PASSWORD')
        if not password:
            raise ValueError('Local ADMIN_PASSWORD is unavailable')
        self.session = requests.Session()
        self.session.trust_env = False
        self.password = password
        self.public = PublicReader()

    def call(self, path, data=None, binary=False, missing=False):
        if not path.startswith('/api/v1/') or '://' in path:
            raise ValueError('Only the FieldToFit API is permitted')
        headers = {'X-Admin-Password': self.password} if path.startswith('/api/v1/admin/') else {}
        try:
            response = self.session.request('POST' if data is not None else 'GET', BASE + path,
                headers=headers, json=data, timeout=150, allow_redirects=False)
        except requests.RequestException:
            raise RuntimeError('Website request incomplete; inspect remote state before retrying') from None
        if response.status_code == 404 and missing:
            return None
        if response.status_code != 200:
            raise RuntimeError('Journal API HTTP ' + str(response.status_code) + '; no blind write retry')
        return response.content if binary else response.json()


def load_bundle(directory, day, now, *, read_only=False):
    data = validate(json.loads((directory / 'issue.json').read_text()), now=now)
    if data['date'] != day or data['kind'] != 'daily' or (not read_only and day != now.astimezone(TZ).date().isoformat()):
        raise ValueError('Automation accepts only the current Beijing daily edition')
    evidence = json.loads((directory / 'evidence.json').read_text())
    report = json.loads((directory / 'review.json').read_text())
    if evidence.get('date') != day or report.get('evidence_hash') != digest(evidence):
        raise ValueError('Evidence changed after editorial review')
    validate_source_checks(data, evidence)
    service.local_review(report, data)
    validate_editorial(data, evidence, now)
    if any(c['state'] != 'checked' for c in data['coverage']):
        raise ValueError('All eleven dimensions require an actual check')
    if any(m['state'] == 'unavailable' or not any(r['state'] in ('verified','partial') for r in m['rows']) for m in data['markets']):
        raise ValueError('A complete market is missing; keep the previous edition')
    return data, report, evidence


def verify_html(reader, live, lang):
    day = live['date']
    path = ('/en' if lang == 'en' else '') + '/for-you/daily/' + day
    doc = reader.page(path, lang)
    revision = live['publication']['revision']
    if (not doc.title or doc.title.get_text() != live['headline'] + ' · FieldToFit'
            or not doc.main.find('p', string=f'{day} · r{revision}')
            or not doc.main.find('a', href=live['pdf'][lang]['url'])):
        raise ValueError('Daily page title, edition or PDF link differs')
    sources = {s['id']: s['url'] for s in live['sources']}
    for story in live['stories']:
        article = doc.main.find('article', id='daily-story-' + story['id'])
        if (not article or story['title'] not in article.get_text()
                or story['summary'] not in article.get_text()
                or any(not article.find('a', href=sources[key]) for key in story['source_ids'])):
            raise ValueError('Daily story or source differs on the public page')
    for product in live['products']:
        if product['version'] not in doc.main.get_text():
            raise ValueError('Product version missing on the public page')


def verify_public(site, directory, data, revision, pages, step):
    public = service._public_copy(data)
    expected = digest(public)
    if type(revision) is not int or revision < 1:
        raise ValueError('Expected a published edition revision')
    day = data['date']
    publication = manifest = None
    pdfs, downloads = {}, {}
    checked = []
    for lang in ('zh', 'en'):
        step('http-' + lang)
        live = json.loads(site.public.fetch('/api/v1/daily/' + day + '?lang=' + lang))
        identity = live['publication']
        if (identity['content_hash'] != expected or identity['revision'] != revision
                or identity['current_revision'] != revision):
            raise ValueError('Public edition differs from the reviewed copy or current revision')
        copy = {k: v for k, v in live.items() if k not in ('publication', 'pdf', 'navigation')}
        if copy != project(public, lang):
            raise ValueError('Published language differs from the reviewed copy')
        if publication and (identity['published_at'] != publication['published_at'] or live['pdf'] != manifest):
            raise ValueError('Bilingual publication identity differs')
        publication, manifest = identity, live['pdf']
        checked.append('http-' + lang)
        step('mcp-' + lang)
        if site.public.tool('curated_daily', day=day, revision=revision, lang=lang) != live:
            raise ValueError('Daily MCP and HTTP editions differ')
        checked.append('mcp-' + lang)
        step('page-' + lang)
        verify_html(site.public, live, lang)
        checked.append('page-' + lang)
        step('pdf-' + lang)
        meta = live['pdf'][lang]
        path = f'/api/v1/daily/{day}/pdf?lang={lang}&revision={revision}'
        if (meta['url'] != path or type(meta['pages']) is not int or meta['pages'] < 1
                or meta['pages'] != pages[lang]):
            raise ValueError('Unexpected PDF URL or page count')
        raw = site.public.fetch(path)
        proof = directory / ('proof-' + lang + '.pdf')
        legacy = data.get('layout_version', 1) == 1 and not proof.exists()
        if (not raw.startswith(b'%PDF-') or hashlib.sha256(raw).hexdigest() != meta['sha256']
                or (not legacy and (not proof.is_file() or proof.read_bytes() != raw))):
            raise ValueError('PDF does not match its local proof and publication receipt')
        downloads[lang] = raw
        pdfs[lang] = {'sha256': meta['sha256'], 'pages': meta['pages'], 'proof_matched': not legacy}
        checked.append('pdf-' + lang)
    # No partial pair may replace the last successful verification.
    for lang, raw in downloads.items():
        (directory / ('published-' + lang + '.pdf')).write_bytes(raw)
    receipt = {'date': day, 'state': 'published', 'publication': publication, 'checks': checked,
               'pdfs': pdfs, 'verified_at': datetime.now(timezone.utc).isoformat()}
    write(directory / 'publication.json', receipt)
    return receipt


def check_layout(directory, data, pages):
    path=directory/'layout-review.json'
    if not path.exists():raise ValueError('Both PDF proofs need a recorded visual review')
    review=json.loads(path.read_text())
    if review.get('approved') is not True or review.get('content_hash')!=digest(data):
        raise ValueError('PDF visual review is stale')
    for lang in ('zh','en'):
        proof=directory/('proof-'+lang+'.pdf')
        entry=review.get('proofs',{}).get(lang,{})
        if (not proof.exists() or entry.get('sha256')!=hashlib.sha256(proof.read_bytes()).hexdigest()
                or entry.get('checked_pages')!=list(range(1,pages[lang]+1))):
            raise ValueError('Every page of both current PDF proofs must be reviewed')
    return {lang:review['proofs'][lang]['sha256'] for lang in ('zh','en')}


def run(phase, day, directory, site=None, now=None):
    day_key(day)
    now = now or datetime.now(timezone.utc)
    if phase == 'plan':
        return research_plan(day)
    if phase == 'status':
        status = site.call('/api/v1/admin/daily')
        result = {'date': day, 'local_gpt_supported': status['configuration'].get('local_gpt_supported', False),
                  'supported_layout_versions': status['configuration'].get('supported_layout_versions', [1]),
                  'cloud_pipeline_enabled': status['configuration']['enabled'],
                  'edition': site.call('/api/v1/admin/daily/' + day, missing=True)}
        write(directory / 'remote-status.json', result)
        return {k: v for k, v in result.items() if k != 'edition'} | {'edition_exists': result['edition'] is not None}
    with locked(directory):
        progress = {'date': day, 'phase': phase, 'step': 'bundle', 'state': 'running'}

        def step(name):
            progress['step'] = name
            write(directory / 'last-run.json', progress)

        try:
            result = run_locked(phase, day, directory, site, now, step)
        except Exception as exc:
            # Keep prior publication evidence. Do not log remote replies or private text.
            progress.update(state='blocked', error=type(exc).__name__)
            raise
        else:
            progress.update(state=result['state'])
            return result
        finally:
            progress['finished_at'] = datetime.now(timezone.utc).isoformat()
            write(directory / 'last-run.json', progress)


def run_locked(phase, day, directory, site, now, step):
    data, report, evidence = load_bundle(directory, day, now, read_only=phase == 'check')
    if phase == 'validate':
        return {'date': day, 'state': 'validated', 'content_hash': digest(data)}
    step('remote-status')
    status = site.call('/api/v1/admin/daily')
    if not status['configuration'].get('local_gpt_supported'):
        raise ValueError('Deploy local GPT support before sending an edition')
    remote = site.call('/api/v1/admin/daily/' + day, missing=True)
    if remote:
        receipt_path=directory/'draft-receipt.json'
        previous=json.loads(receipt_path.read_text()) if receipt_path.exists() else {}
        owned=(remote['state']=='draft' and remote['published_revision'] is None
               and previous.get('content_hash')==digest(remote['draft'])
               and previous.get('draft_version')==remote['draft_version'])
        if remote['state']=='withdrawn' or (remote['draft']!=data and not (phase=='stage' and owned)):
            raise ValueError('An existing draft, correction or withdrawal requires owner inspection')
    if remote and remote['state'] == 'published':
        return verify_public(site, directory, data, remote['published_revision'], remote['review']['pages'], step)
    if phase == 'check':
        raise ValueError('No current publication to verify')
    layouts = status['configuration'].get('supported_layout_versions', [1])
    if data.get('layout_version', 1) not in layouts:
        raise ValueError('Deploy nine-section support before sending a new-format edition')
    if phase in ('stage', 'publish') and max(layouts)>=2 and data.get('layout_version') != max(layouts):
        raise ValueError('New local editions require the latest supported layout and editorial evidence')
    if phase == 'stage':
        step('save-draft')
        # Exact same draft can safely resume after an uncertain save/review response.
        if remote is None or remote['draft']!=data:
            result = site.call('/api/v1/admin/daily', {'issue': data, 'draft_version': remote['draft_version'] if remote else 0})
            version = result['draft_version']
        else:
            version = remote['draft_version']
        write(directory/'draft-receipt.json',{'date':day,'content_hash':digest(data),'draft_version':version})
        step('remote-review')
        if not remote or remote['draft']!=data or not remote['reviewed'] or remote['review'].get('method') != 'local_gpt' or remote['review'].get('evidence_hash') != report['evidence_hash']:
            site.call('/api/v1/admin/daily/' + day + '/review', {'draft_version': version, 'review_report': report, **({'evidence':evidence} if data.get('layout_version') in (3, 4) else {})})
        ready = site.call('/api/v1/admin/daily/' + day)
        if (not ready['reviewed'] or ready['draft'] != data or ready['draft_version'] != version
                or ready['review'].get('method') != 'local_gpt'
                or ready['review'].get('evidence_hash') != report['evidence_hash']):
            raise ValueError('Remote preparation changed; inspect before publication')
        for lang in ('zh','en'):
            step('proof-' + lang)
            raw=site.call('/api/v1/admin/daily/'+day+'/pdf?lang='+lang,binary=True)
            if not raw.startswith(b'%PDF-'):raise ValueError('Private proof is not a PDF')
            (directory/('proof-'+lang+'.pdf')).write_bytes(raw)
        receipt = {'date': day, 'state': 'prepared', 'draft_version': version,
                   'content_hash': digest(data), 'evidence_hash': report['evidence_hash'], 'review': ready['review']}
        write(directory / 'prepared.json', receipt)
        return receipt
    if phase == 'publish':
        if local_time(now) < PUBLISH_AT:
            return {'date': day, 'state': 'not_due'}
        if not remote or not remote['reviewed'] or remote['review'].get('method') != 'local_gpt' or remote['review'].get('evidence_hash') != report['evidence_hash']:
            raise ValueError('A matching local GPT review and both PDFs must be prepared first')
        step('layout-review')
        proof_hashes=check_layout(directory,data,remote['review']['pages'])
        step('publish')
        published = site.call('/api/v1/admin/daily/' + day + '/publish', {'draft_version': remote['draft_version'],
            'automatic': True, 'proof_hashes':proof_hashes, 'reason': {'zh': '按已确认规则，由本地 GPT 核验后自动出刊。',
                                         'en': 'Automatically published after local GPT review under the approved editorial rules.'}})
        if published.get('date') != day or published.get('content_hash') != digest(service._public_copy(data)):
            raise ValueError('Publish acknowledgement differs from the reviewed edition')
        return verify_public(site, directory, data, published['revision'], remote['review']['pages'], step)
    raise ValueError('Unknown local phase')


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('plan', 'status', 'validate', 'stage', 'publish', 'check'))
    parser.add_argument('--day', default=datetime.now(TZ).date().isoformat())
    parser.add_argument('--directory', type=Path)
    parser.add_argument('--env-file', type=Path, default=ROOT / '.env')
    args = parser.parse_args()
    directory = args.directory or ROOT / 'output' / 'daily-journal' / day_key(args.day)
    try:
        site = None if args.phase in ('plan', 'validate') else Website(args.env_file)
        result = run(args.phase, args.day, directory, site)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except Exception as exc:
        # Never print provider replies, credentials or exception text from a request.
        message = str(exc) if isinstance(exc, (ValueError, RuntimeError)) else type(exc).__name__
        print(json.dumps({'date': args.day, 'state': 'blocked', 'reason': message}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    sys.exit(main())
