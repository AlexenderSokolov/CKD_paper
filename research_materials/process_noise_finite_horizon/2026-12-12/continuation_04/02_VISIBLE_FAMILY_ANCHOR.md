# VFA｜由真实系统单一事件转移到可见锚点：有限时域完整证明

日期：2026-12-12。状态：作者完整证明稿，等待独立复核。本文只写理论及可实现的确定公式；没有新增随机样本、训练、参数扫描或预测器修改。

## 0. 结论、信息合同与贡献边界

**真实未知 Q 不必输入证书。** 先对固定真实系统的无噪权重建立一个概率事件，再用逐路径不等式转移到可见锚点。一条预先声明的正交 Procrustes 规则给出可计算锚点；它不要求完整算子覆盖，且保留固定 H 的二次修正。

本结论没有把末次选择的锚点当成可预见鞅系数。全部转移式从**同一个固定真实 Q 的事件**逐路径推出，因而支持全部末次候选和全部实数缩放。代价完整留在锚点到真实无噪权重的显式上包络中。

一般概率步骤是“控制一个确定锚点，再作三角不等式”。CKD 的具体内容是：共享守恒几何使无噪权重二范数至多为 1；原指数核的归一化投影链给出权重敏感性；可见状态距离与回归残差把敏感性变成可计算上包络；这些结构使固定 H 的代价为二次量。

本轮主作者报告：使用未截断半径的基本 Procrustes 转移式在原 768 个含噪前缀上均选 c=0，未缩紧幅度项。这个数值结论由本批结果稿及独立复核负责；本文不重新运行诊断。后文的半径截断、覆盖细化、归一化权重及字典仅是理论接口，**未在该面板另外评价或选择**。本定理解决的是信息可见性及固定 H 阶数，不声称此次有实际缩紧。

采用上一批 [D1](../continuation_03/01_PREDICTABLE_ANCHOR.md) 与 [D2](../continuation_03/02_DEPENDENCE_AND_GEOMETRY.md) 的模型。固定 d≥1、有限整数 H≥1、n=H−1、确定初态 z₁、|τ|<1 和固定但未知的 Q∈O(d)。令

$$
C_R=\begin{pmatrix}\tau(R-I_d)&R\\I_d&0\end{pmatrix},\quad
J=\binom{I_d}{0},\quad
G=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},
\tag{VFA.1}
$$

$$
z_t=(x_t,x_{t-1}),\quad z_{t+1}=C_Qz_t+J\xi_t,
\quad\|\xi_t\|\le b_t,\quad
\mathbb E[\xi_t\mid\mathcal F_t^-]=0.
\tag{VFA.2}
$$

幅度 bₛ≥0 为已知确定数。zₛ 在第 s 次创新揭晓前可见。第 H 次预测仅用 s<H 的标签 yₛ=xₛ₊₁。算法保持原指数核、W₀=0 和单位增益 source：

$$
K_G(z,w)=e^{z^\top Gw},\quad
W_s=W_{s-1}+\frac{(y_s-W_{s-1}\phi_s)\phi_s^*}{\kappa_s},
\quad \kappa_s=e^{\|z_s\|_G^2}.
\tag{VFA.3}
$$

原末次权重记为 θ=ϑ_H∈ℝⁿ，历史噪声及幅度项为

$$
\mathcal Z_H=\sum_{s=1}^n\theta_s\xi_s,
\qquad \mathcal L_H=\sum_{s=1}^n b_s|\theta_s|.
\tag{VFA.4}
$$

允许的证书输入只有 z₁,…,z_H、τ、G、幅度日程、置信水平和声明的计算规则。Q、B 和创新实现均不是输入。真实无噪权重仅用于证明及比较。记

$$
r=\|z_1\|_G,\quad
\mathfrak b=\Big(\sum_{s=1}^n b_s^2\Big)^{1/2},\quad
b_{\max}=\max_{s\le n}b_s,\quad D_b=\operatorname{diag}(b_1,\ldots,b_n),
\quad q_\delta=\sqrt{2\log(2/\delta)}.
\tag{VFA.5}
$$

H=1 时空向量、求和、最大幅度及全部噪声界均定义为零。

## 1. 共享几何与归一化权重

### 1.1 每个正交候选的无噪轨迹保持同一半径

对任意 R∈O(d)，定义

$$
z_t^0(R)=C_R^{t-1}z_1,\qquad a_R=\vartheta_H^0(R,z_1).
\tag{VFA.6}
$$

由 ‖(x,v)‖²_G=‖v+τx‖²+(1−τ²)‖x‖² 和 x⁺=R(v+τx)−τx 直接得到

$$
C_R^\top GC_R=G,\quad J^\top GJ=I_d,\quad
\|z_t^0(R)\|_G=r.
\tag{VFA.7}
$$

这对任何正交候选 R 成立，不要求 R=Q。

### 1.2 原 source 的归一化权重及二范数

令 ν(z)=φ_G(z)/√κ(z)。对任意状态前缀，定义

$$
\Gamma_{ts}=e^{-\|z_t-z_s\|_G^2/2}\quad(1\le t,s\le n),\quad
T=\operatorname{tril}(\Gamma),\quad
\gamma_s=e^{-\|z_H-z_s\|_G^2/2},\quad
w=T^{-\top}\gamma.
\tag{VFA.8}
$$

则

$$
\theta_s=\lambda_s w_s,\quad
\lambda_s=\exp\{(\|z_H\|_G^2-\|z_s\|_G^2)/2\},\quad
\|w\|_2\le1.
\tag{VFA.9}
$$

**证明。** 从单位查询 ν_H 出发，按 n,…,1 的原次序作正交投影。每次取出的标量为 wₛ；正交能量式给 Σwₛ²≤1。展开后续被取出的方向得到
wₛ=〈νₛ,ν_H〉−Σ_{t>s}〈νₛ,νₜ〉wₜ，即 Tᵀw=γ。还原自核比例给 θₛ=λₛwₛ。另外 T+Tᵀ=I+Γ≽I，所以 ‖T⁻¹‖₂≤2。证毕。

无噪候选的范数全为 r，故 λₛ=1，进而

$$
\boxed{a_R=w^0(R),\qquad\|a_R\|_2\le1.}
\tag{VFA.10}
$$

尤其 a_Q 是固定模型中的确定向量。

### 1.3 一个显式敏感性函数

对非负状态距离上包络 D=(D₁,…,D_H) 和参考归一化权重 a，定义

$$
\eta_{ts}(D)=\min\{1,(D_t+D_s)/\sqrt e\},\quad
d_\gamma(D)=\Big(\sum_{s=1}^n\eta_{Hs}(D)^2\Big)^{1/2},
$$

$$
d_T(D)=\Big(\sum_{1\le s<t\le n}\eta_{ts}(D)^2\Big)^{1/2},
$$

$$
\boxed{\mathscr S_H(D;a)=
\min\left\{2,\ D_H+\sqrt2\sum_{s=1}^nD_s,
\ 2[d_\gamma(D)+d_T(D)\|a\|_2]\right\}.}
\tag{VFA.11}
$$

若两前缀满足 ‖zₜ−z̄ₜ‖_G≤Dₜ，a 为第二前缀的归一化权重，w 为第一前缀的归一化权重，则

$$
\boxed{\|w-a\|_2\le\mathscr S_H(D;a).}
\tag{VFA.12}
$$

**证明。** 原指数 Fock 特征满足
〈ν(z),ν(z̄)〉=exp(−‖z−z̄‖²_G/2)，故 ‖ν(z)−ν(z̄)‖≤‖z−z̄‖_G。归一化核对两状态差的梯度范数至多 1/√e；两组对应核值之差由 ηₜₛ 控制。两组三角方程相减，使用 ‖T⁻¹‖₂≤2 得第三项。

对第二项，令 \(\mathcal J_\nu v=(P_\nu v,\langle\nu,v\rangle)\)。它是等距映射。若 c=〈ν,μ〉，直接在两向量张成的平面计算得

$$
\|\mathcal J_\nu-\mathcal J_\mu\|_{\rm op}^2
=(1-c)(3+c)\le2\|\nu-\mu\|^2.
$$

按原反向次序连续应用这些映射，逐个替换给出总算子差至多 √2ΣₛDₛ；替换查询增加至多 D_H。读取权重坐标是收缩。最后，两组权重均在单位球中，差至多 2。所有比较均保留原投影次序。证毕。

## 2. VFA-T1｜一个真实系统事件，全部末次锚点及缩放

### 2.1 唯一概率事件

固定真实 Q。a_Q 在所有创新揭晓前已确定，所以 D1 的有界 Hilbert 鞅差界给

$$
\mathcal E_Q(\delta)=\left\{
\left\|\sum_s(a_Q)_s\xi_s\right\|
\le q_\delta\|D_ba_Q\|_2\right\},\quad
\Pr_Q(\mathcal E_Q(\delta))\ge1-\delta.
\tag{VFA.13}
$$

该浓缩式可由径向 cosh 证明：对向量鞅差 Xₛ 及确定界 ‖Xₛ‖≤cₛ，条件零均值和双曲余弦的端点弦界给
E cosh(λ‖ΣXₛ‖)≤exp(λ²Σcₛ²/2)。利用 cosh(u)≥eᵘ/2、Markov 不等式并优化 λ，得到半径 √{2Σcₛ²log(2/δ)}。取 Xₛ=(a_Q)ₛξₛ 即得 (VFA.13)；完整一般证明见 D1。

这是固定模型下整条有限前缀的覆盖概率，不是给定完整已见前缀后的条件覆盖率。

### 2.2 一般转移定理

设 a∈ℝⁿ 是任意末次可选向量，并有可见非负数 ℓ 满足逐路径不等式

$$
\|a-a_Q\|_2\le\ell.
\tag{VFA.14}
$$

定义

$$
\sigma(a)=\|D_ba\|_2,\quad
\Gamma_\delta=q_\delta b_{\max}+\mathfrak b,
$$

$$
\boxed{\mathscr R_\delta(a,\ell)
=q_\delta\min\{b_{\max},\sigma(a)+b_{\max}\ell\}
+\mathfrak b\ell
\le \mathscr R_\delta^{\rm un}(a,\ell)
:=q_\delta\sigma(a)+\Gamma_\delta\ell.}
\tag{VFA.15}
$$

本轮冻结诊断使用右侧的**未截断半径** \(\mathscr R_\delta^{\rm un}\)。左侧以 b_max 截断概率预算的改进只在本稿证明，未另作数值评价。下文全部合法性、缩放及二阶比较对两种半径均成立；凡称本轮实际证书，特指未截断版本。

**定理 VFA-T1。** 在同一个 \(\mathcal E_Q(\delta)\) 上，**同时对所有满足 (VFA.14) 的 (a,ℓ) 和全部 c∈ℝ**，

$$
\boxed{\|\mathcal Z_H\|
\le |c|\mathscr R_\delta(a,\ell)
+\sum_s b_s|\theta_s-ca_s|.}
\tag{VFA.16}
$$

因此可以用完整前缀选择锚点、选择其合法距离上包络、选择 c 或在这些表达式之间取最小值，不增加失败概率。

**完整证明。** 在 (VFA.13) 上作路径分解

$$
\mathcal Z_H=c\sum_s(a_Q)_s\xi_s
+\sum_s[\theta_s-c(a_Q)_s]\xi_s,
$$

得到

$$
\|\mathcal Z_H\|
\le |c|q_\delta\|D_ba_Q\|_2
+\sum_s b_s|\theta_s-c(a_Q)_s|.
\tag{VFA.17}
$$

对每个满足 (VFA.14) 的 a，

$$
\|D_ba_Q\|_2\le\sigma(a)+b_{\max}\ell,\qquad
\|D_ba_Q\|_2\le b_{\max},
$$

而

$$
\sum_s b_s|\theta_s-c(a_Q)_s|
\le\sum_s b_s|\theta_s-ca_s|
+|c|\sum_s b_s|a_s-(a_Q)_s|
\le\sum_s b_s|\theta_s-ca_s|+|c|\mathfrak b\ell.
$$

代入即得 (VFA.16)。该推导在每条属于 \(\mathcal E_Q\) 的路径上对全部 a、ℓ、c 成立，不要求其可预见或独立，也没有对不可数集合取概率并集。证毕。

必须保留 (VFA.14)：不能任意拟合 a 后无理由把 ℓ 设为零。后续 CKD 几何正是保证这一前提的内容。

### 2.3 可计算缩放及精确零点判据

令 R=\(\mathscr R_\delta(a,\ell)\)，定义

$$
\mathscr B_\delta(a,\ell)=\min_{c\in\mathbb R}
\left\{|c|R+\sum_s b_s|\theta_s-ca_s|\right\}.
\tag{VFA.18}
$$

c=0 给 \(\mathscr B_\delta\le\mathcal L_H\)。目标凸且分段线性，检查

$$
\{0\}\cup\{\theta_s/a_s:b_s>0,\ a_s\ne0\}
\tag{VFA.19}
$$

即可取到最小值。等价地，这是零点权重 R、其余折点权重 bₛ|aₛ| 的加权中位数。它是确定有限代数计算。任意有限候选 c 已给合法数学上界，不依赖求解器达到最优。

令

$$
h=\sum_{\theta_s\ne0}b_sa_s\operatorname{sign}(\theta_s),\qquad
k=\sum_{\theta_s=0}b_s|a_s|.
$$

c=0 的右、左导数分别为 R−h+k 和 −R−h−k，因此

$$
\boxed{c=0\text{ 是全局最小点}\iff |h|\le R+k.}
\tag{VFA.20}
$$

严格反向不等式当且仅当该单锚点缩放证书严格小于幅度项。该判据处理 θₛ=0 的情形。

### 2.4 与真实参照的精确比较

定义仅供比较的真实参照目标

$$
F_Q(c)=|c|q_\delta\|D_ba_Q\|_2+
\sum_s b_s|\theta_s-c(a_Q)_s|,
$$

以及可见目标

$$
F_{a,\ell}(c)=|c|\mathscr R_\delta(a,\ell)+
\sum_s b_s|\theta_s-ca_s|.
$$

由上述证明和反向三角不等式，逐路径对全部 c 有

$$
\boxed{F_Q(c)\le F_{a,\ell}(c)
\le F_Q(c)+2|c|\Gamma_\delta\ell.}
\tag{VFA.21}
$$

左侧使用 (VFA.15) 分别包住真实概率半径和真实残差；右侧先用未截断半径，再比较两组范数。转移式至多多付 \(2|c|\Gamma_\delta\ell\)，并未免费得到真实 Q 的参照。取 c=1 不需要控制最优缩放大小。

本事件上导出的所有候选、幅度项和 D2 参数型界可直接取最小值。若加入另行建立的 PA-T2 特征事件或字典并集事件，则仍需分配总体失败概率。

## 3. VFA-T2｜任意末次正交候选的可见距离上包络

定义

$$
B_t=\sum_{u<t}b_u,\qquad E_t(R)=\|z_t-z_t^0(R)\|_G.
\tag{VFA.22}
$$

真实无噪状态满足

$$
z_t-z_t^0(Q)=\sum_{u<t}C_Q^{t-1-u}J\xi_u,\qquad
\|z_t-z_t^0(Q)\|_G\le B_t.
\tag{VFA.23}
$$

因此对全部 R，

$$
\|z_t^0(Q)-z_t^0(R)\|_G
\le U_t(R):=\min\{2r,E_t(R)+B_t\}.
\tag{VFA.24}
$$

第一项来自相同无噪半径，第二项以实际状态为中间点；两项均可见。

**定理 VFA-T2。** 令

$$
\ell_R=\mathscr S_H(U(R);a_R).
\tag{VFA.25}
$$

则逐路径对全部 R∈O(d)，\(\|a_R-a_Q\|_2\le\ell_R\)。将 (a_R,ℓ_R) 代入 (VFA.18) 即得到可见噪声证书。R 可由完整前缀按可测规则选择，也可以比较多个候选；它们仍共享一个 \(\mathcal E_Q(\delta)\)。

**证明。** 两个无噪轨迹的原权重等于归一化权重。将 (VFA.24) 代入 (VFA.12)，参考前缀取 R，即得距离界；再应用 VFA-T1。证毕。

声明计算规则有助于可复现性；数学选择合法性来自全部末次 R 的路径转移，并不要求 R 可预见。

### 3.1 实际表示残差及显式指数尺度

证书直接使用可见残差

$$
\Delta_R=\sum_s b_s|\theta_s-(a_R)_s|.
\tag{VFA.26}
$$

为证明其阶数，定义

$$
A_R=\max_{s\le n}\left\{
r(E_H(R)+E_s(R))+
\frac{E_H(R)^2+E_s(R)^2}{2}\right\}.
\tag{VFA.27}
$$

由 ‖zₜ⁰(R)‖_G=r 得
|‖zₜ‖²_G−r²|≤2rEₜ+Eₜ²，进而 e^{-A_R}≤λₛ≤e^{A_R}。令
\(L_R^{\rm obs}=\mathscr S_H(E(R);a_R)\)。从
θ−a_R=Λ(w−a_R)+(Λ−I)a_R 得

$$
\boxed{\Delta_R\le\mathfrak b
\{e^{A_R}L_R^{\rm obs}+(e^{A_R}-1)\|a_R\|_2\}.}
\tag{VFA.28}
$$

也可保留实际对角尺度，得到

$$
\Delta_R\le
\Big(\sum_s b_s^2\lambda_s^2\Big)^{1/2}L_R^{\rm obs}
+\sum_s b_s|\lambda_s-1||(a_R)_s|.
\tag{VFA.29}
$$

两式均由 Cauchy 不等式得到。指数上包络用于证明阶数；实际证书可以保留更紧的精确残差 (VFA.26)。

## 4. VFA-T3｜一个闭式 Procrustes 规则，不需要完整算子覆盖

### 4.1 使用严格过去标签的可见回归

定义

$$
r_s=x_{s-1}+\tau x_s,\quad
u_s=y_s+\tau x_s=x_{s+1}+\tau x_s,\quad
u_s=Qr_s+\xi_s,
$$

$$
\mathsf X=[r_1\ \cdots\ r_n],\qquad
\mathsf Y=[u_1\ \cdots\ u_n].
\tag{VFA.30}
$$

\(\mathsf X,\mathsf Y\) 在第 H 次预测之前均可见。对完整 SVD \(\mathsf Y\mathsf X^\top=L\Sigma T^\top\)，定义

$$
\widehat R=LT^\top\in O(d).
\tag{VFA.31}
$$

秩不足时使用事前声明的确定正交补全规则；任一这种选择都满足定理。这里的候选族是 O(d)，没有强制行列式为 +1。

**引理。** \(\widehat R\) 最小化 \(\|\mathsf Y-R\mathsf X\|_F\)，且

$$
\boxed{\|\mathsf Y-\widehat R\mathsf X\|_F\le\mathfrak b.}
\tag{VFA.32}
$$

**证明。** 平方目标等于
\(\|\mathsf Y\|_F^2+\|\mathsf X\|_F^2-2\operatorname{tr}(R^\top\mathsf Y\mathsf X^\top)\)。把迹写成
Σᵢσᵢ(TᵀRᵀL)ᵢᵢ≤Σᵢσᵢ；R=LTᵀ 达到等号。真实 Q 是可行候选，所以

$$
\|\mathsf Y-\widehat R\mathsf X\|_F\le\|\mathsf Y-Q\mathsf X\|_F
=\|[\xi_1,\ldots,\xi_n]\|_F\le\mathfrak b.
$$

证毕。此规则只计算证书锚点，原 source 的预测和更新均不改变。

### 4.2 残差小给有限轨迹逼近，不需要正的最小设计特征值

对任意 R 记可见残差 ρₛ(R)=uₛ−Rrₛ。实际轨迹严格满足

$$
z_{s+1}=C_Rz_s+J\rho_s(R),\qquad
E_t(R)\le\sum_{s<t}\|\rho_s(R)\|.
\tag{VFA.33}
$$

这只使用确定递推和 C_R 的 G 等距性，没有把候选残差当作鞅差。对 R̂，Cauchy 不等式和 (VFA.32) 给

$$
\boxed{E_t(\widehat R)\le\sqrt{t-1}\,\mathfrak b.}
\tag{VFA.34}
$$

即使 \(\mathsf X\) 秩不足、完整 Q 不可识别，候选无噪前缀仍可在固定 H 上逼近实际前缀。零噪声时最小残差为零，任一最小点都逐步重建已见前缀并产生相同的 a_Q；它仍可能在未观察的方向上与 Q 不同。

### 4.3 显式固定 H 二次常数

固定 H、r₀≥r、非负日程 \(\bar b_s\)，写 bₛ=b\bar bₛ，并固定 b_*>0。定义

$$
\beta_b=\|\bar b\|_2,\quad m_b=\max_s\bar b_s,\quad
S_t=\sum_{u<t}\bar b_u,\quad P_t=\beta_b\sqrt{t-1},\quad P=P_H,
$$

$$
K_{\rm fit}=P_H+\sqrt2\sum_{s=1}^nP_s,\quad
K_{\rm tr}=(P_H+S_H)+\sqrt2\sum_{s=1}^n(P_s+S_s),
$$

$$
A_{\rm fit,*}=2r_0b_*P+b_*^2P^2,\quad
K_{\rm fit,*}^{\Delta}=\beta_b e^{A_{\rm fit,*}}
\{K_{\rm fit}+2r_0P+b_*P^2\}.
\tag{VFA.35}
$$

**定理 VFA-T3。** 对所有 0≤b≤b_*，逐路径有

$$
\ell_{\widehat R}\le bK_{\rm tr},\qquad
\Delta_{\widehat R}\le b^2K_{\rm fit,*}^{\Delta}.
\tag{VFA.36}
$$

因此在概率至少 1−δ 的同一事件上，取 c=1 已给

$$
\boxed{\|\mathcal Z_H\|
\le bq_\delta\|D_{\bar b}a_{\widehat R}\|_2
+b^2\{K_{\rm fit,*}^{\Delta}
+(q_\delta m_b+\beta_b)K_{\rm tr}\}.}
\tag{VFA.37}
$$

实际证书在 (VFA.18) 中使用未截断半径 \(\mathscr R_\delta^{\rm un}\)、实际 Eₜ、残差和各敏感性分支，故数值不大于这个 c=1 上包络，也不大于 \(\mathcal L_H\)。

**证明。** (VFA.34) 给 Eₜ(R̂)≤bPₜ，进而 Uₜ≤b(Pₜ+Sₜ)。代入投影链分支得 ℓ≤bK_tr 和 L_obs≤bK_fit。又
A_R≤2r₀bP+b²P²≤A_fit,*，且 e^{A_R}−1≤e^{A_fit,*}A_R。代入 (VFA.28)，使用 ‖a_R̂‖₂≤1、𝔟=bβ_b，得到第二式。在 (VFA.16) 中取 c=1 并使用未截断半径，即得 (VFA.37)。证毕。

固定 H 后常数有限；随 H 可以迅速增长，有限幅度下可能很保守。本轮基本转移式在冻结面板未缩紧，与该定位一致。没有据此推出固定非零 b、H→∞ 的末次衰减。

## 5. 与旧参照的一阶匹配、二阶距离和严格缩紧条件

记 S=S_H，定义 D2 的常数

$$
K_H=S_H+\sqrt2\sum_{s=1}^nS_s,\qquad
A_*=2r_0b_*S+b_*^2S^2,
$$

$$
K_{H,*}=\beta_b e^{A_*}\{K_H+2r_0S+b_*S^2\}.
\tag{VFA.38}
$$

D2 已证明

$$
\sum_s b_s|\theta_s-(a_Q)_s|\le K_{H,*}b^2.
\tag{VFA.39}
$$

其证明也由 (VFA.28) 直接得到：R=Q 时 Eₜ≤bSₜ，故 L_obs≤bK_H、A≤2r₀bS+b²S²，再用 e^A−1≤e^{A_*}A。

设某可见候选满足 ℓ≤bK_cand；Procrustes 可取 K_cand=K_tr。由 (VFA.21) 的 c=1 比较，

$$
\boxed{\mathscr B_\delta(a,\ell)
\le bq_\delta\|D_{\bar b}a_Q\|_2
+b^2\{K_{H,*}+2(q_\delta m_b+\beta_b)K_{\rm cand}\}.}
\tag{VFA.40}
$$

这是一条只用可见输入计算的证书，与真实参照具有相同一阶半径，差额为显式固定 H 二次项。a_Q 仅出现在理论比较中。

定义真实无噪权重的加权分散余量

$$
\mathfrak m_Q=\|D_{\bar b}a_Q\|_1
-q_\delta\|D_{\bar b}a_Q\|_2.
\tag{VFA.41}
$$

**推论 VFA-C1。** 若固定真实系统满足 \(\mathfrak m_Q>0\)，则对于所有满足幅度合同的路径，当

$$
0<b\le b_*,\qquad
b<\frac{\mathfrak m_Q}
{2\{K_{H,*}+(q_\delta m_b+\beta_b)K_{\rm cand}\}},
\tag{VFA.42}
$$

相应可见证书的数值严格小于 \(\mathcal L_H\)。

**证明。** (VFA.39) 给
\(\mathcal L_H\ge b\|D_{\bar b}a_Q\|_1-K_{H,*}b^2\)。减去 (VFA.40) 右侧得

$$
\mathcal L_H-\mathscr B_\delta(a,\ell)
\ge b\mathfrak m_Q-2b^2
\{K_{H,*}+(q_\delta m_b+\beta_b)K_{\rm cand}\}>0.
$$

证毕。这不是任意 Q、任意 H 的普适结论。它要求无噪末次权重的一范数/二范数比超过置信因子。部署无需输入 \(\mathfrak m_Q\)：直接检查 (VFA.20) 或候选值与幅度项的差。阈值说明条件性小噪声存在区间，常数可使其很小；本轮并未把原面板说成落在此区间。

## 6. 可选覆盖细化：仅证明，未在冻结面板评价

本节只减小候选锚点的误差，不替代原 CKD 物理预测。

### 6.1 全空间覆盖

令 \(M=\mathsf X\mathsf X^\top\)、\(\eta_R=\|\mathsf Y-R\mathsf X\|_F\)。由 \(\mathsf Y=Q\mathsf X+\Xi\)，逐路径对全部 R 有

$$
\|(Q-R)\mathsf X\|_F\le\eta_R+\mathfrak b.
\tag{VFA.43}
$$

若 λ_min(M)>0，则

$$
\|Q-R\|_{\rm op}\le\varepsilon_R
:=\min\left\{2,\frac{\eta_R+\mathfrak b}{\sqrt{\lambda_{\min}(M)}}\right\}.
\tag{VFA.44}
$$

这不需要新概率事件。又

$$
(C_Q-C_R)(x,v)=J(Q-R)(v+\tau x),\qquad
\|v+\tau x\|\le\|(x,v)\|_G.
$$

两组 G 等距传播的望远镜式给

$$
\|z_t^0(Q)-z_t^0(R)\|_G\le r(t-1)\varepsilon_R.
\tag{VFA.45}
$$

故 (VFA.24) 中还可以与 r(t−1)ε_R 取最小值。Procrustes 满足 η_R̂≤𝔟，故 ε_R̂≤min{2,2𝔟/√λ_min(M)}。若最小特征值为零，该分支不用；基本 Eₜ+Bₜ 界及固定 H 二次结论仍成立。

### 6.2 仅覆盖候选轨迹所需方向

令 P_M=MM⁺。对候选无噪回归方向

$$
h_s(R)=x_{s-1}^0(R)+\tau x_s^0(R),
$$

定义

$$
d_s^{\rm cov}(R)=(\eta_R+\mathfrak b)
\sqrt{h_s(R)^\top M^+h_s(R)}
+2\|(I-P_M)h_s(R)\|.
\tag{VFA.46}
$$

则逐路径

$$
\|z_t^0(Q)-z_t^0(R)\|_G\le\sum_{s<t}d_s^{\rm cov}(R).
\tag{VFA.47}
$$

**证明。** 对任意 h，\(P_Mh=\mathsf X\alpha\)，其中最小范数系数为 \(\alpha=\mathsf X^\top M^+h\)，且 ‖α‖²=hᵀM⁺h。所以

$$
\|(Q-R)h\|\le\|(Q-R)\mathsf X\|_F\sqrt{h^\top M^+h}
+\|Q-R\|_{\rm op}\|(I-P_M)h\|.
$$

使用 (VFA.43) 和 ‖Q−R‖op≤2。两无噪状态之差满足
dₛ₊₁=C_Qdₛ+J(Q−R)hₛ(R)、d₁=0；G 等距性逐步求和即给 (VFA.47)。证毕。

故可把 (VFA.24) 的 Uₜ 再与 (VFA.47) 右侧取最小值。覆盖负责降低余量；未覆盖方向保留第二项，不能将其设为零。

## 7. 其他理论接口：未进行额外候选诊断

### 7.1 实际归一化权重，无需拟合

使用实际 w=T^{-T}γ，并令

$$
\ell_w=\mathscr S_H((B_1,\ldots,B_H);w).
\tag{VFA.48}
$$

以真实无噪前缀为第一前缀、实际前缀为参考，(VFA.23) 与 (VFA.12) 给 ‖w−a_Q‖₂≤ℓ_w。因此

$$
B_H^{\rm norm}(\delta)=\min_c
\{|c|\mathscr R_\delta(w,\ell_w)+\sum_s b_s|\theta_s-cw_s|\}
\tag{VFA.49}
$$

也是原可见信息证书，且与 Procrustes 共享 (VFA.13)。w 一般依赖全部创新；此处没有称 Σwₛξₛ 为鞅变换。

取 c=1，残差为可见尺度变化 Σbₛ|λₛ−1||wₛ|。在固定日程下，ℓ_w≤bK_H，且由 θ=Λw、‖w‖₂≤1 和 e^A−1≤e^{A_*}A，

$$
\sum_s b_s|\theta_s-w_s|
\le b^2\beta_b e^{A_*}(2r_0S+b_*S^2).
$$

因此

$$
\|\mathcal Z_H\|\le bq_\delta\|D_{\bar b}w\|_2
+b^2\{\beta_b e^{A_*}(2r_0S+b_*S^2)
+(q_\delta m_b+\beta_b)K_H\}
\tag{VFA.50}
$$

在同一事件上成立。这个接口是转移定理的直接推论；本轮没有为它另做面板选择。

### 7.2 预声明有限/可数正交字典

事前给定 Rⱼ∈O(d)、πⱼ>0、Σπⱼ≤1，令 aⱼ=a_Rⱼ。D1 的并集配方直接给：以概率至少 1−δ，同时对全部 j 和 c，

$$
\|\mathcal Z_H\|\le
|c|\sqrt{2\log(2/(\delta\pi_j))}\,\|D_ba_j\|_2
+\sum_s b_s|\theta_s-ca_{j,s}|.
\tag{VFA.51}
$$

该接口不支付 VFA-T1 的转移半径，改付字典概率复杂度；通用并集部分不是新的 CKD 概率工具。有限均匀字典的置信因子是 √{2log(2N/δ)}。

CKD 的族敏感性为：若 ‖R−Q‖op≤ε，则由 (VFA.45) 和投影链，

$$
\|a_R-a_Q\|_2\le\min\{2,L_{H,r}\varepsilon\},\quad
L_{H,r}=r\{n+\sqrt2 n(n-1)/2\}.
\tag{VFA.52}
$$

对于 ε 网中最近的候选 j，记 qⱼ=√{2log(2/(δπⱼ))}。取 c=1 有

$$
\|\mathcal Z_H\|\le q_j\|D_ba_Q\|_2+K_{H,*}b^2
+(q_jb_{\max}+\mathfrak b)L_{H,r}\varepsilon
\tag{VFA.53}
$$

在字典的同时事件上成立。

O(d) 位于 ℝ^{d²} 中半径 √d 的 Frobenius 球。取极大 ε 分离子集，用半径 ε/2 的不交球体积比较，可构造点仍位于 O(d) 的 Frobenius ε 网，满足

$$
N\le(1+2\sqrt d/\varepsilon)^{d^2}.
\tag{VFA.54}
$$

它也是算子范数 ε 网；该环境维数界不声称最佳。令 ε=O(b) 使幅度表示残差为 O_H(b²)，但 qⱼ 通常按 √log(1/b) 增长，完整界仍包含复杂度和相应二阶对数因子。不能把密网写成与单一真实参照相同的一阶常数。多尺度可数网需要给各尺度及各点分配 πⱼ；不能事后只给选中点未分摊的 δ。

## 8. 实现、边界与审阅范围

基本可见评价为：从原状态求 θ、w 和幅度项；由 \(\mathsf X,\mathsf Y\) 的交叉矩阵做一次完整 SVD 得 R̂；生成候选无噪前缀及 a_R̂；计算实际 Eₜ、Uₜ、ℓ_R̂ 和使用 \(\mathscr R_\delta^{\rm un}\) 的缩放折点目标。原 CKD 输出完全保持。稠密运算下，交叉矩阵及 SVD 为 O(nd²+d³)，候选轨迹为 O(Hd²)，Gram 与三角求解为 O(H²d+H²)。缩放问题可通过加权中位数在 O(nlog n) 内求解；本轮实际实现逐个折点评价全部 n 项残差，使用 O(n²) 枚举，另有排序代价。

原物理恒等式仍是 e_H=Bζ_H−\(\mathcal Z_H\)，所以任一上面成立的 B_H(δ) 可接

$$
\|Bz_H-v_H^*\|\le D_\tau(\zeta_H)+B_H(\delta),\quad
D_\tau(u,v)=\|v+\tau u\|+|\tau|\|u\|.
\tag{VFA.55}
$$

原实现若另有已认证的输出误差，再按既有接口添加。本文没有用候选 R 的直接预测替换原 CKD。

| 情形 | 准确边界 |
| --- | --- |
| H=1、全部 bₛ=0 | 历史噪声及噪声证书为零 |
| 部分 bₛ=0 | 对应项为零，不作除 bₛ 的操作 |
| r=0 | 所有候选无噪前缀相同，正交候选 Uₜ 可取零 |
| 回归秩不足 | 不保证完整 Q 可识别；有限轨迹/锚点逼近仍成立 |
| 末次选 R、w、c | 由同一真实 Q 事件后的路径转移覆盖，无独立性假设 |
| 大 H 或中等噪声 | 敏感性可能饱和到 2，缩放最优值可能为零 |
| 末端单脉冲 | 一阶末次噪声仍保留，二次修正不消除既有障碍 |
| 多个 H 同时覆盖 | 必须分配各 H 失败概率；本文默认一个固定 H |
| 浮点计算 | 数学式为精确实数；严格认证仍需权重、范数、SVD及目标值外包络 |

本轮基本 Procrustes 公式的冻结诊断未缩紧，须与固定 H 的信息可见性定理并列报告。可选覆盖细化及其他理论接口不构成新增实证改进。

| 标识 | 结论 | 保留条件 |
| --- | --- | --- |
| VFA-T1 | 同一真实 Q 事件支持全部末次锚点与缩放 | 必须有合法距离上包络 |
| VFA-T2 | 正交族可见候选距离及指数尺度残差 | 原核、共享 G、同一初态 |
| VFA-T3 | 一次 Procrustes 给固定 H 二次代价 | 不要求满秩；常数可能很宽 |
| VFA-C1 | 同一一阶参照半径加二阶代价；小噪声条件性缩紧 | 固定 H，权重分散余量为正 |
| VFA-COVER | 全空间/方向覆盖减小转移半径 | 理论细化，未在面板评价 |
| VFA-NORM | 实际归一化权重的转移推论 | 理论接口，未作额外诊断 |
| VFA-DICT | 字典同时界加 CKD 族敏感性 | 预声明字典，明确计入概率复杂度 |

独立审阅应核查：真实 Q 事件的确定预算；截断半径合法性；末次选择通过路径转移而非可预见性；SVD 的 O(d) 取向；候选残差到连续轨迹的递推；非交换投影次序；零幅度、秩不足、H=1；固定 H 量词及与幅度项比较时完整的二阶余量。
