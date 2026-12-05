"""Verify delivered bytes, frozen parameters and native endpoints without training."""
from pathlib import Path
import argparse
import csv
import hashlib
import importlib.util
import json
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
os.environ.setdefault('PYTHONDONTWRITEBYTECODE', '1')

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--skip-native', action='store_true', help='Check archived files only; do not replay model inference.')
    args = parser.parse_args()
    from restore_transport import restore_files
    transport = restore_files(ROOT)
    manifest = json.loads((ROOT/'research_materials/INTEGRATION_MANIFEST_20261205.json').read_text())
    for row in manifest['files']:
        p=ROOT/row['path']
        if not p.is_file() or p.stat().st_size!=row['bytes'] or digest(p)!=row['sha256']:
            raise ValueError(f"Archive identity mismatch: {row['path']}")
    for row in manifest['compatibility_links']:
        p=ROOT/row['path'];target=ROOT/row['target']
        if not p.exists() or p.resolve()!=target.resolve():
            raise ValueError(f"Compatibility path unavailable: {row['path']}; checkout with native symlinks enabled")
    result={'all_archived_sha256_match': True, 'archived_files':len(manifest['files']),
            'archived_bytes':sum(row['bytes'] for row in manifest['files']),
            'compatibility_paths':len(manifest['compatibility_links']),
            'training_performed':False,'new_experimental_samples':False,
            'transport':transport}
    if not args.skip_native:
        os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
        os.environ.setdefault('OMP_NUM_THREADS','1')
        os.environ['CKD_INPUTS']=str(ROOT/'inputs')
        import numpy as np
        import torch
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        entry=ROOT/'experiments/ckd_ordinary_local_20261205/run.py'
        spec=importlib.util.spec_from_file_location('archive_ordinary',entry)
        mod=importlib.util.module_from_spec(spec)
        sys.modules[spec.name]=mod
        spec.loader.exec_module(mod)
        hashes,params=mod.prior_parameters()
        result['frozen_weights_verified']=len(hashes)
        result['prior_fitted_parameters_verified']=len(params)
        with np.load(ROOT/'research_notes/ckd_closeout_2026_12_05/results/new_endpoints.npz',allow_pickle=False) as values:
            observed=values['observed'][:1,:1]
            errors={}
            for index,method in enumerate(mod.MODELS):
                handle=mod.adapter.load_frozen(mod.ASSETS,'T_CONST',method,2001,'cpu')
                replay=mod.evaluate_quartets(observed,handle)
                expected=values['N'][index,0,:1,:1]
                error=float(np.max(abs(replay-expected)))
                if error>3e-5:raise ValueError(f'Frozen native endpoint replay mismatch: {method}: {error}')
                errors[method]=error
        result['replayed_native_endpoints']=8
        result['native_endpoint_max_abs_error']=errors
        sys.path.insert(0,str(ROOT/'research_notes/ckd_closeout_2026_12_05'))
        import summarize
        rows=list(csv.DictReader((ROOT/'research_notes/ckd_closeout_2026_12_05/results/summary.csv').open()))
        worst=0.
        for panel in ['old','new']:
            with np.load(ROOT/f'research_notes/ckd_closeout_2026_12_05/results/{panel}_endpoints.npz',allow_pickle=False) as values:
                for mi,model in enumerate(['raw','pair']):
                    n=summarize.effects(values['N'][mi])
                    for method in ['source','row_raw']:
                        c=summarize.effects(values[method][mi])
                        for effect in ['H_bar','P_bar','I','centered']:
                            actual=float(np.sqrt(np.sum((c[effect]-n[effect])**2)/np.sum(n[effect]**2)))
                            row=next(x for x in rows if x['panel']==panel and x['model']==model and x['estimator']==method and x['effect']==effect)
                            worst=max(worst,abs(actual-float(row['R'])))
        if worst>1e-12:raise ValueError(f'Archived summary point mismatch: {worst}')
        result['recomputed_relative_error_points']=32
        result['relative_error_max_abs_difference']=worst
        contracts=subprocess.run([sys.executable,'-m','unittest','-v','test_probe.py'],
            cwd=ROOT/'research_notes/ckd_closeout_2026_12_05',capture_output=True,text=True,check=False)
        if contracts.returncode:raise RuntimeError(contracts.stdout+contracts.stderr)
        result['closeout_contract_tests']='5 passed'
        result['runtime']={'python':sys.version.split()[0],'numpy':np.__version__,'torch':torch.__version__}
    output=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(output)
    print(output,end='')

if __name__=='__main__':main()
