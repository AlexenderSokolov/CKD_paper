# Q1 固定混合核的距离率与 Haar 层衰减

## 系统、算子与预算

固定 \(\rho=\sqrt[3]{2}\)、\(\alpha_i=2\pi(\rho^i-1)\)（\(i=1,2\)）。真实轨道为 \(x_{t,i}=\cos((t-1)\alpha_i)\)，满足 \(x_{t+1,i}=2\cos(\alpha_i)x_{t,i}-x_{t-1,i}\)。在相位 \(\theta\in\mathbb T^2\) 上，取
\[
z(\theta)=\big((\cos\theta_i)_{i=1}^2,\;(\cos(\theta_i-\alpha_i))_{i=1}^2\big),
\qquad y_1(\theta)=\cos(\theta_1+\alpha_1).
\]
以 \((\cos\theta_i,\sin\theta_i)\) 为两相平面坐标，度量的对角块为 \(2I_2\)，交叉块为 \(\operatorname{diag}(3/4,1/4)\)。把该度量拉回相邻状态得到 \(G\)。令 \(w=G^{1/2}z\)，\(m\) 为双环面上的 Haar 概率测度，采用冻结稿的权重与行归一化
\[
b(\theta)=e^{-\|w(\theta)\|^2},\qquad
K(\theta,\varphi)=e^{w(\theta)^{\mathsf T}w(\varphi)},\qquad
d(\theta)=\int K(\theta,\varphi)b(\varphi)\,dm(\varphi).
\]
记 \(d\pi=bd\,dm\)、\(\mathcal H=L^2(\pi)\)，以及
\[
(A f)(\theta)=\frac1{d(\theta)}\int K(\theta,\varphi)b(\varphi)f(\varphi)\,dm(\varphi).
\]
在对称张量 Fock 空间记 \(\Phi(w)=\bigoplus_{n\ge0}w^{\otimes n}/\sqrt{n!}\)。令 \(\mathcal F\) 为实际轨道特征的闭线性张成，并定义
\[
(Pa)(\theta)=\frac{\langle\Phi(w(\theta)),a\rangle}{d(\theta)},\qquad a\in\mathcal F.
\]
在 \(\mathcal F\) 中，令 \(\bar U_1\) 为满足 \(P\bar U_1=y_1\) 的最小源。预算 \(R\) 上的距离为
\[
d_{\bar U_1}(R)=\inf_{\|g\|_{\mathcal H}\le R}\|\bar U_1-P^*g\|_{\mathcal F}.
\]

## 命题

若固定 \(C,R_0>0\) 和 \(\gamma>0\) 满足
\[
d_{\bar U_1}(R)\le C R^{-\gamma}\qquad(R\ge R_0),
\]
则每个整数 \(j\ge j_0=\max\{1,\lceil R_0^{2(1+\gamma)}\rceil\}\) 都有
\[
\|(I-A)^j y_1\|_{\mathcal H}
 \le \left(\frac{C}{\sqrt{2e}}+\frac1e\right)j^{-s(\gamma)},
\qquad
s(\gamma)=1-\frac1{2(1+\gamma)}\in(1/2,1).
\tag{1}
\]
该常数使用上述未归一化的 \(\pi\)。系统对结论的依赖经由真实最小源、预算空间和距离假设进入。

## 证明

### 实际因子分解与最小源

紧致性给出 \(M=\max_\theta\|w(\theta)\|<\infty\)、\(\min_\theta d(\theta)>0\)。由 \(\|\Phi(w)\|^2=e^{\|w\|^2}\)，\(P\) 有界。实际轨道在双环面稠密，因为 \(1,\rho,\rho^2\) 在有理数上独立，故由连续性，每个相位的 \(\Phi(w(\theta))\) 属于 \(\mathcal F\)。以内积直接计算伴随，
\[
P^*f=\int b(\varphi) f(\varphi)\Phi(w(\varphi))\,dm(\varphi),\qquad PP^*=A.
\]
此处行归一化的 \(d\) 恰与 \(d\pi=bd\,dm\) 中的因子相消。对称核使 \(\int Af\,d\pi=\int f\,d\pi\)。行内 Jensen 不等式给 \(|Af|^2\le A|f|^2\)，积分后得到 \(\|Af\|_{\mathcal H}\le\|f\|_{\mathcal H}\)。因此 \(A\) 是正自伴收缩。

实际 \(G\) 正定，\(y_1\) 是相邻状态的线性读出，所以 \(y_1(\theta)=\langle\ell,w(\theta)\rangle\) 对某个固定实向量 \(\ell\) 成立。为确认最小源存在，在整个 Fock 空间定义 \(U_0=0\)，且
\[
U_{n+1}=\frac{\sqrt{(n+1)!}}{n!}
\int b(\varphi)\operatorname{Sym}\big(\ell\otimes w(\varphi)^{\otimes n}\big)\,dm(\varphi)
\quad (n\ge0),
\]
其中 \(\operatorname{Sym}\) 是到对称张量的正交投影。因为 \(b\le1\) 且 \(m\) 为概率测度，
\(\|U_{n+1}\|^2\le\|\ell\|^2(n+1)M^{2n}/n!\)，故 \(U\) 属于 Fock 空间。逐阶配对并求和给
\(\langle\Phi(w(\theta)),U\rangle=y_1(\theta)d(\theta)\)。指数级数在紧致相位空间一致绝对收敛，允许逐项积分。投影 \(U\) 到 \(\mathcal F\) 得 \(\bar U_1\)。评价函数连续且 \(\pi\) 有全支撑，所以评价为零的向量与全部轨道特征正交。在 \(\mathcal F\) 中这只可能是零，投影所得向量就是最小源。

### 两项谱界与同一预算选择

令 \(B_j=(I-A)^j\)。对每个整数 \(j\ge1\)，由 \(PP^*=A\) 和谱定理，
\[
\begin{aligned}
\|B_jP\|^2
 &=\|B_jAB_j\|
 \le\sup_{0\le\lambda\le1}\lambda(1-\lambda)^{2j}
 \le (2ej)^{-1},\\
\|B_jA\|
 &\le\sup_{0\le\lambda\le1}\lambda(1-\lambda)^j
 \le (ej)^{-1}.
\end{aligned}
\tag{2}
\]
末两界由 \(1-\lambda\le e^{-\lambda}\) 和
\(\sup_{\lambda\ge0}\lambda e^{-u\lambda}=1/(eu)\) 得到。

对所有 \(\|g\|_{\mathcal H}\le R\)，按同一实际 \(P\) 分解
\(y_1=P(\bar U_1-P^*g)+Ag\)。将式 (2) 用到这两项并对 \(g\) 取下确界，
\[
\|B_j y_1\|_{\mathcal H}
\le \frac{d_{\bar U_1}(R)}{\sqrt{2ej}}+\frac{R}{ej}.
\tag{3}
\]
令 \(R=j^{1/[2(1+\gamma)]}\)。当 \(j\ge j_0\) 时 \(R\ge R_0\)，且
\[
j^{-1/2}R^{-\gamma}
 = j^{-1/2-\gamma/[2(1+\gamma)]}
 = j^{-s(\gamma)}
 = j^{-1}R.
\]
代回式 (3) 即得式 (1)。

## 适用范围与依赖

这是对固定实际核、未归一化权重、第一物理坐标的条件命题。它把全大预算的正幂距离率转成全大整数层数的 Haar 范数衰减。实际无限逼近族须同时控制真实正弦和余弦所贡献的同一个 \(\bar U_1\)。要把衰减应用到原零初始化 matched-row 半窗口，需使用经独立复核的物理归约，并保留原深度路径和真实残差范数。

| 冻结输入 | SHA-256 | 使用内容 |
|---|---|---|
| [证明任务](../../03_PROOF_TASKS.md) §4 | 26956b186742f855976345340ed7a3a3cf8633f1e518d244437f9a8f33d06fd5 | 固定系统、预算距离、目标指数 |
| [谱阶与真实半窗原稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/Q1/proof_v01.md) | 9f2fbdace11f8bfcf0661af2e8071a9cff902624c3a5e64fdb5d531d794fdcb7 | 对象与归一化，原物理窗口仅作为下游应用 |
| [来源评议](../../sources/review/q1_review.md) | e50dccc1fb25feba1de555fc9d9b2c98a0c998362c7ad1e5e4d88b42dec31241 | 本接口与待完成距离率的边界 |
