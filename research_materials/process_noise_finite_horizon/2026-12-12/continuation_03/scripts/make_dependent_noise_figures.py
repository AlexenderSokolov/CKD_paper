"""Plots of frozen summaries and one exact two-point analytical identity."""
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parents[1]
OUT=HERE/'figures'
OUT.mkdir(exist_ok=True)
with (HERE/'results'/'dependent_noise_summary.csv').open() as f:
    table={(r['b'],int(r['H'])):r for r in csv.DictReader(f)}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,
                     'axes.spines.right':False,'figure.dpi':150,'savefig.dpi':200})
fig,axes=plt.subplots(1,2,figsize=(11.8,4.8),sharey=False)
colors=['#7A8797','#2379AE','#D48830','#39835F']
for ax,h in zip(axes,[32,128]):
    x=np.arange(2);width=.19
    metrics=['baseline_noise_l1_mean','anchor_general_noise_bound_mean',
             'anchor_general_unscaled_bound_mean','oracle_noise_norm_mean']
    labels=['Original amplitude bound','Scaled reference, 95%',
            'Unscaled reference, 95%','Realized historical noise']
    for j,(metric,label,color) in enumerate(zip(metrics,labels,colors)):
        values=[float(table[(b,h)][metric]) for b in ['0.01','0.05']]
        bars=ax.bar(x+(j-1.5)*width,values,width,label=label,color=color,
                    alpha=.95,edgecolor='white',linewidth=.4)
        for bar,value in zip(bars,values):
            ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+.003,
                    f'{value:.3f}',ha='center',va='bottom',fontsize=8.5,rotation=0)
    ax.set_xticks(x,['b = 0.01','b = 0.05'])
    ax.set_title(f'H = {h}; strict-past labels = {h-1}',weight='bold')
    ax.set_ylabel('Mean noise norm / bound')
    ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
    ax.set_ylim(0,max(float(table[(b,h)][m]) for b in ['0.01','0.05'] for m in metrics)*1.24)
handles,labels=axes[0].get_legend_handles_labels()
fig.legend(handles,labels,loc='upper center',bbox_to_anchor=(.5,.89),ncol=2,frameon=False,fontsize=10)
fig.suptitle('Dependence correction determines whether concentration helps',fontsize=15,weight='bold',y=.98)
fig.text(.5,.035,'Same 128 frozen streams per cell. Reference weights require extra same-system noiseless information.\n95% is per fixed horizon/construction; bars are descriptive averages, not confidence intervals.',ha='center',fontsize=9)
fig.subplots_adjust(top=.69,bottom=.20,wspace=.24)
for suffix in ['png','svg']:fig.savefig(OUT/f'dependent_noise_reference_comparison.{suffix}',bbox_inches='tight')
plt.close(fig)

# Continuous analytic function, not new sampled trajectories or an experiment.
a=1.0
b=np.linspace(0,.25,501)
mean=b*np.sinh(a*b)
leading=a*b*b
fig,axes=plt.subplots(1,2,figsize=(11.8,4.7))
axes[0].plot(b,mean,label='Exact mean: b sinh(a b)',color='#2379AE',lw=2.5)
axes[0].plot(b,leading,label='Leading term: a b²',color='#D48830',ls='--',lw=2)
axes[0].set(xlabel='Noise amplitude b',ylabel='Mean historical noise',title='One innovation already creates a nonzero mean')
axes[0].legend(frameon=False);axes[0].grid(alpha=.2)
axes[1].axis('off')
axes[1].text(.03,.94,'Exact two-point example',weight='bold',fontsize=14,va='top')
lines=[r'$d=1,\ \tau=0,\ Q=1,\ H=2,\ x_0=x_1=a=1$',
       r'$\xi_1=\varepsilon b,\quad \Pr(\varepsilon=\pm1)=1/2$',
       r'$\vartheta_{1,2}=e^{a\varepsilon b}$',
       r'$\mathcal{Z}_2=\varepsilon b\,e^{a\varepsilon b}$',
       r'$\mathbb{E}\mathcal{Z}_2=b\sinh(ab)=ab^2+O(b^4)$',
       r'$\mathbb{E}\xi_1=0\quad\mathrm{while}\quad\mathbb{E}\mathcal{Z}_2>0$']
for i,line in enumerate(lines):axes[1].text(.03,.79-.125*i,line,fontsize=13,va='top')
fig.suptitle('Endogenous weights generate a second-order drift',fontsize=15,weight='bold',y=1.01)
fig.text(.5,-.005,'Analytical formula from DG5. No new samples. This is the historical-noise component of the full prediction error.',ha='center',fontsize=9)
fig.tight_layout()
for suffix in ['png','svg']:fig.savefig(OUT/f'dependent_noise_second_order_bias.{suffix}',bbox_inches='tight')
plt.close(fig)

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
provenance={'inputs':{'results/dependent_noise_summary.csv':sha(HERE/'results'/'dependent_noise_summary.csv')},
 'script_sha256':sha(Path(__file__)),
 'analytical_plot':'DG5 exact b*sinh(a*b), a=1, continuous display interval [0,.25]; no trajectory samples',
 'figures':{p.name:{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(OUT.glob('*'))}}
(HERE/'results'/'figure_provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
print(json.dumps(provenance['figures'],indent=2))
