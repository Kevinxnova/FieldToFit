"""Public HTTP and MCP requests to a Flask test client, with no credential injection."""
from scripts.maintenance.public_readback import BASE, CURATED, PublicReader


class LocalReader(PublicReader):
    def __init__(self, client):
        self.client = client
        self.calls = []

    def fetch(self, path, message=None):
        self.calls.append((path, message))
        assert not path.startswith('/api/v1/admin/')
        if message is None:
            response = self.client.get(path, base_url=BASE)
        else:
            assert path == CURATED and message['method'] == 'tools/call'
            response = self.client.post(path, base_url=BASE, json=message,
                                        headers={'Accept': 'application/json, text/event-stream'})
        if response.status_code != 200:
            raise RuntimeError(f'Public read returned HTTP {response.status_code}')
        return response.data
