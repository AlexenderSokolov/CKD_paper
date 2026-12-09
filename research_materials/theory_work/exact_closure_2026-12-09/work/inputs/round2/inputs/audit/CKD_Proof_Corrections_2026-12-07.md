# CKD 独立复核：可合入的勘误与补证

日期：2026-12-07。本文与 CKD_L1-L4_Review_2026-12-07.md 配套。上传原件保持不变。A 节修复附件 B 主证明；B 节为本次新增的 L4 加强；C–D 节给出应替换的表述和可选理论补充。

## A. matched row(source) 联合长度与层数：完整修复

### A.1 设定

取单频轨道，旋转角 \(\theta_t=\theta_0+2\pi\alpha t\)，\(x>0\) 为实际核中的旋转能量，目标

\[
y_t=\operatorname{Re}(Ue^{i\theta_t}),\qquad U\in\mathbb C^d.
\]

设

\[
k_{ts}=e^{x\cos(\theta_s-\theta_t)},\quad
D_t=\sum_{s=1}^t k_{ts},\quad
A_{ts}=\mathbf1_{s\le t}\frac{k_{ts}}{D_t}.
\]

等价的 source 核条目为 \(e^{-x}k_{ts}=e^{x(\cos(\theta_s-\theta_t)-1)}\)，相应分母为 \(Z_t=e^{-x}D_t\)。应分别使用

\[
D_t\ge te^{-x},\qquad Z_t\ge te^{-2x}.
\]

两个核给相同 \(A\)。其对角 \(A_{tt}=e^x/D_t=1/Z_t\)，含对角行和为 1。

两头共用完整行分母，预测头读取 \(s\le t\)，标签头只读取 \(s<t\)。零初值，单位层步长：

\[
v^{(\ell+1)}=(I-A)v^{(\ell)}+(A-D_A)y,\qquad
D_A=\operatorname{diag}(A).
\]

因而 \(r^{(\ell)}=y-v^{(\ell)}\) 满足

\[
r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay,\quad r^{(0)}=y.
\]

这些矩阵都对应固定前缀；末槽不读取 \(y_T\)。

### A.2 正确强迫恒等式

令

\[
\lambda=I_1(x)/I_0(x),\quad q=1-\lambda\in(0,1),\quad
\rho^{(\ell)}=r^{(\ell)}-q^\ell y.
\]

直接相减得到

\[
\rho^{(\ell+1)}=(I-A)\rho^{(\ell)}+H^{(\ell)},\qquad
H^{(\ell)}=D_Ay+q^\ell(\lambda I-A)y,\quad\rho^{(0)}=0.
\]

含对角和与严格过去和的两个正确写法分别是

\[
H_t^{(\ell)}
=A_{tt}y_t+q^\ell\sum_{s\le t}A_{ts}(\lambda y_t-y_s),
\]

\[
\boxed{
H_t^{(\ell)}
=A_{tt}(1-q^{\ell+1})y_t
-q^\ell\sum_{s<t}A_{ts}(y_s-\lambda y_t).
}
\]

取 \(t=1\)，\(A_{11}=1\)，有 \(H_1^{(\ell)}=(1-q^{\ell+1})y_1\)；直接递推还给 \(r_1^{(\ell)}=y_1\) 对所有层成立。

取允许的 \(y_1\ne0\)，原稿 §2(ii) 在 \(\ell=0\) 给出的首槽零值与 \(\lambda y_1\) 不同，故该等式需替换。

### A.3 Fourier 强迫界

记 \(\Delta=\theta_s-\theta_t\)，指数核绝对收敛展开为

\[
e^{x\cos\Delta}=\sum_{j\in\mathbb Z}I_{|j|}(x)e^{ij\Delta}.
\]

于是

\[
k_{ts}(y_s-\lambda y_t)
=\operatorname{Re}\left[
Ue^{i\theta_t}\sum_{j\in\mathbb Z}a_je^{ij\Delta}
\right],\quad
a_j=I_{|j-1|}(x)-\lambda I_{|j|}(x).
\]

其中 \(a_0=0\)。核只乘一次。若

\[
\|j\alpha\|_{\mathbb R/\mathbb Z}
\ge\varkappa_D|j|^{-\sigma}
\quad(j\ne0),\qquad\varkappa_D>0,
\]

有限几何和及 \(|\sin(\pi u)|\ge2\|u\|_{\mathbb R/\mathbb Z}\) 给出

\[
\left|\sum_{s=1}^t e^{ij(\theta_s-\theta_t)}\right|
\le\frac{|j|^\sigma}{2\varkappa_D}.
\]

Bessel 系数按阶乘衰减，所以
\(\sum_{j\ne0}|a_j||j|^\sigma<\infty\)。据此

\[
\|(\lambda I-A)y\|_t
\le\frac{\|U\|e^x}{2\varkappa_Dt}
\sum_{j\ne0}|a_j||j|^\sigma.
\]

另有 \(A_{tt}\|y_t\|\le e^{2x}\|U\|/t\)。利用 \(q^\ell\le1\)，定义

\[
F=\|U\|\left[e^{2x}
+\frac{e^x}{2\varkappa_D}\sum_{j\ne0}|a_j||j|^\sigma\right],
\]

得到 \(\|H_t^{(\ell)}\|\le F/t\)，对所有前缀和层编号成立。

### A.4 \(K=2+e^x\) 的直接证明

定义 \(\|u\|_*=\sup_{1\le t\le T}\sqrt t\,\|u_t\|\)，令 \(E=e^x\)、\(H=1+E\)。某行设 \(b_j=E k_{tj}\in[1,E^2]\)。要证

\[
\sum_{j\le t}A_{tj}\sqrt{t/j}\le H,
\]

只需证明
\(\sum_{j\le t}b_j[(j/t)^{-1/2}-H]\le0\)。

置 \(d(u)=u^{-1/2}-H\)，以及

\[
g(u)=d(u)+(E^2-1)[d(u)]_+.
\]

对每个 \(b_j\in[1,E^2]\)，有 \(b_jd(j/t)\le g(j/t)\)。函数 \(g\) 单调递减，且在 0 附近可积。右端 Riemann 和给

\[
\sum_{j=1}^tg(j/t)\le t\int_0^1g(u)\,du.
\]

由于 \(d(u)>0\) 恰在 \(u<H^{-2}\)，

\[
\int_0^1g(u)\,du
=2-H+\frac{E^2-1}{H}=0.
\]

因此上述加权行和成立。又 \(0<A_{tt}\le1\)，故

\[
\begin{aligned}
\|I-A\|_*
&\le\sup_t\left[(1-A_{tt})
+\sum_{j<t}A_{tj}\sqrt{t/j}\right]\\
&=\sup_t\left[1+\sum_{j\le t}A_{tj}\sqrt{t/j}-2A_{tt}\right]\\
&\le2+e^x=:K.
\end{aligned}
\]

这里不需要频率的丢番图条件。该条件只用于 A.3 的强迫界。

在各行条目可独立选择的放宽模型中可使常数任意逼近 \(2+e^x\)。真实旋转轨道的最优常数另论；本文只使用充分性。

### A.5 联合界与整数选择

由 \(\rho^{(0)}=0\)、
\(\|H^{(\ell)}\|_*\le F\)，

\[
\|\rho^{(L)}\|_*
\le F\sum_{\ell=0}^{L-1}K^\ell
=F\frac{K^L-1}{K-1}.
\]

故

\[
\|r_T^{(L)}\|
\le q^L\|U\|+
\frac{F(K^L-1)}{(K-1)\sqrt T}.
\]

当 \(U=0\) 时，取 \(T=1,L=0\)。当 \(\varepsilon\ge\|U\|\) 时，零层满足要求。否则使用主报告中的上取整公式，使两项各不超过 \(\varepsilon/2\)。标签数 \(N=M=T-1\)。

若保留正交静态偏移，使用基准度量 \(G_0\) 的坐标 \(w_t=c+s(a\cos\theta_t+b\sin\theta_t)\)，核行只依赖旋转能量 \(x=\beta s^2\)，实际总白化能量则为 \(\beta(\|c\|^2+s^2)\)。物理目标若含常数项 \(b_0\)，需单列。因为 \((I-A)\mathbf1b_0=0\)，纯直流在第一层后有 \(r_T^{(1)}=A_{TT}b_0\)；混合目标在 \(L\ge1\) 时可把 \(F\) 增加 \(e^{2x}\|b_0\|\) 后使用同一传播证明。

---

## B. 完整 L4：提高指数的补证

### B.1 共同设定与原稿已经证明的输入

保留原 D 稿的 \(B,G,p,R_0,\ell,a,A,J\)，均匀白化球 i.i.d. 单行重启，零初值、单位增益。记

\[
\mathsf C=\mathbb E[\nu(w)\otimes\nu(w)],\qquad
S_\lambda=\mathbf1_{[0,\lambda]}(\mathsf C).
\]

\(\mathsf C\) 为正、无核、迹为 1 的算子。原稿 §1–2 已给

\[
\sup_{w\in\mathbb B(0,R_0)}
\|S_\lambda\nu(w)\|^2\le A\lambda^a,\qquad
\|S_\lambda g_e\|^2\le J\lambda^{2a/3}
\]

对所有单位一次块向量 \(g_e\) 及 \(0<\lambda\le1\) 成立。

任取 \(0<\gamma<2a/3\)。由

\[
t^{-\gamma}=1+\gamma\int_t^1\lambda^{-\gamma-1}\,d\lambda
\]

和非负谱积分换序，得到

\[
\sup_w\|\mathsf C^{-\gamma/2}\nu(w)\|^2
\le K_\gamma:=1+\frac{\gamma A}{a-\gamma},
\]

\[
\|\mathsf C^{-\gamma/2}g_e\|^2
\le B_{0,\gamma}:=1+\frac{\gamma J}{2a/3-\gamma}.
\]

每条 \(W_g^*\) 的目标行都在一次块上，故初始负谱矩至多
\(B_{0,\gamma}a_0\)，其中 \(a_0=\|W_g\|_{\rm HS}^2\)。

### B.2 允许负谱矩上升，但累计上升有界

记

\[
Q_n=\mathbb E(E_n^*E_n),\quad
a_n=\operatorname{tr}Q_n,\quad
d_n=\operatorname{tr}(\mathsf C Q_n).
\]

独立性与真实更新给

\[
Q_{n+1}=\mathbb E[P_wQ_nP_w],\qquad
a_{n+1}=a_n-d_n.
\]

对 \(0<\delta\le1\)，取有界算子

\[
H_\delta=(\mathsf C\vee\delta I)^{-\gamma}.
\]

它满足 \(H_\delta\succeq I\)，并与 \(\mathsf C\) 交换。展开

\[
\begin{aligned}
\mathbb E[P_wH_\delta P_w]
&=H_\delta-2\mathsf C H_\delta
+\mathbb E[\langle\nu,H_\delta\nu\rangle\nu\otimes\nu]\\
&\preceq H_\delta-2\mathsf C H_\delta+K_\gamma\mathsf C\\
&\preceq H_\delta+(K_\gamma-2)_+\mathsf C.
\end{aligned}
\]

将算子序与正迹类 \(Q_n\) 配对，得到

\[
\operatorname{tr}(H_\delta Q_{n+1})
-\operatorname{tr}(H_\delta Q_n)
\le(K_\gamma-2)_+d_n.
\]

不要求 \(Q_n\) 与 \(\mathsf C\) 交换。累加并用
\(\sum_{j<n}d_j=a_0-a_n\)，可得

\[
\operatorname{tr}(H_\delta Q_n)
\le B_{0,\gamma}a_0+(K_\gamma-2)_+(a_0-a_n)
\le b_\gamma,
\]

\[
b_\gamma=[B_{0,\gamma}+(K_\gamma-2)_+]a_0.
\]

用有限正谱测度

\[
\xi_n(D)=
\operatorname{tr}\!\left(Q_n^{1/2}\mathbf1_D(\mathsf C)Q_n^{1/2}\right)
\]

表达该不等式。\(\ker\mathsf C=\{0\}\) 保证零点无质量。令 \(\delta\downarrow0\)，单调收敛给

\[
\int\lambda^{-\gamma}\,d\xi_n(\lambda)\le b_\gamma.
\]

这一步只涉及有界截断和正测度，避开直接操作未经证明有定义的无界算子乘积。

### B.3 均方率

\[
a_n=\int1\,d\xi_n,\qquad d_n=\int\lambda\,d\xi_n.
\]

由 Hölder，

\[
a_n\le d_n^{\gamma/(1+\gamma)}
b_\gamma^{1/(1+\gamma)}.
\]

因此

\[
a_{n+1}\le a_n-b_\gamma^{-1/\gamma}a_n^{1+1/\gamma}.
\]

\(a_0\le b_\gamma\)。当 \(b_\gamma>0\) 时，置 \(r_n=a_n/b_\gamma\)。在非零误差步骤，

\[
r_{n+1}^{-1/\gamma}\ge r_n^{-1/\gamma}+1/\gamma.
\]

若误差某步为零，后续也为零。因此对全部整数 \(N\ge0\)，

\[
\boxed{a_N\le b_\gamma(1+N/\gamma)^{-\gamma},
\quad0<\gamma<2a/3.}
\]

当 \(B=0\) 时所有误差恒为零。

RMS 精度 \(\varepsilon>0\) 的充分数为

\[
N_\gamma(\varepsilon)=
\left\lceil\gamma
\left[\left(\frac{b_\gamma}{\varepsilon^2}\right)^{1/\gamma}-1\right]_+
\right\rceil.
\]

若需要概率至少 \(1-\delta_{\rm prob}\) 的 HS 精度，可由 Markov 直接把分母替为 \(\delta_{\rm prob}\varepsilon^2\)。这是由均方界派生的充分保证。

### B.4 数值例及限制

取单位圆盘、\(G=I_2,B=(0,-1)\)，故 \(a_0=1\)。此时 \(a=1/2,A=8,J=32+2\sqrt2+1/16\)。取 \(\gamma=1/4\)，有

\[
K_\gamma=9,\quad
B_{0,\gamma}=1+3J,\quad
b_\gamma=8+3J\approx112.672781374.
\]

RMS 阈值 \(1/2\) 的上取整数为 \(10{,}314{,}686{,}547\)。

这是本次新增的数学加强，已经独立交叉复核。它提高了指数，未证明最优性。常数在 \(\gamma\uparrow2a/3\) 时发散；端点不包含在此定理中。数值由 80 位 Decimal 独立复算，解析合法性由 B.1–B.3 给出。

---

## C. 可直接替换的表述

### C.1 L1 的极限与静态缺口

建议替换 L1-SOURCE §5 的相关段落：

> 记 \(\Delta_N=\|W_g-W_N\|_{\rm HS}^2\)，则 \(\Delta_N\downarrow\Delta\)。令 \(S\) 为全协议特征的闭张成。对每个有限 \(N\)，有
> \[
> \Delta_N=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+
> \|W_N-W_g\Pi_S\|_{\rm HS}^2.
> \]
> 因而极限恰等于静态缺口，当且仅当可见误差趋零。等价地，伴随投影积在 \(\operatorname{ran}W_g^*\) 上收敛到 \(\Pi_{S^\perp}\)。无需要求某个有限投影积本身已经是这个正交投影。

有限访问后一直重复第二方向的反例，取
\(\phi_1=(1,0),\phi_t=(1,1)\ (t\ge2),W_g=(0,1)\)。则 \(S=\mathbb R^2\)，但第二步起平方误差恒为 \(1/2\)。

若在两个方向间周期交替，同一误差每周期继续缩小，平方误差依次为 \(1/2,1/8,1/32,\ldots\)，极限为零。有限积没有必要精确成为零算子。

### C.2 L1 的条件强弱

自核有界是把加权预算转为普通残差平方可和的充分条件。需要区分：

- 一般预算不能推出末步 \(C/N\)；
- 在固定协议上，可以补充真正定量的窗口或周期条件；
- 相对误差可用标签下界等条件推出，原稿“非消去”一词本身还不是完整假设；
- 平方可和不应缩写成绝对可和。

### C.3 固定前缀一般几何界

对于 \(\rho(M)<1\)、固定矩阵范数与任意
\(0<\delta<1-\rho(M)\)，存在
\(C=C(M,\|\cdot\|,\delta)<\infty\)，使

\[
\|M^\ell\|\le C(\rho(M)+\delta)^\ell.
\]

原稿所用 Jordan 例有
\(\|M^\ell\|_\infty=(1+20\ell)2^{-\ell}\)。
若 \(C\) 对所有 \(\delta\) 统一，令 \(\delta\downarrow0\)，就会得到
\(1+20\ell\le C\) 对所有 \(\ell\)，矛盾。

### C.4 单轨平稳性的充分条件

建议用以下句子替换 L3 §4.2：

> 度量守恒 \(C^\top GC=G\) 保证轨道的归一化特征 Gram 随时间平移不变。对给定非守恒系统，平稳性应按具体轨道检查。独立重启定理的 i.i.d. 假设与单轨的平稳性假设分别使用，不能互相代入。

常值轨道的反例见主报告第 5 节。

### C.5 B 证据说明

候选脚本目前只显式累加正频，且有限截尾没有完整双边余项认证。在 \(x=0.1\) 时 \(a_{-1}\ne0\)。同时其有限样本检查针对 \(\sqrt t\|H_t\|\)，而正文逐行界针对 \(t\|H_t\|\)。建议把该脚本列为辅助模拟；完整解析级数由 A.3 负责。若保留“认证”措辞，则应补双边外向区间、无限尾界以及相同被估量的检查。

---

## D. 可选的范围补强

这些补充用于明确充分条件与必要条件，并非原附件已经完成的成果。

### D.1 任意 i.i.d. 单行重启的极限

令 \(\mu_\nu\) 是归一化特征的分布，\(S=\overline{\operatorname{span}}\operatorname{supp}\mu_\nu\)。
在可分 Hilbert 空间 \(S\) 上，特征支撑按定义线性稠密，Kwapień–Mycielski 定理给
\(P_N\cdots P_1h\to0\) 对全部 \(h\in S\) 几乎必然成立；在 \(S^\perp\) 上每步恒等。

逐目标行求和与支配收敛给

\[
W_N\to W_g\Pi_S\quad{\rm a.s.\ and\ in\ mean\ square}.
\]

因此对指定物理目标，完整恢复当且仅当
\(\operatorname{ran}W_g^*\subset S\)。开集支撑使 \(S=\mathcal H\)，是其中一个方便检查的充分情形。

对分布族没有统一样本数可用以下物理见证：固定非零 \(W_g\)，取
\(\mu_\delta=(1-\delta)\delta_0+\delta\,{\rm Unif}(\mathbb B)\)。
每个分布的支撑均含开集，但前 \(N\) 次全为零的概率为 \((1-\delta)^N\)，这时算法一直为零。所以

\[
\mathbb E\|E_N\|^2\ge(1-\delta)^N\|W_g\|^2.
\]

对任意有限 \(N\)，允许 \(\delta\downarrow0\) 就排除了整个分布族共同趋零的上界。

### D.2 C3 的完整球面条件是充分设定

原稿的严格超临界条件为 \(\rho>1/(2\pi)\)，半径
\(r_j^2=j/\rho\)。

对任意 Fock 向量 \(h\)，沿单位方向 \(u\) 写

\[
h(tu)=\sum_{m\ge0}c_{m,u}\frac{t^m}{\sqrt{m!}}
=E_u(t^2)+tO_u(t^2),\qquad
\sum_m|c_{m,u}|^2\le\|h\|^2.
\]

Cauchy–Schwarz 给
\(|E_u(s)|,|O_u(s)|\le\|h\|e^{|s|/2}\)。
若 \(h\) 在 \(\pm r_ju\) 全部为零，则奇偶部分都在 \(j/\rho\) 为零。
把 \(E_u((z+1)/\rho)\) 或 \(O_u((z+1)/\rho)\) 代入 Carlson 定理，指数型至多 \(1/(2\rho)<\pi\)，得到对应部分恒零。

- 每壳只有正负坐标轴点时，对各 \(u=e_i\) 使用奇部，得到 \(h\perp H_1\)。所以这些稀疏方向已足以覆盖一次目标。
- 完整球面时，对全部单位 \(u\) 使用奇偶两部，得到 \(h\equiv0\)，从而 \(S_{\rm full}=\mathcal H\)。

第一种集合仍可遗漏高阶方向，例如 \(w_1w_2\) 在所有坐标轴上为零。两种结论都描述静态访问集合。指定确定性访问顺序的在线收敛另查；i.i.d. 单行重启可以直接使用 D.1。

### D.3 指定临界壳的正缺口

原快照的临界序列 \(r_j^2=2\pi j\) 使用

\[
F_J(s)=\frac{\sin(s/2)}{s/2}
\prod_{j=1}^J\left(1+\frac{s}{2\pi j}\right)^{-1},\qquad J>n/4.
\]

分母消去有限个负零点，正零点保留，\(F_J\) 仍整且 \(F_J(0)=1\)。
在大圆上有 \(O(R^{-J-1}e^{R/2})\) 界；取 Cauchy 半径 \(R=2k\) 再用 Stirling，
\[
|a_k|^2\,4^kk!(n/2+1)_k=O(k^{n/2-2J-1}),
\]
因而可和。由此构造有限 Fock 范数、在全部正临界壳消失且一次系数非零的函数，证明正静态缺口。这个等号结论由显式构造承担，Carlson 的严格型条件没有被用于临界点。

---

## E. 给本地 agent 的定稿任务

保持系统、核、原 source 更新和本轮声明域固定。按以下顺序处理：

1. 用 A 节替换 B-FORCE 的强迫与传播证明，统一纯圆假设和 \(N=T-1\)。
2. 合入 C 节勘误；同步 L1、L3、DEP-FIXED、checks/README 和旧 REC-07 页面。
3. 将 B 候选模拟标成探索性；若继续称认证，则按 C.5 补完整证书。
4. 将 B 节新增 L4 定理单独编号，保留原界，记录交叉复核与常数。
5. 重新生成命题状态表，明确主结论、适用域、证明位置和验证覆盖范围；冻结该修订版本。

多频定量率、最优 L4 和含噪理论另开任务。上述清单完成后，第一阶段可以按原计划的指定范围验收。
