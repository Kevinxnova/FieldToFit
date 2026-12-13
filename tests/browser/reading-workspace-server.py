"""Run the built app with public seeds and a linked research pair on temporary SQLite."""
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path[:0] = [str(Path.cwd()), str(Path.cwd() / 'tests')]
port = 18169
origin = f'http://127.0.0.1:{port}'
with TemporaryDirectory(prefix='fieldtofit-reading-') as folder:
    os.environ.update(PYTHON_DOTENV_DISABLED='1', FIELDTOFIT_DATA_DIR=folder,
                      ADMIN_PASSWORD='test-admin-password', FIELDTOFIT_READ_TOKEN='',
                      TURSO_DATABASE_URL='', TURSO_AUTH_TOKEN='', FIELDTOFIT_ANALYTICS_ENABLED='0',
                      ALLOWED_ORIGINS=origin, FRONTEND_URL=origin)
    import backend.db as database
    import backend.config as config
    database.TURSO_URL = database.TURSO_TOKEN = ''
    config.DATA_DIR = database.DATA_DIR = Path(folder)
    config.DB_PATH = Path(folder) / 'fixture.db'
    from backend.api.main import app
    from test_content_workspace import call, make, migrate, publish, valid

    database.init_db()
    client = app.test_client()
    migrate(client)
    previous = ''
    for index in (1, 2):
        ident, _ = make(client, 'news')
        valid(client, 'news', ident)
        endpoint = f'/content/news/{ident}'
        draft = call(client, endpoint, method='get').json
        item = draft['draft']
        item.update(organization='OpenAI', title=f'Isolated study {index}', source_published_at=f'2025-02-0{index}')
        item['ai_science'] = dict(field='math', question=f'Question {index} in an isolated test',
                                  contribution='Reviewers checked the proof', method='Symbolic method',
                                  verification='Checked by recursion', limits='Special conditions',
                                  status='Preprint', source_id=item['sources'][0]['id'],
                                  locator=f'Equation {index}', previous_id=previous)
        assert call(client, endpoint, draft, 'patch').status_code == 200
        publish(client, 'news', ident)
        previous = ident
    app.run(host='127.0.0.1', port=port, use_reloader=False)
