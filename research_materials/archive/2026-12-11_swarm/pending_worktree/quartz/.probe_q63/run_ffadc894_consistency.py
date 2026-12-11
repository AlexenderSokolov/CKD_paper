"""Internal consistency of run ffadc894 records: ordering of bounds, margins, cutoffs."""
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
seen = {}
for r in deg:
    seen[(r['degree'], r['block'], str(r['node']), r['cutoff_rule'])] = r

bad = 0
pairs = 0
for key in sorted(seen):
    r = seen[key]
    for base in ('full_weighted_phi', 'full_weighted_psi', 'full_weighted_mixed',
                 'high_weighted_phi', 'high_weighted_psi', 'high_weighted_mixed',
                 'high_beta_abs'):
        lo = float(r[base + '_lower'])
        hi = float(r[base + '_upper'])
        pairs += 1
        if lo > hi * (1 + 1e-12) + 1e-300:
            bad += 1
            print('  ORDER', key, base, lo, hi)
print(f'lower<=upper: {pairs} pairs, {bad} failures')

# triangle inequality: high_beta_triangle_upper >= high_beta_abs_upper (phi+psi+|mixed|)
bad = 0
for key in sorted(seen):
    r = seen[key]
    tri = float(r['high_beta_triangle_upper'])
    tot = (float(r['high_beta_abs_upper'])
           + abs(float(r['high_weighted_mixed_upper'])))
    if tri + 1e-300 < float(r['high_beta_abs_upper']) * (1 - 1e-12):
        bad += 1
        print('  TRI', key, tri, tot)
print(f'triangle >= beta_abs: {bad} failures')

# full = low + high decomposition sanity
for key in sorted(seen):
    r = seen[key]
    if r['cutoff_rule'] != 'half':
        continue
    pass
print('low_min_lower vs full_min_lower at half cutoff (should coincide or differ slightly):')
for key in sorted(seen):
    if key[3] != 'half':
        continue
    r = seen[key]
    print(f"  N={r['degree']:>3} block={r['block']} node={r['node']:>3} "
          f"low_min={float(r['low_min_lower']):.12e} "
          f"full_min={float(r['full_min_lower']):.12e} "
          f"glob_pos={float(r['global_positive_margin_lower']):.12e}")

print('\nfixed-cutoff records with high_raw_abs_upper == 0:')
for key in sorted(seen):
    r = seen[key]
    if float(r['high_raw_abs_upper']) == 0.0:
        print(f"  N={r['degree']:>3} block={r['block']} node={r['node']:>3} rule={r['cutoff_rule']} "
              f"k0={r['source_cutoff']}")
