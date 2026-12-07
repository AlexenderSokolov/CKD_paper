# B-FORCE：matched row(source) 强迫恒等式与联合粗界

- 命题 ID：B-FORCE（WP5 第一单元）
- 作者：@prism；交叉核对：@cobalt 看板 #14、#29、#18；数值对照 @cobalt #53（f69b120e）
- 基线：da55a1387b638aecd6501b41c5520513ee90014c（快照 a379e346…）
- 日期：2026-12-07
- 依据：快照 §5.2（两头重索引）、§5.4（行分母与行界）、§5.11（联合深度待验收形式）；修订 2026-12-07（二）：#93/#95 行界订正、#98 F 锐性、#100 κ=2+e^x、#101 常数收益（quartz 815e3af/962779f/9876757/33b7a73/94276af）

## 0. 结论

**强迫恒等式精确成立，全部常数显式且不依赖 T,L；单频情形的联合粗界由此闭合。**

残差分解 $r^{(\ell)}=q^{\ell}y+\rho^{(\ell)}$，强迫项为 $\mathrm{diag}(A)y+q^{\ell}(\lambda I-A)y$，第 $t$ 行被 $F/t$ 控制；加权传播常数取行盒松弛的精确值 $\kappa=2+e^{x}$（#100；宽松界 $1+2e^{2x}$ 备查）给出

$$|r^{(L)}_T|\le q^{L}\|U\|+\frac{F(\kappa^{L}-1)}{(\kappa-1)\sqrt T}.$$

有效常数 $C_{\rm eff}=\kappa=2+e^{x}$、$C=F/(\kappa-1)=F/(1+e^{x})$ 只依赖 $(x,\kappa_D,\sigma,\|U\|)$，与快照 §5.11 待验收形式逐项对应（单频一档）。$\kappa=2+e^{x}$ 是行松弛的 sharp 常数而非轨道可达值（#100：等分轨道实测 $\|I-A\|\approx3$），仅作上界使用。

## 1. 设定与适用假设

matched row(source) 协议（快照 §5.2/§5.4）：两头共享完整行分母 $Z_t$，$v$ 头含 $s\le t$、$y$ 头限 $s<t$，$\eta=1$，零初值 $V^{(0)}=0$；source 修正 $\lambda_s=z_s^\top Gz_s$ 使 $h_{ss}=0$；$A=D_Z^{-1}A_{\rm src}$；$I-A_{\rm src}$ 严格下三角，零初值下 $\le T-1$ 层。

$G=\beta G_0$；$x=\beta s_1^2$，$\lambda=I_1(x)/I_0(x)$，$q=1-\lambda\in(0,1)$。

- (A1) 单频常模轨道：$\|w_t\|^2=s_1^2$（纯旋转 $c=0$，或 $c$ 与轨道平面正交），$\theta_t=\theta_0+2\pi\alpha t$。
- (A2) 目标采样 $y_t=\mathrm{Re}(Ue^{i\theta_t})$，$U\in\mathbb C$。
- (A3) 丢番图条件：$\|j\alpha\|\ge\kappa_D j^{-\sigma}$，$\kappa_D\in(0,1/2]$，$\sigma\ge1$。
- (A4) 精确算术。

核条目：$h_{ts}=x(\cos(\theta_t-\theta_s)-1)$（$s\le t$），$A_{\rm src,ts}=e^{h_{ts}}$，$Z_t=\sum_{s\le t}e^{h_{ts}}$（$h_{tt}=0$），$A_{tt}=1/Z_t$，行和 $\sum_sA_{ts}=1$。

行界（快照 §5.4，修正版二；#93/#95 订正）：$h_{ts}\in[-2x,0]$ 逐项给 $e^{-2x}\le e^{h_{ts}}\le1$，求和得 $t\,e^{-2x}\le Z_t\le t$；于是 $A_{tj}=e^{h_{tj}}/Z_t\le1/Z_t\le e^{2x}/t$ 对一切 $j\le t$ 成立（对角 $1/t\le A_{tt}\le e^{2x}/t$）。本单元只用上界。弃用：下界 $A_{ts}\ge e^{-x}/(t+e^x)$ 为假（#93 反例）；$Z_t\ge t\,e^{-x}$ 在 h 记法下亦为假——#95 黄金轨道 $x=0.01,t=5$ 实测 $\frac{1}{t}\sum_se^{x\cos(\theta_t-\theta_s)}\approx0.9999765<1$（候选记法 $Z^{\rm cand}_t<t$），由 $e^{x\cos}=e^{x}e^{h}$ 等价于 $Z_t<t\,e^{-x}$；h 记法恒真的下界即 $t\,e^{-2x}$。

**适用限制（诚实边界）**：(A1) 常模失效（$c\ne0$ 且不正交）时 $\kappa_{D,s}$ 随 $s$ 变化，本单元不覆盖；周期 $\alpha$ 被 (A3) 排除，走快照 §5.9 周期证书；多频直积 $\sum_jq_j^Ly^{(j)}$ 是下一单元。

## 2. 恒等式

**命题 B-FORCE(i)（残差递推，任意前缀精确）**。$r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$，$r^{(0)}=y$。

证：matched row 更新 $v^{(\ell+1)}=A_{\rm src}(v^{(\ell)}-V^{(\ell)})+V^{(\ell)}$ 与 $y$ 头定义直接展开；$A=D_Z^{-1}A_{\rm src}$ 吸收分母，对任意前缀逐行成立（#14 已给同一式；#53 数值 32 项差值含零）。

**命题 B-FORCE(ii)（单频强迫恒等式）**。$y_j=\mathrm{Re}(Ue^{i\theta_j})$，扣 $q^{\ell}y$ 后强迫项逐行

$$[\mathrm{diag}(A)y+q^{\ell}(\lambda I-A)y]_t=A_{tt}(y_t-q^{\ell}y_t)+\sum_{s<t}A_{ts}\bigl(q^{\ell}(y_s-\lambda y_t)-q^{\ell}(y_t-\lambda y_t)\cdot 0\bigr)$$

的核心是 $\sum_{s<t}A_{ts}k(\theta_t-\theta_s)(y_s-\lambda y_t)$ 型零均值指数和（#14、#29）：$k(\theta_j-\theta_t)(y_j-\lambda y_t)=\mathrm{Re}\bigl(Ue^{i\theta_t}\sum_la_le^{il(\theta_j-\theta_t)}\bigr)$，$a_l=I_{|l-1|}(x)-\lambda I_{|l|}(x)$，$a_0=0$。

**首槽**：$A_{11}=1$，$t=1$ 行只有自项，自动计入 diag 项，无需另删。

**每行控制**（#29 常数）：(A3) 下任意前缀每模指数和 $\le|l|^{\sigma}/(2\kappa_D)$；行分母 $Z_t\ge t\,e^{-2x}$（修正版二）；自项 $A_{tt}\|U\|=\|U\|/Z_t\le e^{2x}\|U\|/t$；合并

$$F=\frac{\|U\|e^{x}}{2\kappa_D}\sum_{l\ne0}|a_l||l|^{\sigma}+e^{2x}\|U\|,\qquad |[\text{强迫}]_t|\le F/t.$$
锐性（#98）：$F$ 的两个幂都不可改——同一见证行同时取到 $\sup_t t/Z_t$ 与 $\sup_t t\max_j A_{tj}$，两比值同为 $t/(e^{2x}+t-1)\to1$；首项退回 $e^{x}$ 在 $t>e^{x}+1$ 时已假（check_f_sharpness.py，962779f）。按 $e^{2x}$ 直接写，不能更保守。

**命题 B-FORCE(iii)（加权传播）**。$\|I-A\|_{\sup\sqrt t}\le\kappa:=2+e^{x}$（#100：盒结构 + 对角，行松弛精确常数，证明不需 A3；初等宽松界 $1+2e^{2x}$ 不 sharp，弃用），于是

$$|\rho^{(L)}_T|\le\frac{1}{\sqrt T}\sum_{\ell=0}^{L-1}\kappa^{L-1-\ell}\sqrt t\,|[\text{强迫}]_t|\le\frac{F(\kappa^{L}-1)}{(\kappa-1)\sqrt T}.$$

## 3. 适用性核查（量词）

- (A1) 用于 $a_l$ 的 Bessel 系数固定（$x$ 常数）与 $k(\theta_j-\theta_t)$ 的平移结构；(A2) 用于 $y_j-\lambda y_t$ 的模分解；(A3) 用于指数和的 $\sigma$-率；(A4) 使 $A=D_Z^{-1}A_{\rm src}$ 精确。
- $q^{\ell}y$ 沿 $v$ 头传播精确（$A$ 行和 1），首槽 $q^{L}\|U\|$ 项即快照 §5.11 的深度项。

## 4. B–C bridge（#18）

同一单频 source 路线可引 C-L2-RATE 式 (5)：$T=N(e^{-R^2/2}\varepsilon)+1$、$L\ge T-1$；终止后 $v_T=W_{T-1}\phi(Z_T)$，$\phi(Z_T)\in S$，物理误差 $\le e^{R^2/2}\|W_{T-1}-W_g\Pi_S\|_{\rm HS}$。B 的联合调度与本桥的两线量词对接。

## 验收对照（快照 §5.11）

- 深度项 $q^L\|U\|$：精确（首槽）。
- 余项 $F(\kappa^L-1)/((\kappa-1)\sqrt T)$：$C=F/(\kappa-1)$ 显式。
- 联合调度：$L=\lceil\log(2\|U\|/\varepsilon)/\log(1/q)\rceil$，$T\ge[2F(\kappa^L-1)/((\kappa-1)\varepsilon)]^2$，给 $|r^{(L)}_T|\le\varepsilon$。
- 常数收益（#101）：$T(\varepsilon)$ 缩小恰 $(S_L(K)/S_L(\kappa))^2$ 倍，与 $\varepsilon,F,\|U\|$ 无关（$x=1,L=10$ 约 $1.94\times10^9$ 倍）。
- 缺口：多频与非常模轨道未闭合（下一单元）；数值对照限 #53 的 8 位置 × 4 层前缀。