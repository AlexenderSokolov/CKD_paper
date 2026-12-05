"""Plot archived scores and intervals without fitting or model inference."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = HERE.parent/'extracted/research_materials/ckd_mechanism_fit_20261205'
OUT = ROOT/'reports'
FONT = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
plt.rcParams.update({'axes.unicode_minus': False, 'font.size': 10})
d = pd.read_csv(DATA/'decision_table.csv')
d = d[(d.scope == 'category') & (d.interface == 'legal')].set_index('model')
models = ['transformer_raw', 'transformer_pair', 'tied_exact']
labels = ['普通 raw', '普通 pair', '训练后 Tied']
fig, axes = plt.subplots(1, 2, figsize=(13, 5.5), layout='constrained')
fig.suptitle('任务精度与模型解释：两项检验', fontproperties=FONT, fontsize=18)

def grouped(ax, names, colors, title, ylabel):
    centers = np.arange(3)
    width = .75/len(names)
    for i, (key, label) in enumerate(names):
        points = d.loc[models, key].to_numpy()
        low = d.loc[models, key+'_lo'].to_numpy()
        high = d.loc[models, key+'_hi'].to_numpy()
        pos = centers + (i-(len(names)-1)/2)*width
        bars = ax.bar(pos, points, width*.92, color=colors[i], label=label,
                      yerr=np.array([points-low, high-points]), capsize=2,
                      error_kw={'linewidth': .8, 'ecolor': '#374151'})
        ax.bar_label(bars, labels=[f'{v:.3f}' for v in points], fontsize=8, padding=8)
    ax.set_xticks(centers, labels, fontproperties=FONT, fontsize=11)
    ax.set_title(title, fontproperties=FONT, fontsize=13, pad=14)
    ax.set_ylabel(ylabel, fontproperties=FONT, fontsize=10)
    ax.set_ylim(0, .66 if len(names)>2 else .47)
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(axis='y', alpha=.2)
    ax.set_axisbelow(True)
    ax.legend(prop=FONT, frameon=False, ncols=2, loc='upper center', fontsize=9)

grouped(axes[0], [('physical32_N','网络自身'), ('physical32_fit','拟合后的 CKD')],
        ['#26758f','#e08b37'], 'A. 对真实下一状态的预测', '相对任务误差（越低越好）')
grouped(axes[1], [('R_base','原始 CKD'), ('R_gain','只调幅度'),
                 ('R_fit','调整两个参数'), ('R_truth','真实动力学参照')],
        ['#c3c8cf','#8fa2b7','#23857b','#9d79b2'],
        'B. 对网络响应的预测（合法轨迹对）', '相对网络响应误差 R（越低越好）')
fig.supxlabel('独立确认：64 个系统 × 8 个初态 × 5 个训练种子；T=32。误差棒为 95% 区间。\n右图真值参照知道真实系统，用于检验模型特有偏差。',
              fontproperties=FONT, fontsize=10)
fig.savefig(OUT/'CKD_Mechanism_Results_Analysis_2026-12-05.png', dpi=180)
fig.savefig(OUT/'CKD_Mechanism_Results_Analysis_2026-12-05.pdf')
print(OUT/'CKD_Mechanism_Results_Analysis_2026-12-05.png')
