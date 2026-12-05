"""Figures from the frozen pilot result tables; no additional evaluation."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

PILOT = Path(__file__).resolve().parents[1]
ROOT = PILOT.parents[1]
OUT = ROOT / 'reports/CKD_Focused_Pilot_2026-12-05'
OUT.mkdir(parents=True, exist_ok=True)
font_manager.fontManager.addfont('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
plt.rcParams.update({'font.family':'Noto Sans CJK JP','font.size':11,'axes.unicode_minus':False,
                     'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':180})
a = pd.read_csv(PILOT/'experiments/e1/summary.csv')
b = pd.read_csv(PILOT/'review/e2_summary.csv')
fig, axes = plt.subplots(1,2,figsize=(14,5.4),gridspec_kw={'width_ratios':[1.05,1]})
labels = ['原样','只配对值映射','只配对头权重','同时配对']
modes = ['native','value_balance','match_weights','joint']
colors = ['#257d9c','#df8b39']
for i, (arm,name) in enumerate([('T_CONST','固定能量'),('T_VAR','变幅与衰减')]):
    vals = [a[(a.arm==arm)&(a.method=='tied_exact')&(a['mode']==m)&(a.depth==4)].iloc[0].nmse for m in modes]
    x = np.arange(4)+(i-.5)*.36
    axes[0].bar(x,vals,width=.34,color=colors[i],label=name)
    for xx,v in zip(x,vals): axes[0].text(xx,v+.009,f'{v:.3f}',ha='center',fontsize=10)
axes[0].set_xticks(np.arange(4),labels,rotation=15,ha='right')
axes[0].set_ylabel('末八步宏 NMSE（越低越好）')
axes[0].set_ylim(0,.54)
axes[0].set_title('E1：训练后 Tied 的固定规则替换',loc='left',fontweight='bold',pad=15)
axes[0].legend(frameon=False,loc='upper left')
methods = ['transformer_pair','tied_exact','explicit_tied']
names = ['普通 pair Transformer','CKD 初始化后训练的 Tied','显式四步 CKD']
for i,(face,label) in enumerate([('legal_native','完整合法前缀'),('frozen_history_query','冻结历史的只读查询')]):
    rows = [b[(b.method==m)&(b.radius=='same_energy_antipodal')&(b.interface==face)&(b.metric=='relative_error')].iloc[0] for m in methods]
    yy = np.arange(3)+(i-.5)*.18
    means = np.array([r['mean'] for r in rows])
    errs = np.array([[r['mean']-r.low_95 for r in rows],[r.high_95-r['mean'] for r in rows]])
    axes[1].errorbar(means,yy,xerr=errs,fmt='o',color=colors[i],capsize=4,label=label,markersize=6)
    for x,y,r in zip(means,yy,rows): axes[1].text(r.high_95+.02,y,f'{x:.3f}',va='center',fontsize=10,color=colors[i])
axes[1].set_yticks(np.arange(3),names,fontsize=10)
axes[1].invert_yaxis()
axes[1].set_xlim(0,.86)
axes[1].set_xlabel('相对响应误差（越低越好）；线段为 95% 区间')
axes[1].set_title('E2：同能量主探针的第二滞后响应',loc='left',fontweight='bold',pad=15)
axes[1].legend(frameon=False,loc='upper right',fontsize=10)
for ax in axes:
    ax.set_axisbelow(True)
    ax.grid(axis='y' if ax is axes[0] else 'x',alpha=.16)
fig.suptitle('先导实验：16 个新系统，保留全部训练种子，网络参数冻结',fontsize=15,fontweight='bold',y=1.02)
fig.text(.01,-.025,'E1：各臂分别训练与评估，五个种子；E2：同能量对径查询。两图度量不同，不能直接比较数值。\n原始结果：E1 summary.csv；E2 e2_summary.csv。',fontsize=10,color='#555555')
fig.tight_layout(w_pad=3)
fig.savefig(OUT/'CKD_Focused_Pilot_Results.png',bbox_inches='tight')
fig.savefig(OUT/'CKD_Focused_Pilot_Results.pdf',bbox_inches='tight')
plt.close(fig)

fig, axes = plt.subplots(1,2,figsize=(12,4.5),sharey=True)
for ax,(arm,title) in zip(axes,[('T_CONST','固定能量'),('T_VAR','变幅与衰减')]):
    for method,label,color in [('explicit_tied','未训练显式 CKD','#777777'),('tied_exact','CKD 初始化后训练','#257d9c')]:
        s=a[(a.arm==arm)&(a.method==method)&(a['mode']=='native')].sort_values('depth')
        ax.plot(s.depth,s.nmse,'o-',color=color,label=label)
    ax.axvline(4,color='#df8b39',linestyle='--',alpha=.65,label='训练迭代次数' if arm=='T_CONST' else None)
    ax.set_xscale('log',base=2)
    ax.set_xticks([1,2,4,8,16,32],[1,2,4,8,16,32])
    ax.set_xlabel('冻结权重后的迭代次数')
    ax.set_title(title,loc='left',fontweight='bold')
    ax.grid(alpha=.16)
axes[0].set_ylabel('末八步宏 NMSE（越低越好）')
axes[0].legend(frameon=False,fontsize=10)
fig.suptitle('四步训练之后，继续迭代的效果取决于数据条件',fontweight='bold',fontsize=14)
fig.tight_layout()
fig.savefig(OUT/'CKD_Depth_Pilot.png',bbox_inches='tight')
fig.savefig(OUT/'CKD_Depth_Pilot.pdf',bbox_inches='tight')
print('Saved four figures from existing results.')
