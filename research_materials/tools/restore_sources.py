#!/usr/bin/env python3
"""Restore one frozen source directory from the deduplicated archive."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json

ROOT = Path(__file__).resolve().parents[1]

def safe_join(root, relative):
    rel = PurePosixPath(relative)
    if rel.is_absolute() or '..' in rel.parts:
        raise ValueError(f'Unsafe source path: {relative}')
    p = root.joinpath(*rel.parts)
    if not p.resolve().is_relative_to(root.resolve()):
        raise ValueError(f'Path leaves destination: {relative}')
    return p

def restore(source_id, destination):
    manifest = json.loads((ROOT/'provenance/source_manifest.json').read_text())
    files = [r for r in manifest['files'] if r['source_id'] == source_id]
    if not files:
        choices = sorted({r['source_id'] for r in manifest['files']})
        raise ValueError('Unknown source. Choose: '+', '.join(choices))
    destination = destination.resolve()
    if destination.is_relative_to(ROOT):
        raise ValueError('Choose a restoration directory outside research_materials.')
    # Validate every source and existing destination before writing any file.
    pending = []
    for row in files:
        src = safe_join(ROOT, row['canonical_path'])
        data = src.read_bytes()
        if hashlib.sha256(data).hexdigest() != row['sha256']:
            raise ValueError(f'Checksum mismatch: {src}')
        dest = safe_join(destination, row['source_path'])
        if dest.exists() and dest.read_bytes() != data:
            raise ValueError(f'Destination contains a different file: {dest}')
        pending.append((dest, data))
    for dest, data in pending:
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            dest.write_bytes(data)
    return {'source_id': source_id, 'restored_files': len(files), 'destination': str(destination)}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_id', help='For example package-round-03 or full-theory-bundle')
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    print(json.dumps(restore(args.source_id, args.destination), ensure_ascii=False, indent=2))
