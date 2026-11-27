#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parent
obj=json.loads((root/'MANIFEST_SHA256.json').read_text(encoding='utf8'))
errors=[]
for row in obj['files']:
    p=root/row['path']
    if not p.is_file():errors.append('missing '+row['path']);continue
    actual=hashlib.sha256(p.read_bytes()).hexdigest()
    if actual!=row['sha256']:errors.append('hash mismatch '+row['path'])
print('Checked',len(obj['files']),'files. Errors:',len(errors))
for line in errors[:50]: print('ERROR:',line)
sys.exit(1 if errors else 0)
