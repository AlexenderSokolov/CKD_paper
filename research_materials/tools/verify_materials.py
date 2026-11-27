#!/usr/bin/env python3
"""Verify source coverage, exact deduplication, original packages and reading links."""
from pathlib import Path, PurePosixPath
from urllib.parse import unquote
from collections import defaultdict
import csv, hashlib, json, re, zipfile
ROOT=Path(__file__).resolve().parents[1]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def safe_path(relative):
    path=PurePosixPath(relative)
    require(bool(relative) and not path.is_absolute() and '..' not in path.parts
            and str(path)==relative, f'Unsafe or noncanonical path: {relative}')
    return path

def archive_path(relative):
    path=ROOT.joinpath(*safe_path(relative).parts)
    require(path.resolve().is_relative_to(ROOT.resolve()), f'Path leaves archive: {relative}')
    return path

def git_blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

def branch_tree(rows, modes):
    """Rebuild the frozen Git tree from verified file bytes, paths and modes."""
    nodes={}
    for row in rows:
        parts=safe_path(row['source_path']).parts
        node=nodes
        for part in parts[:-1]:
            node=node.setdefault(part,{})
            require(isinstance(node,dict), f'File/directory path conflict: {row["source_path"]}')
        require(parts[-1] not in node, f'File/directory path conflict: {row["source_path"]}')
        mode=modes[row['source_path']]
        require(mode in {'100644','100755','120000'}, f'Unsupported blob mode: {mode}')
        node[parts[-1]]=(mode,row['git_blob_sha'])
    def tree(node):
        entries=[]
        for name,value in node.items():
            mode,sha=('40000',tree(value)) if isinstance(value,dict) else value
            name=name.encode('utf-8')
            key=name+(b'/' if mode=='40000' else b'')
            entries.append((key,mode.encode()+b' '+name+b'\0'+bytes.fromhex(sha)))
        data=b''.join(value for _,value in sorted(entries))
        return hashlib.sha1(b'tree '+str(len(data)).encode()+b'\0'+data).hexdigest()
    return tree(nodes)

def check_archive(m):
    """Verify source bytes and coverage independently of unfinished reading pages."""
    source_ids=[source['source_id'] for source in m['sources']]
    require(len(source_ids)==len(set(source_ids)), 'Duplicate source declarations')
    declared=set(source_ids)
    hashes={};paths=set();by_source=defaultdict(list);by_hash=defaultdict(list);source_paths=set()
    for row in m['unique_files']:
        p=archive_path(row['canonical_path']);data=p.read_bytes();h=hashlib.sha256(data).hexdigest()
        require(h==row['sha256'],f'Content changed: {p}')
        require(len(data)==row['size'],f'Size mismatch: {p}')
        require(git_blob(data)==row['git_blob_sha'],f'Git blob mismatch: {p}')
        require(h not in hashes,f'Duplicate canonical bytes: {p}')
        require(row['canonical_path'] not in paths,f'Duplicate canonical path: {p}')
        hashes[h]=row;paths.add(row['canonical_path'])
    for row in m['files']:
        source=row['source_id'];key=(source,row['source_path'])
        require(source in declared,f'Undeclared source: {source}')
        safe_path(row['source_path'])
        require(key not in source_paths,f'Duplicate source path: {key}')
        source_paths.add(key)
        require(row['sha256'] in hashes,f'Missing canonical content: {key}')
        canonical=hashes[row['sha256']]
        for field in ('canonical_path','git_blob_sha','size'):
            require(row[field]==canonical[field],f'Source {field} mismatch: {key}')
        by_source[source].append(row);by_hash[row['sha256']].append(row)
    require(set(by_source)==declared,'Declared source has no file records')
    for h,canonical in hashes.items():
        rows=by_hash[h]
        require(bool(rows),f'Canonical content has no source records: {canonical["canonical_path"]}')
        require(canonical['occurrences']==len(rows),f'Occurrence count mismatch: {canonical["canonical_path"]}')
        require(canonical['rounds']==sorted({row['round'] for row in rows if row['round']}),
                f'Round metadata mismatch: {canonical["canonical_path"]}')
    with (ROOT/'provenance/source_manifest.csv').open(newline='') as f:
        csv_rows=list(csv.DictReader(f))
    require(csv_rows==[{key:str(value) for key,value in row.items()} for row in m['files']],
            'CSV and JSON source mappings differ')
    packages=[]
    for source in m['sources']:
        if source['kind']!='original_package':continue
        rows={r['source_path']:r for r in by_source[source['source_id']]}
        p=archive_path(source['package_path']);data=p.read_bytes()
        require(hashlib.sha256(data).hexdigest()==source['package_sha256'],f'Package SHA-256 mismatch: {p}')
        require(git_blob(data)==source['package_git_blob_sha'],f'Package Git blob mismatch: {p}')
        with zipfile.ZipFile(p) as z:
            entries=[e for e in z.infolist() if not e.is_dir()]
            require(len(entries)==len({e.filename for e in entries}),f'Duplicate ZIP member paths: {p}')
            require({e.filename for e in entries}==set(rows),f'Package member coverage: {source["source_id"]}')
            for e in entries:
                require(hashlib.sha256(z.read(e)).hexdigest()==rows[e.filename]['sha256'],
                        f'Package member changed: {e.filename}')
        packages.append({'source':source['source_id'],'files':len(rows)})
    container_rows=by_source['package-containers']
    require(len(container_rows)==len(packages) and
            {row['canonical_path'] for row in container_rows}==
            {source['package_path'] for source in m['sources'] if source['kind']=='original_package'},
            'Original package container coverage mismatch')
    branch_sources=[source for source in m['sources'] if source['kind']=='branch_snapshot']
    heads=json.loads((ROOT/'provenance/branch_heads.json').read_text())
    heads_by_branch={head['branch']:head for head in heads}
    require(len(heads)==len(heads_by_branch),'Duplicate frozen branch heads')
    require(len(branch_sources)==len(heads) and
            {source['branch'] for source in branch_sources}==set(heads_by_branch),
            'Frozen branch coverage mismatch')
    for source in branch_sources:
        rows=by_source[source['source_id']];modes=source['file_modes']
        require({row['source_path'] for row in rows}==set(modes),
                f'Frozen branch file coverage mismatch: {source["branch"]}')
        for field in ('commit','tree','date'):
            require(source[field]==heads_by_branch[source['branch']][field],
                    f'Frozen branch {field} mismatch: {source["branch"]}')
        require(branch_tree(rows,modes)==source['tree'],f'Frozen Git tree mismatch: {source["branch"]}')
    summary=json.loads((ROOT/'provenance/inventory_summary.json').read_text())
    counts={'branches':len(branch_sources),
            'branch_file_occurrences':sum(len(by_source[source['source_id']]) for source in branch_sources),
            'branch_unique_blobs':len({row['git_blob_sha'] for source in branch_sources for row in by_source[source['source_id']]}),
            'package_member_occurrences':sum(package['files'] for package in packages),
            'bundle_files':len(by_source['full-theory-bundle']),
            'all_source_occurrences':len(m['files']),
            'unique_source_files':len(hashes),
            'duplicate_occurrences_merged':len(m['files'])-len(hashes),
            'source_bytes_before':sum(row['size'] for row in m['files']),
            'source_bytes_after':sum(row['size'] for row in m['unique_files'])}
    for field,value in counts.items():
        require(summary[field]==value,f'Inventory summary mismatch: {field}')
    expected_packages=[{'source_id':source['source_id'],'round':source['round'],
                        'files':len(by_source[source['source_id']]),'package_path':source['package_path']}
                       for source in m['sources'] if source['kind']=='original_package']
    require(summary['original_packages']==expected_packages,'Inventory package summary mismatch')
    return {'unique_source_files':len(hashes),'source_occurrences':len(m['files']),
            'duplicate_occurrences_merged':len(m['files'])-len(hashes),
            'sources_checked':len(declared),'branch_trees_checked':len(branch_sources),'packages':packages}

def check():
    m=json.loads((ROOT/'provenance/source_manifest.json').read_text())
    result=check_archive(m)
    errors=[];docs=[]
    for p in ROOT.rglob('*.md'):
        if 'archive' in p.relative_to(ROOT).parts:continue
        docs.append(p)
        text=p.read_text()
        if re.search(r'\{\{[A-Z][A-Z0-9_]+\}\}',text):errors.append(f'Placeholder in {p}')
        if text.count('<details>')!=text.count('</details>'):errors.append(f'Details mismatch in {p}')
        for target in re.findall(r'\]\(([^)]+)\)',text):
            if target.startswith(('http:','https:','#','mailto:')):continue
            target=unquote(target.split('#')[0])
            if target and not (p.parent/target).exists():errors.append(f'Broken link: {p.relative_to(ROOT)} -> {target}')
    require(not errors,'\n'.join(errors))
    return {**result,'reading_documents_checked':len(docs),'errors':0}
if __name__=='__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
