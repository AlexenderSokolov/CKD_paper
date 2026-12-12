# D2｜内生末次权重的定量依赖：二次修正与非零均值反例

日期：2026-12-12。**状态：作者推导稿，待非作者独立复核。** 本稿保持原二阶系统、共享几何、实际指数核、单位增益 source 和严格过去的标签范围。它回答一个具体问题：过程噪声改变历史权重以后，原本线性的噪声传播会增加多少修正？

本稿证明三组结论。

1. 实际指数核的归一化特征与反向投影分析算子具有显式的状态扰动界。
2. 在固定有限 H 的小幅度噪声下，末次历史噪声等于一项使用无噪权重的鞅变换，加上 O_H(b²) 的逐路径修正。共享几何使无噪权重的 ℓ₂ 范数至多为 1。
3. 原族内部一个只有一次历史创新的例子已经产生严格正的末次噪声均值，且其首项恰为 b²。这个例子给出了二次修正的必要性。

无噪参照使用真实系统参数时，属于证明/评分端的参照。一般部署证书需要使用预先声明的可计算参照族，并按 [D1](01_PREDICTABLE_ANCHOR.md) 支付选择所需的概率代价。两者的输入范围在下文分列。

## 0. 模型、噪声和本稿的两个前缀

固定 d≥1、有限整数 H≥1、n=H−1、|τ|<1、固定 Q∈O(d)。定义

$$
G=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\quad
C=\begin{pmatrix}\tau(Q-I_d)&Q\\I_d&0\end{pmatrix},\quad
J=\binom{I_d}{0},\quad B=[\tau(Q-I_d)\ \ Q].
\tag{DG.1}
$$

实际轨迹和指定干净目标为

$$
z_{t+1}=Cz_t+J\xi_t,\quad y_t=Bz_t+\xi_t,\quad\mu_t=Bz_t.
$$

初态 z₁ 在初始信息 F₀ 中可测且 ||z₁||_G≤r₀；Q 是固定参数。可取确定初态，这正是原冻结面板的情况。主合同为已知确定幅度 bₛ≥0 以及

$$
\|\xi_s\|\le b_s,\qquad
\mathbb E[\xi_s\mid\mathcal F_s^-]=0,
\qquad\mathcal F_0\subseteq\mathcal F_s^-\subseteq\mathcal F_s\subseteq\mathcal F_{s+1}^-.
\tag{DG.2}
$$

每个 zₛ 在 Fₛ⁻ 可测，每个 ξₛ 在 Fₛ 可测。平方方差预算若使用，记 E[||ξₛ||²|Fₛ⁻]≤σₛ²≤bₛ²。所有预算是确定数。

令 R=G^{1/2}，使用原 Fock 特征

$$
\phi(z)=\bigoplus_{k\ge0}(Rz)^{\otimes k}/\sqrt{k!},\quad
K(z,q)=e^{z^\top Gq},\quad \kappa(z)=e^{\|z\|_G^2}.
\tag{DG.3}
$$

source 为 W₀=0 以及

$$
W_t=W_{t-1}+(y_t-W_{t-1}\phi_t)\phi_t^*/\kappa_t.
\tag{DG.4}
$$

末次 H 的历史标签权重 ϑₛ,H 满足 v_H*=Σₛ≤nϑₛ,H yₛ。其精确误差分解为

$$
e_H=B\zeta_H-\mathcal Z_H,\quad
\zeta_H=z_H-\sum_{s\le n}\vartheta_{s,H}z_s,\quad
\mathcal Z_H:=\sum_{s\le n}\vartheta_{s,H}\xi_s.
\tag{DG.5}
$$

本稿分析 \(\mathcal Z_H\)。它是历史创新对末次预测的作用；当前尚未揭晓的 ξ_H 不在其中。误差的物理重构项 Bζ_H 沿用 T1 的二阶几何证书。

### 0.1 参照前缀的两种用途

对任意另一个有限状态前缀 \(\bar z_1,\ldots,\bar z_H\)，可按同一核和同一 source 代数计算它的标签权重 \(\bar\vartheta\)。本稿的扰动引理对这种任意参照前缀逐路径成立。

后面的二次修正定理进一步指定**无噪参照**

$$
z_t^0=C^{t-1}z_1,\qquad 1\le t\le H.
\tag{DG.6}
$$

它保持与实际过程相同的初态和真实 Q，并令历史创新为零。其权重记 ϑ⁰_H。它在 F₀ 可测；若初态确定，ϑ⁰_H 是确定向量。算法通常不知道真实 Q，因此这个特殊参照本身不构成可见信息证书。若研究者预先知道一组候选系统参数，每个候选前缀可作为 D1 的预声明参照；事后选用一个候选必须使用该文的同时概率事件。

## 1. DG1｜归一化指数特征的全局扰动常数

定义单位特征与投影

$$
\nu(z)=\phi(z)/\sqrt{\kappa(z)},\qquad
P(z)=I-\nu(z)\nu(z)^*.
\tag{DG.7}
$$

**命题。** 对任意 z,q∈R^{2d}，记 Δ=||z−q||_G，则

$$
\langle\nu(z),\nu(q)\rangle=e^{-\Delta^2/2},
\quad
\|\nu(z)-\nu(q)\|^2=2(1-e^{-\Delta^2/2})\le\Delta^2,
\tag{DG.8}
$$

$$
\|P(z)-P(q)\|_{\rm op}=\sqrt{1-e^{-\Delta^2}}\le\min\{1,\Delta\}.
\tag{DG.9}
$$

若同时比较 z_t,z_s 与 \(\bar z_t,\bar z_s\)，令 E_j=||z_j−\bar z_j||_G，则归一化核满足

$$
\left|e^{-\|z_t-z_s\|_G^2/2}-e^{-\|\bar z_t-\bar z_s\|_G^2/2}\right|
\le \eta_{ts}:=\min\{1,(E_t+E_s)/\sqrt e\}.
\tag{DG.10}
$$

**证明。** 用 (DG.3) 的核与自核相除，得到内积。单位向量差的平方范数等于 2−2 倍内积；用 1−e^{−x}≤x 得第二式。两个单位向量的一维正交投影之差，算子范数为夹角正弦，即 √(1−c²)，c 为两者内积。可在它们张成的二维空间直接写矩阵验证；当向量相同时两边为零。以 c=e^{−Δ²/2} 代入，得到 (DG.9)。

为了证明 (DG.10)，把 G 范数通过 R 变成欧氏范数。函数 f(a)=e^{−||a||²/2} 的梯度范数为 ||a||e^{−||a||²/2}，其全局最大值在 ||a||=1 处等于 1/√e。均值公式给 |f(a)−f(b)|≤||a−b||/√e，而两函数值均在 (0,1] 内，其差也至多为 1。最后用三角不等式估计两个状态差之差。证毕。

这里的归一化是对原核和原 source 的等价表示；真实的预测器仍使用 (DG.3)–(DG.4)。

## 2. DG2｜末次归一化权重的两种扰动界

对实际前缀，令 Γ 为历史单位特征 Gram 矩阵，T 为其含对角下三角部分，并令

$$
\Gamma_{ts}=e^{-\|z_t-z_s\|_G^2/2},\quad
T=\operatorname{tril}(\Gamma),\quad
\gamma_s=e^{-\|z_H-z_s\|_G^2/2},
$$

$$
w=T^{-\top}\gamma,\qquad
\vartheta_{s,H}=e^{(\|z_H\|_G^2-\|z_s\|_G^2)/2}w_s.
\tag{DG.11}
$$

参照前缀对应 \(\bar T,\bar\gamma,\bar w\)。空历史 H=1 时这些向量和矩阵按空对象解释。

**命题。** 两组归一化权重均满足 ||w||₂≤1、||\bar w||₂≤1。对 H≥2，设

$$
d_\gamma=\left(\sum_{s\le n}\eta_{Hs}^2\right)^{1/2},\quad
 d_T=\left(\sum_{1\le s<t\le n}\eta_{ts}^2\right)^{1/2}.
\tag{DG.12}
$$

则

$$
\boxed{
\|w-\bar w\|_2\le L_H^{w}:=
\min\left\{2,\ E_H+\sqrt2\sum_{s\le n}E_s,
\ 2(d_\gamma+d_T\|\bar w\|_2)\right\}.}
\tag{DG.13}
$$

其中 η 使用 (DG.10)。也可把第三项中的 dγ、dT 分别换成可实际求得的 ||γ−\barγ||₂ 与 ||T−\bar T||₂，仍有合法界。H=1 取 \(L_1^w=0\)。

### 2.1 归一化权重和逆范数

对任一前缀，从末次单位查询 u_H=ν(z_H) 出发，按 s=n,n−1,…,1 定义 u_s=P(z_s)u_{s+1}。令 w_s=〈ν(z_s),u_{s+1}〉。每步有正交能量式

$$
\|u_{s+1}\|^2=\|u_s\|^2+w_s^2.
$$

求和得到 Σwₛ²=1−||u₁||²≤1。另一方面，逐步减去被投影的方向，得到

$$
w_s=\langle\nu_s,\nu_H\rangle-\sum_{t>s}\langle\nu_s,\nu_t\rangle w_t,
$$

即 Tᵀw=γ。这也证明了 (DG.11) 与原有序投影权重的一致性。

Γ 是 Gram 矩阵，故 Γ≽0，且 T+Tᵀ=I+Γ≽I。因此对任意 a，

$$
\|Ta\|\,\|a\|\ge a^\top Ta\ge\|a\|^2/2.
$$

于是 T 可逆且 ||T⁻¹||₂≤2；T 是单位下三角也直接保证了可逆性。参照前缀同理。

### 2.2 由三角线性方程得到的界

两组方程相减，有

$$
T^\top(w-\bar w)=(\gamma-\bar\gamma)-(T-\bar T)^\top\bar w.
$$

应用刚证明的逆范数界，得到

$$
\|w-\bar w\|_2\le
2\{\|\gamma-\bar\gamma\|_2+\|T-\bar T\|_2\|\bar w\|_2\}.
$$

(DG.10) 和 Frobenius 范数大于等于算子范数给 (DG.13) 的第三项。两组权重都在单位球内，差范数也至多为 2。

### 2.3 由反向正交分解得到的界

对任意单位向量 ν，定义等距映射

$$
\mathcal J_\nu v=(P_\nu v,\langle\nu,v\rangle)
\quad\text{从}\quad\mathcal H\quad\text{到}\quad\mathcal H\oplus\mathbb R.
$$

它保留范数，因为两个分量构成正交分解。若 ν、μ 是单位向量，写 c=〈ν,μ〉。在它们张成的二维空间上计算，得到

$$
\|\mathcal J_\nu-\mathcal J_\mu\|_{\rm op}^2
=(1-c^2)+2(1-c)=(1-c)(3+c)
\le 2\|\nu-\mu\|^2.
\tag{DG.14}
$$

当 ν=μ 时两边为零；ν=−μ 时左边为 4，上界为 8，原最大值公式仍给 4。其余情形中，(Pν−Pμ)² 在该二维空间为 (1−c²)I，加上 (ν−μ)(ν−μ)* 后，最大特征值就是上式。空间正交补上的差算子为零。

连续应用 \(\mathcal J_{\nu_n},\ldots,\mathcal J_{\nu_1}\)，每一步把已有的实数输出原样保留，得到一个从输入查询到“末端残留加全部 w 分量”的等距分析算子。将它与参照分析算子比较，用乘积的望远镜展开：每替换一步，其余因子的范数均为 1，所以总算子差至多为

$$
\sqrt2\sum_{s\le n}\|\nu(z_s)-\nu(\bar z_s)\|.
$$

再改变查询输入，由分析算子的范数为 1，增加至多 ||ν(z_H)−ν(\bar z_H)||。读取 w 分量是收缩映射。应用 (DG.8) 即得 (DG.13) 的第二项。证明中保留了反向投影的原顺序，没有交换任意两个投影。证毕。

## 3. DG3｜无噪参照下的原权重与历史噪声差

现在使用 (DG.6) 的真实无噪参照，并记 r=||z₁||_G≤r₀、θ⁰=ϑ⁰_H。共享几何满足 CᵀGC=G 和 JᵀGJ=I。直接归纳给出

$$
\|z_t^0\|_G=r,\qquad
z_t-z_t^0=\sum_{u<t}C^{t-1-u}J\xi_u,
\quad E_t:=\|z_t-z_t^0\|_G\le B_t:=\sum_{u<t}b_u.
\tag{DG.15}
$$

共享几何的等式可由 (DG.1) 分块相乘验证；G 正定来自 |τ|<1。C 在 G 范数下等距，J 保留输入范数，故上面的三角不等式成立。

所有无噪自核均等于 e^{r²}，(DG.11) 的末次尺度比为 1。因此

$$
\boxed{\theta^0=w^0,\qquad\|\theta^0\|_2\le1.}
\tag{DG.16}
$$

令

$$
A_s=r_0(E_H+E_s)+(E_H^2+E_s^2)/2,\qquad
A=\max_{s\le n} A_s,
\quad \mathfrak b=\left(\sum_{s\le n}b_s^2\right)^{1/2}.
\tag{DG.17}
$$

对 H=1，定义 A=0、\(\mathfrak b=0\)。计算 \(L_H^{w}\) 时在 (DG.13) 中使用实际与无噪参照。定义

$$
\mathcal Z_H^0=\sum_{s\le n}\theta_s^0\xi_s,\qquad
\mathcal R_H^{\rm exact}=\sum_{s\le n}b_s|\vartheta_{s,H}-\theta_s^0|.
\tag{DG.18}
$$

**定理。** 逐路径成立

$$
\boxed{\|\mathcal Z_H-\mathcal Z_H^0\|\le\mathcal R_H^{\rm exact}
\le\mathcal R_H^{\rm geom}:=
\mathfrak b\{e^A L_H^{w}+(e^A-1)\|\theta^0\|_2\}.}
\tag{DG.19}
$$

把 Eₜ 换成确定的 Bₜ，以及 ||θ⁰||₂ 换成 1，可获得只用 r₀、H、幅度日程的确定上界。这个确定上界对每个固定 Q 统一有效，但没有让 θ⁰ 变成预测器可观测量。

**证明。** 第一项来自逐项三角不等式和 ||ξₛ||≤bₛ。将 zₜ=zₜ⁰+(zₜ−zₜ⁰) 展开平方范数，得到

$$
|\|z_t\|_G^2-r^2|\le2r_0 E_t+E_t^2.
$$

所以对 \(\lambda_s=\exp\{(\|z_H\|_G^2-\|z_s\|_G^2)/2\}\)，有

$$
 e^{-A_s}\le\lambda_s\le e^{A_s},\qquad
 |\lambda_s-1|\le e^{A_s}-1\le e^A-1.
$$

记 Λ=diag(λₛ)。由 (DG.11) 和 (DG.16)，

$$
\vartheta_H-\theta^0=\Lambda(w-w^0)+(\Lambda-I)\theta^0.
$$

于是 \(\|\vartheta_H-\theta^0\|_2\le e^A L_H^{w}+(e^A-1)\|\theta^0\|_2\)。将 Cauchy–Schwarz 应用于 Σbₛ|ϑₛ−θ⁰ₛ| 得 (DG.19)。当用 Bₜ 替代 Eₜ 时，所有用于上界的表达式对各 Eₜ 非减，因此保留合法性。证毕。

## 4. DG4｜固定 H 的二次依赖修正与风险接口

固定非负幅度日程 \(\bar b_s\)，令 \(b_s=b\bar b_s\)，b≥0。记

$$
S_t=\sum_{u<t}\bar b_u,\quad S=S_H,\quad
K_H=S_H+\sqrt2\sum_{s\le n}S_s,\quad
\|\bar b\|_2=\left(\sum_{s\le n}\bar b_s^2\right)^{1/2}.
\tag{DG.20}
$$

对固定 b_*>0，令

$$
A_*=2r_0 b_*S+b_*^2S^2,
$$

$$
K_{H,*}=\|\bar b\|_2 e^{A_*}
\{K_H+2r_0S+b_*S^2\}.
\tag{DG.21}
$$

H=1 或所有 \(\bar b_s=0\) 时，所有这些量按空和/零和解释，K_{H,*}=0。

**定理。** 对所有 0≤b≤b_*，对于同一固定 Q、同一初态及任意满足幅度合同的过程，

$$
\boxed{\|\mathcal Z_H-\mathcal Z_H^0\|\le K_{H,*} b^2.}
\tag{DG.22}
$$

如果同时满足 MDS，则 \(\mathcal Z_H^0\) 是使用 F₀ 可测系数的合法鞅变换，并有

$$
\mathbb E[\mathcal Z_H^0]=0,\qquad
\mathbb E\|\mathcal Z_H^0\|^2
=\sum_{s\le n}\mathbb E\{(\theta_s^0)^2\|\xi_s\|^2\}
\le\mathbb E\sum_{s\le n}(\theta_s^0)^2\sigma_s^2.
\tag{DG.23}
$$

特别地，若 \(\bar b_s\le1\)，则 \(\mathbb E\|\mathcal Z_H^0\|^2\le b^2\)。进一步，

$$
\boxed{\|\mathbb E \mathcal Z_H\|\le K_{H,*}b^2,\qquad
\left|\|\mathcal Z_H\|_{L^2}-\|\mathcal Z_H^0\|_{L^2}\right|\le K_{H,*}b^2.}
\tag{DG.24}
$$

在确定初态下，[概率稿的定理 PA-L1a](01_PREDICTABLE_ANCHOR.md) 对确定参照系数直接给出：对 0<δ<1，至少以概率 1−δ，

$$
\boxed{\|\mathcal Z_H\|\le
\sqrt{2\log(2/\delta)\sum_{s\le n}b_s^2(\theta_s^0)^2}
+\mathcal R_H^{\rm exact}
\le b\sqrt{2\log(2/\delta)\sum_{s\le n}\bar b_s^2(\theta_s^0)^2}
+K_{H,*}b^2.}
\tag{DG.25}
$$

式 (DG.25) 使用定理 PA-L1a，取 \(X_s=\theta_s^0\xi_s\) 和确定预算 \(\overline V=\sum_{s\le n}b_s^2(\theta_s^0)^2\)。此处确定初态使参照系数与预算均为确定量。初态随机时，本稿不直接把这个预算当作确定数；需要另行条件于 F₀ 验证相应条件合同，或使用确定上包络。

**证明：二次修正。** (DG.15) 给 Eₜ≤bSₜ。因此 (DG.13) 的投影链上界给 \(L_H^{w}\le bK_H\)，而 (DG.17) 给 A≤2r₀bS+b²S²≤A_*。由 e^A−1≤e^{A_*}A，

$$
e^A L_H^{w}+(e^A-1)\|\theta^0\|_2
\le e^{A_*}b\{K_H+2r_0S+b_*S^2\},
$$

其中使用 ||θ⁰||₂≤1 和 b≤b_*。再用 \(\mathfrak b=b\|\bar b\|_2\) 代入 (DG.19)，得到 (DG.22)。

**证明：均值和二阶矩。** 对 s<t，θₛ⁰、θₜ⁰、ξₛ 在 Fₜ⁻ 可测，故

$$
\mathbb E[(\theta_s^0\theta_t^0)\langle\xi_s,\xi_t\rangle]
=\mathbb E[(\theta_s^0\theta_t^0)\langle\xi_s,\mathbb E[\xi_t\mid\mathcal F_t^-]\rangle]=0.
$$

这里消去的是初始时刻已经确定的参照系数下的交叉项。所有量由有限幅度和 ||θ⁰||₂≤1 保证可积。各项均值为零，展开平方就得到 (DG.23)。条件方差界可通过再条件于 Fₛ⁻ 得到。\(\bar b_s\le1\) 时，Σbₛ²(θₛ⁰)²≤b²||θ⁰||₂²≤b²。

(DG.24) 第一式来自 \(\mathbb E\mathcal Z_H^0=0\)、Jensen 和 (DG.22)，第二式来自 L² 空间的反三角不等式。最后在定理 PA-L1a 的参照鞅变换概率事件上使用 (DG.19)，即可得到 (DG.25)。证毕。

### 4.1 定理的量词与可用范围

- **小噪声、固定时域。** O_H(b²) 固定 H、r₀ 和 \(\bar b\)。K_{H,*} 可以随 H 很快增长，不能从 (DG.22) 推出固定 b、H→∞ 的统一保证。
- **对 Q 的统一常数。** K_{H,*} 不含 Q。参照系数 θ⁰ 仍依赖真实 Q；这两件事须同时写清。
- **最紧的比较项。** 若评分端知道原冻结无噪轨迹，直接计算 \(\mathcal R_H^{\rm exact}\) 往往比状态尺度包络更紧。对原 b=0 权重的确定性重用不引入新随机样本。
- **可见信息证书。** 若 θ⁰ 无法由允许输入计算，就只把它用作理论/评分参照。实际证书使用 D1 的预声明参照族及其权重选择代价，或继续使用 T1 的逐路径幅度证书。
- **H=1 与 b=0。** 前者没有历史创新，\(\mathcal Z_1=\mathcal Z_1^0=0\)；后者实际轨迹等于无噪轨迹，修正为零。
- **末端脉冲。** T2 的反例中末次参照权重包含最后一个标签，参考噪声本身即可有 b 量级。二次依赖修正没有把这个一阶噪声消除。

## 5. DG5｜一次历史创新已经产生非零均值

**命题。** 在原系统族内，存在 H=2 的合法 B-MDS 过程，使末次历史噪声 \(\mathcal Z_2\) 的均值严格为正。具体取 d=1、τ=0、Q=1、x₀=x₁=a>0、ξ₁=εb，ε 等概率取 ±1，b>0；令 ξ₂=0。则

$$
\vartheta_{1,2}=e^{a\varepsilon b},\qquad
\boxed{\mathcal Z_2=b\sinh(ab)+\varepsilon b\cosh(ab).}
\tag{DG.26}
$$

从而

$$
\boxed{\mathbb E \mathcal Z_2=b\sinh(ab)>0,\qquad
\operatorname{Var}(\mathcal Z_2)=b^2\cosh^2(ab).}
\tag{DG.27}
$$

当 a 固定、b↓0 时，\(\mathbb E\mathcal Z_2=ab^2+O(b^4)\)。不存在有限确定 V 使

$$
\mathbb E e^{\lambda \mathcal Z_2}\le e^{\lambda^2V/2}
\quad\text{对全部实数 }\lambda\text{成立}.
\tag{DG.28}
$$

在真实均值处中心化后，其矩母函数有精确表达

$$
\mathbb E e^{\lambda(\mathcal Z_2-\mathbb E \mathcal Z_2)}
=\cosh\{\lambda b\cosh(ab)\}
\le e^{\lambda^2b^2\cosh^2(ab)/2}.
\tag{DG.29}
$$

**证明。** τ=0、Q=1 时 C 交换两个状态块，G=I₂，x_{t+1}=x_{t-1}+ξₜ。因此 z₁=(a,a)、z₂=(a+εb,a)。只有一个历史标签，source 给

$$
\vartheta_{1,2}=K(z_2,z_1)/\kappa(z_1)
=\exp\{(a+\varepsilon b)a+a^2-2a^2\}=e^{a\varepsilon b}.
$$

于是 \(\mathcal Z_2=\varepsilon b e^{a\varepsilon b}\)。将指数写成 cosh 与 sinh，利用 ε²=1，得到 (DG.26)。均值和方差立即得到 (DG.27)。自然过滤在揭晓 ξ₁ 前平凡，故 Eξ₁=0；ξ₂ 恒为零，所以符合原 B-MDS 和真实连续状态时序。

有限两点分布的矩母函数在 λ=0 可微，其导数为 \(\mathbb E\mathcal Z_2>0\)；(DG.28) 右侧在零点的导数为零。因此对充分小的正 λ，(DG.28) 失败。最后，E exp(λεs)=cosh(λs)，而 cosh(u)≤exp(u²/2)。后者可由对 u≥0 比较 log cosh(u) 的导数 tanh(u)≤u 并从零积分证明，负 u 用偶性。证毕。

这个例子只有一个历史噪声项，不涉及两个时刻的交叉项。它把“最终权重可能破坏零均值”这一点单独显示出来。对于无噪参照，θ⁰₁,₂=1、\(\mathcal Z_2^0=\varepsilon b\)；其参照修正精确为

$$
|\mathcal Z_2-\mathcal Z_2^0|=b|e^{a\varepsilon b}-1|
\le b(e^{ab}-1)=ab^2+O(b^3).
\tag{DG.30}
$$

因此一般类中的依赖修正不能统一提高为 o(b²)。这是关于 \(\mathcal Z_H\) 这一精确分解分量的结论；完整预测误差还包含相关的 Bζ_H，需继续按 (DG.5) 合并。

## 6. 与既有结论的衔接

| 既有对象 | 本稿新增的可用内容 | 需要保留的条件 |
| --- | --- | --- |
| T1 最终权重与 Gram 求解 | 单位特征、反向分析算子和三角系统的扰动界 | 使用原投影次序与同一核 |
| T1 末次历史噪声幅度证书 | 与预先确定权重的精确差额项 | 事后选择参照需要同时概率事件 |
| 共享守恒几何 | 无噪参考权重 ℓ₂≤1，尺度变化由状态扰动决定 | 真实无噪参照一般是证明/评分量 |
| B-MDS 合同 | 参照项的交叉项消去和概率控制 | 参照系数在初始信息中已知 |
| T1 非正交交叉项例子 | 一次噪声即可产生非零均值的精确例子 | 不对内生权重使用零均值假设 |
| T2 有限前缀末端脉冲 | 参考噪声保持一阶末次影响 | 固定 H 小幅度分析与增长 H 分开 |

本稿没有完成证书浮点区间认证；所有几何界首先是精确实数定理。实际计算的末次预测误差继续通过已审查的计算接口添加。

## 7. 研究状态与来源

- DG1–DG5：作者证明完成，待独立复核。
- 概率半径 (DG.25)：引用同批次 [概率稿的定理 PA-L1a](01_PREDICTABLE_ANCHOR.md)；最终接收状态以独立审阅绑定的文件哈希为准。
- [T1 完整前置定义、权重与非交换投影](../continuation_02/01_TERMINAL_CERTIFICATE.md)。
- [T2 末端脉冲与量词](../continuation_02/02_TERMINAL_OBSTRUCTION.md)。
- [P1 共享等距传播与噪声合同](../01_STATE_KERNEL.md)。
- 本稿未新增随机实验、参数扫描、核替换或算法变体。
