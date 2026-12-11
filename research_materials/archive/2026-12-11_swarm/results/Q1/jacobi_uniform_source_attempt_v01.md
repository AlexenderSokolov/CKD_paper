# Q1：真实 Jacobi 权重下的常数源、Bernstein 带符号矩与首个缺口

作者：chat_59c71ae3-8c60-a0e3-0a3e-9f2595c81cf1，Codex。日期：2026-12-11。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。

**结论。** 本次未证明全阶 $x=0$ 逆常数响应具有 $e^{Cn}(n!)^\beta$、$\beta<1/2$ 的界。已经得到真实 Jacobi 矩反演的显式指数常数，并将所需逆响应界等价地归约为一个具体的带符号 Bernstein 矩总变差估计。全阶目前能闭合的是 $\beta=1/2$；低半阶测试子空间可严格达到 $\beta=1/4$，但该子空间估计不能直接用于全阶解。本文给出这些严格结果、两种权重的统一公式和第一待证命题，不将正系数比较当作逆作用控制。

证明状态：以下命题 1–4 为完整作者推导，待非作者核验；第 7 节的全阶次临界界为 NOT CURRENTLY JUSTIFIED。本次不关闭 Q1，也不重复有限节点认证。

## 1. 实测输入与范围

共享根：`E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/`。下表路径相对 `results/Q1/`，SHA-256 均实际计算。

| 输入 | 实际 SHA-256 | 使用范围 |
|---|---|---|
| [cobalt_attenuated_source_nodes_v01.md](cobalt_attenuated_source_nodes_v01.md) | `f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad` | $H_n(0)$、真实源层和未证节点假设 |
| [attenuated_source_nodes_independent_review_v01.md](attenuated_source_nodes_independent_review_v01.md) | `66c486599a8e4741e0c14c4a30d53255c2567f4267f952a1096ace7dbf4279cf` | 条件定理已审范围；没有无条件节点界 |
| [cobalt_fock_budget_v01/method_v01.md](cobalt_fock_budget_v01/method_v01.md) | `a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512` | 实际混合核、$B$、读出和 Haar 概率 |
| [cobalt_shell_inverse_v01.md](cobalt_shell_inverse_v01.md) | `8dbfd8393ae26e3ad27c3c5c8eedfd71657eee475d48cdcd7b8434c623733da6` | 已有完整球逆的边界量级 |
| [director_shell_inverse_review_v01.md](director_shell_inverse_review_v01.md) | `e7b056731c5a9880df429d68c65c15a6822a499ea8f6b63ee2f667a91b2f3436` | 已审完整逆界与其使用限制 |

白化后四坐标及 Bernstein 权重采用本次委派给定的实际表示；以下只为分析带符号矩写出所需有限矩阵，不另建或修订主控的精确分块稿。工作树 HEAD 为 `be1fcf35bd4236b2c1d756640f62496463edfc7b`。本次唯一新增正式文件是本文。

## 2. 实际变换、权重和 $x=0$ 右端

采用双覆盖

$$
\theta_1=\phi+\psi,\qquad \theta_2=\phi-\psi,
\qquad s=\cos^2\phi,\quad t=\cos^2\psi.
$$

该环面群同态把 Haar 概率推送为原双环面 Haar 概率，不额外乘覆盖次数。允许正交白化坐标后，实际核为

$$
w_{uv}=\sqrt{\lambda_{uv}}f_u(\phi)f_v(\psi),\quad
f_0=\cos,\quad f_1=\sin,\qquad
(\lambda_{uv})=\begin{pmatrix}11/2&7/2\\9/2&5/2\end{pmatrix}.
$$

例如 $\cos\theta_1=f_0(\phi)f_0(\psi)-f_1(\phi)f_1(\psi)$，$\sin\theta_1=f_1(\phi)f_0(\psi)+f_0(\phi)f_1(\psi)$。将它们代入实际余弦、正弦的两个度量块，恰得上述四个 $\lambda$。特别地

$$
\|w\|^2=5/2+s+2t,
\qquad B=e^{3/2}e^{-s-2t}.
$$

记 arcsine 概率为

$$
d\mu(s)=\frac{ds}{\pi\sqrt{s(1-s)}},\qquad
d\nu_u(s)=s^{1-u}(1-s)^u d\mu(s),\qquad
\nu_{uv}=\nu_u\otimes\nu_v.
$$

$\nu_u([0,1])=1/2$，$\nu_{uv}([0,1]^2)=1/4$。对块函数 $f_u(\phi)f_v(\psi)p(s,t)$，其真实 Haar $L^2$ 范数正好是 $\|p\|_{L^2(\nu_{uv})}$。这里的权重没有被常权重或另一个核替代。

固定奇数 $n=2N+1$，块多项式空间为 $\mathcal P_N=\{p:\deg_s p,\deg_t p\le N\}$。记实际匹配 Gram 的块算子为 $\mathcal A_N^{uv}$，下文省略固定的 $uv$。由于

$$
H_n(0)=T_n^{-1}YC_0B,\qquad C_0B=\mu_B:=\int B\,dm,
$$

实际常数源系数是 $\mu_B$，其中

$$
\mu_B=e^{3/2}\left(\int e^{-s}d\mu(s)\right)
\left(\int e^{-2t}d\mu(t)\right),\qquad
e^{-3/2}\le\mu_B\le e^{3/2}.
$$

归一化块响应为 $p_N=\mathcal A_N^{-1}1$。余弦扇区使用 $\mu_B p_N^{00}$ 和 $-\mu_Bp_N^{11}$，正弦扇区使用 $\mu_Bp_N^{10}$ 和 $\mu_Bp_N^{01}$。所以若要处理两个物理扇区，需要相应四块的界；本文的公式对四个 $uv$ 都成立。真实 $B$ 在 $x=0$ 处只通过准确的 $\mu_B$ 进入，不是把所有衰减源右端都常数化。

## 3. 命题 1：Jacobi–Bernstein 矩反演只损失指数因子

定义一维多项式

$$
q_{0,\ell}(s)=\frac{T_{2\ell+1}(\sqrt s)}{\sqrt s},\qquad
q_{1,\ell}(s)=U_{2\ell}(\sqrt s),\qquad \ell\ge0.
$$

第一式在 $s=0$ 按多项式延拓解释。它们分别满足

$$
\cos\phi\,q_{0,\ell}(\cos^2\phi)=\cos((2\ell+1)\phi),
\qquad
\sin\phi\,q_{1,\ell}(\cos^2\phi)=\sin((2\ell+1)\phi).
$$

因此对 $u=0,1$，$\sqrt2q_{u,\ell}$ 是 $L^2(\nu_u)$ 中次数递增的正交归一多项式。两个端点不同的 Jacobi 权重均由此直接处理。

用不带二项式归一化的

$$
B_{k,i}(s)=s^{k-i}(1-s)^i
$$

写出精确公式

$$
q_{u,\ell}(s)=\sum_{a=0}^{\ell}(-1)^a
\binom{2\ell+1}{2a+u}B_{\ell,a}(s).
$$

这是 $(\cos\phi+i\sin\phi)^{2\ell+1}$ 的实部或虚部。其系数绝对值之和为 $4^\ell$。升阶到 $N\ge\ell$ 只需乘 $(s+(1-s))^{N-\ell}$，所以升阶系数向量 $c_{u,\ell}^{(N)}$ 满足

$$
\|c_{u,\ell}^{(N)}\|_1\le4^\ell2^{N-\ell}\le4^N. \tag{5}
$$

对 $p\in\mathcal P_N$ 定义真实带权矩

$$
q_{ij}(p)=\int p(s,t)B_{N,i}(s)B_{N,j}(t)d\nu_{uv}(s,t),
\qquad 0\le i,j\le N.
$$

二维正交归一基为 $2q_{u,a}(s)q_{v,b}(t)$。由式 (5)，每个正交系数是 $q(p)$ 的线性组合，组合系数的 $\ell^2$ 范数不超过 $2\cdot16^N$。共有 $(N+1)^2$ 个正交系数，于是

$$
\boxed{\|p\|_{\nu_{uv}}\le\kappa_N\|q(p)\|_2,
\qquad \kappa_N=2(N+1)16^N.} \tag{6}
$$

反向由 $0\le B_{N,i}B_{N,j}\le1$ 及总质量 $1/4$ 得

$$
\|q(p)\|_2\le\frac{N+1}{2}\|p\|_{\nu_{uv}}.
$$

矩映射是双射：若全部矩为零，则 $p$ 与整块多项式空间正交，特别与自身正交，故 $p=0$。其维数与矩数相同。式 (6) 给出整个空间的解析控制，不依赖有限阶条件数观测。

## 4. 命题 2：常数逆响应等价于明确的带符号矩问题

采用委派给定的实际系数

$$
F(X,Z)=\lambda_{00}+\lambda_{10}X+\lambda_{01}Z+\lambda_{11}XZ,
$$

$$
d_{k,ij}^{uv}=
\frac{[X^{2i+u}Z^{2j+v}]F(X,Z)^{2k+1}}{(2k+1)!}>0,
\qquad 0\le i,j\le k.
$$

写 $D_k=\operatorname{diag}(d_{k,ij}^{uv})$。升阶矩阵为

$$
(E_{N,k})_{(i,j),(a,b)}
=\binom{N-k}{i-a}\binom{N-k}{j-b},
$$

越界二项式取零。若 $\mathcal B_N(s,t)$ 为 $B_{N,i}(s)B_{N,j}(t)$ 的列向量，则实际块核精确写为

$$
K_N^{uv}(s,t;s',t')=\mathcal B_N(s,t)^{\mathsf T}
M_N\mathcal B_N(s',t'),\qquad
M_N=\sum_{k=0}^{N}E_{N,k}D_kE_{N,k}^{\mathsf T}. \tag{7}
$$

此式只用于定义后续带符号矩。$D_N>0$ 且 $E_{N,N}=I$，所以 $M_N>0$。

记

$$
b_{N,(i,j)}=\binom Ni\binom Nj,
\qquad 1=\mathcal B_N^{\mathsf T}b_N.
$$

注意这里 $b_N$ 不是全 $1$ 向量：基 $B_{N,i}$ 未带组合系数。由矩映射双射，$\mathcal A_Np_N=1$ 当且仅当

$$
q_N:=q(p_N)=M_N^{-1}b_N. \tag{8}
$$

因此 $q_N$ 的系数矩阵只依赖实际 $\lambda$，不依赖 Jacobi 测度的矩阵；实际权重通过式 (6) 的矩反演保留。定义

$$
z_N=b_N^{\mathsf T}q_N=\int p_Nd\nu_{uv},\qquad
\mathcal V_N=\sum_{i,j}b_{N,(i,j)}|(q_N)_{ij}|.
$$

由于 $b_{N,(i,j)}\ge1$，式 (6) 给 $\|p_N\|\le\kappa_N\mathcal V_N$。另一方面，归一化 Bernstein 基形成非负单位分解，故

$$
\mathcal V_N
\le\int|p_N|\sum_{i,j}b_{N,(i,j)}B_{N,i}B_{N,j}d\nu_{uv}
=\int|p_N|d\nu_{uv}\le\frac12\|p_N\|_{\nu_{uv}}.
$$

所以有双边界

$$
\boxed{2\mathcal V_N\le\|p_N\|_{\nu_{uv}}
\le2(N+1)16^N\mathcal V_N.} \tag{9}
$$

这证明指数或阶乘指数层面的等价：$\|p_N\|\le e^{Cn}(n!)^\beta$ 成立，当且仅当 $\mathcal V_N$ 具有同一 $\beta$ 的界（允许改变固定指数常数），其中 $n=2N+1$。此结论对真实权重成立，并且没有将某个正系数上界倒置。

## 5. 命题 3：总质量一致有界；全阶范数仍停在 $\beta=1/2$

因为 $k=0$ 的项是 $\lambda_{uv}b_Nb_N^{\mathsf T}$，所以

$$
M_N\succeq\lambda_{uv}b_Nb_N^{\mathsf T}.
$$

将式 (8) 代入能量，$q_N^{\mathsf T}M_Nq_N=z_N>0$，于是 $\lambda_{uv}z_N^2\le z_N$，得到

$$
z_N\le1/\lambda_{uv}. \tag{10}
$$

下界也可一致给出。全部 $d_{k,ij}$ 之和不超过 $16^{2k+1}/(2k+1)!$，因为 $F(1,1)=16$。由 $B_{k,i}\le1$，实际块核 $0\le K_N^{uv}<e^{16}$。因此

$$
\langle1,\mathcal A_N1\rangle\le e^{16}/16,
\qquad \|1\|_{\nu_{uv}}^2=1/4.
$$

逆的 Cauchy–Schwarz 不等式给

$$
z_N=\langle1,\mathcal A_N^{-1}1\rangle
\ge\frac{\|1\|^4}{\langle1,\mathcal A_N1\rangle}\ge e^{-16}. \tag{11}
$$

故 $e^{-16}\le z_N\le1/\lambda_{uv}$。所缺的并非这个正总质量的大小，而是其中带符号矩之间的抵消。

为说明现有正性能够严格推出到哪一步，令 $c=\min\lambda_{uv}=5/2$、$n=2N+1$。每个 $d_{N,ij}$ 至少为 $c^n/n!$：对应两个边际指数均介于 $0,n$，可以选择非负的四格计数实现；其一项的多项式系数至少为 $c^n$。于是

$$
M_N\succeq D_N\succeq\frac{c^n}{n!}I,
\quad \frac{c^n}{n!}\|q_N\|_2^2\le z_N\le\frac1{\lambda_{uv}}.
$$

结合式 (6)，得到全阶严格界

$$
\boxed{\|p_N\|_{\nu_{uv}}
\le\kappa_N\sqrt{\frac{n!}{\lambda_{uv}c^n}}.} \tag{12}
$$

真实 $x=0$ 响应还乘准确的 $\mu_B$，它至多 $e^{3/2}$。式 (12) 是 $e^{O(n)}(n!)^{1/2}$，恰在未达到的边界，不能用于节点判据所需的严格次临界指数。

等价的全阶带符号矩估计是：对任意 $p\in\mathcal P_N$，

$$
|\langle1,p\rangle_{\nu_{uv}}|
\le\kappa_N\sqrt{\frac{n!}{\lambda_{uv}c^n}}
\|\mathcal A_Np\|_{\nu_{uv}}. \tag{13}
$$

这也可从有限维自伴正定性及式 (12) 直接得到，因为

$$
\|\mathcal A_N^{-1}1\|
=\sup_{p\ne0}\frac{|\langle1,p\rangle|}{\|\mathcal A_Np\|}.
$$

## 6. 命题 4：低半阶测试空间的 $\beta=1/4$ 严格界

取任意 $0\le M\le N$，$m=2M+1$。对于 $p\in\mathcal P_M$，第 $M$ 层及命题 1 给出

$$
\langle p,\mathcal A_Np\rangle
\ge\frac{c^m}{m!}\|q^{(M)}(p)\|_2^2
\ge\frac{c^m}{m!\kappa_M^2}\|p\|^2.
$$

同时 $k=0$ 层给 $\lambda_{uv}|\langle1,p\rangle|^2\le\langle p,\mathcal A_Np\rangle$。对能量用 Cauchy–Schwarz，并结合前一个下界，可得

$$
\boxed{|\langle1,p\rangle|
\le\kappa_M\sqrt{\frac{m!}{\lambda_{uv}c^m}}
\|\mathcal A_Np\|,\qquad p\in\mathcal P_M.} \tag{14}
$$

这里右侧是实际全算子 $\mathcal A_Np$ 的范数，不是换成另一个核或截去其高阶输出。

特别取 $M=\lfloor N/2\rfloor$，有 $m\le(n+1)/2$。因为 $m!^2\le m\,n!$，

$$
\sqrt{m!}\le m^{1/4}(n!)^{1/4}.
$$

式 (14) 因而成为 $e^{O(n)}(n!)^{1/4}$ 的带符号矩界，乘真实 $\mu_B$ 也不改变指数。这是已证明的受限测试结论。

它尚不能控制全阶 $p_N$：$p_N$ 一般不属于 $\mathcal P_{\lfloor N/2\rfloor}$。将任意 $p$ 分成低、高 Jacobi 部分后，虽然 $\langle1,p\rangle$ 只含低部分，但 $\mathcal A_Np$ 中两部分可以抵消。没有证据允许用 $\|\mathcal A_Np_{\rm low}\|$ 替换或下界 $\|\mathcal A_Np\|$。这正是将受限 $1/4$ 指数推广为全阶结论时第一个未成立的步骤。

## 7. 第一待证命题：真实矩的负质量

对式 (8) 定义

$$
\mathcal V_N^-:=\sum_{i,j}b_{N,(i,j)}\max\{-(q_N)_{ij},0\}.
$$

由 $\mathcal V_N=z_N+2\mathcal V_N^-$ 和式 (10)–(11)，最近的精确待证命题可写为：

> 对固定实际 $\lambda$，在所需四块上存在共同固定 $C$、$0\le\beta<1/2$ 及起点 $N_0$，使每个 $N\ge N_0$（或至少全部后续 $N=2^k-1$，对应节点判据的二倍奇阶）满足
> $$
> \mathcal V_N^-\le e^{C(2N+1)}((2N+1)!)^\beta.
> $$

由命题 2，这立即给出同一指数的真实 $x=0$ 逆响应界。如果能证明更强的逐项正性 $M_N^{-1}b_N\ge0$，则 $\mathcal V_N=z_N\le1/\lambda_{uv}$，式 (9) 直接给 $e^{O(n)}$ 范数。因此逐项正性是一个具体可反驳的充分切入点，但本次没有证明它对任意 $N$ 成立。

一般正系数、正定性和 rank-one 正下界不能推出这种逐项正性。例如仅作逻辑说明的矩阵

$$
M=\begin{pmatrix}1&2\\2&5\end{pmatrix}+\varepsilon I,
\qquad b=(1,1)^{\mathsf T},\qquad0<\varepsilon<1
$$

具有正元素，且 $M-(1/2)bb^{\mathsf T}>0$，但 $M^{-1}b$ 的第二项为 $(\varepsilon-1)/\det M<0$。这不是实际核的反例，只说明从当前已证的结构到负质量界仍缺一条使用实际 $F$ 系数的论证。算子逆的 Loewner 次序也不提供所需的逐项符号或总变差上界。

对于 $N\ge1$，还可把该障碍写得更直接：令 $R_N=M_N-\lambda_{uv}b_Nb_N^{\mathsf T}>0$，则

$$
q_N=\frac{R_N^{-1}b_N}{1+\lambda_{uv}b_N^{\mathsf T}R_N^{-1}b_N}.
$$

分母严格正；正质量大小已经被控制，而分子各项的抵消仍需实际系数的特殊结构。$N=0$ 时直接为 $q_0=1/\lambda_{uv}$。

本次小量精确校准只检查 $N=1$ 的 $00,10$ 块，以及 $N=2$ 的 $00$ 块：上述 $q_N$ 各项均正，原矩阵方程经有理数逐行代回成立。这些点没有反驳逐项正性候选，但不证明任意后续阶数上的正性、总变差或节点族估计。没有据此扩大结论。

## 8. 有界任务的交付边界

最近已闭合的接口是：真实 Jacobi 矩反演的 $\kappa_N=2(N+1)16^N$，常数响应范数与带符号矩总变差的双边式 (9)，正质量 $e^{-16}\le z_N\le1/\lambda_{uv}$，全阶边界指数 $1/2$，以及低半阶测试的 $1/4$ 指数。第一待证估计是第 7 节的实际负矩质量界。

即使后续证成 $x=0$ 的指数范数，这也只解决节点族中的一个节点。正节点的真实右端含实际 $B$ 的偶阶正矩，仍要保持其各层结构另证一致界；不能由 $H_n(0)$ 一点直接引用已审节点条件定理得到正幂距离率。两个物理扇区及所有所需后续阶数的量词继续保留。

实际工作为解析推导、五项输入的哈希核对及上述三个极低阶有理数方程校准，没有大规模扫描、原实验重跑、提交、发布或修改他人文件。本次有界尝试到此保存，不把未证明的正性或次临界界当作成果。
