"""Run E0 / M3 locally with one numerical thread. See --help for independent entry points."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS',
            'BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key] = '1'
import argparse
import csv
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy
import sympy
from threadpoolctl import threadpool_info
from m3_core import (MatrixLayers, TokenHeads, depths, fp_defect, lag_pairs, maxabs,
                     prompts, reference_weights, triangular)
from m3_e0 import run_e0
from m3_precision import decimal_layers, exact_gap


def csv_out(path, rows):
    if not rows:
        return
    with path.open('w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def js(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False), encoding='utf-8')


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_hashes():
    files = ('m3.py','m3_core.py','m3_e0.py','m3_precision.py')
    return {name:hash_file(Path(__file__).with_name(name)) for name in files}


def e0(out):
    out.mkdir(parents=True, exist_ok=True)
    checks, rows = run_e0()
    js(out/'e0_checks.json',checks)
    csv_out(out/'a5_integer_certificate.csv',rows)


def run_prompt(name, x, g, generation, out):
    logfile, fixed_rows, summaries, precision, fp_checks = [], [], [], [], []
    archive = dict(x=x, p=lag_pairs(x), y=x[2:], metric=g, **generation)
    hash_data = hashlib.sha256(x.tobytes()+g.tobytes()).hexdigest()
    for t in (4,8,16,32,64):
        p, y = archive['p'][:t], archive['y'][:t]
        visible = x[:t+1]
        keep = depths(t)
        archive[f'depths_{t}'] = np.array(keep)
        for mode in ('source','row_source'):
            row = mode == 'row_source'
            a,z,h = reference_weights(p,g,mode)
            raw,_,_ = reference_weights(p,g,'row_raw' if row else 'raw')
            fixed = triangular(a,y)
            rhs = np.tril(a,-1) @ y
            back = np.linalg.norm(a@fixed-rhs)
            denominator = np.linalg.norm(a,2)*np.linalg.norm(fixed)+np.linalg.norm(rhs)
            rootk = np.sqrt(h.diagonal())
            unit = h / (rootk[:,None]*rootk[None,:])
            archive[f'fixed_{mode}_{t}'] = fixed
            fixed_rows.append(dict(prompt=name,T=t,method=mode,condition=float(np.linalg.cond(a)),
                diagonal_min=float(np.min(a.diagonal())),diagonal_max=float(np.max(a.diagonal())),
                fixed_backward_abs=back,fixed_backward_relative=back/denominator if denominator else None,
                row_vs_source_fixed=maxabs(fixed-triangular(reference_weights(p,g,'source')[0],y)),
                similarity_fixed=maxabs(fixed-rootk[:,None]*triangular(unit,y/rootk[:,None]))))
            for eta in (.25,1.):
                tag = f'{mode}_{t}_{eta:g}'
                matrix = MatrixLayers(a,y,eta)
                heads = TokenHeads(visible,g,eta,row)
                heads32 = TokenHeads(visible,g,eta,row,dtype=np.float32)
                conjugate = MatrixLayers(unit,y/rootk[:,None],eta) if not row else None
                raw_control = (MatrixLayers(raw,y,eta if row else eta/np.e)
                               if name.startswith('S2') or row else None)
                # Negative controls are confined to short independent runs.
                wrong = None
                if t == 8 and not row:
                    wrong = (MatrixLayers(raw,y,eta) if name.startswith('S2')
                             else MatrixLayers(unit,y,eta))
                dropped = TokenHeads(visible,g,eta,True,drop_bos=True) if t==8 and row else None
                lifted = TokenHeads(visible,g,eta,row,lifted=True) if t==8 else None
                archive[f'zpos_{tag}'], archive[f'zneg_{tag}'] = heads.zplus, heads.zminus
                if dropped:
                    archive[f'zpos_dropped_{tag}'] = dropped.zplus
                saved, raw_values, wrong_values = [], [], []
                all_fp = []
                peak = first64 = first32 = None
                maxscaled = 0.
                hp_needed = False
                for ell in range(4*t+1):
                    if ell:
                        pm,nm = matrix.step()
                        ph,nh = heads.step()
                        heads32.step()
                        for control in (conjugate,raw_control,wrong,dropped,lifted):
                            if control:
                                control.step()
                        posgap, neggap = maxabs(pm-ph), maxabs(nm-nh)
                        head_scaled = max(fp_defect(ph,pm),fp_defect(nh,nm))
                    else:
                        posgap = neggap = head_scaled = 0.
                    local = fp_defect(heads.v, matrix.v)
                    z_gap = maxabs(heads.zplus-heads.zminus)
                    z_refgap = max(maxabs(heads.zplus-z),maxabs(heads.zminus-z))
                    cong = (fp_defect(rootk[:,None]*conjugate.v, matrix.v)
                            if conjugate is not None else None)
                    const = (fp_defect(raw_control.v,matrix.v) if name.startswith('S2') else None)
                    lift = fp_defect(lifted.v[:,:y.shape[1]],heads.v) if lifted else None
                    checks = [local,head_scaled, z_refgap/(1+maxabs(z))]
                    checks.extend(v for v in (cong,const,lift) if v is not None)
                    maxscaled = max(maxscaled,*checks)
                    if max(checks)>1e-10:
                        hp_needed = True
                        if first64 is None:
                            first64 = ell
                    gap32 = fp_defect(heads32.v,matrix.v)
                    if gap32>2e-5 and first32 is None:
                        first32 = ell
                    numerical_peak = max(maxabs(heads.v),maxabs(matrix.v))
                    peak = numerical_peak if peak is None else max(peak,numerical_peak)
                    all_fp.append((matrix.v.copy(),heads.v.copy(),heads32.v.copy()))
                    logfile.append(dict(prompt=name,T=t,method=mode,eta=eta,depth=ell,
                        matrix_peak=maxabs(matrix.v),heads_peak=maxabs(heads.v),
                        heads32_peak=maxabs(heads32.v),heads_gap=maxabs(heads.v-matrix.v),
                        heads_scaled=local,pos_gap=posgap,neg_gap=neggap,heads_terms_scaled=head_scaled,
                        denominator_mutual=z_gap,denominator_reference=z_refgap,conjugacy_scaled=cong,
                        constant_raw_scaled=const,lift_scaled=lift,fp32_scaled=gap32,
                        dropped_bos_gap=maxabs(dropped.v-heads.v) if dropped is not None else None))
                    if ell in keep:
                        saved.append(np.stack((matrix.v,heads.v,heads32.v)))
                        if raw_control:
                            raw_values.append(raw_control.v.copy())
                        if wrong:
                            wrong_values.append(wrong.v.copy())
                        base,delta,actual = y-fixed,fixed-heads.v,y-heads.v
                        cross = 2*float(np.dot(base[-1],delta[-1]))
                        er = float(np.linalg.norm(actual[-1]))
                        ef = float(np.linalg.norm(base[-1]))
                        ed = float(np.linalg.norm(delta[-1]))
                        summaries.append(dict(prompt=name,data_hash=hash_data,T=t,method=mode,eta=eta,
                            depth=ell,true_last=er,fixed_last=ef,solver_last=ed,
                            true_full=np.linalg.norm(actual),fixed_full=np.linalg.norm(base),
                            solver_full=np.linalg.norm(delta),last_cross=cross,
                            signed_identity_max=maxabs(actual-(base+delta)),
                            squared_identity_abs=abs(er**2-(ef**2+ed**2+cross))))
                if t<=16:
                    assert maxscaled <= 1e-10, (name,t,mode,eta,maxscaled)
                archive[f'values_{tag}'] = np.array(saved)
                if raw_values:
                    archive[f'raw_control_{tag}'] = np.array(raw_values)
                if wrong_values:
                    archive[f'wrong_control_{tag}'] = np.array(wrong_values)
                if dropped:
                    assert np.allclose(dropped.zplus[1:],heads.zplus[1:]-1)
                    assert dropped.zplus[0]==0 and heads.zplus[0]==1
                fp_checks.append(dict(prompt=name,T=t,method=mode,eta=eta,peak=peak,
                    first_fp64_equivalence_exceed=first64,first_fp32_vs_matrix_exceed=first32,
                    max_fp64_equivalence_scaled=maxscaled,
                    spectral_radius=maxabs(1-eta*a.diagonal())))
                # Predeclared long-transient checks; add any run where the FP64 controls disagree.
                if hp_needed or (mode=='source' and eta==1 and t>=32) or (name=='A5' and t==64):
                    saved_hp = []
                    for ell,v,f in decimal_layers(p,g,y,eta,mode,4*t):
                        exact64 = v.astype(float)
                        mv,hv,sv = all_fp[ell]
                        ma,ha,sa = (exact_gap(vv,v) for vv in (mv,hv,sv))
                        scale = 1+maxabs(exact64)
                        precision.append(dict(prompt=name,T=t,method=mode,eta=eta,depth=ell,
                            peak=maxabs(exact64),last_solver_100d=maxabs((f-v)[-1].astype(float)),
                            fp64_matrix_abs=ma,fp64_heads_abs=ha,
                            fp32_heads_abs=sa,matrix_scaled=ma/scale,
                            heads_scaled=ha/scale,heads32_scaled=sa/scale,
                            last_high_precision='|'.join(str(u) for u in v[-1])))
                        if ell in keep:
                            saved_hp.append(exact64)
                    archive[f'hp100_rounded_{tag}'] = np.array(saved_hp)
    np.savez_compressed(out/(name+'.npz'),**archive)
    return logfile, fixed_rows, summaries, precision, fp_checks


def grid(out):
    out.mkdir(parents=True, exist_ok=True)
    e0(out)
    cpu0, start = time.process_time(), time.perf_counter()
    frozen = source_hashes()
    rows = [[],[],[],[],[]]
    names = []
    for split in ('anchor','dev','test'):
        assert source_hashes() == frozen, 'Implementation changed after run started.'
        for name,x,g,meta in prompts(split):
            names.append(name)
            result = run_prompt(name,x,g,meta,out)
            for table, new_rows in zip(rows,result):
                table.extend(new_rows)
            print('finished',name,flush=True)
    for fname,data in zip(('layer_checks','fixed_checks','metrics','precision','numerical_cases'),rows):
        csv_out(out/(fname+'.csv'),data)
    js(out/'manifest.json',dict(protocol='route-a-v1.1-M3',prompts=names,code_sha256=frozen,
       files_sha256={p.name:hash_file(p) for p in sorted(out.glob('*')) if p.is_file() and
                     p.suffix in ('.npz','.csv','.json') and p.name!='manifest.json'},
       reference_ids=['426b41f6f15281a3899dcb3b963d8a51','425b41f6f152814aa376da208d0317b6',
                      '426b41f6f152815bbe9aff3c8432054a'],
       T=[4,8,16,32,64],depth={i:depths(i) for i in (4,8,16,32,64)},eta=[.25,1],
       row_modes=['source','row_source'],s2_rng='PCG64(SeedSequence([78431,split,0,2,Q,stream]))',
       units='original trajectory units; S2 starts at unit G energy; A5 a=1',
       value_axes=['requested_depth','path:matrix64/token64/token32','position 1..T','coordinate'],
       controls='raw_control: S2 eta/e unnormalized; row(raw) ordinary row matrix in all rows. '
                'wrong_control: at T8 source, S2 raw with unscaled eta; others unit kernel unscaled labels.',
       split_policy='E0, all anchors and dev checks before test; fixed source hashes across all splits',
       numerical_eq_fp64=1e-10,numerical_eq_fp32=2e-5,threshold_scale='1+max|reference|',
       high_precision='100 decimal digits; from exact binary prompt; direct log-kernel/source evaluation',
       git_commit=None,platform=platform.platform(),python=sys.version,numpy=np.__version__,
       scipy=scipy.__version__,sympy=sympy.__version__,threadpool=threadpool_info(),
       cpu_seconds=time.process_time()-cpu0,wall_seconds=time.perf_counter()-start))


if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('action',choices=['e0','run','rebuild'])
    ap.add_argument('--out',type=Path,default=Path('runs/route_a/m3_formal'))
    args=ap.parse_args()
    if args.action=='e0':
        e0(args.out)
    elif args.action=='run':
        grid(args.out)
    else:
        from m3_report import rebuild
        rebuild(args.out)
