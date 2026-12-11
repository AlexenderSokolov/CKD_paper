# Q1 中阶频带混合响应：精确 Jacobi 公式、源阶子域与剩余缺式

作者：chat_59c71ae3-8c60-a0e3-0a3e-9f2595c81cf1，Codex。日期：2026-12-11。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。

**本次结果。** 对实际中阶频带，给出保持 Haar／Jacobi 范数的精确有限矩阵公式。在整个 $0\le x\le1/(2\sqrt n)$ 上，源多项式中 $x^r$ 次数满足 $r\ge\lceil n/9\rceil$ 的部分，经全逆、投影到中阶、再混合进高频的完整响应，已有 $e^{O(n)}(n!)^{1/3}$ 上界。这与直接高阶右端 $F_G$ 的 $1/6$ 界不同。

**未解决部分。** 较低源阶 $0\le r<\lceil n/9\rceil$ 对中阶频带的实际混合响应仍未闭合。$x=0$ 对应其中 $r=0$，本文把其缺口精确写为实际常数矩向量的高阶 Jacobi 过滤估计，但没有证明该估计。全中阶混合界及无条件 Q1 距离率仍不可宣布。

证明状态：第 3–5 节是完整作者推导，待非作者核验；第 6 节是第一待证输入。本文不重证已有低阶能量界，不进行有限节点或 Bernstein 符号扫描。

## 1. 冻结输入

共享根为 `E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/`。下表路径相对 `results/Q1/`，哈希均由本席实际计算并读取相应正文。

| 输入 | 实际 SHA-256 | 用途 |
|---|---|---|
| [director_low_high_source_response_v01.md](director_low_high_source_response_v01.md) | `245a9aa7a4a74624222e2c1bbf265d993dc70eed752811381390e86f06b32cad` | 主任务分块、实际源和 Schur 界 |
| [low_high_source_response_independent_review_v01.md](low_high_source_response_independent_review_v01.md) | `e43b4d9230695250d48c8cabce564b1aa060482fdf0507fdb1f0b70bd65d4dd9` | 已接受界的准确适用域 |
| [director_four_parity_gram_v02.md](director_four_parity_gram_v02.md) | `a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a` | 实际四块、共同右端和实际权重 |
| [jacobi_uniform_source_attempt_v01.md](jacobi_uniform_source_attempt_v01.md) | `2509994ada11b57d86b15ba09d971daca175d010688264c0c126cb611b1e1da0` | Jacobi 正交基和 Bernstein 矩坐标 |
| [jacobi_uniform_source_independent_review_v01.md](jacobi_uniform_source_independent_review_v01.md) | `fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e` | 采用其实际绑定的上述正文；不采用其中未复得的另一个委派哈希 |
| [cobalt_attenuated_source_nodes_v01.md](cobalt_attenuated_source_nodes_v01.md) | `f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad` | 实际齐次源 $U'_j$ 与 Fock 尾 |

本文采用这些同版输入，不使用有限负矩认证作为全阶结论。实际工作树 HEAD 为 `be1fcf35bd4236b2c1d756640f62496463edfc7b`。仅新增本文，不修改输入、提交或配置。

## 2. 频带、源阶和两种指标

保留原立方双频、实际混合度量、真实 $B=e^{-r(\theta)}$ 和两种读出。固定一个实际四反射块 $(u,v)$。置 $n=2N+1$，$m$ 为不超过 $2n/3$ 的最大正奇数，$\ell$ 为不超过 $n/3$ 的最大正奇数；以下取充分大奇数 $n$。在原 Fourier 字长上定义

$$
K=\{|k|_1\le\ell\},\quad
U=\{\ell<|k|_1\le m\},\quad
G=\{m<|k|_1\le n\}.
$$

这里 $U$ 是本任务中阶频带。$\ell$ 与 $n/3$ 之间没有其它允许的奇字长，故它对应任务的 $n/3<|k|_1\le m$。记 $P_K,P_U,P_G$ 为这些正交坐标的选取矩阵，$L=K\oplus U$。

另用 $r$ 表示**源多项式次数**，其 Fock 层为 $2r+1$：

$$
F_{n,x}=E_{\le n}^*V_{n,x},\qquad
V_{n,x}=\bigoplus_{r=0}^{N}x^rU'_{2r+1},\qquad h(x)=T_n^{-1}F_{n,x}.
$$

源阶 $r$ 与 Fourier 字长 $|k|_1$ 不是同一指标。本文控制的是指定源阶经过实际全逆后落到整个 $U$ 频带、再耦合到 $G$ 的响应。

## 3. 实际中频混合响应的精确 Jacobi／Bernstein 公式

### 3.1 真正正交的频带坐标

沿用 $s=\cos^2\phi,t=\cos^2\psi$、$\theta_1=\phi+\psi,\theta_2=\phi-\psi$，以及

$$
d\nu_u(s)=s^{1-u}(1-s)^u\frac{ds}{\pi\sqrt{s(1-s)}},
\qquad \nu_{uv}=\nu_u\otimes\nu_v.
$$

在块空间中使用正交归一基

$$
\Psi_{ab}(s,t)=2q_{u,a}(s)q_{v,b}(t),\quad 0\le a,b\le N,
$$

$$
q_{0,a}(s)=T_{2a+1}(\sqrt s)/\sqrt s,\qquad
q_{1,a}(s)=U_{2a}(\sqrt s).
$$

经实际等距 $W_{uv}$ 后，基函数的两个角频率为 $2a+1,2b+1$。原字长是 $2\max(a,b)+1$。因此上述三个频带对应

$$
K:\max(a,b)\le(\ell-1)/2,\quad
U:(\ell-1)/2<\max(a,b)\le(m-1)/2,
$$

$$
G:\max(a,b)>(m-1)/2.
$$

这是按 Jacobi 系数作的正交投影，不是按非正交 Bernstein 系数直接裁剪。

### 3.2 实际算子的坐标矩阵

令 $\mathcal B_N$ 为不带二项式归一化的 $B_{N,i}(s)B_{N,j}(t)$ 列向量，$B_{N,i}(s)=s^{N-i}(1-s)^i$。定义可逆的实矩阵 $C_N$，使

$$
\Psi=C_N\mathcal B_N.
$$

其行系数由已审公式 $q_{u,a}=\sum_i(-1)^i\binom{2a+1}{2i+u}B_{a,i}$ 升阶并张量化得到。记实际核的 Bernstein 系数矩阵为

$$
M_N^{uv}=\sum_{k=0}^{N}E_{N,k}D_k^{uv}E_{N,k}^{\mathsf T},
$$

$$
(D_k^{uv})_{ij,ij}
=[X^{2i+u}Z^{2j+v}]
\frac{(11/2+(9/2)X+(7/2)Z+(5/2)XZ)^{2k+1}}{(2k+1)!}.
$$

两项升阶系数为 $\binom{N-k}{i-a}\binom{N-k}{j-b}$。$M_N^{uv}>0$；以下略去 $uv$。

若 $\alpha$ 是多项式的 Jacobi 正交系数，$q$ 是其 Bernstein 带权矩，则

$$
q=C_N^{-1}\alpha.
$$

证明：写 Bernstein 的实际 Gram 为 $W_N$，则 $C_NW_NC_N^{\mathsf T}=I$，故 $W_NC_N^{\mathsf T}=C_N^{-1}$。所以实际算子在正交坐标中的矩阵恰为

$$
A_N=C_N^{-\mathsf T}M_NC_N^{-1}. \tag{1}
$$

设右端共同多项式的 Bernstein 系数为 $c_N(x)$。全阶解的正交系数为

$$
\alpha(x)=C_NM_N^{-1}c_N(x). \tag{2}
$$

用 $A_{GH}=P_GA_NP_H^{\mathsf T}$、$D=A_{GG}$ 表示真压缩，任务中阶混合响应在 $G$ 的正交系数精确为

$$
\boxed{Z_U(x)=D^{-1}A_{GU}P_UC_NM_N^{-1}c_N(x).} \tag{3}
$$

其 Euclidean 范数就是实际 Haar 块范数。因此式 (3) 没有用普通多项式系数范数替代实际范数，也没有把压缩逆当成全逆的压缩。

### 3.3 保留真实 $B$ 的每一源阶

可把 $c_N(x)=\sum_{r=0}^{N}x^rc_{N,r}$ 完全写出。令

$$
F(X,Z)=11/2+(9/2)X+(7/2)Z+(5/2)XZ,
\quad a^{\rm e}_{r,ij}=[X^{2i}Z^{2j}]F^{2r}/(2r)!,
$$

$$
\eta_{r,i}(a)=\int_0^1B_{r,i}(s)e^{-as}\frac{ds}{\pi\sqrt{s(1-s)}}.
$$

则

$$
c_{N,r}=E_{N,r}\bigl(e^{3/2}a^{\rm e}_{r,ij}
\eta_{r,i}(1)\eta_{r,j}(2)\bigr)_{ij}. \tag{4}
$$

这由实际 $B=e^{3/2}e^{-s-2t}$ 得出，四块共用 $c_N(x)$，各自的 $C_N,M_N$ 保持对应权重。定义线性映射

$$
\mathcal R_{N,U}:=D^{-1}A_{GU}P_UC_NM_N^{-1},
$$

便有 $Z_U(x)=\sum_{r=0}^{N}x^r\mathcal R_{N,U}c_{N,r}$。这给出了中频问题的逐源阶精确公式。

## 4. $x=0$：过滤后的常数矩与准确缺式

此时 $c_N(0)=\mu_Bb_N$，$b_{N,ij}=\binom Ni\binom Nj$，$\mu_B=\int Bdm>0$。记 $q_N=M_N^{-1}b_N$。全阶解的高频系数为 $\alpha_G(0)=\mu_BP_GC_Nq_N$。

把全方程投影到 $G$。因 $F_G(0)=0$，有精确恒等式

$$
\boxed{Z_U(0)=-\mu_BP_GC_Nq_N
-D^{-1}A_{GK}\,\mu_BP_KC_Nq_N.} \tag{5}
$$

第二项是任务已支付的 $|k|_1\le\ell\approx n/3$ 混合响应，具有 $e^{O(n)}(n!)^{1/3}$ 界。因此在 $x=0$，本任务目标与下面的实际过滤矩估计等价（允许改变固定指数常数）：

$$
\boxed{\|P_GC_NM_N^{-1}b_N\|_2
\le e^{Cn}(n!)^{1/3}.} \tag{6}
$$

展开后它要求控制 $\max(a,b)>(m-1)/2$ 的那些带交错符号的 Jacobi 行：

$$
\sum_{\max(a,b)>(m-1)/2}
\left|\sum_{i,j}(C_N)_{ab,ij}(M_N^{-1}b_N)_{ij}\right|^2
\le e^{C'n}(n!)^{2/3}. \tag{7}
$$

式 (7) 是本次在常数节点留下的首个缺式。已知正总质量 $e^{-16}\le b_N^{\mathsf T}q_N\le1/\lambda_{uv}$，没有控制这些交错高阶行。全阶能量给出的仍是 $1/2$ 指数。

此前总变差方法能给一个充分条件：若 $\sum b_{N,ij}|(q_N)_{ij}|\le e^{Cn}(n!)^{1/3}$，则已审指数矩反演界推出式 (6)。反过来，式 (6) 与已审 $h_L(0)$ 的 $1/3$ 界合并，也控制全响应并给相同指数的总变差界。因此这里没有凭坐标改写消除原先的变号矩障碍；式 (7) 明确了当前真正需要估计的高阶组合。

## 5. 新的可控子域：高源阶经中频的完整混合路径

这一节的频带始终为整个 $U$；只按实际源阶作分解，不缩小 Fourier 中阶范围。

置 $\nu=11/2$、$\mu=32/55+32/63$。采用已审完整逆及同一 Schur 界。对于任意实际 Fock 源 $V$，令 $h^V=T_n^{-1}E_{\le n}^*V$。已有低阶投影能量界给

$$
\|\Pi_Lh^V\|\le\sqrt{14m!\mu^m}\,\|V\|.
$$

对充分大 $m$，奇核尾给 $\|A_{\rm tail}\|\le2\nu^{m+2}/(m+2)!$，而 $\|D_G^{-1}\|\le14n!\mu^n$。因此同一 Schur 估计与 $\|\Pi_Uh^V\|\le\|\Pi_Lh^V\|$ 合用，得到

$$
\|D_G^{-1}J^*\Pi_Uh^V\|
\le a_n\sqrt{n!}\,\|V\|, \tag{8}
$$

$$
a_n=\frac{\sqrt{392}\,\mu^{(n+m)/2}\nu^{(m+2)/2}}
{\sqrt{(m+1)(m+2)}}=e^{O(n)}.
$$

这只是引用已有估计并保留源范数，不重新证明低阶能量方法。改进来自接下来的真实 Fock 源尾，而非把 $h_L$ 换成另一个解。

取整数 $R$，$5\le R\le N$，定义

$$
V_{\ge R}(x)=\bigoplus_{r=R}^{N}x^rU'_{2r+1},\qquad
h^{\ge R}(x)=T_n^{-1}E_{\le n}^*V_{\ge R}(x).
$$

由已审真实源界 $\|U'_j\|\le5j\nu^{(j-1)/2}/\sqrt{j!}$，平方主项在允许的奇阶 $j\mapsto j+2$ 的比为

$$
\nu^2\frac{j+2}{j^2(j+1)}\le\frac{13}{48}<\frac12
\qquad(j\ge11).
$$

所以以 $j_0=2R+1$ 计，$0\le x\le1$ 时 Fock 正交性给

$$
\|V_{\ge R}(x)\|
\le10(2R+1)\frac{\nu^Rx^R}{\sqrt{(2R+1)!}}.
$$

响应向量本身不被假定正交。代入式 (8)，获得可直接核对的严格上界

$$
\boxed{\|D_G^{-1}J^*\Pi_Uh^{\ge R}(x)\|
\le10(2R+1)a_n\nu^Rx^R
\sqrt{\frac{n!}{(2R+1)!}}.} \tag{9}
$$

现在取 $R=\lceil n/9\rceil$，对充分大奇数 $n$ 有 $5\le R\le N$。在任务给定的整个区间 $0\le x\le1/(2\sqrt n)$，右侧的对数阶乘主项为

$$
\frac12\log n!-\frac12\log(2R+1)!-\frac R2\log n
=\frac13n\log n+O(n)
=\frac13\log n!+O(n).
$$

因而无条件得到

$$
\boxed{\|D_G^{-1}J^*\Pi_Uh^{\ge\lceil n/9\rceil}(x)\|
\le e^{Cn}(n!)^{1/3},\quad
0\le x\le\frac1{2\sqrt n}.} \tag{10}
$$

这条界控制的是高源阶经全逆后的中阶混合项。首个源 Fock 阶约为 $2n/9$，无需等到源阶超过 $m\approx2n/3$。它与直接高阶 $D_G^{-1}F_G$ 界作用于不同路径。在 $x=0$，这些高源阶项全部为零，故式 (10) 不会填补常数节点的缺口。

## 6. 指定 $x$ 区间的最小剩余门槛

设 $R=\lceil n/9\rceil$。由精确式 (3)–(4) 及式 (10)，完整中阶混合目标只剩

$$
\boxed{\left\|\sum_{r=0}^{R-1}x^r
\mathcal R_{N,U}c_{N,r}\right\|_2
\le e^{Cn}(n!)^{1/3}} \tag{11}
$$

对全部所需后续二倍奇阶、四块及指定节点一致成立。证明在整个区间成立当然更强，但不能由常数节点自动推得。

一个充分但非必要的逐源阶条件是

$$
\|\mathcal R_{N,U}c_{N,r}\|_2
\le e^{Cn}(n!)^{1/3}(2\sqrt n)^r,
\qquad0\le r<R, \tag{12}
$$

其中 $C$ 不得随 $r,n$ 改变；$R$ 项求和的因子可以吸收到 $e^{O(n)}$。直接证明实际加权和 (11) 可以保留响应之间的抵消，不必强求 (12)。

现成的逐源阶估计来自式 (8)：

$$
\|\mathcal R_{N,U}c_{N,r}\|_2
\le5(2r+1)a_n\nu^r
\sqrt{\frac{n!}{(2r+1)!}}. \tag{13}
$$

乘上 $x^r\le(2\sqrt n)^{-r}$，在 $r=\tau n+O(1)$ 时，式 (13) 的阶乘指数为 $1/2-3\tau/2$。它恰在 $\tau\ge1/9$ 达到所需 $1/3$，对 $0\le\tau<1/9$ 仍不足。因此本次高源阶切割的阈值不是有限扫描推测，而是这个严格上界账项的准确交点。

对每个固定小 $r$，已有界仍接近 $(n!)^{1/2}$；小 $x$ 只给多项式于 $n$ 的衰减，不能支付 $1/2$ 到 $1/3$ 的阶乘差。尤其 $r=0$ 没有任何衰减因子。未知之处是这些真实低源阶通过实际 $M_N^{-1}$ 形成的带符号 Jacobi 过滤，不能由右端正系数或总能量来替代。

## 7. 交付、限制和下一项最小任务

已完成：式 (3)–(4) 的实际中频精确公式；式 (5)–(7) 的常数节点过滤矩接口；式 (9) 的显式源尾混合界；式 (10) 对全部高源阶 $r\ge\lceil n/9\rceil$ 在指定整个 $x$ 区间的统一 $1/3$ 控制。

未完成：式 (11)，其中首先包含 $r=0$ 的式 (7)。下一项最小分析任务是估计实际 $q_N=M_N^{-1}b_N$ 在高阶 Jacobi 行 $P_GC_N$ 下的平方和，或在低源阶的共同右端上直接证明式 (11)。全阶原命题尚无新增无条件次临界结论，也不能据此调用 $\gamma<1/22$。

本次为有界解析尝试，仅核对输入哈希、坐标恒等式、明确的奇阶比值和阶乘指数，没有重复半阶能量证明、有限节点扫描或负矩认证。新公式和界是作者推导，尚待独立非作者核验。唯一新增文件为本文，冻结输入与其他席文件均保留。
