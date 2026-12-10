#!/usr/bin/env python3
"""Validate checkpoint05 same-version nonauthor receipts; not a math prover."""
from pathlib import Path
from hashlib import sha256
import json

WORK = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def bound_file(relative, expected):
    path = (WORK / relative).resolve()
    assert path.is_relative_to(WORK.resolve()), relative
    assert path.is_file(), relative
    assert digest(path) == expected, relative
    return path


def receipt_bindings(receipt):
    pairs = {}
    def add(path, value):
        if path in pairs:
            assert pairs[path] == value, path
        pairs[path] = value
    for key in ('verified_author_artifacts', 'verified_dependencies',
                'review_artifacts', 'reviewed_artifacts'):
        for path, value in receipt.get(key, {}).items():
            add(path, value)
    for item in receipt.get('required_artifacts', []):
        add(item['path'], item['sha256'])
    for stem in ('review_body', 'review_note'):
        if stem + '_path' in receipt:
            add(receipt[stem + '_path'], receipt[stem + '_sha256'])
    add(receipt['proof_path'], receipt['proof_sha256'])
    return pairs


def main():
    index = json.loads((HERE / 'CHECKPOINT_05_ACCEPTED_RESULTS.json').read_text())
    ledger = json.loads((WORK / 'outputs/CLOSURE_LEDGER.json').read_text())
    parents = {q['id']: q for q in ledger['questions']}
    assert len(parents) == index['registered_parents'] == 62
    assert sum(q['answers_original_question'] for q in parents.values()) == index['accepted_parents'] == 53
    assert index['new_parent_closures'] == 0 and not index['research_complete']
    checked = {}
    review_count = 0
    packet_ids = set()
    accepted = []
    for packet in index['accepted_packets']:
        assert packet['id'] not in packet_ids
        packet_ids.add(packet['id'])
        acceptance = packet['acceptance']
        ap = bound_file(acceptance['path'], acceptance['sha256'])
        checked[acceptance['path']] = acceptance['sha256']
        obj = json.loads(ap.read_text())
        assert obj['id'] == packet['id']
        assert obj['parent_status'] == 'PARTIAL'
        assert not obj['answers_original_contract'] and not obj['scope_changed']
        authors = set(obj['authors'])
        seen = set()
        roles = set()
        merged = {}
        for ref in obj['review_records']:
            rp = bound_file(ref['path'], ref['sha256'])
            checked[ref['path']] = ref['sha256']
            receipt = json.loads(rp.read_text())
            reviewer = receipt['reviewer']
            assert reviewer not in authors and reviewer not in seen
            seen.add(reviewer)
            roles.add(receipt['role'])
            assert receipt['verdict'] == 'ACCEPT'
            assert not receipt['answers_original_contract'] and not receipt['parent_closed']
            assert set(receipt['authors']) == authors
            assert receipt['proof_path'] in packet['manuscripts']
            assert receipt['proof_sha256'] == obj['reviewed_artifacts'][receipt['proof_path']]
            for qid, qhash in receipt['original_question_sha256'].items():
                assert parents[qid]['question_sha256'] == qhash
                assert parents[qid]['state'] == 'PARTIAL'
            for path, value in receipt_bindings(receipt).items():
                bound_file(path, value)
                assert path not in merged or merged[path] == value
                merged[path] = value
                checked[path] = value
            review_count += 1
        assert len(seen) >= 2 and seen == set(obj['reviewers'])
        assert {'equation_review', 'adversarial_review'} <= roles
        for path, value in obj['reviewed_artifacts'].items():
            bound_file(path, value)
            checked[path] = value
        for path, value in merged.items():
            assert obj['reviewed_artifacts'].get(path) == value, path
        for qid, qhash in obj['covered_questions'].items():
            assert parents[qid]['question_sha256'] == qhash
        accepted.append({'id':packet['id'], 'reviewers':sorted(seen), 'status':'SAME_VERSION_DUAL_NONAUTHOR_ACCEPTED'})
    result = {
        'status':'CHECKPOINT05_EVIDENCE_STRUCTURE_PASS',
        'registered_parents':62, 'accepted_parents':53,
        'new_parent_closures':0, 'research_complete':False,
        'accepted_scoped_packets':len(accepted),
        'independent_receipts_checked':review_count,
        'unique_bound_files_checked':len(checked),
        'packets':accepted,
        'notice':'Byte integrity and independent receipt structure only. Mathematical conclusions have precisely the reviewed scopes; finite tests and hashes do not prove infinite theorems.'
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
