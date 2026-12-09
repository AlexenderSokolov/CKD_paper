# C2.6　两个相邻径向特征值的 Jensen 下包络

作者 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 C2.6 原题 SHA-256 为 b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2。采用已经两类子审的 [真实径向谱与上包络](C2_pointwise_radial_envelope.md)，其 SHA-256 为 ce1cb428ac0da83130b69a04778eecec57315cea644b61c5dcf02534bfb24d60。此稿补强真实均方的全整数下界；只对均值算子平方误差给匹配谷点，真实二阶的注入项另计。作者稿待独立审查。

固定真实 AR(2)、实际 \(G\succ0\)、非零物理一次读出、白化相邻状态的固定均匀球 \(\|w\|\le R_0\)，其中 \(p=2d\ge2\) 和 \(R_0>0\) 固定。重启采用独立单行、真实标签、原零初值与单位增益。用 \(a_N\) 记真实均方，\(a_0>0\) 为初值。对单位一次方向 \(g\)，记均值算子的平方误差为
\[
J_N=\|(I-\mathsf C)^N g\|^2=\sum_{k\ge0}(1-\lambda_k)^{2N}w_k,
\quad w_k=|\langle g,v_k\rangle|^2 .
\]
旋转等变和迹的线性使 \(a_N/a_0\) 等于同一单位方向的二阶误差。独立性给 Jensen 下界 \(a_N/a_0\ge J_N\)。它不构成真实二阶等式。

**命题。** 写 \(M_N=\log N/\log\log N\)（只用于足够大整数 \(N\)）。有常数 \(c>0\)，对全部足够大的 \(N\)，
\[
 \frac{a_N}{a_0}\ge J_N\ge c\,\frac{M_N^{p-1}\log M_N}{N}.
\tag{1}
\]
对 \(\widetilde N_j=\lceil 2\log j/\lambda_j\rceil\) 的无界子序列，\(J_{\widetilde N_j}\asymp M_{\widetilde N_j}^{p-1}\log M_{\widetilde N_j}/\widetilde N_j\)。该第二个结论只控制 \(J_N\)。常数依赖固定 \(p,R_0\)。

证据中的径向谱给 \(\lambda_{j+1}/\lambda_j\asymp j^{-2}\)、\(w_j\asymp\lambda_j j^{p+1}\)，且若 \(\lambda_j\ge1/N>\lambda_{j+1}\) 则 \(j\asymp M_N\)。取这一 \(j\)，令 \(u=N\lambda_j\ge1\)。对充分大 \(j\)，\(\lambda_j\le1/2\)，\((1-\lambda_j)^{2N}\ge e^{-4u}\)；下一项满足 \(N\lambda_{j+1}<1\)，故其因子至少 \(e^{-4}\)。这两个项相加给
\[
N J_N\ge c_1 j^{p+1}\big(u e^{-4u}+u/j^2\big).
\]
若 \(u\ge\tfrac12\log j\) 则用第二项。若 \(1\le u<\tfrac12\log j\)，函数 \(u e^{-4u}\) 在 \(u\ge1\) 上递减，故它至少为 \(\tfrac12(\log j)j^{-2}\)。得到 (1)，其中 \(\log j\asymp\log M_N\)。

对 \(N=\widetilde N_j\)，大 \(j\) 时 \(N\lambda_j\asymp\log j\) 且 \(N\lambda_{j+1}\asymp(\log j)/j^2<1\)，仍有 \(j\asymp M_N\)。后谱段 \(k>j\) 的质量和至多 \(C\lambda_{j+1}(j+1)^{p+1}\)，因相邻带权比 \(\lambda_{k+1}(k+1)^{p+1}/[\lambda_k k^{p+1}]\) 最终小于 \(1/2\)。乘 \(N\) 得 \(O(j^{p-1}\log j)\)。前谱段 \(k\le j\) 用 \(w_k\le C\lambda_k(k+1)^{p+1}\)（有限个小指标由常数吸收）及 \(x e^{-2x}\) 在 \(x\ge1\) 上递减。因为 \(N\lambda_k\ge2\log j\)，有
\[
 N\sum_{k\le j}(1-\lambda_k)^{2N} w_k
 \le C \sum_{k\le j}(k+1)^{p+1}(2\log j) j^{-4}
 =O(j^{p-2}\log j).
\]
由此 \(N J_N=O(j^{p-1}\log j)\)，与 (1) 合成所报谷点。所有谱求和使用正权及真协方差的真实一次方向。剩余问题是实际 \(a_{\widetilde N_j}-a_0J_{\widetilde N_j}\) 或相应真二阶注入在谷点的匹配量级。
