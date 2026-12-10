# M1：matched row 的完整联合极限与规定路径

**原题：** B3.3-universal、B3.3-paths。**原子项：** M-ALL、M-PATHS。先读 `00_COMMON.md`。

## 两个必须分别回答的问题

1. 对每个固定合法系统，是否对独立整数 $T,L$ 存在一致收敛尾？若原断言为假，给出同一个固定系统和明确的无界违例 $(T,L)$ 序列。
2. 原规定的 $L_T=\max(1,\lfloor c\log T\rfloor)$ 与 $L_T=\max(1,\lfloor cT^\beta\rfloor)$，$c>0$、$0<\beta\le1$，在新旧充分域之外如何分类？

一般联合命题的反例未必解决每条规定路径。source 的一般联合断言已有反例，按原题原件继承。

## 最新可用接口

在实际字符商空间上合并共振字符后，按最短词长定义
\[
D(k)=\max\bigl(\{1\}\cup\{|1-\chi(\alpha)|^{-1}:0<|\chi|\le k\}\bigr).
\]
采用 joint 式 (4) 的系数预算，任意实际正定 $G$、任意频率关系及有限因子均有
\[
\eta_K\le Ce^{-b\sqrt K}.
\]
两类特殊度量有 $Ce^{-bK}$。令一般情形 $p=1/2$，只在该两类中取 $p=1$：
\[
\log\log(e+D(k))=o(k^p)\ \Longrightarrow\ \text{固定系统任意联合尾收敛},
\]
\[
\log\log\log(e^e+D(k))=o(k^p)
\ \Longrightarrow\ \text{每条发散且 }L=O((\log T)^d)\text{ 的路径收敛}.
\]
这里 $d>0$ 固定。有限指数级逆除数增长已进入一般的第一个充分域。

设 $s_K=K\log(K+2)$、$V=\min(L,T^{1-c_0})$。在源稿规定的非深层区间，中段积分满足
\[
C\left[(\eta_K+e^{-s_K})\log(2L)
+e^{Cs_K}\left(L^{-1/2}+\frac{D(JK)V\log(2T)}{T}\right)\right].
\]
此处符号 $J,c_0$ 取源稿定义。其他积分段目前有相应定性控制；整项数值界由 P1 继续补足。

## 第一处缺口

对所有已审充分域之外的实际系统，证明完整一致尾，或构造合法固定反例；再覆盖原规定路径与尚未判定的等号域。某充分条件失效时，算法成败仍为待判。

## 执行与可选路线

先汇总有限闭包、共形/特殊度量、strip、深尾、第七轮截断 discrepancy 以及第八轮域的并集。主控可协调 P1 提供完整有序传播接口。可采用末槽连续深度协方差 $C/T$、夹层 $J$ 有限性或物理切向驱动，但这三者是方法选择，不增加原题。

全前缀全矩阵 $C\preceq K AHA^*$ 已被固定无理圆反例排除，甚至允许有限 $K$ 依赖系统。它不排除末槽 $C/T$ 或 matched row 收敛。改变分解或证明方法应保留这一准确事实。

## 送审重点

- 固定系统内的坏层序列，不能通过逐层改变频率构造。
- 层均值、密度一和“存在邻层”都要桥接到原指定层。
- 原算法的对角驱动、固定点修正和 query 归一化保留。
- 一般度量使用 $\sqrt K$ 版本；特殊类的 $K$ 版本明确标出条件。
- 常数对固定系统依赖与对参数族一致分开。
- 所用字符已按实际共振合并，保留有限因子。

## 起始原件

- `C/run08/joint/finite_drive_v01.md`，式 (4)、(6)、(9)，§1、§5。
- `C/run08/resonant/ideal_localization_v01.md`，式 (1) 及应用。
- `C/run08/frame/complex_orbit_v01.md` 与 `C/run08/integration/erratum.md`。
- `C/run07/joint/truncated_discrepancy_v01.md`。
- `C/integration/B_JOINT_LYAPUNOV_FACTORIZATION_ACCEPTANCE_v01.json`。
- `C/integration/B_JOINT_PHYSICAL_TANGENT_DRIVE_ACCEPTANCE_v01.json`。
- `W/tasks/B_DEPTH_ALL_REMAINING.md` 与最新余项各条旧证据。

**任务完成：** M-ALL 与 M-PATHS 分别给出覆盖原量词的结论，两名非作者审查。仅增加一个充分域时保持父题 PARTIAL。
