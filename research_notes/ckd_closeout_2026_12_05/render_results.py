"""Render the fixed normalization comparison from its saved tables."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import fontManager, FontProperties

HERE=Path(__file__).resolve().parent
REPORTS=HERE.parents[1]/"reports"
s=pd.read_csv(HERE/"results/summary.csv")
d=pd.read_csv(HERE/"results/paired_differences.csv")
font="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
fontManager.addfont(font)
plt.rcParams.update({"font.family":FontProperties(fname=font).get_name(),"axes.unicode_minus":False,
                     "font.size":11,"axes.spines.top":False,"axes.spines.right":False})
fig,axes=plt.subplots(1,2,figsize=(12.7,6.8),gridspec_kw={"width_ratios":[1.16,1]})
fig.subplots_adjust(left=.105,right=.95,top=.76,bottom=.29,wspace=.35)
fig.text(.065,.93,"固定对照完成：保留现行 CKD",fontsize=23,weight="bold",color="#183c51")
fig.text(.065,.86,"新 32 个系统 · 普通 raw Transformer · 5 个冻结种子 · 参数与四步更新均保持不变",fontsize=11.5,color="#61717b")
keys=["H_bar","P_bar","I","centered"]
names=["历史响应","当前输入响应","交互响应","三项合成的变化"]
colors={"source":"#177c78","row_raw":"#bb723a"}
ax=axes[0]
for off,est,label in [(-.12,"source","现行 source 校正"),(.12,"row_raw","改用原始点积 raw")]:
    for j,k in enumerate(keys):
        r=s[(s.panel=="new")&(s.model=="raw")&(s.effect==k)&(s.estimator==est)].iloc[0]
        ax.errorbar(r.R,j+off,xerr=np.maximum(0,[[r.R-r.R_lo],[r.R_hi-r.R]]),fmt="o",color=colors[est],capsize=3,ms=6,label=label if j==0 else None)
        ax.annotate(f"{r.R:.3f}",(r.R,j+off),xytext=(5,-13 if off>0 else 9),textcoords="offset points",fontsize=9,color=colors[est])
ax.set_yticks(range(4),names);ax.set_ylim(3.55,-.55);ax.set_xlim(0,2.9)
ax.set_title("响应相对误差：越小越好",loc="left",weight="bold",fontsize=13,pad=16)
ax.set_xlabel("误差 / 网络实测响应大小")
ax.grid(axis="x",alpha=.2)
ax.legend(loc="upper left",bbox_to_anchor=(-.10,-.21),ncol=2,frameon=False,fontsize=10)
ax=axes[1]
for j,k in enumerate(keys):
    r=d[(d.panel=="new")&(d.model=="raw")&(d.effect==k)].iloc[0]
    ax.errorbar(r.delta_R,j,xerr=[[r.delta_R-r.delta_R_lo],[r.delta_R_hi-r.delta_R]],fmt="o",color="#8e5631",capsize=4)
    ax.annotate(f"+{r.delta_R:.3f}",(r.delta_R,j),xytext=(3,-16),textcoords="offset points",fontsize=10,color="#8e5631")
ax.set_yticks(range(4),names);ax.set_ylim(3.55,-.55);ax.set_xlim(-.025,.43)
ax.axvline(0,color="#526674",linestyle="--",lw=1)
ax.grid(axis="x",alpha=.2)
ax.set_title("配对误差差值：四项都变差",loc="left",weight="bold",fontsize=13,pad=16)
ax.set_xlabel("raw 规则误差 − source 规则误差")
fig.text(.065,.035,"误差棒：按系统与训练种子交叉重抽 4,000 次的 95% 区间；右图使用同一批配对重抽。\n合法输入的两种 CKD 输出一致。本图比较的是四格响应，改动只影响人工拼接端点。",fontsize=10,color="#62717c",linespacing=1.7)
target=REPORTS/"CKD_Closeout_Results_2026-12-05.png"
fig.savefig(target,dpi=180,facecolor="white")
fig.savefig(target.with_suffix(".pdf"),facecolor="white")
plt.close(fig)
print(target)
