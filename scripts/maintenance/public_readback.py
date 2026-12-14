"""Anonymous verification of the public website. No editor credentials or write tools."""
import hashlib
import json
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
import requests

BASE = 'https://fieldtofit.top'
CURATED = '/api/mcp/curated'


class PublicReader:
    def __init__(self):
        self.session = requests.Session()
        self.session.trust_env = False

    def fetch(self, path, message=None):
        parsed = urlsplit(path)
        if (not path.startswith('/') or path.startswith('//') or parsed.netloc or parsed.scheme
                or '\\' in path or parsed.fragment or path.startswith('/api/v1/admin')
                or (message is not None and path != CURATED)):
            raise ValueError('Expected a public FieldToFit path')
        try:
            response = self.session.request('GET' if message is None else 'POST', BASE + path,
                json=message, headers={'Accept': 'application/json, text/event-stream'} if message else {},
                allow_redirects=False, timeout=90)
        except requests.RequestException:
            raise RuntimeError('Public read failed') from None
        if response.status_code != 200:
            raise RuntimeError(f'Public read returned HTTP {response.status_code}')
        return response.content

    def page(self, path, lang):
        doc = BeautifulSoup(self.fetch(path).decode('utf-8'), 'html.parser')
        canonical = doc.find_all('link', rel='canonical')
        if (not doc.html or doc.html.get('lang') != ('en' if lang == 'en' else 'zh-CN')
                or len(canonical) != 1 or canonical[0].get('href') != BASE + path
                or not doc.main or not doc.main.h1):
            raise ValueError('Public HTML language, canonical URL or content mismatch')
        return doc

    def tool(self, name, **args):
        if name not in ('curated_news', 'curated_watch', 'curated_maps', 'curated_daily'):
            raise ValueError('Expected a curated read tool')
        message = {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
                   'params': {'name': name, 'arguments': args}}
        rpc = json.loads(self.fetch(CURATED, message))
        result = rpc.get('result', {})
        if (rpc.get('jsonrpc') != '2.0' or rpc.get('id') != 1 or 'error' in rpc
                or result.get('isError') is not False or 'structuredContent' not in result
                or len(result.get('content', [])) != 1 or result['content'][0].get('type') != 'text'
                or json.loads(result['content'][0]['text']) != result['structuredContent']):
            raise ValueError('MCP response missing, inconsistent or unsuccessful')
        return result['structuredContent']

    def collection(self, kind, lang, revision, **query):
        """Compare each ordered MCP fragment with the complete HTTP representation."""
        from urllib.parse import urlencode
        if kind not in ('news', 'watch', 'maps'):
            raise ValueError('Unexpected collection')
        args = {**query, 'lang': lang, 'revision': revision}
        live = json.loads(self.fetch('/api/v1/platform/' + kind + '?' + urlencode(args)))
        if live.get('revision') != revision or len(live.get('items', [])) != 1:
            raise ValueError('Wrong public revision or item count')
        serialized = json.dumps(live, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
        fingerprint = hashlib.sha256(serialized.encode()).hexdigest()
        offset, cursor = 0, ''
        name = 'curated_' + kind
        while True:
            part = self.tool(name, **args, response_mode='chunk', max_characters=6000, response_cursor=cursor)
            text = part.get('text')
            if (part.get('source_tool') != name or part.get('response_mode') != 'chunk'
                    or part.get('content_hash') != fingerprint or part.get('offset') != offset
                    or part.get('total_characters') != len(serialized) or not isinstance(text, str)
                    or not text or len(text) > 6000 or not serialized.startswith(text, offset)):
                raise ValueError('MCP fragment differs from HTTP data')
            offset += len(text)
            if offset == len(serialized):
                if part.get('has_more') is not False or part.get('next_cursor') is not None:
                    raise ValueError('MCP returned extra fragments')
                return live['items'][0]
            cursor = part.get('next_cursor')
            if part.get('has_more') is not True or not isinstance(cursor, str) or not cursor:
                raise ValueError('Incomplete MCP response')
