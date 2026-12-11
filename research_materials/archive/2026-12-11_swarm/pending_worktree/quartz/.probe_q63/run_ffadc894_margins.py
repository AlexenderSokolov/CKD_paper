"""Sign check on positive margins across all 80 records of run ffadc894."""
import json

LOG = 'E:/openresearch/run-logs/ffadc894-df50-49d0-b292-30ac6492ac7f.log'
_recs = []
for line in open(LOG, encoding='utf-8', errors='replace'):
    s = line.strip()
    if s.startswith('::orx::'):
        s = s[7:].strip()
    if s.startswith('{') and '"degree"' in s:
        try:
            _recs.append(json.loads(s))
        except Exception:
            pass
seen = {}
for r in _recs:
    if 'degree' in r:
        seen[(r['degree'], r['block'], str(r['node']), r['cutoff_rule'])] = r

print('records whose *global* positive margin lower bound is negative:')
neg = 0
for key in sorted(seen):
    r = seen[key]
    g = float(r['global_positive_margin_lower'])
    if g < 0:
        neg += 1
        print(f"  N={r['degree']:>3} block={r['block']} node={r['node']:>3} "
              f"rule={r['cutoff_rule']:>5} k0={r['source_cutoff']:>2} "
              f"global={g:+.6e} local={float(r['local_positive_margin_lower']):.6e}")
print(f'  total {neg} of {len(seen)}')

print('\nrecords whose *local* positive margin lower bound is negative:')
neg = 0
for key in sorted(seen):
    r = seen[key]
    l = float(r['local_positive_margin_lower'])
    if l < 0:
        neg += 1
        print(f"  N={r['degree']:>3} block={r['block']} node={r['node']:>3} "
              f"rule={r['cutoff_rule']:>5} k0={r['source_cutoff']:>2} local={l:+.6e}")
print(f'  total {neg} of {len(seen)}')

print('\nper degree+rule: min global margin')
for N in sorted({k[0] for k in seen}):
    for rule in ('fixed', 'half'):
        vals = [(float(seen[k]['global_positive_margin_lower']), k)
                for k in seen if k[0] == N and k[3] == rule]
        v, k = min(vals)
        print(f'  N={N:>3} {rule:>5}: min global {v:+.6e} at block={k[1]} node={k[2]}')
