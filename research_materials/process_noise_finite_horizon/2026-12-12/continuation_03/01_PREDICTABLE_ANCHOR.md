# D1｜状态依赖末次权重：可预见参照与可计算的概率证书

日期：2026-12-12。**状态：作者完整证明稿，待非作者独立复核。** 本稿研究原 source 在有限连续轨迹上的末次历史创新。所有新增概率事件明确计入实际依赖。证书中的辅助参照或有限维特征只用于分析原有预测误差；原系统、指数核、目标及 source 更新保持不变。

## 0. 对象、时序与本稿解决的问题

固定整数 $d\ge1,H\ge1$，记 $n=H-1$。系统及共享几何为

$$
z_t=(x_t,x_{t-1}),\quad B=[\tau(Q-I_d)\ \ Q],\quad
x_{t+1}=Bz_t+\xi_t,\quad Q\in O(d),\quad |\tau|<1,
$$
$$
G=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\quad
K_G(z,w)=e^{z^\top Gw},\quad
\phi_G(z)=\bigoplus_{k\ge0}\frac{(G^{1/2}z)^{\otimes k}}{\sqrt{k!}},\quad
\kappa_t=e^{\|z_t\|_G^2}.
\tag{PA.1}
$$

指定目标为 $W_g=BG^{-1/2}\pi_1$。原 source 使用已揭晓的标签 $y_t=x_{t+1}$：

$$
W_0=0,\quad v_t^*=W_{t-1}\phi_t,\quad
W_t=W_{t-1}+\frac{(y_t-v_t^*)\phi_t^*}{\kappa_t}.
\tag{PA.2}
$$

信息顺序为 $\mathcal F_s^-\subseteq\mathcal F_s\subseteq\mathcal F_{s+1}^-$；$z_s$ 在 $\mathcal F_s^-$ 可测，$\xi_s$ 在 $\mathcal F_s$ 可测。主合同为给定确定幅度 $b_s\ge0$，

$$
\|\xi_s\|\le b_s\quad\text{a.s.},\qquad
\mathbb E[\xi_s\mid\mathcal F_s^-]=0.
\tag{PA.3}
$$

所有向量均为实向量。第 $H$ 次预测只使用 $s\le n$ 的标签。令 $P_s=I-\phi_s\phi_s^*/\kappa_s$，严格按升序写右乘积，则

$$
\vartheta_{s,H}=
\frac{\phi_s^*P_{s+1}\cdots P_n\phi_H}{\kappa_s},\quad
v_H^*=\sum_{s=1}^{n}\vartheta_{s,H}y_s,
$$
$$
\zeta_H=z_H-\sum_{s=1}^{n}\vartheta_{s,H}z_s,\qquad
\mathcal Z_H:=\sum_{s=1}^{n}\vartheta_{s,H}\xi_s,\qquad
e_H=Bz_H-v_H^*=B\zeta_H-\mathcal Z_H.
\tag{PA.4}
$$

这些恒等式来自 [T1 的有序投影展开](../continuation_02/01_TERMINAL_CERTIFICATE.md)。直接证明也很短：将更新写成 $W_s=W_{s-1}P_s+y_s\phi_s^*/\kappa_s$，从 $W_0=0$ 逐次代入，再作用于 $\phi_H$；将 $y_s=Bz_s+\xi_s$ 代入即可。空乘积为恒等，空和为零。

$\vartheta_H=(\vartheta_{1,H},\ldots,\vartheta_{n,H})^\top$ 一般依赖全部历史创新。它在第 $H$ 次预测之前可由状态、$G$ 和有限三角代入求出。当前创新 $\xi_H$ 不进入 $\mathcal Z_H$。

本稿构造一个在事件 $\mathcal E_\delta$ 上满足

$$
\Pr(\mathcal E_\delta)\ge1-\delta,\qquad
\|\mathcal Z_H\|\le B_H(\delta),\quad 0<\delta<1,
\tag{PA.5}
$$

的可见证书。这里的概率是给定固定系统、确定初态及噪声合同下的**整条有限前缀分布**概率。读取全部历史状态以后，$\mathcal Z_H$ 已是历史可测量；本稿不把 (PA.5) 改写成给定完整已见前缀后的条件覆盖率。

## 1. PA-L1｜有界向量鞅差的无维数浓缩：完整初等证明

### 1.1 一个径向双曲余弦不等式

设 $x,y$ 属于任意有限维实 Hilbert 空间，$\|y\|\le c$，$r=\|x\|$。对 $\lambda\in\mathbb R$，若 $r,c>0$，则

$$
\cosh(\lambda\|x+y\|)
\le \cosh(\lambda r)\cosh(\lambda c)
+\frac{\langle x,y\rangle}{rc}
\sinh(\lambda r)\sinh(\lambda c).
\tag{PA.6}
$$

**证明。** 可以取 $\lambda\ge0$，因为右侧两项在 $\lambda$ 反号时均不变。写 $t=\langle x,y\rangle/(rc)\in[-1,1]$。由 $\|y\|\le c$，
$\|x+y\|^2\le r^2+c^2+2rct$。函数
$u\mapsto\cosh(\lambda\sqrt u)=\sum_{k\ge0}\lambda^{2k}u^k/(2k)!$
在 $u\ge0$ 单调且凸。因此对应的 $t$ 函数不超过两端点的连线，给出

$$
\cosh(\lambda\|x+y\|)
\le\frac{1+t}{2}\cosh(\lambda(r+c))
+\frac{1-t}{2}\cosh(\lambda(r-c)).
$$

用双曲函数加法公式即得 (PA.6)。$r=0$ 或 $c=0$ 时直接用单调性或等号，以下结论仍成立。证毕。

设 $X_s$ 是向量鞅差，$c_s\ge0$ 为 $\mathcal F_s^-$ 可测量，且 $\|X_s\|\le c_s$。定义

$$
M_t=\sum_{s\le t}X_s,\qquad V_t=\sum_{s\le t}c_s^2.
$$

在 (PA.6) 中条件于 $\mathcal F_s^-$，$x=M_{s-1}$ 已知，含 $X_s$ 的线性项条件均值为零，故

$$
\mathbb E[\cosh(\lambda\|M_s\|)\mid\mathcal F_s^-]
\le\cosh(\lambda\|M_{s-1}\|)\cosh(\lambda c_s)
\le\cosh(\lambda\|M_{s-1}\|)e^{\lambda^2c_s^2/2}.
\tag{PA.7}
$$

最后一步可由 $\log\cosh u\le u^2/2$ 得到：对 $u\ge0$，其导数差为 $u-\tanh u\ge0$。因此

$$
Z_t(\lambda)=e^{-\lambda^2V_t/2}\cosh(\lambda\|M_t\|)
\tag{PA.8}
$$

是从 1 出发的非负超鞅，特别地 $\mathbb EZ_n(\lambda)\le1$。有限维空间可以是向量空间，也可以是带 Frobenius 内积的矩阵空间。

### 1.2 确定平方预算

**定理 PA-L1a。** 若有确定数 $\overline V\ge0$ 使 $V_n\le\overline V$ a.s.，则对 $0<\alpha<1$，

$$
\Pr\left\{\|M_n\|>
\sqrt{2\overline V\log(2/\alpha)}\right\}\le\alpha.
\tag{PA.9}
$$

$\overline V=0$ 时所有增量为零，半径定义为零。

**证明。** 当 $\overline V>0$，由 (PA.8) 和确定上界，
$\mathbb E\cosh(\lambda\|M_n\|)\le e^{\lambda^2\overline V/2}$。
对 $r>0$、$\lambda>0$ 使用 $\cosh(\lambda r)\ge e^{\lambda r}/2$ 及 Markov 不等式，得到
$\Pr(\|M_n\|>r)\le2e^{-\lambda r+\lambda^2\overline V/2}$。
取 $\lambda=r/\overline V$，再令 $r$ 为 (PA.9) 半径即可。证毕。

### 1.3 已实现的可预见平方预算

**定理 PA-L1b。** 固定与数据无关的 $\rho>0$，则以概率至少 $1-\alpha$，

$$
\|M_n\|\le R_{\rm mix}(V_n;\rho,\alpha)
:=\sqrt{(V_n+\rho)
\left[2\log(1/\alpha)+\log(1+V_n/\rho)\right]}.
\tag{PA.10}
$$

在 $V_n=0$ 的路径上可以将该半径替换为零。

**证明。** 将 (PA.8) 对独立的标量高斯参数 $\lambda\sim N(0,1/\rho)$ 积分。Tonelli 定理与非负超鞅性质给

$$
\mathbb E\left[
\sqrt{\frac{\rho}{V_n+\rho}}
\exp\left\{\frac{\|M_n\|^2}{2(V_n+\rho)}\right\}
\right]\le1.
\tag{PA.11}
$$

积分等式由对 $e^{\lambda\|M_n\|}$ 和 $e^{-\lambda\|M_n\|}$ 各配方得到。若 (PA.10) 失败，方括号内的非负变量大于 $1/\alpha$；Markov 不等式完成证明。若 $V_n=0$，则沿该路径每个 $c_s=0$，故每个 $X_s=0$。证毕。

$\rho$ 的选择是概率合同的一部分。可以预先给定多个 $\rho$ 并分配失败概率；将观察到的 $V_n$ 直接代入一个原本要求预先固定的最优 $\rho$，需要另行证明。

## 2. PA-L2｜已知条件线性 MGF 时的较紧半径

设另有合法、可预见的标量代理 $v_s\ge0$，对所有 $u\in\mathbb R^d$ 在一个共同的满概率事件上，

$$
\mathbb E[e^{u^\top\xi_s}\mid\mathcal F_s^-]
\le e^{v_s\|u\|^2/2}.
\tag{PA.12}
$$

条件 MGF 也可首先对固定 $u$ 声明；由有界创新保证的连续性，先在可数有理网格上选共同满概率事件，再延拓到所有 $u$，即可用于可预见的随机方向。B-MDS 本身保证可取 $v_s=b_s^2$。证明是对标量 $u^\top\xi_s\in[-b_s\|u\|,b_s\|u\|]$ 用凸函数的端点弦及零条件均值得到 $\cosh(b_s\|u\|)$，再用上一节的 $\cosh$ 界。

在既有二维四点合同
$\xi_s\in\{\pm b_s\mathbf e_1,\pm b_s\mathbf e_2\}$、条件等概率时，可以取 $v_s=b_s^2/2$，因为

$$
\frac{\cosh(b_su_1)+\cosh(b_su_2)}2
=\cosh\frac{b_s(u_1+u_2)}2\,
 \cosh\frac{b_s(u_1-u_2)}2
\le e^{b_s^2\|u\|^2/4}.
\tag{PA.13}
$$

该代理描述每个方向的 MGF，创新向量的平方能量仍为 $b_s^2$。

**定理 PA-L2。** 若标量 $a_s$ 在 $\mathcal F_s^-$ 可测，且有确定数 $\overline\sigma^2$ 使
$\sum_{s\le n}v_sa_s^2\le\overline\sigma^2$ a.s.，则 $M_n=\sum a_s\xi_s$ 满足

$$
\Pr\left\{\|M_n\|>
R_{\rm sg}(\overline\sigma^2;d,\alpha)\right\}\le\alpha,
$$
$$
R_{\rm sg}(\overline\sigma^2;d,\alpha)
=\sqrt{\overline\sigma^2
\left[d+2\sqrt{d\log(1/\alpha)}+2\log(1/\alpha)\right]}.
\tag{PA.14}
$$

**证明。** 对每个固定 $u$，条件 MGF 逐步相乘的指数超鞅及确定预算给
$\mathbb E e^{u^\top M_n}\le e^{\overline\sigma^2\|u\|^2/2}$。
对独立 $g\sim N(0,I_d)$、$0<t<1/(2\overline\sigma^2)$，配方和 Tonelli 定理给

$$
\mathbb E e^{t\|M_n\|^2}
=\mathbb E_g\mathbb E e^{\sqrt{2t}g^\top M_n}
\le(1-2\overline\sigma^2t)^{-d/2}.
$$

令 $\eta=\overline\sigma^2t$。幂级数 $-\log(1-2\eta)-2\eta
\le2\eta^2/(1-2\eta)$ 给

$$
\log\mathbb E e^{t(\|M_n\|^2-d\overline\sigma^2)}
\le\frac{d\eta^2}{1-2\eta}.
$$

写 $x=\log(1/\alpha)>0$，取
$\eta=\sqrt{x}/(\sqrt d+2\sqrt x)\in(0,1/2)$。
对门槛 $\overline\sigma^2(2\sqrt{dx}+2x)$ 用 Chernoff 不等式，上式指数恰不超过 $-x$，即得 (PA.14)。$\overline\sigma^2=0$ 时，所有固定方向的 MGF 都不超过 1；其二阶导数或 $u$ 与 $-u$ 的和给 $M_n=0$ a.s.。证毕。

(PA.14) 是已知次高斯向量二次型界的各向同性特殊形式。标准来源为 Hsu、Kakade、Zhang，*A tail inequality for quadratic forms of subgaussian random vectors*, ECP 17(52), 2012，[原始论文](https://www.cs.columbia.edu/~djhsu/papers/quadratic-ecp.pdf)，Theorem 2.1。本稿完整重证实际使用的形式；新增研究内容在其与内生末次权重、可见残差和 CKD 物理证书的连接。

## 3. PA-T1｜可预见参照、后选参照与依赖代价

取一个预先给定的有限或可数索引集 $\mathcal J$，以及确定先验权重 $\pi_j>0$、$\sum_j\pi_j\le1$。对每个 $j$，预先声明一个系数生成规则 $a_s^{(j)}$，要求它在 $\mathcal F_s^-$ 可测：读取第 $s$ 步创新之前的信息后，即确定该步系数。规则可以使用当前状态及过去标签，规则本身不能在看到整段未来创新后才选定而不支付概率代价。

每个参照选择 PA-L1a、PA-L1b 或 PA-L2 的一个合法半径
$R_j(\delta\pi_j)$。其输入分别是确定平方上界、已实现的可预见平方预算加预定 $\rho_j$，或确定 MGF 平方上界。用完整状态观察后可以计算的残差

$$
\Delta_j(\vartheta_H)
=\sum_{s=1}^{n}b_s|\vartheta_{s,H}-a_s^{(j)}|,
\qquad \mathcal L_H=\sum_{s=1}^{n}b_s|\vartheta_{s,H}|,
\tag{PA.15}
$$

定义

$$
\boxed{B_H^{\rm anchor}(\delta)
=\min\left\{\mathcal L_H,\ \inf_{j\in\mathcal J}
\left[R_j(\delta\pi_j)+\Delta_j(\vartheta_H)\right]\right\}.}
\tag{PA.16}
$$

**定理。** 以概率至少 $1-\delta$，$\|\mathcal Z_H\|\le B_H^{\rm anchor}(\delta)$。

**证明。** 对每个 $j$，$M_j=\sum a_s^{(j)}\xi_s$ 的失败概率至多 $\delta\pi_j$。可数并集界给出单一事件：概率至少 $1-\delta$，且所有 $j$ 同时满足 $\|M_j\|\le R_j$。对任意实际 $\vartheta_H$，路径上的精确分解及三角不等式给

$$
\mathcal Z_H=M_j+\sum_{s=1}^{n}(\vartheta_{s,H}-a_s^{(j)})\xi_s,
\qquad \|\mathcal Z_H\|\le R_j+\Delta_j.
$$

全部参照同时受控，故可在观察完整前缀后取下确界。另有逐路径确定界 $\|\mathcal Z_H\|\le \mathcal L_H$，取最小值不增加失败概率。证毕。

**依赖代价的含义。** (PA.15) 明确量化最终权重偏离可预见参照多少。概率化只作用在合法参照上，偏离部分按真实最终权重保留。若某一参照满足
$R_j+\Delta_j<\mathcal L_H$，本条证书便严格缩紧原幅度项；这是当次观察后可检查的充分条件。

### 3.1 一个参照支持全部末次缩放

在同一个 $\|M_j\|\le R_j$ 事件上，对**任意观察后选择的实数 $c$**，

$$
\|\mathcal Z_H\|\le |c|R_j+
\sum_{s=1}^{n}b_s|\vartheta_{s,H}-c a_s^{(j)}|.
\tag{PA.17}
$$

因为 $\sum c a_s^{(j)}\xi_s=cM_j$ 是路径代数等式，不需要 $c$ 可预见。因此可将 (PA.16) 的每个候选替换为对 $c\in\mathbb R$ 的下确界，且 $c=0$ 自动给出 $\mathcal L_H$。

当参照向量及 $R_j$ 已知时，(PA.17) 右侧是凸分段线性函数。只需检查

$$
\{0\}\cup\{\vartheta_{s,H}/a_s^{(j)}: b_s>0,\ a_s^{(j)}\ne0\}
\tag{PA.18}
$$

即可达到一个数学最小值。若 $R_j>0$，函数在 $|c|\to\infty$ 时趋于无穷，最小值在折点或恒定线段端点取得；若 $R_j=0$ 且加权参照有非零分量，残差仍具有同样性质；若所有加权参照均为零，函数为常数 $\mathcal L_H$，$c=0$ 即可。浮点计算这些候选属于数值求值，严格认证仍需舍入上界。

### 3.2 参照信息合同

若 $a^{(j)}$ 是从独立先行实验、已知系统或在第一个创新之前提供的参考轨迹计算的，则可以条件于这些初始信息使用定理。它作为额外已知输入应明确列出。

若 $a=\vartheta_H^0$ 来自**实际未知 Q 对应的无噪轨迹**，该参照在固定 Q 的数学概率空间上是确定的，因此可以证明相应概率界；一般预测器却不能从本轮受扰状态自动得到它。这样的数值比较应标为“给定无噪参照的附加信息分析”。若初态随机，应将它包含在 $\mathcal F_1^-$ 中，并验证对应条件合同；本文的冻结参照分析使用确定初态。要形成只用原可见信息的证书，可预先给定合法参考字典并计入 $\pi_j$，或使用下一节的可预见特征法。

## 4. PA-T2｜可预见有限维特征：对所有末次拟合系数同时成立

这是本稿最直接的原可见信息接口。自归一化高斯混合方法的标准标量输出来源是 Abbasi-Yadkori、Pál、Szepesvári，*Improved Algorithms for Linear Stochastic Bandits*, NeurIPS 2011，Theorem 1，[原始论文](https://sites.ualberta.ca/~szepesva/papers/linear-bandits-NeurIPS2011.pdf)。下文完整给出有限维矩阵输出的积分证明，明确其在当前可预见特征、内生末次系数和 CKD 物理误差中的使用；标准浓缩方法本身不计作新的 CKD 贡献。

预先给定有限整数 $p\ge1$、标量 $\lambda>0$ 和一个特征生成规则，令

$$
g_s\in\mathbb R^p\quad\text{在 }\mathcal F_s^-\text{ 可测},\qquad
\Psi_H=\begin{pmatrix}g_1^\top\\ \vdots\\g_n^\top\end{pmatrix}.
\tag{PA.19}
$$

特征规则只读取其时刻已经可见的信息。使用合法条件线性 MGF 代理 (PA.12)，定义

$$
\mathsf M_H=\sum_{s=1}^{n}g_s\xi_s^\top\in\mathbb R^{p\times d},\qquad
V_H=\lambda I_p+\sum_{s=1}^{n}v_sg_sg_s^\top\succ0,
$$
$$
\chi_H(\alpha)=
\sqrt{d\log\det(V_H/(\lambda I_p))+2\log(1/\alpha)}.
\tag{PA.20}
$$

这里 $\det(V_H/(\lambda I_p))$ 表示 $\det(\lambda^{-1}V_H)$。$\mathsf M_H$ 是证明中的创新矩阵，不是证书输入；$V_H$ 与 $\chi_H$ 可以由已见特征和已知代理计算。

**定理 PA-T2。** 以概率至少 $1-\alpha$，单一事件同时满足

$$
\|V_H^{-1/2}\mathsf M_H\|_{\rm F}^2\le \chi_H(\alpha)^2,
\tag{PA.21}
$$

以及对**所有** $\beta\in\mathbb R^p$，

$$
\left\|\sum_{s=1}^{n}\vartheta_{s,H}\xi_s\right\|
\le \chi_H(\alpha)\sqrt{\beta^\top V_H\beta}
+\sum_{s=1}^{n}b_s|\vartheta_{s,H}-g_s^\top\beta|.
\tag{PA.22}
$$

特别地，$\beta$ 可以在读取全部前缀后任意选择。

### 4.1 完整高斯矩阵混合证明

对任意固定矩阵 $A\in\mathbb R^{p\times d}$，由 (PA.12) 及 $g_s$ 的可预见性，

$$
\mathbb E\!\left[
\exp\left\{\langle A,g_s\xi_s^\top\rangle_{\rm F}
-\frac{v_s}{2}\|A^\top g_s\|^2\right\}
\middle|\mathcal F_s^-\right]\le1.
$$

因此逐步相乘后，

$$
\mathbb E\exp\left\{\operatorname{tr}(A^\top \mathsf M_H)
-\frac12\operatorname{tr}\left[A^\top(V_H-\lambda I_p)A\right]\right\}\le1.
\tag{PA.23}
$$

对 $A$ 的各列独立取 $N(0,\lambda^{-1}I_p)$。该分布在观察数据前固定，与轨迹独立；它是证明中的积分变量，不是实际算法随机化。Tonelli 定理允许交换期望和积分。对 $A$ 每列完成平方，得到

$$
\mathbb E\left[
\det(\lambda^{-1}V_H)^{-d/2}
\exp\left\{\frac12\operatorname{tr}(\mathsf M_H^\top V_H^{-1}\mathsf M_H)\right\}
\right]\le1.
\tag{PA.24}
$$

完整配方为：每列 $a\in\mathbb R^p$、对应 $s$，

$$
-\tfrac12a^\top V_Ha+a^\top s
=-\tfrac12(a-V_H^{-1}s)^\top V_H(a-V_H^{-1}s)
+\tfrac12s^\top V_H^{-1}s.
$$

高斯积分的常数为 $\det(\lambda^{-1}V_H)^{-1/2}$，$d$ 列相乘得到 (PA.24)。若 (PA.21) 失败，(PA.24) 内的变量大于 $1/\alpha$；Markov 不等式证明 (PA.21)。

在这个事件上，对任意实际 $\beta$，

$$
\|\mathsf M_H^\top\beta\|
=\|(V_H^{-1/2}\mathsf M_H)^\top V_H^{1/2}\beta\|
\le\|V_H^{-1/2}\mathsf M_H\|_{\rm F}\|V_H^{1/2}\beta\|.
$$

再用精确分解
$\mathcal Z_H=\mathsf M_H^\top\beta+\sum(\vartheta_{s,H}-g_s^\top\beta)\xi_s$
以及幅度合同，得到 (PA.22)。证明对所有 $\beta$ 是路径同时成立的，故观察后选择 $\beta$ 合法。证毕。

### 4.2 原可见信息下的凸证书

令

$$
\boxed{B_H^{\rm feat}(\alpha)
:=\min_{\beta\in\mathbb R^p}
\left\{\chi_H(\alpha)\sqrt{\beta^\top V_H\beta}
+\sum_{s=1}^{n}b_s|\vartheta_{s,H}-g_s^\top\beta|\right\}.}
\tag{PA.25}
$$

该目标连续且凸。因为 $\chi_H(\alpha)>0$、$V_H\succeq\lambda I_p$，它随 $\|\beta\|\to\infty$ 趋于无穷，所以最小值达到。选 $\beta=0$ 给

$$
0\le B_H^{\rm feat}(\alpha)\le \mathcal L_H.
\tag{PA.26}
$$

一个可见的具体规则为

$$
g_s=e^{-\|z_s\|_G^2/2}\binom{1}{G^{1/2}z_s},\qquad p=2d+1.
\tag{PA.27}
$$

这是实际归一化指数 Fock 特征的零次与一次块，满足
$\|g_s\|^2=e^{-h_s}(1+h_s)\le1$，其中 $h_s=\|z_s\|_G^2\ge0$。计算它只需当前已见状态和 $G$。其用途是近似**最终历史权重在历史时刻上的系数形状**；原 CKD 仍使用全部指数核。

另一个简单选择是常数特征 $g_s=1$。固定有限时间基函数、预先声明的有限 Fock 块、只用过去资料训练的可预见规则也可用。规则与 $\lambda$ 的选择须在相应当前轨迹之前声明；若要观察后选择多种规则，用 §6 的统一失败概率。

(PA.25) 可写成二阶锥形式：最小化 $\chi_Ht+\sum b_su_s$，约束
$\|V_H^{1/2}\beta\|\le t$ 及
$-u_s\le\vartheta_{s,H}-g_s^\top\beta\le u_s$。
若 $V_H=LL^\top$ 为 Cholesky 分解，范数应计算为 $\|L^\top\beta\|$。
实际求解器给出的任意有限候选 $\widehat\beta$ 都形成一个合法的**数学候选上界**，无需先证明求到了最小值；同时评估 $\beta=0$ 保留原幅度证书。浮点求值的严格外包络应另行认证。

### 4.3 PA-T2a｜为什么最优值有时仍等于旧幅度项

写 $\chi=\chi_H(\alpha)$、$V=V_H$。选择 $u\in\mathbb R^n$，使

$$
u_s=b_s\operatorname{sign}(\vartheta_{s,H})\quad
(\vartheta_{s,H}\ne0),\qquad
|u_s|\le b_s\quad(\vartheta_{s,H}=0).
\tag{PA.28}
$$

若

$$
\boxed{\|V^{-1/2}\Psi_H^\top u\|\le\chi,}
\tag{PA.29}
$$

则 $\beta=0$ 是 (PA.25) 的全局最小点，故 $B_H^{\rm feat}(\alpha)=\mathcal L_H$。

**证明。** 逐项绝对值的支撑直线给

$$
\sum b_s|\vartheta_{s,H}-g_s^\top\beta|
\ge \mathcal L_H-u^\top\Psi_H\beta.
$$

由 Cauchy 不等式及 (PA.29)，
$u^\top\Psi_H\beta\le\chi\sqrt{\beta^\top V\beta}$。
两式相加使目标总是不小于 $\mathcal L_H$，而 $\beta=0$ 达到 $\mathcal L_H$。证毕。

如果所有 $b_s>0$ 对应的 $\vartheta_{s,H}$ 均非零，则 $u$ 在有效坐标上由 (PA.28) 唯一决定，(PA.29) 也是零点最优的**必要条件**。若令 $a=\Psi_H^\top u$ 且 $\|V^{-1/2}a\|>\chi$，取方向 $h=V^{-1}a$。因为有效坐标的 $\vartheta$ 全非零，足够小的正 $t$ 保持每个绝对值符号，故目标在 $\beta=th$ 的右导数为

$$
\chi\sqrt{a^\top V^{-1}a}-a^\top V^{-1}a<0.
$$

因而存在小的正 $t$ 严格缩紧 $\mathcal L_H$。有零系数时，取 $u_s=0$ 是一个合法选择，(PA.29) 仍是充分条件；不能因这一特定选择失败就断言零点不是最优。

## 5. PA-T3｜固定低维时间子空间：允许末次任意拟合

这一形式不需要可见状态特征，只预先指定时间形状。为处理非恒定幅度，令

$$
\eta_s=\begin{cases}\xi_s/b_s,&b_s>0,\\0,&b_s=0,\end{cases}
\qquad \widetilde\vartheta_s=b_s\vartheta_{s,H},\qquad
\mathcal Z_H=\sum_{s=1}^{n}\widetilde\vartheta_s\eta_s.
\tag{PA.30}
$$

$\eta_s$ 是范数不超过 1 的鞅差，向量 $\widetilde\vartheta_H=(\widetilde\vartheta_1,\ldots,\widetilde\vartheta_n)^\top$ 收集幅度加权的末次系数。取预先给定的确定矩阵 $U\in\mathbb R^{n\times r}$，其列正交且单位长，$1\le r\le n$。令

$$
M_U=\sum_{s=1}^{n}\eta_s U_{s,:}\in\mathbb R^{d\times r}.
$$

每个矩阵增量的 Frobenius 范数不超过 $\|U_{s,:}\|$，平方和为 $r$。由 PA-L1a，以概率至少 $1-\alpha$，

$$
\|M_U\|_{\rm F}\le\sqrt{2r\log(2/\alpha)}=:R_U(\alpha).
\tag{PA.31}
$$

在此事件上，对**所有观察后选择** $a\in\mathbb R^r$，

$$
\boxed{\|\mathcal Z_H\|\le
R_U(\alpha)\|a\|+\|\widetilde\vartheta_H-Ua\|_1.}
\tag{PA.32}
$$

**证明。** 写
$\mathcal Z_H=M_Ua+\sum_s(\widetilde\vartheta_H-Ua)_s\eta_s$，分别用矩阵 Frobenius 范数界和 $\|\eta_s\|\le1$ 即得。证毕。

因此可对 $a$ 取凸最小值，$a=0$ 自动给出 $\mathcal L_H=\|\widetilde\vartheta_H\|_1$。欧氏投影 $a=U^\top\widetilde\vartheta_H$ 也给一个直接可算的候选：

$$
B_{H,U}^{\rm proj}(\alpha)
=\min\{\mathcal L_H,
R_U(\alpha)\|U^\top\widetilde\vartheta_H\|+
\|(I-UU^\top)\widetilde\vartheta_H\|_1\}.
\tag{PA.33}
$$

预定时间形状可以是分段常数或一般固定离散基；不要求实际 CKD 权重属于该子空间。若观察后选了更有利的子空间，则必须在预先字典上计入选择代价。以整个 $n$ 维空间作为子空间时，$R_U\|\widetilde\vartheta_H\|$ 通常大于 $\|\widetilde\vartheta_H\|_1$；低维近似质量才是这一构造的适用条件。

**非空的代数缩紧条件。** 若实际观察到 $\widetilde\vartheta_H=(b/n)\mathbf1_n$，且预先选 $U=\mathbf1_n/\sqrt n$，则 (PA.32) 的候选为
$b\sqrt{2\log(2/\alpha)/n}$，原幅度项为 $b$。当 $n>2\log(2/\alpha)$ 时严格缩紧。该例说明条件具有非空代数内容；它不声称原 CKD 在任意系统上都会产生这个权重向量。应用到实际轨迹需检查 (PA.32) 的残差。

## 6. 多证书、多个末次时刻及比较口径

### 6.1 后选多个特征与多个参照

若预先给定候选证书族 $j\in\mathcal J$、$\pi_j>0$、$\sum\pi_j\le1$，每个候选以失败概率 $\delta\pi_j$ 建立自己的事件，那么所有候选同时覆盖的概率至少 $1-\delta$。可以在实际前缀上取候选的最小值，并且同时与逐路径 $\mathcal L_H$ 取最小。

一个 PA-T2 的特征规则和固定 $\lambda$ 支持全部观察后 $\beta$，不用再为优化中的每个 $\beta$ 支付概率。一个 PA-T3 的预定子空间也支持全部观察后 $a$。一个 PA-T1 的参照支持全部观察后缩放 $c$。

若两个半径都只依赖事前确定数据，可以在看轨迹前选取数值更小的那条已证明公式。对依赖当前轨迹的多个随机证书分别按 $\delta$ 计算，再观察后取较小值，通常只直接得到失败概率至多候选数乘 $\delta$。

### 6.2 有限时域与重复使用

本文默认一个事前指定的 $H$。若要对一组时刻 $\mathcal T$ 同时覆盖，预分配 $\delta_H>0$、$\sum_{H\in\mathcal T}\delta_H\le\delta$，逐时刻应用再取并集即可。此时不能仍把每个时刻都按未分摊的 $\delta$ 解释为全程覆盖。

旧冻结面板的 128 条样本平均和证书缩紧比例是确定后处理描述。每条轨迹的概率定理与样本整体同时覆盖是不同量词；报告样本中零次违约本身不把数值校验升级为额外置信定理。

## 7. 与二阶物理误差及计算精度接合

对 $\zeta_H=(u,v)$，共享族的确定物理界是

$$
\|B\zeta_H\|
\le D_\tau(\zeta_H)
:=\|v+\tau u\|+|\tau|\|u\|.
\tag{PA.34}
$$

证明由 $B\zeta_H=Q(v+\tau u)-\tau u$、$Q$ 正交及三角不等式直接得到。于是任一在单一概率事件上有效的 $B_H(\delta)$ 都给

$$
\boxed{\|e_H\|
\le D_\tau(\zeta_H)+B_H(\delta)
=:C_H^{\rm prob}(\delta),\quad
\Pr(\text{该不等式成立})\ge1-\delta.}
\tag{PA.35}
$$

如果证书与 $\mathcal L_H$ 取了逐路径最小，则概率证书数值不超过上一轮
$C_H^{\rm geom}=D_\tau(\zeta_H)+\mathcal L_H$。代价是从逐路径保证转为声明置信水平的保证；两者应同时列出。

如果已有实现误差认证 $\|\widehat v_H-v_H^*\|\le\delta_H^{\rm comp}$，在该认证成立及同一概率事件上，

$$
\|Bz_H-\widehat v_H\|
\le C_H^{\rm prob}(\delta)+\delta_H^{\rm comp}.
\tag{PA.36}
$$

若证书由浮点数计算，进一步使用已证明的外包络
$C_H^{\rm prob}\le\overline C_H^{\rm prob}$；
$\overline C_H^{\rm prob}+\delta_H^{\rm comp}\le\varepsilon$
便是对应事件上的充分达标条件。该数值外包络是独立实现任务。

真实下一状态仍含当前创新。条件于 $\mathcal F_H^-$，

$$
\mathbb E[\|y_H-v_H^*\|^2\mid\mathcal F_H^-]
=\|e_H\|^2+
\mathbb E[\|\xi_H\|^2\mid\mathcal F_H^-].
\tag{PA.37}
$$

在覆盖历史的事件上，可以把第一项上界为 $(C_H^{\rm prob})^2$。这一步没有从 $\mathcal Z_H$ 的高概率范数界推导出无附加尾部控制的期望界。

## 8. 边界与旧反例核验

| 情形 | 本稿结论 |
| --- | --- |
| $H=1$ | $n=0,\mathcal Z_H=0,\mathcal L_H=0$；所有最小化取零系数得到零噪声项。物理误差仍由初始状态缺口给出 |
| 全部 $b_s=0$ | 历史创新逐路径为零；证书噪声项设零。需要正 $\lambda$ 的公式可保留任意正值，$\beta=0$ 仍给零 |
| 部分 $b_s=0$ | 对应创新为零；PA-T3 按 (PA.30) 定义零向量，避免除零 |
| 一般 $\vartheta$ 依赖创新 | PA-T1 留下 $\Delta_j$；PA-T2/PA-T3 在对所有末次系数同时成立的事件上控制，无须其可预见性 |
| T1 的内生权重交叉项 | 本稿没有删除 $\vartheta_s\vartheta_t\xi_s^\top\xi_t$ 的期望，因此与其非零交叉项完全相容 |
| T2 的末端单脉冲 | 该例 $\vartheta_{n,H}=1$、$\|\mathcal Z_H\|=b$ 逐路径；所有合法 $1-\delta$ 上界在该例的覆盖路径上必须至少为 $b$。含 $\mathcal L_H$ 回退的证书在覆盖路径上恰给 $b$ |
| 指定 source 的统一末次衰减 | 本稿给有限 $H$ 的条件性证书；其缩紧取决于可预见拟合质量与复杂度，不消除 T2 的量词障碍 |
| 原目标与原算法 | 指定 $W_g$、无限指数核以及单位增益更新均保持；辅助特征只参与证书计算 |
| 概率与数值 | 理论事件、冻结样本描述、浮点求值以及严格区间认证分别报告 |

## 9. 本稿命题状态与论文位置

本稿证明了：PA-L1a（确定预算的无维数半径）、PA-L1b（可预见预算的标量混合半径）、PA-L2（已知线性 MGF 的向量半径）、PA-T1（参照族与后选缩放）、PA-T2（自归一化矩阵事件及全部末次拟合系数）、PA-T2a（零点最优可检查条件）、PA-T3（预定时间子空间）以及它们与物理证书的连接。以上是作者证明状态，最终接收状态以独立审阅绑定的文件哈希为准。

论文逻辑上，本稿接在 [T1 的精确末次分解](../continuation_02/01_TERMINAL_CERTIFICATE.md) 之后，与 [T2 的末端脉冲边界](../continuation_02/02_TERMINAL_OBSTRUCTION.md) 同时阅读。主公式可选 (PA.25) 与 (PA.35)：**把最终权重用可预见历史特征拟合，给拟合部分统一概率保障，再按实际偏离付出幅度代价。** 参照形式用于解释小扰动区间中的改进机制；它要求的额外信息单独标明。
