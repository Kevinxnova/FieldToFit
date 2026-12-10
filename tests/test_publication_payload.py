import json
import sqlite3

import pytest

from backend.knowledge.content_workspace import collection_write
from backend.knowledge.platform import PlatformError
from backend.knowledge.workspace_transactions import GuardedWrites, collection_snapshot


class BatchDB(sqlite3.Connection):
    def atomic_statements(self, statements):
        with self:
            for sql, params in statements:
                self.execute(sql, params)


def test_publication_reuses_large_unchanged_items_with_revision_guard():
    db = sqlite3.connect(':memory:', factory=BatchDB)
    db.row_factory = sqlite3.Row
    db.execute('CREATE TABLE fieldtofit_content_sets(kind TEXT PRIMARY KEY,published_json TEXT,revision INTEGER,updated_at TEXT)')
    original = {'items': [{'id': 'old', 'body': 'large unchanged item' * 40000},
                          {'id': 'card', 'rank': 1}, {'id': 'removed'}]}
    db.execute('INSERT INTO fieldtofit_content_sets VALUES(?,?,1,?)', ('news', json.dumps(original), 'before'))
    db.commit()
    new = {'items': [{'id': 'new', 'nullable': None, 'flag': False}, original['items'][0],
                     {'id': 'card', 'rank': 2}], 'reviewed_at': '2026-12-10'}
    def prepare():
        guarded = GuardedWrites(db)
        snap = collection_snapshot(guarded, 'news')
        guarded.execute(*collection_write('news', json.loads(snap['published_json']), new))
        assert len(json.dumps([guarded.reads, guarded.writes])) < 2500
        return guarded
    stale = prepare()
    fresh = prepare()
    fresh.commit()
    with pytest.raises(PlatformError, match='重新读取'):
        stale.commit()
    row = collection_snapshot(db, 'news')
    assert row['revision'] == 2 and json.loads(row['published_json']) == new
    missing = GuardedWrites(db)
    assert collection_snapshot(missing, 'watch') is None
    missing.execute("UPDATE fieldtofit_content_sets SET updated_at='wrong' WHERE kind='watch'")
    db.execute("INSERT INTO fieldtofit_content_sets VALUES('watch','{}',1,'concurrent')")
    db.commit()
    with pytest.raises(PlatformError):
        missing.commit()
    assert db.execute("SELECT updated_at FROM fieldtofit_content_sets WHERE kind='watch'").fetchone()[0] == 'concurrent'
