"""Scan run ffadc894 records: structure, and high-band magnitudes vs eq (5) bound."""
import json
import math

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

deg = [r for r in _recs if 'degree' in r]
other = [r for r in _recs if 'degree' not in r]
print('JSON records with degree:', len(deg), ' with only (m,row):', len(other))

seen = {}
for r in deg:
    seen[(r['degree'], r['block'], str(r['node']), r['cutoff_rule'])] = r
print('distinct (degree,block,node,cutoff_rule):', len(seen))

print('\ncutoffs used per degree and rule:')
for rule in ('fixed', 'half'):
    row = []
    for N in sorted({k[0] for k in seen}):
        cs = sorted({int(seen[k]['source_cutoff']) for k in seen
                     if k[0] == N and k[3] == rule})
        row.append(f'N={N}:{cs}')
    print(' ', rule, ' '.join(row))

print('\neq (5) bound vs run-reported high-band magnitudes')
print('  note: high_beta_abs_upper is the band-averaged absolute sum; the bound is')
print('        4 sqrt2 D^1.5 e^{-k(k+1)/(2D)} times an *unweighted* L2 norm, so the')
print('        comparison below is only a crude consistency check on the exponent.')
viol = zero = n = 0
worst = None
for key in sorted(seen):
    r = seen[key]
    N = r['degree']
    D = N + 1
    k0 = int(r['source_cutoff'])
    raw = float(r['high_raw_abs_upper'])
    if raw <= 0:
        zero += 1
        continue
    beta = float(r['high_beta_abs_upper'])
    tri = float(r['high_beta_triangle_upper'])
    ratio = beta / raw
    bound = 4 * math.sqrt(2) * D ** 1.5 * math.exp(-k0 * (k0 + 1) / (2.0 * D))
    n += 1
    if tri > bound * (1 + 1e-9):
        viol += 1
    if worst is None or tri / bound > worst[0]:
        worst = (tri / bound, N, key[1], key[2], key[3], k0, tri, bound)
print(f'  raw>0 records {n}, raw==0 records {zero}, triangle_upper > bound: {viol}')
print('  worst triangle/raw/bound: ratio/bound %.6f  N=%d block=%s node=%s rule=%s k0=%d '
      'tri=%.4e bound=%.4e' % worst)

print('\nper-degree max of high_weighted_phi_upper at half cutoff (should decay):')
for N in sorted({k[0] for k in seen}):
    vals = [float(seen[k]['high_weighted_phi_upper']) for k in seen
            if k[0] == N and k[3] == 'half']
    print(f'  N={N:>3} max {max(vals):.4e}  (k0='
          f'{sorted({int(seen[k]["source_cutoff"]) for k in seen if k[0]==N and k[3]=="half"})})')
