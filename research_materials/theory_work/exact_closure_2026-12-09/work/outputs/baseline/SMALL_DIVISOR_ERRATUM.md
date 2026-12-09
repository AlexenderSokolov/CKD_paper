# R0.2 黄金比频率的全整数小除数

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。

固定 $\alpha=(\sqrt5-1)/2$。对每个整数 $j\ge1$ 和每个 $\sigma\ge1$，
$$
\|j\alpha\|_{\mathbb R/\mathbb Z}>\frac1{3j}\ge\frac13j^{-\sigma}.
$$
旧诊断中的 $\kappa=1/\sqrt5$ 在 $j=1$ 失败。此时距离为 $(3-\sqrt5)/2$，严格小于 $1/\sqrt5$ 等价于 $3\sqrt5<7$，平方化为 $45<49$。

取距离 $j\alpha$ 最近的整数 $m$，令 $\alpha'=-(1+\sqrt5)/2$。因为 $\alpha+\alpha'=-1$、$\alpha\alpha'=-1$，
$$
(j\alpha-m)(j\alpha'-m)=m^2+jm-j^2.
$$
两个因子均非零，右边为非零整数，绝对值至少 1。同时
$$
|j\alpha'-m|\le j|\alpha'-\alpha|+|j\alpha-m|
\le \sqrt5\,j+1/2<3j .
$$
严格不等式使用 $\sqrt5<5/2$ 和 $j\ge1$。因此所有较大整数与 $j=1$ 同受一个常数控制。负整数按距离对称处理，零整数没有纳入条件。

黄金比示例在下游使用 $\kappa=1/3$。A1 的真实双频见证沿用各自已审的 $\kappa=7^{-3},\sigma=3$，B1 的定理保留给定有效 $\kappa$ 的陈述。上述证明只给可用常数。历史诊断见 [旧脚本](../../inputs/round2/results/A_L1_L2/A_propagation_norm_check.py) 和 [独立 B 审计](../../inputs/audit_round2/B_review.md)。[r0_exact_diagnostics.py](../checks/r0_exact_diagnostics.py) 复算决定性有理比较。新稿等待两位非作者复核。
