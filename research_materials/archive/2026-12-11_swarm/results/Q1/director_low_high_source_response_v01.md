# Q1 低阶源与直接高阶源的分块响应界

## 原对象与命题

固定原立方双频、实际混合核、Haar 权重和两个真实读出分量。各奇反射块记
\[
C_p:\quad K_p(\theta,\varphi)=
 \frac{(w(\theta)^{\mathsf T}w(\varphi))^p}{p!},\qquad
T_n=\sum_{p\le n}C_p,\qquad
B=e^{-r}.
\]
对 \(Y=\cos\theta_1\) 或 \(Y=\sin\theta_1\)，沿用原衰减源
\[
F_{n,x}=Y\sum_{\substack{0\le p<n\\p\ {\rm even}}}x^{p/2}C_pB,
\qquad h=H_n(x)=T_n^{-1}F_{n,x}.
\tag{1}
\]
所有范数在实际 Haar Fourier 支撑上计算。由已审四块等距，这些等式也可逐个四反射块使用。

取正奇数 \(n\)，令 \(m\) 为不超过 \(2n/3\) 的最大正奇数。记 \(L\) 为当前块的字长至多 \(m\) 的子空间，\(G\) 为它在字长至多 \(n\) 空间内的正交补。对对应的投影 \(\Pi_L,\Pi_G\)，设
\[
h_L=\Pi_Lh,\quad h_G=\Pi_Gh,\quad
D_G=\Pi_G T_n|_G,\quad J=\Pi_L T_n|_G,\quad F_G=\Pi_GF_{n,x}.
\]
在 \(0\le x\le1/(2\sqrt n)\) 上，对两个真实读出及其四块存在固定常数 \(C\)，使所有充分大的奇数 \(n\) 都满足
\[
\|h_L\|\le e^{Cn}(n!)^{1/3},\qquad
\|D_G^{-1}F_G\|\le e^{Cn}(n!)^{1/6},
\qquad
h_G=D_G^{-1}F_G-D_G^{-1}J^*h_L.
\tag{2}
\]

因此若能在原判据要求的全部充分大二倍奇阶和两个真实读出上，证明
\[
\|D_G^{-1}J^*h_L\|\le e^{C'n}(n!)^{1/3}
\tag{3}
\]
对 \(r_n=1/(2\sqrt n)\) 的指定节点一致成立，则由原节点定理可得每个 \(0<\gamma<1/22\) 的全大预算距离率。式 (3) 是这一分块路线剩下的待证输入。

## 低阶响应的无条件界

记实际 Fock 评价的伴随为 \(E_{\le n}^*\)，并把实际源的齐次向量写作 \(U'_j\)。由受审节点稿的源配对恒等式，
\[
F_{n,x}=E_{\le n}^*V_{n,x},\qquad
V_{n,x}=\bigoplus_{\substack{1\le j\le n\\j\ {\rm odd}}}
                        x^{(j-1)/2}U'_j .
\]
\(0\le x\le1\) 时，齐次层正交给 \(\|V_{n,x}\|\le\|U'\|\)，右端为固定常数。于是
\[
\|E_{\le n}h\|^2
=\langle h,T_nh\rangle
=\langle E_{\le n}h,V_{n,x}\rangle
\le \|E_{\le n}h\|\,\|U'\|.
\]
取 \(T_m\) 嵌入大空间并在 \(G\) 上置零。其核所有 Fourier 模式都在原字长至多 \(m\) 的球内，且 \(T_n-T_m\) 是正算子。故
\[
\langle h_L,T_mh_L\rangle
\le \langle h,T_nh\rangle
\le\|U'\|^2 .
\]
按同版完整球逆界，\(\|T_\ell^{-1}\|\le14\,\ell!\mu^\ell\)，其中 \(\mu=32/55+32/63\)，对每个正整数 \(\ell\) 成立，并可限制到当前块。因此 \(\|h_L\|\le \|U'\|\sqrt{14\,m!\mu^m}\)。由 \(m=2n/3+O(1)\) 得式 (2) 的第一项。这一估计控制的是原全阶解的低阶投影。

## 直接高阶源的无条件界

\(YC_pB\) 的 Fourier 字长至多 \(p+1\)，故 \(p\le m-1\) 的项在 \(F_G\) 中消失。使用 \(\nu=11/2\)、\(\|C_p\|\le\nu^p/p!\)、\(\|B\|_2\le5\) 及 \(\|Y\|_\infty\le1\)。在四块中 \(Y\) 取相应单块因子时仍有这条上界。对所有充分大的 \(m\)，后续项与前项的比例至多 \(x\nu^2/((m+2)(m+3))\le1/2\)，所以
\[
\|F_G\|\le 10\,\frac{\nu^{m+1}}{(m+1)!}\,x^{(m+1)/2}.
\tag{4}
\]
\(G\) 上压缩的 \(D_G\ge (14\,n!\mu^n)^{-1}I_G\)，这是同一完整球逆界在子空间的二次型限制。合并 (4) 与 \(x\le1/(2\sqrt n)\)，得
\[
\|D_G^{-1}F_G\|
\le e^{O(n)}\,\frac{n!}{(m+1)!}\,n^{-(m+1)/4}
\le e^{O(n)}(n!)^{1/6}.
\]
最后一步来自 \(m+1=2n/3+O(1)\) 下的 Stirling 公式。这个估计等价于控制任意纯高阶测试 \(p\in G\) 上的比值
\[
\sup_{p\in G\setminus\{0\}}
\frac{|\langle F_{n,x},p\rangle|}{\|D_Gp\|}
=\|D_G^{-1}F_G\|.
\]
若使用全算子分母 \(\|T_np\|\)，因 \(\|T_np\|\ge\|D_Gp\|\)，也得到同样的纯高阶测试界。它覆盖 \(G\) 内所有线性组合。

## 剩下的混合响应

将 \(T_nh=F_{n,x}\) 投影到 \(G\) 得 \(J^*h_L+D_Gh_G=F_G\)，即式 (2) 的精确等式。此前几个界已经支付低阶响应和直接高阶源。由
\[
T_n-T_m=
\begin{pmatrix}
A_{\rm tail}&J\\
J^*&D_G
\end{pmatrix}\succeq0
\]
可得 \(JD_G^{-1}J^*\preceq A_{\rm tail}\)，且 \(A_{\rm tail}\) 的范数用奇尾给
\(\|A_{\rm tail}\|\le e^{O(m)}\nu^{m+2}/(m+2)!\)。由此现成的混合响应估计为
\[
\|D_G^{-1}J^*h_L\|
\le \sqrt{\|D_G^{-1}\|\|A_{\rm tail}\|}\,\|h_L\|
\le e^{O(n)}(n!)^{1/2}.
\]
它保留了原全阶的临界阶乘指数。式 (3) 只需对实际 \(h_L\) 成立。特别地 \(x=0\) 时 \(F_G=0\)，常数节点的全部高阶响应就等于 \(-D_G^{-1}J^*h_L\)。

若 (3) 得证，(2) 给原节点假设的 \(\beta=1/3,\ \delta=1/2\)，从而
\(a=\max(1/4,1/3+1/8)=11/24\)。已审节点定理给
\(0<\gamma<(1/2-a)/(2a)=1/22\)，适用于同一个真实最小源的全大实预算。相应真实预测半窗可按原距离率接口传递。当前已证明式 (2) 与混合响应的临界上界，式 (3) 仍开放。

| 冻结输入 | SHA-256 |
|---|---|
| [实际完整球逆界](cobalt_shell_inverse_v01.md) | 8dbfd8393ae26e3ad27c3c5c8eedfd71657eee475d48cdcd7b8434c623733da6 |
| [完整球逆界独立复核](director_shell_inverse_review_v01.md) | e7b056731c5a9880df429d68c65c15a6822a499ea8f6b63ee2f667a91b2f3436 |
| [实际衰减源节点判据](cobalt_attenuated_source_nodes_v01.md) | f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad |
| [节点判据独立复核](attenuated_source_nodes_independent_review_v01.md) | 66c486599a8e4741e0c14c4a30d53255c2567f4267f952a1096ace7dbf4279cf |
| [实际四块等距表示](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |

本稿待非作者同版复核。
