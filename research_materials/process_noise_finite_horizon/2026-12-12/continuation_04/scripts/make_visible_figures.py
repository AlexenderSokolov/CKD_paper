"""Scientific plots of the frozen diagnostic means, not confidence intervals."""
import csv,hashlib,json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run():
    source=HERE/'results'/'visible_summary.csv'
    rows=list(csv.DictReader(source.open()))
    out=HERE/'figures';out.mkdir(exist_ok=True)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,
        'axes.spines.right':False,'figure.dpi':140,'savefig.dpi':190})
    colors={'old':'#88939f','new':'#147d92','actual':'#282c34','window':'#7758a5','fit':'#d79438'}
    fig,axes=plt.subplots(1,2,figsize=(11.5,4.7),sharey=True)
    for ax,b in zip(axes,['0.01','0.05']):
        rs=[r for r in rows if r['b']==b]
        x=np.arange(3)
        for key,label,color,marker in [
            ('baseline_total_mean','Existing pathwise upper bound',colors['old'],'s'),
            ('physical_upper_capped_mean','Visible physical upper bound',colors['new'],'o'),
            ('clean_error_mean','Actual original CKD error',colors['actual'],'D')]:
            ax.plot(x,[float(r[key]) for r in rs],color=color,label=label,marker=marker,lw=2.2,ms=6)
        ax.set_xticks(x,[r['H'] for r in rs]);ax.set_xlabel('Prediction horizon H')
        ax.set_yscale('log');ax.grid(axis='y',alpha=.22);ax.set_title('Noise amplitude b = '+b,weight='bold')
        last=rs[-1];drop=100*(1-float(last['physical_upper_capped_mean'])/float(last['baseline_total_mean']))
        ax.annotate(f'H = 128: upper bound reduced {drop:.1f}%',xy=(.04,.06),xycoords='axes fraction',
                    color=colors['new'],fontsize=10,weight='bold')
    axes[0].set_ylabel('Mean norm / upper bound (log scale)')
    handles,labels=axes[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='lower center',ncol=3,bbox_to_anchor=(.5,.075),frameon=False,fontsize=10)
    fig.suptitle('The same CKD predictions, tighter observable error bounds',weight='bold',fontsize=15)
    fig.text(.5,.02,'128 archived paths per cell. Means shown; no confidence interval on means. Probability bounds use a fixed-H 95% event.',ha='center',fontsize=9,color='#555')
    fig.tight_layout(rect=(0,.16,1,.91))
    for ext in ('png','svg'):fig.savefig(out/f'visible_physical_certificate.{ext}',bbox_inches='tight',metadata={'Creator':'CKD deterministic frozen-panel analysis'})
    plt.close(fig)

    fig,axes=plt.subplots(1,2,figsize=(11.5,4.9),sharey=True)
    for ax,b in zip(axes,['0.01','0.05']):
        rs=[r for r in rows if r['b']==b]
        x=np.arange(3);w=.24
        base=np.array([float(r['baseline_noise_mean']) for r in rs])
        ax.bar(x-w,np.ones(3),width=w,color=colors['old'],label='Existing amplitude bound')
        ax.bar(x,np.array([float(r['transfer_noise_mean']) for r in rs])/base,width=w,color=colors['fit'],label='Fitted reference + transfer')
        wins=np.array([float(r['window_noise_mean']) for r in rs])/base
        ax.bar(x+w,wins,width=w,color=colors['window'],label='Predictable past window')
        for i,r in enumerate(rs):
            ax.text(i+w,wins[i]+.025,f"{int(r['window_improvement_count'])}/128",ha='center',fontsize=9,color=colors['window'])
        ax.set_xticks(x,[r['H'] for r in rs]);ax.set_xlabel('Prediction horizon H')
        ax.set_title('Noise amplitude b = '+b,weight='bold');ax.set_ylim(0,1.18)
        ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
    axes[0].set_ylabel('Mean bound / mean amplitude bound')
    handles,labels=axes[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='lower center',ncol=3,bbox_to_anchor=(.5,.075),frameon=False,fontsize=10)
    fig.suptitle('Which visible reference gives a useful noise bound?',weight='bold',fontsize=15)
    fig.text(.5,.02,'Labels count improved archived paths. Fixed half-history window; no window search. Separate 95% events for the two methods.',ha='center',fontsize=9,color='#555')
    fig.tight_layout(rect=(0,.16,1,.91))
    for ext in ('png','svg'):fig.savefig(out/f'visible_noise_reference_comparison.{ext}',bbox_inches='tight',metadata={'Creator':'CKD deterministic frozen-panel analysis'})
    plt.close(fig)
    meta={'input_sha256':{str(source.relative_to(HERE)):sha(source)},
          'script_sha256':sha(__file__),'figures':{p.name:sha(p) for p in sorted(out.glob('*'))},
          'caption_scope':'mean values and path counts only; no new sampling; each method separately fixed-H 95%'}
    (HERE/'results'/'figure_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(json.dumps(meta,indent=2))
if __name__=='__main__':run()
