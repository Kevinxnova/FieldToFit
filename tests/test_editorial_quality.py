"""Publicly reviewed history only. No external sites, credentials, or generated approval."""
from copy import deepcopy

import pytest

from backend.knowledge import content_workspace as ws, locale, source_reading
from backend.knowledge.platform import PlatformError


@pytest.fixture(scope='module')
def articles():
    return {r['id']: r for r in ws.seeds()['news']['items'] if r['state'] == 'published'}


@pytest.mark.parametrize('ident,field,known,incorrect', [
    ('D-325', 'title', '20%', '30%'),
    ('D-343', 'title', '7.50', '75.00'),
    ('D-326', 'title', '0.167.0', '0.176.0'),
    ('D-326', 'summary', '2026-11-06', '2026-06-11'),
])
def test_reviewed_facts_and_english_changes(articles, ident, field, known, incorrect):
    item = articles[ident]
    source = item[field]
    approved = locale.require_review('news', item)
    assert known in source and known in approved[source]
    change = {'source_hash': locale.source_hash('news', item), 'fields': {source: approved[source]}}
    ws.reviewed_english('news', item, change)
    change['fields'][source] = approved[source].replace(known, incorrect)
    with pytest.raises(PlatformError) as caught:
        ws.reviewed_english('news', item, change)
    assert caught.value.code == 'english_fact_mismatch'


def test_release_claim_must_keep_the_reviewed_source_and_locator(articles):
    article = deepcopy(articles['D-326'])
    block = source_reading.metadata(article)['blocks'][0]
    source = next(s for s in article['sources'] if s['id'] == block['source_id'])
    assert source['url'] == 'https://github.com/openai/codex/releases/tag/rust-v0.167.0'
    assert block['locator'] == 'Bug fixes' and 'Saved chats stay visible' in block['quote']
    # A different existing source is syntactically valid, but invalidates the prior review.
    article['source_reading']['blocks'][0]['source_id'] = 'changelog'
    with pytest.raises(PlatformError) as caught:
        locale.require_review('news', article)
    assert caught.value.code == 'english_review_required'
    article['source_reading']['blocks'][0]['source_id'] = 'missing'
    with pytest.raises(ValueError):
        source_reading.metadata(article)


def test_date_next_to_chinese_and_version_numbers_are_distinct():
    assert locale.protected_facts('于2026-11-06发布版本0.167.0') == ['2026-11-06', '0.167.0']
    with pytest.raises(PlatformError, match='Preserve'):
        locale.reviewed_note('于2026-11-06发布版本0.167.0', {
            'english_confirmed': True, 'public_note_en': 'Version 0.167.0 released on 2026-06-11',
        })
