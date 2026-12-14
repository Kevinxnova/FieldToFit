"""Only content-addressed scripts and styles from the Vite build are immutable."""
from functools import lru_cache
import json
from pathlib import Path
import re


CHUNK_NAME = re.compile(r'[\w-]+-[\w-]{8}\.(?:js|css)', re.ASCII)


@lru_cache(maxsize=2)
def _built_chunks(manifest: Path, modified_ns: int) -> frozenset[str]:
    # Stylesheets are listed as dependencies of their parent JS chunk.
    entries = json.loads(manifest.read_text(encoding='utf-8'))
    return frozenset(path.removeprefix('assets/') for entry in entries.values()
                     for path in (entry.get('file'), *entry.get('css', ()))
                     if isinstance(path, str) and path.startswith('assets/')
                     and CHUNK_NAME.fullmatch(path.removeprefix('assets/')))


def built_chunks(dist: Path) -> frozenset[str]:
    manifest = dist / '.vite' / 'manifest.json'
    return _built_chunks(manifest, manifest.stat().st_mtime_ns)


def immutable_chunk(dist: Path, filename: str) -> bool:
    if not CHUNK_NAME.fullmatch(filename):
        return False
    try:
        return filename in built_chunks(dist)
    except (OSError, ValueError, AttributeError, TypeError):
        # Older or incomplete deployments keep Flask's normal revalidation.
        return False
