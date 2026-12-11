"""Inspect the 8 fixed-cutoff N=7 triangle outliers (magnitudes near 1e-113)."""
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

fields = ('high_raw_abs_upper', 'high_beta_abs_upper', 'high_beta_triangle_upper',
          'high_weighted_phi_upper', 'high_weighted_psi_upper', 'high_weighted_mixed_upper')
for key in sorted(seen):
    if key[0] != 7 or key[3] != 'fixed':
        continue
    r = seen[key]
    print(key, 'k0=', r['source_cutoff'])
    for f in fields:
        print('   ', f, '=', r[f])
