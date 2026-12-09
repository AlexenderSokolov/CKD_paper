# C4.0 历史无限 Bessel 正零点壳与稀疏采样条件

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本页补齐 [既有球壳主入口](C4_established_shells.md) 缺少的无限 Bessel 例和静态覆盖条件。主入口仍保有 C4.1–.5 已审所绑定的字节。下列结论来自既有理论或其精确代入。

固定白化维数 $p$，令 $h=p/2$。对 $a>0$，以普通 Bessel 函数 $J_h$ 的第 $j$ 个正零点 $j_{h,j}$ 定义 $r_j=j_{h,j}/\sqrt a$，$j\ge1$。令
$$
F_a(s)=\sum_{k=0}^\infty\frac{(-as/4)^k}{k!(h+1)_k}.
$$
由 $J_h$ 的级数，对正实 $s$，$F_a(s)=\Gamma(h+1)\bigl(2/\sqrt{as}\bigr)^h J_h(\sqrt{as})$。于是所有 $F_a(r_j^2)=0$ 且 $F_a(0)=1$。径向权重逐项给
$$
\|F_a\|_{{\rm rad},p}^2
=\sum_{k\ge0}\frac{(a/2)^{2k}}{k!(h+1)_k}
=\Gamma(h+1)(2/a)^h I_h(a).
$$
相邻项之比为 $a^2/[4(k+1)(h+k+1)]$，所以对每个固定 $a>0$ 范数有限且正。结合一阶角分量接口，对同一真实 $W_g=BG^{-1/2}\pi_1$ 的静态平方缺口至少为
$$
\frac{\|W_g\|_{\rm HS}^2}{\Gamma(h+1)(2/a)^h I_h(a)} .
$$
该下界也适用于从这些完整壳任取的采样子集。有限壳亦同理：采样子集使特征闭张成缩小，投影剩余能量增加，完整壳 Gram 所给精确缺口成为采样缺口的下界。只有覆盖各完整壳的条件满足时使用完整壳的精确等式。[冻结理论快照 §6.13](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) · [NIST 普通 Bessel 级数](https://dlmf.nist.gov/10.2.E2) · [NIST 正零点](https://dlmf.nist.gov/10.21.i)

等差平方半径的超临界唯一性另外用 $r_j^2=j/\rho$。沿单位方向 $e$ 把原 Fock 评价分成 $E_e(t^2)+tO_e(t^2)$。逐阶 Cauchy–Schwarz 给 $E_e,O_e$ 为整函数，绝对值至多 $\|h_{\rm Fock}\|e^{|s|/2}$。在观察到 $\pm r_j e$ 时，两部在 $j/\rho$ 同时为零。代入 $(z+1)/\rho$ 后在全部非负整数为零，且闭右半平面有限指数型、虚轴型至多 $1/(2\rho)<\pi$，因而满足 Carlson 的严格唯一性条件。坐标轴只需要奇部来检出一次系数，完整球面沿全部方向应用奇偶两部。原等差临界采用 $F_J(s)=\operatorname{sinc}(s/2)\prod_{j=1}^J(1+s/(2\pi j))^{-1}$，有限负零点可去，全部正零点保留，大圆界为 $O(R^{-J-1}e^{R/2})$。系数平方乘径向权重为 $O(k^{p/2-2J-1})$，$J>p/4$ 给严格可和性。这里的 $J$ 只属于历史等差临界见证。[冻结勘误 D.2–D.3](../../inputs/round2/inputs/audit/CKD_Proof_Corrections_2026-12-07.md) · [Carlson 定理陈述](https://people.maths.ox.ac.uk/pila/carlson.pdf)

E09 的已审修正按 C0 旧正文的版本引用，HIST-C3-SHELLS 与 REVIEW-C3-SPARSE 的旧规范写回状态参见 [R0.4](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md)。本轮交替偏移球壳的 [相图](C4.md) 使用另一正零点序列、临界见证和论证，均依本轮两个独立审查。
