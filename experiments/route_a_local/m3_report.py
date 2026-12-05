"""Validate archives and reconstruct figures from the stored per-position predictions."""
import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import numpy as np

from m3 import hash_file, js
from m3_core import depths


TS = (4,8,16,32,64)
LABELS = ['0','1','2','4','8','16','T−2','T−1','T','2T','4T']


def load_csv(path):
    with path.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))


def maxfield(rows, field):
    return max(float(r[field]) for r in rows if r[field] != '')


def grid_from_npz(out, name, mode, eta):
    result = np.zeros((3, len(TS), len(LABELS)))
    with np.load(out/(name+'.npz')) as data:
        for i,t in enumerate(TS):
            y, f = data['y'][t-1], data[f'fixed_{mode}_{t}'][-1]
            orders = data[f'depths_{t}'].tolist()
            for j, ell in enumerate((0,1,2,4,8,16,t-2,t-1,t,2*t,4*t)):
                v = data[f'values_{mode}_{t}_{eta:g}'][orders.index(ell),1,-1]
                result[:,i,j] = [np.linalg.norm(y-f),np.linalg.norm(f-v),np.linalg.norm(y-v)]
    return result


def plot_grid(out, names):
    values = [np.mean([grid_from_npz(out,n,mode,1.) for n in names],axis=0)
              for mode in ('source','row_source')]
    fig, axs = plt.subplots(3,2,figsize=(10.5,7.2),layout='constrained',sharex=True,sharey=True)
    cmap = plt.get_cmap('magma').copy()
    cmap.set_under('#b8e2e7')
    bounds = LogNorm(1e-12,1e13)
    for j,method in enumerate(('Source sum','Row-normalized source')):
        for i,label in enumerate(('Fixed-point error','Depth solver error','Prediction error')):
            ax=axs[i,j]
            v=values[j][i]
            im=ax.imshow(np.maximum(v,1e-24),aspect='auto',interpolation='nearest',
                         cmap=cmap,norm=bounds)
            ax.set_yticks(range(len(TS)),labels=TS)
            ax.set_xticks(range(len(LABELS)),labels=LABELS,rotation=35,ha='right')
            if i==0:
                ax.set_title(method)
            if j==0:
                ax.set_ylabel(label+'\nPrefix length')
            if i==2:
                ax.set_xlabel('Layer count')
    fig.colorbar(im,ax=axs,extend='both',label='Mean last-position L2 error (original units)')
    fig.suptitle('Held-out shared systems · 4 Q × 2 starts · step size 1 · FP64 token outputs')
    fig.savefig(out/'figure_3_depth.png',dpi=180)
    plt.close(fig)


def plot_a5(out, precision):
    cert = {(int(r['T']),int(r['depth'])):abs(int(r['last_error']))
            for r in load_csv(out/'a5_integer_certificate.csv')}
    fig,axs = plt.subplots(1,3,figsize=(12.6,3.8),layout='constrained')
    for ell in (0,1,2,4):
        axs[0].plot(TS,[cert[t,ell] for t in TS],'o-',label=str(ell),ms=4)
    axs[0].set(xscale='log',yscale='symlog',xlabel='Prefix length',ylabel='Exact |prediction − 1|',
               title='Fixed depth',xticks=TS,xticklabels=TS)
    axs[0].legend(title='Depth',fontsize=8,ncol=2)
    axes=axs[1]
    for offset,marker in ((-2,'o'),(-1,'s'),(0,'+')):
        axes.plot(TS,[cert[t,t+offset] for t in TS],marker+'-',fillstyle='none',
                  label=['T−2','T−1','T'][offset+2],ms=8 if offset==-1 else 5)
    axes.set(xscale='log',xlabel='Prefix length',ylabel='Exact |prediction − 1|',
             title='Depth tied to prefix length',xticks=TS,xticklabels=TS,yticks=[0,1])
    axes.legend(fontsize=8)
    rows = [r for r in precision if r['prompt']=='A5' and r['T']=='64' and r['method']=='source'
            and float(r['eta'])==1 and int(r['depth'])<=64]
    ell=[int(r['depth']) for r in rows]
    axs[2].plot(ell,[cert[(64,k)] for k in ell],color='#222222',label='Exact solver error')
    for f,lab in [('fp64_heads_abs','FP64 arithmetic error'),('fp32_heads_abs','FP32 arithmetic error')]:
        axs[2].plot(ell,[float(r[f]) for r in rows],label=lab)
    axs[2].set(yscale='symlog',xlabel='Layer count',ylabel='Absolute error',
               title='Transient and roundoff at T=64')
    axs[2].legend(fontsize=8)
    fig.suptitle('A5 constant trajectory · source sum · step size 1')
    fig.savefig(out/'figure_3_a5.png',dpi=180)
    plt.close(fig)
    # Exact zero is a categorical color. FP64/FP32 diagnostics are in the companion line plot.
    modes=('source','row_source')
    fig,axs=plt.subplots(2,2,figsize=(9.4,4.8),sharex=True,sharey=True,layout='constrained')
    cmap=plt.get_cmap('magma').copy()
    cmap.set_bad('#81c9cc')
    for j,mode in enumerate(modes):
        vals=grid_from_npz(out,'A5',mode,1.)
        if mode=='source':
            for i,t in enumerate(TS):
                for k,e in enumerate((0,1,2,4,8,16,t-2,t-1,t,2*t,4*t)):
                    vals[1:,i,k]=cert[t,e]
        for h in range(2):
            v=vals[h+1]
            ax=axs[h,j]
            im=ax.imshow(np.ma.masked_equal(v,0),cmap=cmap,aspect='auto',norm=LogNorm(1e-8,1e15))
            ax.set_xticks(range(len(LABELS)),labels=LABELS,rotation=30,ha='right')
            ax.set_yticks(range(len(TS)),labels=TS)
            if j==0: ax.set_ylabel(('Solver error','Prediction error')[h]+'\nPrefix length')
            if h==0: ax.set_title(('Exact source sum','FP64 row-normalized source')[j])
            if h==1: ax.set_xlabel('Layer count')
    fig.colorbar(im,ax=axs,extend='both',label='Last-position absolute error')
    fig.suptitle('A5 · turquoise marks zero · identical truth and fixed point at the last position')
    fig.savefig(out/'figure_3_a5_grid.png',dpi=170)
    plt.close(fig)


def rebuild(out):
    manifest = json.loads((out/'manifest.json').read_text())
    for name,digest in manifest['files_sha256'].items():
        assert hash_file(out/name)==digest, name
    metrics,layer,prec,cases,fixed = [load_csv(out/(name+'.csv')) for name in
              ('metrics','layer_checks','precision','numerical_cases','fixed_checks')]
    index = {(r['prompt'],int(r['T']),r['method'],float(r['eta']),int(r['depth'])):r for r in metrics}
    verified = 0
    for name in manifest['prompts']:
        with np.load(out/(name+'.npz')) as data:
            for t in TS:
                y = data['y'][:t]
                for mode in ('source','row_source'):
                    fixedpoint = data[f'fixed_{mode}_{t}']
                    for eta in (.25,1.):
                        arr = data[f'values_{mode}_{t}_{eta:g}']
                        assert np.isfinite(arr).all()
                        for ell,values in zip(depths(t),arr):
                            r=index[name,t,mode,eta,ell]
                            v=values[1]
                            rstar,solver,true=y-fixedpoint,fixedpoint-v,y-v
                            for kind,vec in zip(('true','fixed','solver'),(true,rstar,solver)):
                                np.testing.assert_allclose(float(r[kind+'_last']),np.linalg.norm(vec[-1]),rtol=1e-12)
                                np.testing.assert_allclose(float(r[kind+'_full']),np.linalg.norm(vec),rtol=1e-12)
                            np.testing.assert_allclose(float(r['last_cross']),2*rstar[-1]@solver[-1],rtol=1e-13)
                            verified+=1
    assert verified==len(metrics)==3648
    short=[r for r in layer if int(r['T'])<=16]
    end=[r for r in prec if int(r['T'])==64 and r['method']=='source' and float(r['eta'])==1 and int(r['depth'])==63]
    a5=[r for r in prec if r['T']=='64' and r['prompt']=='A5' and r['method']=='source' and float(r['eta'])==1]
    row64=next(r for r in metrics if r['prompt']=='A5' and r['T']=='64' and r['depth']=='64'
               and r['method']=='row_source' and float(r['eta'])==1)
    wrong=[r for r in layer if r['dropped_bos_gap']!='']
    stats=dict(prompts=len(manifest['prompts']),configurations=len(cases),requested_depth_records=verified,
       complete_layer_records=len(layer),hp100_layer_records=len(prec),
       short_compare={k:maxfield(short,k) for k in ('heads_scaled','heads_terms_scaled','denominator_mutual',
           'conjugacy_scaled','constant_raw_scaled','lift_scaled')},
       largest_wrong_bos_gap=maxfield(wrong,'dropped_bos_gap'),
       fixed_backward_relative=maxfield(fixed,'fixed_backward_relative'),
       row_fixed_gap=maxfield(fixed,'row_vs_source_fixed'),
       fp64_cases_exceed=sum(bool(r['first_fp64_equivalence_exceed']) for r in cases),
       fp32_cases_exceed=sum(bool(r['first_fp32_vs_matrix_exceed']) for r in cases),
       terminal_T64_depth63={k:maxfield(end,k) for k in ('fp64_matrix_abs','fp64_heads_abs',
           'fp32_heads_abs','last_solver_100d')},
       a5_peak_error_integer=str(math.comb(62,31)),a5_row_T64_depth64=float(row64['true_last']),
       a5_precision_at_peak=next(r for r in a5 if int(r['depth'])==31),
       a5_return=next(r for r in a5 if int(r['depth'])==63),
       expected_bound=1e-10, cpu_seconds=manifest['cpu_seconds'])
    js(out/'summary.json',stats)
    plot_grid(out,[n for n in manifest['prompts'] if n.startswith('S2_test')])
    plot_a5(out,prec)
    print(json.dumps(stats,indent=2))
