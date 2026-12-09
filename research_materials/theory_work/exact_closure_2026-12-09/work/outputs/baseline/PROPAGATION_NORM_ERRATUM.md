# R0.1 加权最大诱导范数

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本文给出 B0/B1 辅助诊断的替换。B0 E03、B1 的解析行和不等式沿用原受审稿。

在实值或复化 Euclidean 输出块上，固定有限前缀 $T\ge1$，令 $A$ 是同一真实轨道的因果 matched row 核矩阵。$A_{ts}\ge0$，$A_{ts}=0$ 当 $s>t$，每行求和为 1。设 $\|u\|_*=\max_{1\le t\le T}\sqrt t\|u_t\|_2$，$S=\operatorname{diag}(\sqrt1,\dots,\sqrt T)$。则
$$
\|I-A\|_*=\max_{1\le t\le T}
\left(1-A_{tt}+\sum_{s<t}A_{ts}\sqrt{t/s}\right).
$$

把每个块变为 $v_t=\sqrt t\,u_t$ 得 $C=S(I-A)S^{-1}$。三角不等式给至多 $\max_t\sum_s|C_{ts}|$。取使最大值达到的行 $t_*$，固定单位输出向量 $e$，令 $v_s=\operatorname{sign}(C_{t_*s})e$，零系数位置可取零。该行输出的范数等于绝对行和，且输入最大块范数至多 1，故上界达到。$T=1$ 时矩阵为零。

## 真实二槽见证

取二维状态 \(x_t=R_{t\pi/2}e_1\)，$A_1=0$，$A_2=-I_2$，$B=[0,-I_2]$，$z_t=(x_t,x_{t-1})$，$G=(\log2/2)I_4$。相邻态余弦使 $z_t^\top Gz_t=\log2$，$z_2^\top Gz_1=0$。指数核中第二行前两项为 $(1,2)$，按 matched row 归一化后 $a=A_{21}=1/3$。由此
$$
C=\begin{pmatrix}0&0\\-\sqrt2\,a&a\end{pmatrix},\qquad
\|I-A\|_*=(1+\sqrt2)a,\qquad
\|C\|_{2\to2}=\sqrt3\,a .
$$
谱范数由唯一非零行的 Euclidean 长度给出。$\sqrt2>7/5$ 和 $\sqrt3<7/4$ 都可平方比较，故前者严格大于 $4/5$，后者严格小于 $7/12$。这是同一指数核与真实状态拼接上的有限精确见证。

替换旧 [A_propagation_norm_check.py](../../inputs/round2/results/A_L1_L2/A_propagation_norm_check.py) 中的“真 star 范数”、谱范数标签和大 T 幂迭代段，使用 [r0_exact_diagnostics.py](../checks/r0_exact_diagnostics.py) 的绝对行和计算。旧迭代反复作用 $C$，不等同于对 $C^*C$ 求最大特征值。新脚本的浮点行和仅用于诊断，二槽区分由有理比较验证。解析 B0/B1 继续引用 [B 审计](../../inputs/audit_round2/B_review.md) 和原受审正文 [B0](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md)、[B1](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md)。新稿等待两位非作者复核。
