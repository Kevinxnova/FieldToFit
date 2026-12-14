"""Stage one preceding build's lazy chunks without replacing a single file."""
import argparse
from pathlib import Path

from backend.api.assets import CHUNK_NAME, built_chunks


def retain(previous: Path, staged: Path) -> list[str]:
    for dist in (previous, staged):
        if not (dist / 'index.html').is_file() or (dist / 'assets').is_symlink():
            raise ValueError(f'Expected a built frontend directory: {dist}')
    if previous.resolve() == staged.resolve():
        raise ValueError('Supply separate previous and staging directories')
    current = built_chunks(staged)
    if not current or not all((staged / 'assets' / name).is_file() for name in current):
        raise ValueError('Staged build is missing one or more chunks')
    try:
        names = built_chunks(previous)
    except FileNotFoundError:
        # v1.24.2 built without a manifest. Limit this compatibility copy to
        # flat public Vite chunk names, never the shell, maps or media.
        names = {p.name for p in (previous / 'assets').iterdir() if CHUNK_NAME.fullmatch(p.name)}
    if not names:
        raise ValueError('No previous chunks found')

    pending = []
    for name in sorted(names):
        source, target = previous / 'assets' / name, staged / 'assets' / name
        if source.is_symlink() or not source.is_file() or target.is_symlink():
            raise ValueError(f'Expected a regular chunk: {name}')
        if not target.exists():
            pending.append(name)
        elif source.read_bytes() != target.read_bytes():
            raise ValueError(f'Conflicting bytes for {name}')
    for name in pending:
        with (staged / 'assets' / name).open('xb') as output:
            output.write((previous / 'assets' / name).read_bytes())
    return pending


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('previous', type=Path)
    parser.add_argument('staged', type=Path)
    args = parser.parse_args()
    print('Retained chunks:', retain(args.previous, args.staged))
