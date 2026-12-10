# Q1：固定立方系统的物理窗口精细速度

**原题：** B3.6。**原子项：** Q-FINE-RATE。先读 `00_COMMON.md`。

## 固定对象与目标

保持既有立方例：$\rho=\sqrt[3]2$，$\alpha_j=2\pi(\rho^j-1)$，
\[
x_{t,j}=\cos((t-1)\alpha_j).
\]
实际相平面度量的对角块为 $2I_2$，交叉块为 $\operatorname{diag}(3/4,1/4)$。使用原系统与物理读出。

固定 $c>0$，在 matched row 深度
\[
L(t)=\max(1,\lfloor c\log t\rfloor)
\]
下，令 $E_c(T)$ 为 $\lceil T/2\rceil\le t\le T$ 上第一物理分量的绝对残差最大值，或双输出欧氏残差最大值。两种指标各自保留。

目标是确定余下准确对数指数及匹配包络。已得 $q_*=1$，直接继承。

## 最新已证公式

写 $H_T=\log\log T/\log\log\log T$。所有充分大整数窗口满足
\[
E_c(T)\le C_c(\log T)^{-1/2}\exp[-b_0\sqrt{H_T}].
\]
对每个 $a>\tfrac12\log(9/2)$，
\[
\limsup_{T\to\infty}(\log T)e^{aH_T}E_c(T)=\infty.
\]
因此
\[
\frac12\le\liminf_T\frac{-\log E_c(T)}{\log\log T}\le1.
\]
第一物理输出另满足
\[
y\notin\operatorname{ran}A^{1+\epsilon},\qquad
\int\lambda^{-2-2\epsilon}\,d\nu_y=\infty
\quad(\epsilon>0).
\]

下方阻碍沿无界窗口子列成立；上界覆盖所有晚窗口。必须保持这种不对称的量词。任何大于 1 的纯对数全窗口上界指数已被排除。

## 第一处缺口与研究顺序

1. 列出谱尾到 Haar 深度曲线，再到真实采样半窗口的完整传递。
2. 缩小并确定 $[1/2,1]$ 中的准确下极限指数。
3. 获得与目标量词兼容的匹配上下包络，必要时与 P1 更新物理比较。
4. 将同系统、同精度的结果交 D1 与主控整合 B3.6。

$\operatorname{ran}A$ 端点是否包含 $y$ 尚未决定，可作为速度问题的工具。它不增加独立合同义务。旧条件 $c\log(1/q_*)=1/2$ 在 $q_*=1$ 下没有有限正 $c$，不能继续当作待求临界斜率。

## 双审重点

区分范数和范数平方、第一坐标和向量、Haar 曲线和真实末槽、子列窗口下界和每槽下界。若仍有上、下界差距，写出差距。不得从严格高于二阶的逆矩发散推断二阶端点。保持固定度量和真实物理输出。

## 起始原件

- `C/run08/spectral/log_envelope_v01.md`，式 (1)–(3)、§4。
- `C/Bspectral_edge/physical_spectral_edge_v01.md`。
- `C/Bwindow/short_log_half_window_v01.md`，式 (8)、(10)。
- `C/run08/frame/complex_orbit_v01.md`。
- `C/run08/integration/erratum.md` 及 spectral 两份审稿。
- `W/tasks/B_DEPTH_ALL_REMAINING.md` §7.6。

**任务完成：** 原固定例的物理窗口精细率在目标量词下匹配并获双审。只得到新单侧界时，按新增范围登记并保留差距。
