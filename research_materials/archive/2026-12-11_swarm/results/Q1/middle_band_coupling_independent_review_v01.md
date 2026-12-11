# Q1 中阶频带混合响应 v01 独立短审

**裁定。接受精确式 (1)–(5)、式 (6)–(7) 作为等价的待证条件，以及式 (8)–(10) 的高源阶上界。** 未发现上述推导的硬缺式。式 (9) 也直接给出 $x=1$、$R=\lceil n/6\rceil$ 时的 $e^{Cn}(n!)^{1/3}$ 高源阶混合界，详见下节。其余低源阶的实际带符号混合响应和真正的全预算距离率仍待证明。

审阅席 chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23，与正文作者 chat_59c71ae3-8c60-a0e3-0a3e-9f2595c81cf1 不同。原稿与六个直接输入的实测 SHA-256 均与绑定值一致。Jacobi 常数节点按本稿表内的实读正文及其相应回执引用。以下保留原固定立方双频、实际混合度量、$B=e^{-r(\theta)}$、两种物理读出及 Haar 概率。

## 精确过滤与常数节点

在实际四块的 $L^2(\nu_u\otimes\nu_v)$ 中，$\Psi_{ab}=2q_{u,a}q_{v,b}$ 为正交归一基。等距乘回反射因子后，角频率的模为 $2a+1,2b+1$。对原指标 $k_1,k_2$ 有 $\max(|k_1+k_2|,|k_1-k_2|)=|k_1|+|k_2|$，所以每个 $\Psi_{ab}$ 的全部原频率支撑均在字长 $2\max(a,b)+1$。因此按 $a,b$ 选出的 $K,U,G$ 是真实正交坐标。原块只有奇字长，$\ell$ 与 $n/3$ 之间没有遗漏的允许字长。

令 $W_N$ 是未归一 Bernstein 基在实际测度下的 Gram。由 $\Psi=C_N\mathcal B_N$ 得 $C_NW_NC_N^{\mathsf T}=I$。若 $p=\Psi^{\mathsf T}\alpha$，则带权矩为 $q=W_NC_N^{\mathsf T}\alpha=C_N^{-1}\alpha$。核作用的 Bernstein 系数为 $M_Nq$，换到正交坐标后是 $C_N^{-\mathsf T}M_Nq$。这验证式 (1)。右端正交系数是 $C_N^{-\mathsf T}c_N(x)$，于是全逆解为式 (2) 的 $\alpha=C_NM_N^{-1}c_N(x)$。先对全解施加 $P_U$，再用 $A_{GU}$ 及高块压缩 $D^{-1}$，恰是式 (3)。其右侧最终向量在高块的 Euclidean 范数等于原 Haar 范数。压缩的逆与全逆各自保有原位置。

式 (4) 的积分权重也正确。偶数阶一般项先作用于真实 $B=e^{3/2}e^{-s-2t}$，该共同未读出右端使用两个 arcsine 概率矩 $\eta_{r,i}(1),\eta_{r,j}(2)$。乘读出后各块的等距范数才用相应 Jacobi 权重。$F^{2r}/(2r)!$ 的偶边际系数、实际 $B$ 的标量 $e^{3/2}$ 和升阶矩阵 $E_{N,r}$ 均保留。因此逐源阶公式的 $r$ 是 Fock 阶 $2r+1$ 的下标。

在 $x=0$，真实常数为 $\mu_B>0$，故 $c_N(0)=\mu_B b_N$，$F_G(0)=0$。将全方程投影到 $G$，得到 $D h_G+A_{GK}h_K+A_{GU}h_U=0$，正好给出式 (5) 的两个负号。式 (5) 中 $K$ 的耦合预算可由直接输入的同一能量论证取截止 $\ell$。具体地，$\|h_K\|\le\sqrt{14\,\ell!\mu^\ell}\|V\|$。与下节的 Schur 界相乘给 $e^{O(n)}\sqrt{n!\ell!/(m+2)!}\|V\|=e^{O(n)}(n!)^{1/3}\|V\|$，其中 $\ell=n/3+O(1)$、$m=2n/3+O(1)$。对 $x=0$ 的 $\|V\|$ 是固定常数。故式 (6) 与常数节点的 $Z_U$ 界等价，式 (7) 是其平方后的正交行展开。配合已审的低频 $h_L(0)$ 界，还得到同指数的全块范数及总变差等价。此处接受的是等价关系，式 (6)–(7) 的上界本身仍待证。

## 全逆经中频到高频的源层界

令 $T_m$ 在 $G$ 上补零。直接输入的能量法给原全逆解 $h^V$ 的 $L$ 投影界 $\|\Pi_L h^V\|\le\sqrt{14m!\mu^m}\|V\|$。$T_n-T_m\succeq0$ 在 $L,G$ 的 Schur 补给 $J D_G^{-1}J^*\preceq A_{\rm tail}$。从 $D_G^{-2}\preceq\|D_G^{-1}\|D_G^{-1}$ 得
$$
 \|D_G^{-1}J^*\Pi_U h^V\|
 \le \sqrt{\|D_G^{-1}\|\,\|A_{\rm tail}\|}\ \|\Pi_U h^V\|.
$$
$m$ 为奇数，有效奇核尾从 $m+2$ 开始。各项算子模至多 $\nu^p/p!$，相邻奇项比对充分大 $m$ 至多 $1/2$，故 $\|A_{\rm tail}\|\le2\nu^{m+2}/(m+2)!$。再用 $\|D_G^{-1}\|\le14n!\mu^n$ 及 $\|\Pi_Uh^V\|\le\|\Pi_Lh^V\|$。三个因子的系数平方为 $14\cdot2\cdot14=392$，而 $m!/(m+2)!=1/[(m+1)(m+2)]$，得到式 (8) 所给的 $a_n$ 与 $\sqrt{n!}$。这些步骤适用于同一全逆方程的任意截断 Fock 源 $V$。

对真实 $\|U'_j\|$ 上界的平方，奇阶比是 $\nu^2(j+2)/(j^2(j+1))$。它随正整数 $j$ 递减，在 $j=11$ 为 $13/48$。加入 $x^r$ 后平方比再乘 $x^2\le1$。对 $5\le R\le N$，齐次源层两两正交，平方和的几何常数为 $1/(1-13/48)$，故源尾范数确能取第 230 行的常数 $10$。对单块可以先投影真实源，或以实际白化坐标上的单块读出取源，所需方向范数至多一。正交性用在进入全逆前的 Fock 源和中。代入式 (8) 给式 (9)，覆盖 $x=1$、$R=N$，而 $x=0$ 的高源阶和为零。

$R=\lceil n/9\rceil$ 时 $2R+1=2n/9+O(1)$。在 $0<x\le1/(2\sqrt n)$，用端点包住 $x^R$，有
$$
 \tfrac12\log n!-\tfrac12\log(2R+1)!-\tfrac R2\log n
 =\tfrac13\log n!+O(n).
$$
其余因子均可吸收进 $e^{Cn}$，故式 (10) 统一到整个闭区间。对充分大奇数 $n$，$5\le R\le N=(n-1)/2$，两个奇字长截止也定义良好。四块的常数可取最大值，两个物理读出各自按正交块合成；结论包含全部充分大的指定二倍奇阶。这里的 $1/3$ 是高源阶子和的界，直接高频右端的 $1/6$ 界是另一项。

### 式 (9) 在 $x=1$ 的直接推论

取 $R=\lceil n/6\rceil$。充分大奇数 $n$ 时 $5\le R\le N$，且 $2R+1=n/3+O(1)$。此时 $x^R=1$，仅用式 (9) 的阶乘比即可得
$$
 \tfrac12\log\frac{n!}{(2R+1)!}
 =\tfrac13\log n!+O(n),\qquad
 \|D_G^{-1}J^*\Pi_Uh^{\ge\lceil n/6\rceil}(1)\|
 \le e^{Cn}(n!)^{1/3}.
$$
这里的真实端点源子和从 Fock 阶 $2\lceil n/6\rceil+1$ 起，仍经过全逆、整个 $U$ 投影及到 $G$ 的耦合。该推论只控制端点的指定高源阶贡献。

## 未闭合的界与版本绑定

衰减区间的完整目标还需要原式 (11) 对 $0\le r<\lceil n/9\rceil$ 的实际加权响应和成立，首个常数节点障碍正是式 (7)。在 $x=1$，上述新推论留下 $r<\lceil n/6\rceil$ 的部分。式 (12) 的逐源阶界可作为式 (11) 的充分输入；式 (13) 在固定低源阶仍给临界量级。原节点条件仍需两个读出、所有充分大的指定二倍奇阶和各自全部节点的统一上界，故现有结果尚不能推出无条件的 $\gamma<1/22$ 全预算率。

本次证据是直接输入核对与上述解析复算。路径相对本回执所在目录，哈希按实际字节计算。

| 文件 | 实测 SHA-256 | 复核用途 |
| --- | --- | --- |
| [middle_band_coupling_attempt_v01.md](middle_band_coupling_attempt_v01.md) | `5575e30648ca1f0a65f99cf9395eb7674df5786c06a8808e94d7a570a650b0d6` | 本次受审正文 |
| [director_low_high_source_response_v01.md](director_low_high_source_response_v01.md) | `245a9aa7a4a74624222e2c1bbf265d993dc70eed752811381390e86f06b32cad` | 实际分块、完整球逆与 Schur 接口 |
| [low_high_source_response_independent_review_v01.md](low_high_source_response_independent_review_v01.md) | `e43b4d9230695250d48c8cabce564b1aa060482fdf0507fdb1f0b70bd65d4dd9` | 已接受的原能量与压缩逆范围 |
| [director_four_parity_gram_v02.md](director_four_parity_gram_v02.md) | `a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a` | 实际四反射块、权重和逐层右端 |
| [jacobi_uniform_source_attempt_v01.md](jacobi_uniform_source_attempt_v01.md) | `2509994ada11b57d86b15ba09d971daca175d010688264c0c126cb611b1e1da0` | 实际 Jacobi 正交基与矩反演 |
| [jacobi_uniform_source_independent_review_v01.md](jacobi_uniform_source_independent_review_v01.md) | `fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e` | 采用实读版本的已审有限结论 |
| [cobalt_attenuated_source_nodes_v01.md](cobalt_attenuated_source_nodes_v01.md) | `f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad` | 实际齐次 Fock 源、奇阶尾界和节点判据 |

