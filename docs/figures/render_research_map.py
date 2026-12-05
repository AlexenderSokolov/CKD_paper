"""Render the project evidence map. No new experimental measurements."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.font_manager import FontProperties

OUT = Path(__file__).resolve().parent
FONT = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
COL = dict(ink='#172D42', muted='#566D81', teal='#187B80', blue='#346CC0', amber='#AD6D20', pale='#F4F7FA')

def txt(ax, x, y, s, size=14, color=None, weight='normal', ha='left', va='center'):
    ax.text(x,y,s,fontproperties=FONT,fontsize=size,color=color or COL['ink'],weight=weight,ha=ha,va=va,linespacing=1.5)

def box(ax,x,y,w,h,title,body,color,bg='#FFFFFF',ts=16,bs=12.5):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.13',facecolor=bg,edgecolor='#DCE5ED',linewidth=1))
    ax.add_patch(FancyBboxPatch((x,y+h-0.09),w,0.09,boxstyle='square,pad=0',facecolor=color,edgecolor='none'))
    txt(ax,x+0.23,y+h-0.4,title,ts,color,weight='bold')
    txt(ax,x+0.23,y+h-0.93,body,bs,va='top')

def arrow(ax,a,b,color='#95A6B6',style='-',rad=0):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=15,lw=1.5,color=color,linestyle=style,connectionstyle=f'arc3,rad={rad}',shrinkA=3,shrinkB=3))

fig, ax=plt.subplots(figsize=(16.8,10.5),dpi=180)
fig.patch.set_facecolor('#F4F7FA');ax.set_facecolor('#F4F7FA')
ax.set_xlim(0,16.8);ax.set_ylim(0,10.5);ax.axis('off');fig.subplots_adjust(0.025,0.02,0.975,0.98)
txt(ax,0.35,9.97,'二阶 CKD：从数学规则到普通 Transformer 的响应分析',25,weight='bold')
txt(ax,0.35,9.45,'研究地图  ·  截至 2026.12.05 的已完成证据',12,COL['muted'])

box(ax,0.35,7.8,16.1,1.12,'共同任务：看到一段真实历史，预测下一状态',
    '二阶动力系统提供已知真值；普通模型不接收真实系统矩阵。训练、验证与测试按系统分开。',COL['ink'],ts=16,bs=12.5)
xs=[0.35,5.85,11.35];w=5.1
arrow(ax,(2.9,7.8),(2.9,7.35));arrow(ax,(8.4,7.8),(8.4,7.35));arrow(ax,(13.9,7.8),(13.9,7.35))

box(ax,xs[0],4.1,w,3.2,'01  CKD 的理论',
    '目标：归一化与特征决定拟合对象\n恢复：轨迹预测、可见空间、完整算子\n计算：有限深度与浮点误差分开\n结构：共享几何给出统一预测预算',COL['teal'])
box(ax,xs[1],4.1,w,3.2,'02  Attention 的计算',
    '规定双头：逐层实现 CKD 更新\n训练 Tied：两项偏差会配合与抵消\n有限四步：预测收益与继续迭代分开\n证据：权重、逐层输出、传播恒等式',COL['blue'])
box(ax,xs[2],4.1,w,3.2,'03  普通 Transformer',
    '普通 raw / pair：4 层、4 头、宽 64\n本组复用 raw / pair 共 10 份冻结权重\nCKD：开发面板确定温度和步长\n四格比较：历史、当前输入、交互',COL['amber'])
arrow(ax,(5.45,5.72),(5.82,5.72),COL['teal']);arrow(ax,(10.95,5.72),(11.32,5.72),COL['blue'])

box(ax,0.35,1.95,7.8,1.57,'得到的对应',
    '普通 raw 的历史响应：两批独立系统 R = 0.427 / 0.412\n方向余弦 = 0.909 / 0.914，支持稳定的部分功能对应',COL['teal'],bg='#ECF6F3',ts=16,bs=12.5)
box(ax,8.65,1.95,7.8,1.57,'明确的边界',
    '当前输入与交互仍有失配；已知系统参照更接近网络\n完整内部算法、长度修复与一般恢复率仍有开放问题',COL['amber'],bg='#FBF3E8',ts=16,bs=12.5)
arrow(ax,(4.25,4.08),(4.25,3.54));arrow(ax,(12.55,4.08),(12.55,3.54))
ax.add_patch(FancyBboxPatch((0.35,0.65),16.1,0.84,boxstyle='round,pad=0.02,rounding_size=0.14',facecolor=COL['ink'],edgecolor='none'))
txt(ax,8.4,1.08,'收尾决定：保留 row(source)  ·  普通模型补充实验结束  ·  进入成稿与作者审阅',15,'white',ha='center',weight='bold')
txt(ax,0.35,0.23,'R 为 CKD 与网络响应的相对误差，越小越接近；方向余弦不等于机制恢复比例。详细条件与数据见研究总览。',10,COL['muted'])
fig.savefig(OUT/'ckd_research_map.png',dpi=180,facecolor=fig.get_facecolor())
fig.savefig(OUT/'ckd_research_map.pdf',facecolor=fig.get_facecolor())
plt.close(fig)
print('Saved ckd_research_map.png and ckd_research_map.pdf')
