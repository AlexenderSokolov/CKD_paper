# Q1 实际源端点的中阶耦合条件

## 声明

仍取[原实际混合核与真实读出](cobalt_fock_budget_v01/method_v01.md)，沿用[已审分块命题](director_low_high_source_response_v01.md)的记号。\(n\) 取充分大的正奇数，\(m\) 是不超过 \(2n/3\) 的最大正奇数，\(L\) 是字长至多 \(m\) 的部分，\(G\) 是 \(L\) 的正交补。再令 \(\ell\) 为不超过 \(n/3\) 的最大正奇数，\(h_{\le\ell}\) 和 \(h_{\mathrm{mid}}\) 分别为原全阶解 \(h=H_n(x)\) 的字长至多 \(\ell\) 与 \(\ell<|k|_1\le m\) 的投影。固定常数 \(C\) 可同时用于两个真实读出及四个反射块。

对每个 \(0\le x\le1\)，下列三项均有界
\[
 \|h_L\|+\|D_G^{-1}F_G\|+\|D_G^{-1}J^*h_{\le\ell}\|
 \le e^{Cn}(n!)^{1/3}.
\tag{1}
\]
剩余高阶响应由一项 \(D_G^{-1}J^*h_{\mathrm{mid}}\) 表示。特别地，若存在固定 \(C'\)，使两个真实读出在 \(x=1\) 和所有充分大的二倍奇阶 \(n=2^{k+1}-1\) 上满足
\[
 \|D_G^{-1}J^*h_{\mathrm{mid}}\|
 \le e^{C'n}(n!)^{1/3},
\tag{2}
\]
则同一真实最小源的全大预算距离满足 \(d_{\bar U_1}(R)\le C_\gamma R^{-\gamma}\)，对任意固定 \(0<\gamma<1/4\)。式 (2) 仍待证明。

## 证明

首先此前试探的能量界
\[
\langle h,T_nh\rangle\le\|U'\|^2,\qquad 0\le x\le1,
\]
依赖的是 \(x\) 在各源齐次层给出的权重至多 1。对字长 \(m\) 或 \(\ell\) 的完整实际子球应用 \(T_j\preceq T_n\) 及球逆界 \(\|T_j^{-1}\|\le14\,j!\mu^j\)，可得
\[
\|h_L\|\le \|U'\|(14 m!\mu^m)^{1/2},\qquad
\|h_{\le\ell}\|\le\|U'\|(14 \ell!\mu^\ell)^{1/2}.
\tag{3}
\]

直接高阶右端从 \(p=m+1\) 的偶数阶源开始。仍以 \(\nu=11/2\)、
\(\|Y\|_\infty\le1\)、\(\|B\|_2\le5\) 及 \(\|C_p\|\le\nu^p/p!\) 得
\(\|F_G\|\le 10 \nu^{m+1}x^{(m+1)/2}/(m+1)!\)，对充分大 \(n\) 一致。\(x\le1\) 即可结合 \(\|D_G^{-1}\|\le14\,n!\mu^n\) 得
\(\|D_G^{-1}F_G\|\le e^{O(n)} n!/(m+1)!\le e^{O(n)}(n!)^{1/3}\)。

最后 \(T_n-T_m\) 在 \(L\oplus G\) 上为正的分块算子，其低块 \(A_{\rm tail}\) 从 \(m+2\) 阶的奇核开始，故
\(\|A_{\rm tail}\|\le C\nu^{m+2}/(m+2)!\)。由其 Schur 不等式
\(JD_G^{-1}J^*\preceq A_{\rm tail}\)，
\[
\begin{aligned}
\|D_G^{-1}J^*h_{\le\ell}\|
&\le \sqrt{\|D_G^{-1}\|\|A_{\rm tail}\|}\,\|h_{\le\ell}\|\\
&\le e^{O(n)}\sqrt{n!\,\ell!/(m+2)!}
 \le e^{O(n)}(n!)^{1/3}.
\end{aligned}
\]
末步用 \(\ell=n/3+O(1)\)、\(m=2n/3+O(1)\) 和 Stirling 公式。这证明 (1)。精确高阶方程给
\[
h_G=D_G^{-1}F_G-D_G^{-1}J^*h_{\le\ell}-D_G^{-1}J^*h_{\mathrm{mid}},
\]
因此 (2) 只需控制该中间字长带在实际全阶解中的贡献。

为传回原预算，令 \(x=1\)。由 (1)、(2)，全阶密度满足 \(\|H_n(1)\|\le e^{O(n)}(n!)^{1/3}\)。按[已审二倍奇阶匹配](cobalt_dyadic_transfer_v01.md)，取原物理逼近元 \(g_n=e^{-4}H_n(1)/b\)，其范数为 \(e^{n\log n/3+O(n)}\)。头部差在实际轨道评价为零，向闭特征空间投影后消失。合成奇尾给 \(e^{-n\log n/6+O(n)}\)，原导数源尾更小，故同一逼近元的真实 Fock 残差也至多 \(e^{-n\log n/6+O(n)}\)。按原相位系数合并两个真实分量可保留这些指数。

对给定 \(\gamma<1/4\)，选 \(a>1/3\) 使 \(2a\gamma<1/6\)，写 \(R_n=e^{a n\log(n+2)}\)。对 \(R_n\le R<R_{2n+1}\) 用第 \(n\) 阶逼近元。因 \(\log R_{2n+1}=2a n\log n+O(n)\)，得到上述全大预算结论。所用条件只涉及原实际源 \(x=1\) 的中阶混合响应。

| 冻结输入 | SHA-256 |
|---|---|
| [实际低阶与直接高阶响应](director_low_high_source_response_v01.md) | 245a9aa7a4a74624222e2c1bbf265d993dc70eed752811381390e86f06b32cad |
| [分块响应的独立复核](low_high_source_response_independent_review_v01.md) | e43b4d9230695250d48c8cabce564b1aa060482fdf0507fdb1f0b70bd65d4dd9 |
| [实际混合核与读出](cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
| [二倍奇阶与全预算论证](cobalt_dyadic_transfer_v01.md) | 9fa6623ea08f4de6f1cd6c050e8e909564d08303ee57ee745c52c7e613583376 |
| [二倍奇阶论证的独立复核](dyadic_transfer_independent_review_v01.md) | 588b8d184a532622451fad677d51a6ba6655836533ccbdc8f0779eea38f1b226 |

本推论待同版独立复核。式 (2) 仍是未证的一致估计。
