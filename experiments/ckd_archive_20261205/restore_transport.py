"""Reconstruct unchanged large scientific originals from ordered Git transport parts."""
from pathlib import Path
import argparse
import hashlib
import json
import os

ROOT=Path(__file__).resolve().parents[2]
MANIFEST='research_materials/transport/2026-12-05/TRANSPORT_MANIFEST.json'

def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def restore_files(root=ROOT, output_root=None):
    root=Path(root).resolve()
    target=Path(output_root).resolve() if output_root else root
    manifest=json.loads((root/MANIFEST).read_text())
    restored=0
    for row in manifest['files']:
        out=target/row['path']
        if not out.resolve().is_relative_to(target):raise ValueError('Invalid archive path')
        if out.exists():
            if out.stat().st_size!=row['bytes'] or digest(out)!=row['sha256']:
                raise ValueError(f"Existing original differs: {row['path']}")
        for part in row['parts']:
            p=root/part['path']
            if not p.is_file() or p.stat().st_size!=part['bytes'] or digest(p)!=part['sha256']:
                raise ValueError(f"Transport part mismatch: {part['path']}")
        if out.exists():continue
        out.parent.mkdir(parents=True,exist_ok=True)
        temp=out.with_name(out.name+'.restore-tmp')
        if temp.exists():raise FileExistsError(f'Remove or inspect previous temporary file: {temp}')
        state=hashlib.sha256();size=0
        try:
            with temp.open('xb') as destination:
                for part in row['parts']:
                    with (root/part['path']).open('rb') as source:
                        while data:=source.read(1024*1024):
                            destination.write(data);state.update(data);size+=len(data)
            if size!=row['bytes'] or state.hexdigest()!=row['sha256']:
                raise ValueError(f"Restored original mismatch: {row['path']}")
            os.replace(temp,out)
            restored+=1
        except BaseException:
            temp.unlink(missing_ok=True)
            raise
    return {'scientific_originals':len(manifest['files']),
            'transport_parts':sum(len(row['parts']) for row in manifest['files']),
            'restored_now':restored,'all_part_and_original_hashes_match':True}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root',type=Path)
    args=parser.parse_args()
    print(json.dumps(restore_files(output_root=args.output_root),indent=2))

if __name__=='__main__':main()
