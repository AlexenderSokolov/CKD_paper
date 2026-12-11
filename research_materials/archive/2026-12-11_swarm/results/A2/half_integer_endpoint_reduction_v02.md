# A1/A2 固定半整数频率与固定根式对的普通端点

## 对象与定理

对 \(\beta\in\mathbb R^2\)，令
\[
\lambda_d(\beta)=\liminf_{\|h\|_\infty\to\infty}
 \|h\|_\infty^2\|h\cdot\beta\|_{\mathbb T},
\qquad
\|u\|_{\mathbb T}=\min_{p\in\mathbb Z}|u-p|.
\]
固定整数 \(n\ge60\)，设 \(m=n+1\)、\(A=2^m\)、\(B=3^m\)，并记
\[
a=\sqrt2/A,\quad b=\sqrt3/B,\quad
\kappa_*=(4+3a+b)^{-1},\quad
\alpha_*=(\kappa_*,(2+a)\kappa_*),\quad \beta_0=(\sqrt2,\sqrt3).
\]

**定理。** 在固定 \(n\) 时，
\[
\frac{\kappa_*}{49\cdot54^m}\lambda_d(\beta_0)
\ \le\ \lambda_d(\alpha_*)\
\le\ 16\cdot9^m\kappa_*\lambda_d(\beta_0).
\tag{1}
\]
因此这两个端点同为正或同为零。两个比较常数都允许依赖固定的 \(n\)。

## 证明

### 双向整数坐标及齐次高度

对 \(h=(h_1,h_2)\)、\(p\in\mathbb Z\)，令
\[
(u,v,p)=(h_1+2h_2-4p,h_2-3p,p).
\]
此变换及其逆矩阵分别为
\[
T=\begin{pmatrix}1&2&-4\\0&1&-3\\0&0&1\end{pmatrix},
\qquad T^{-1}=\begin{pmatrix}1&-2&-2\\0&1&3\\0&0&1\end{pmatrix}.
\]
行列式为 \(1\)，故它在整数三元组上双射。令 \(J=AB=6^m\)，则
\[
h\cdot\alpha_*-p
 =\kappa_*(u+va-pb)
 =\frac{\kappa_*}{J}(M+g_1\sqrt2+g_2\sqrt3),
\quad (M,g_1,g_2)=(Ju,Bv,-Ap).
\tag{2}
\]
像子格为 \(\Lambda=J\mathbb Z\times B\mathbb Z\times A\mathbb Z\)，指数 \(JBA=36^m\)，并且 \(J\mathbb Z^3\subset\Lambda\)。取 \(J\) 倍再送回是从任意根式三元组构造反向整数三元组的具体方法。

这条满秩线性变换也给出齐次高度双向控制。若 \(K=\max(|M|,|g_1|,|g_2|)\)、\(K'=\max(|h_1|,|h_2|,|p|)\)，则从正向公式有 \(K\le7JK'\)。反向用
\[
|u|\le K/J,\quad |v|\le K/B,\quad |p|\le K/A
\]
及 \(h_2=v+3p\)、\(h_1=u-2v-2p\) 得 \(K'\le (1/J+2/B+3/A)K\)。下面进一步使用最近整数来控制式 (1) 所需的二维高度。

\(1,\sqrt2,\sqrt3\) 的有理独立性可由 \(\mathbb Q(\sqrt2,\sqrt3)\) 的两个独立变号看出。由式 (2) 及整数变换可逆，\(1,\alpha_{*,1},\alpha_{*,2}\) 也有理独立。任一这类频率的 \(\lambda_d\) 都有限。具体地，将 \((Q+1)^2\) 个 \(h\cdot\beta\bmod1\)（\(0\le h_i\le Q\)）放进 \(Q^2\) 个等距半开区间，得到非零高度至多 \(Q\) 的差 \(h\)，使 \(\|h\cdot\beta\|_{\mathbb T}\le Q^{-2}\)。随着 \(Q\to\infty\)，这些差的高度趋于无穷，因为每个有限高度集合上的非零残差都有正最小值。

### 从半整数频率到根式对

取一列 \(H=\|h\|_\infty\to\infty\)，使 \(H^2\|h\cdot\alpha_*\|_{\mathbb T}\to\lambda_d(\alpha_*)\)，并取最近整数 \(p\)。由于 \(\alpha_{*,1}+\alpha_{*,2}<1\)，有 \(|p|\le2H\)，从而 \(|v|\le7H\)。式 (2) 所得根式对的整数高度 \(H_0=\max(|Bv|,|Ap|)\le7BH\)。同时 \(H_0\to\infty\)：若在无穷子列上 \(v,p\) 有界，由 \(u+va-pb\to0\) 得 \(u\) 有界，继而 \(h\) 有界，与 \(H\to\infty\) 冲突。

因 \(\|g_1\sqrt2+g_2\sqrt3\|_{\mathbb T}\le|M+g_1\sqrt2+g_2\sqrt3|\)，在该序列上有
\[
 H_0^2\|g_1\sqrt2+g_2\sqrt3\|_{\mathbb T}
 \le (7B)^2 J\,\kappa_*^{-1} H^2\|h\cdot\alpha_*\|_{\mathbb T}.
\]
取下极限即得 \(\lambda_d(\beta_0)\le49\cdot54^m\kappa_*^{-1}\lambda_d(\alpha_*)\)。

### 从根式对到半整数频率

取一列 \(H_0=\|g\|_\infty\to\infty\)，使 \(H_0^2\|g\cdot\beta_0\|_{\mathbb T}\to\lambda_d(\beta_0)\)。取整数 \(M_0\) 使 \(|M_0+g\cdot\beta_0|=\|g\cdot\beta_0\|_{\mathbb T}\)。把 \(J(M_0,g_1,g_2)\) 送入 \(\Lambda\)，再由式 (2) 逆行得到 \((u,v,p)=(M_0,A g_1,-B g_2)\)，以及
\[
h_1=M_0-2A g_1+2B g_2,\qquad h_2=A g_1-3B g_2,\qquad
h\cdot\alpha_*-p=\kappa_*(M_0+g\cdot\beta_0).
\tag{3}
\]
由 \(|M_0|\le4H_0\) 和 \(B\ge A+2\)（\(m\ge61\)），有
\(\max(|h_1|,|h_2|)\le4B H_0\)。式 (3) 右侧趋于零，故 \(p\) 最终就是最近整数。当 \(h=0\) 时，足够小的残差迫使 \(p=0\)，继而式 (2) 使 \(g=0\)，所以该序列最终 \(h\ne0\)。若 \(H=\|h\|_\infty\) 在无穷子列上有界，则 \(p\) 有界，式 (2) 的反向运算使 \(g\) 有界，仍矛盾。于是 \(H\to\infty\)。

再由 (3)，
\[
 H^2\|h\cdot\alpha_*\|_{\mathbb T}
 \le(4B)^2\kappa_* H_0^2\|g\cdot\beta_0\|_{\mathbb T}.
\]
取下极限得到式 (1) 的上界。

## 和原物理端点的关系

固定 A1 两频 \((\sqrt2-1,2-\sqrt3)\) 通过坐标变号与整数平移得到 \(\beta_0\)，这些操作保持 \(\lambda_d\)。对该非共振频率，令 \(d(Q)=\min_{0<\|h\|_\infty\le Q}\|h\cdot\beta\|_{\mathbb T}\)。取 \(Q=\|h\|_\infty\) 得 \(\liminf_Q Q^2d(Q)\le\lambda_d(\beta)\)。反向取盒内最小化子 \(h_Q\)，上面的格点抽屉论证给 \(d(Q)\to0\)，所以 \(\|h_Q\|_\infty\to\infty\)。由 \(\|h_Q\|_\infty^2 d(Q)\le Q^2 d(Q)\) 得反向不等式。因此 A1 的盒距端点是同一个算术条件。应用原 A1 的物理判据时，保持该固定轨道、实际 \(G\)、真实读出 \(W_g=BG^{-1/2}\pi_1\)、原相邻状态和单遍迭代协议。

半整数频率取原族 \(\sigma=n+1/2,\ \kappa=\kappa_*\)。其坐标置换与变号保持 \(\lambda_d\)。物理回接须核准冻结的半整数极值稿、\(d\ge4,\ L^2\ge d/g_+\) 及其余合法参数、实际双旋转几何与允许半径、真实相邻初态及物理读出。族上界还需要同一冻结族上的统一谱常数，族下界需要一条合法实现满足对应的真实读出条件。式 (1) 给出共同的算术输入。共同端点的正性或零性待解。

## 输入与版本

| 冻结输入 | SHA-256 |
|---|---|
| [任务原题](../../03_PROOF_TASKS.md) §5 | 26956b186742f855976345340ed7a3a3cf8633f1e518d244437f9a8f33d06fd5 |
| [算术评议](../../sources/review/arithmetic_review.md) §二 | 7709dc22079b0ec279bc87a7889ae63ad161fe244ccd6127981ae936fa2fb9fe |
| [半整数极值稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/pulsar/A2/half_integer_extremum_v01.md) | 5668fa39e63ff4937509565b83a224c900b1a079e68e099f154fa68c642981ac |
| [A1 实际端点稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_A1_algebraic_endpoint.md) | fe8a2560febeaabc06be238cfc7955f852eb21db692205cb6e3cc7e51aa60487 |
| [首稿核验记录](half_integer_endpoint_reduction_v01.md) | 50a9e7ade7dc800b09b1763e627297ff4ff2caa9c0d3e3c3cdcc934ed2ae8a7c |

v02 补齐正反向高度及量词，特别是子格逆向采用显式整倍数和原残差缩放，全文待非作者复核。
