# S1：source 规定幂深度的余下指定初相

**原题：** B3.3-paths、B3.4、B3.6。**主原子项：** S-POWER-FIXED。先读 `00_COMMON.md`。

## 要解决什么

对原规定路径
\[
L_T=\max(1,\lfloor cT^\beta\rfloor),\quad c>0,
\]
扣除全部已审范围后，判断剩余固定真实系统、指定初相和物理分量上的成败。主要余域为
\[
\beta_r\le\beta\le\tfrac12,\qquad
\beta_r=\left[1+(r+1)(r+2)/2\right]^{-1},
\]
其中 $r$ 按源稿的闭包定义。秩一保留旧 $\beta<1/3$ 结果，因此不能把 $[1/4,1/3)$ 重列为普遍缺口。

定义
\[
\Lambda=\limsup_T
\frac{\log\|r^{(L_T)}_{T,\mathrm{src}}\|}{L_T\log(T/L_T)}.
\]
一个固定系统的结论需要全过程使用同一系统、$G$、初相和真实输出。

## 已到哪一步

| 范围 | 已审接口 |
|---|---|
| 任意算术、每个指定初相和非零分量，$1/2<\beta<1$ | $\Lambda=1$ |
| $0<\beta<\beta_r$ | $(1-2\beta)/(1-\beta)\le\Lambda\le1$ |
| $0<\beta<1/2$ 且 source 式 (3) 的间隙条件沿无界整数成立 | 同一正下界 |
| 任意 $0<\beta<1$ | $\Lambda<1$ 推出所有标量入口在整个充分小正区间指数平坦 |
| 非降、发散、至多多对数深度 | 每个指定初相上 $\Lambda=1$，保留零标签分支 |
| 正压力线性斜率 | 已有有界间隔坏槽；临界斜率另有全入口阶数判据及反例 |

平坦性接口为
\[
|R_h(x)|\le C\exp[-a_1x^{-\beta/(1-\beta)}].
\]
任一标量投影违反该条件可推出 $\Lambda=1$。该条件成立时，原路径成败仍需论证。$\beta=1/2$ 的地位尚待决定。

间隙条件按源稿原式使用：固定 $0<\delta<1-2\beta$，令 $Q_T=\lfloor T^{\beta+\delta}\rfloor$。在 $X=\mathbb T^r\times\mathbb Z/p$、生成步长 $(\alpha,b)$ 下，对每个连续频率 $|h|_1\le2Q_T$ 和每个有限阶指标 $0\le\ell<p$，距离 $\|h\cdot\alpha+\ell b/p\|_{\mathbb R/\mathbb Z}$ 避开
\[
[T^{-(1-\beta+\delta)},T^{-(1-2\beta-\delta)}],
\]
保留有限阶字符；更小除数可以存在。

## 第一处缺口与执行顺序

1. 建立“闭包/算术/初相/物理分量/幂次”覆盖表，逐项减去最新及旧定理。
2. 对真正余项提出一个精确命题。可优先研究半幂入口、分组平台或物理抵消，方法可替换。
3. 决定原指定取整路径的成功、失败或完整分类。若只得到 $\Lambda>0$，记录这一准确结论；匹配 $\Lambda$ 的值另立命题。
4. 将同系统必要深度结论交 D1，将匹配率结论交主控的 B3.6 汇总。

## 继承与审稿重点

继承等距、有限闭包、非零 Gaussian 权重 Perron 均值、弱度量、稀疏除数、物理振荡和第七轮共同例外集等全部已判域。零 DC 与零 Perron 均值分别处理。

一般有限幂入口下界已被一个固定真实系统的无穷正入口零点反驳。该方法反例不决定规定路径。检查指定初相与几乎处处、稠密 $G_\delta$ 与测度一、逐槽与 limsup、单个与共用子序列等量词。带符号路径的下界须保留抵消；换成相邻“好层”须给出返回原层的严格传递。

## 从这些原件接着做

- `C/run08/crossing/last_crossing_v01.md`，式 (1)–(2)。
- `C/run08/source/clustered_plateaus_v01.md`，式 (1)–(3)。
- `C/run07/phase/common_exception_v01.md`。
- `C/Bsource_completion/sparse_divisors_v01.md`。
- `C/integration/B_SOURCE_PHYSICAL_ENTRANCE_ZEROS_ACCEPTANCE_v01.json`。
- `C/run08/integration/remaining.json` 中 S-POWER-FIXED 的完整旧证据列表。
- 原合同 `W/tasks/B_DEPTH_ALL_REMAINING.md`。

**任务完成：** 原规定幂路径在扣除旧域后的全部目标范围得到同版双审结论。局部扩大域记为子成果，未覆盖分支继续保留。
