# A2：冻结算术参数族的剩余常数与边界

**原题：** A-L2.3。**原子项：** A-FAMILY。先读 `00_COMMON.md`。

## 原目标

对固定参数元组
\[
\mathcal P=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma)
\]
的原族 $\mathfrak F_2(\mathcal P)$，分类余下非空域，确定归一化和绝对平方可见误差的匹配族上确界。这里的参数 $L$ 按 A 族原定义，勿与 B 线层数混用。

固定的是整组约束；族下界见证允许随整数 $N$ 变化。每个见证仍须实现真实读出、相邻初态和整个伴随矩阵的 $G$ 守恒。

## 已审域及公式

$\sigma>2$ 时，设 $U$ 为加入算术约束前的可实现频率内域，
\[
b(\alpha)=\inf_{h\ne0}\|h\|_\infty^\sigma\|h\cdot\alpha\|_{\mathbb T}.
\]
存在 $\alpha_0\in U$ 使 $b(\alpha_0)>\kappa$ 的严格见证域，已有对所有充分大整数 $N$：
\[
\sup_{\mathfrak F_2(\mathcal P),\,V>0}D_N^2/V^2
\asymp_{\mathcal P}
\sup_{\mathfrak F_2(\mathcal P)}D_N^2
\asymp_{\mathcal P}M_N^{2\sigma}/N.
\]
该条件在源稿中等价于 $U\cap\{b\ge\kappa\}$ 正测度。

$\sigma=2$ 时，若 $U\cap(0,1)^2$ 包含闭坐标方块，其 sup 半径为 $2^{1-m}$、整数 $m\ge4$，则
\[
0<\kappa\le2^{-6(52+4m)-34}
\]
下同式取指数 4，得到 $M_N^4/N$。允许原半径区间为单点。$m=4$ 时共同常数界为 $2^{-442}$。

加入算术约束前，能容纳独立频率对的几何充要条件为
\[
d\ge2,\quad L^2\ge d/g_+,\quad
[d\ge4\ \text{或}\ (g_-<g_+\ \text{且}\ L^2>d/g_+)].
\]
可行几何给出某个内域方块，但指定 $\kappa$ 的算术非空性仍要分别确认。

## 第一处缺口

对剩余固定非空元组给正确的族率，包含：

- $\sigma=2$ 的未覆盖共同 $\kappa$。
- $\sigma>2$ 在严格内域见证条件之外的极值常数。
- 原合同仍允许的边界专属实现域。

可以换见证构造；特定 tuned-shell 路线只是方法。完成一个新区间时按区间登记，继续保留其他元组。

## 执行和审查

先画参数域覆盖表，每格附实际非空证据和已审定理。新构造写清全部参数约束、共同常数、真实物理实现和对充分大整数的范围。

重点检查临界 $\sigma=2$ 的非可和 strip 问题、几何非空与算术非空、极值等号、整伴随守恒、可变族见证与固定系统、归一化分母 $V=0$。需要绝对率时说明物理幅度上下界。

## 起始原件

- `W/tasks/A_L1_L2_ALL_REMAINING.md` §10 与原附加域。
- `C/run07/arithmetic/primitive_shell_v01.md` 主定理及式 (1)。
- `C/run08/arithmetic/critical_primitive_v01.md`，式 (1)–(3)、(15)、§8。
- `C/run07/integration/accepted_results.json`。
- `C/run08/integration/accepted_results.json` 及 arithmetic 双审。
- `C/integration/AFAMILY_GENERAL_SIGMA_ACCEPTANCE_v01.json`。
- `C/integration/AFAMILY_SIGMA2_ACCEPTANCE_v01.json`。

**任务完成：** 原参数族全部剩余允许域得到完整分类和匹配率双审。A-L2.3 同时等待 A1 的固定根式两问。
