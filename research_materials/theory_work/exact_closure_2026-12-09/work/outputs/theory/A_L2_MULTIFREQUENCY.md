# A-L2.4 固定有限多频的物理谱像与可见误差

作者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。原题 SHA-256 为 660267368e1b5c6a7d2c2944fb7052fb4927cdd9ef924155b068161fa5b62147。工作树实际 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c。待两名非作者复核。依赖如下。

| 版本 | SHA-256 |
| --- | --- |
| [冻结注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [A 卡 §11](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [双审 A-L2.1](A_L2_ARITHMETIC.md) | 919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314 |
| [双审 A-L2.2](A_L2_RESONANCE.md) | 58cb3451f1a096152dad582b30ca869aa0091e976d0ff0a931584620ea6e6e76 |
| [A-L2.3 质量阈值](A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [冻结 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2 |
| [R0.3](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |

**结论。** 对任意固定有限频数的真实守恒 AR(2)，可由实际频率、振幅、读出及合并类质量构造适用于全部 $N\ge0$ 的有限谱包络。固定轨道给出有效实输入及精确关系格时，任意正容差均可得到充分整数，未给全局小除数常数时也可用能量证书终止。给出共同小除数常数时，完整合并原子的质量阈值截取给 $O((\log N/\log\log N)^{4\sigma+m-1}\log N/N)$ 的平方 HS 相对能量上界，其中 $m$ 为固定活动频率坐标数。常数允许依赖 $m$。纯周期有单列全周期窗。

## 真实轨道及谱像

取真实 $z_t=(x_t,x_{t-1})$、$z_{t+1}=C_{\rm sys}z_t$、$y_t=Bz_t$、实际 $G\succ0$。在轨道张成上 $C_{\rm sys}$ 对 $G$ 等距。以 $w_t=G^{1/2}z_t$、$D=BG^{-1/2}$ 表示白化状态和实际读出，物理目标是 $W_g=D\pi_1$。从零初值以单位增益先预测后揭晓每条真标签，$N$ 计实际更新。取 $S=\overline{\operatorname{span}}\{\phi(z_t):t\ge1\}$，$V=\|W_g\Pi_S\|_{\rm HS}$、$D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$。

把实际初相位吸收到正交分量，$n=t-1$。非零旋转平面写作 $r_i(a_i\cos(2\pi n\alpha_i)+b_i\sin(2\pi n\alpha_i))$，其中 $a_i,b_i$ 正交归一，$r_i>0$。令 $c$ 为正交静态分量。若存在活跃的实 $-1$ 等型分量，把它的合成初向量写成 $r_i a_i$，用额外符号坐标 $\alpha_i=1/2$ 表示 $(-1)^n r_i a_i$；在整数访问上可在物理系数公式里取 $b_i=0$。这额外坐标计入 $m$。实际非零旋转平面的频率可以有理、无理、同频或反频，零幅删除，零角并入 $c$。置 $x_i=r_i^2,\ s_i=x_i/2,\ R^2=\|c\|^2+\sum_i x_i$。

归一化特征 $\nu_t=e^{-R^2/2}\phi(z_t)$ 的 Gram 为 $\prod_i e^{-x_i+x_i\cos(2\pi(n-\ell)\alpha_i)}$。旋转内积及符号坐标的 $(-1)^{n-\ell}=\cos(\pi(n-\ell))$ 都给同一式。$c$ 只在 Gram 的归一化指数中抵消。逐坐标展开 $e^{s_i u}e^{s_i/u}$，得到
$$
p_k=\prod_{i=1}^m \pi_i(k_i),\qquad
\pi_i(j)=e^{-x_i}I_{|j|}(x_i),\qquad \zeta_k=e^{2\pi i k\cdot\alpha}.
$$
全部质量正、和为 1，Gram 等于 $\sum_kp_k\zeta_k^{n-\ell}$。按 $e^{-R^2/2}y_{n+1}=\sum_kv_k\zeta_k^{-n}$ 的约定，
$$
v_0=e^{-R^2/2}Dc,\qquad
v_{\pm e_i}=\tfrac12 e^{-R^2/2}r_i D(a_i\pm i b_i).
$$
其余为零。符号坐标的两个半系数在阶二角色合并为一个实系数。常值标签可以有非零零频系数，与 Gram 中静态能量抵消相容。

令 $\mathcal L=\{h\in\mathbb Z^m:h\cdot\alpha\in\mathbb Z\}$、$\Gamma=\mathbb Z^m/\mathcal L$。两原子重合等价于同类；精确整数基的 Smith 正规形给自由和有限扭结坐标，并保留非饱和关系。Haar 闭包为 $H=\overline{\mathbb Z\alpha}$，角色索引为 $\Gamma$。对每类 $\gamma$ 定义完整质量 $\bar p_\gamma=\sum_{[k]=\gamma}p_k$、物理向量 $\bar v_\gamma=\sum_{[k]=\gamma}v_k$。正质量可以重排，向量和有限且允许相消。置 $\zeta_\gamma=\zeta_k$（任意代表），$\mu=\sum_\gamma\bar p_\gamma\delta_{\zeta_\gamma}$、$f(\zeta_\gamma)=\bar v_\gamma/\bar p_\gamma$。

发送 $\nu_{n+1}$ 到 $e_n(\zeta)=\zeta^n$ 保持 Gram。对固定 $\xi$，$J^{-1}\sum_{n<J}\bar\xi^ne_n$ 以模 1 支配并逐原子趋向 $\mathbf1_{\{\xi\}}$，故在 $L^2(\mu)$ 收敛。原子指示张成稠密，得到等距满射。$f$ 的每个输出分量与全部 $e_n$ 的配对还原实际归一化标签，因此是 $W_g\Pi_S$ 对应行的唯一谱像。由冻结 Hardy 接口，实伴随误差在复化后仍是按 $e_0,e_1,\ldots$ 的投影积，可数离散概率 $\mu$ 适用奇异测度等距。于是
$$
V^2=\sum_\gamma\|\bar v_\gamma\|^2/\bar p_\gamma,\quad
H_f=\sum_\gamma\|\bar v_\gamma\|/\bar p_\gamma,\quad
D_N=\|\mathcal T_N(C_\mu f/C_\mu1)\|_{H^2},
$$
其中 $\mathcal T_N$ 保留次数至少 $N$ 的系数。$D_N$ 非增且趋于零。静态缺口 $\|W_g\Pi_{S^\perp}\|_{\rm HS}^2$ 加到 $D_N^2$ 才是完整平方 HS 误差。

## 任意有限集的全 \(N\) 包络

保留非空有限 $\Lambda\subset\Gamma$，含全部物理支撑。设 $P=\sum_{\gamma\in\Lambda}\bar p_\gamma$、$p_*=\min_{\gamma\in\Lambda}\bar p_\gamma$、$\tau=1-P$，$\delta$ 为互异原子的最小模 1 距离，单点时约定 $\delta=1/2$。可用认证的 $0<d\le\delta$、$p_-\le p_*$、$P_-\le P$、$\tau_+\ge\tau$。令 $\widehat\mu=\mu|_\Lambda/P$，其归一化 Cauchy 函数为 $F_\Lambda$。A-L2.1 的截断恒等式和乘子证明只依赖保留原子的距离和完整质量，给
$$
\|C_\mu f/C_\mu1-F_\Lambda\|_{H^2}
\le H_f(1+d^{-1})\sqrt{\tau_+}.
\tag{1}
$$
具体地，目标支撑被完整保留时，两分子写成同一个 $C_{\mu|_\Lambda}f$，分式相减得到 $-F_\Lambda V_\mu\mathbf1_{\Lambda^c}$。原等距使后一因子范数为 $\sqrt\tau$。保留 Cauchy 分母实部至少 $P/2$。按一个原子距盘内点是否小于半最小弦距，估计其份额或其余份额，得 $\|F_\Lambda\|_\infty\le H_f(1+d^{-1})$。有限模型的初范数为 $V/\sqrt P$。

A-L2.1 的普通窗口可以直接使用，现给一个只依赖对间距下界的窗口，以接质量阈值。令 $b=\lceil2/d\rceil$、$M=2b-1$。对 $0\le s<M$，用权重 $w_s=b^{-1}\#\{(i,j)\in\{0,\ldots,b-1\}^2:i+j=s\}$，其值在 $[0,1]$。对从 $t$ 开始的任意窗，写 $a_\gamma=(\bar p_\gamma/P)u(\zeta_\gamma)\bar\zeta_\gamma^t$。加权配对平方和的对角系数为 $b$，非对角的模至多 $1/(4b\|\theta_\gamma-\theta_\eta\|^2)$，因为该权重的变换是 $b^{-1}(\sum_{i<b}e^{2\pi i i v})^2$。对固定原子，沿各半圆按距离排序，第 $j$ 个至少距 $jd$，两侧的逆平方和至多 $4/d^2$（$\sum_{j\ge1}j^{-2}\le2$）。用 $2|a_\gamma a_\eta|\le |a_\gamma|^2+|a_\eta|^2$ 得加权下界 $(b-1/(bd^2))\sum|a_\gamma|^2\ge M\sum|a_\gamma|^2/4$。未加权能量更大，故至少为 $(Mp_-/4)\|u\|^2_{\widehat\mu}$。这在复坐标任意窗起点成立。

一窗真实投影积损失的平方能量记为 $\Delta$。第 $s$ 次访问方向和初始向量的配对模至多 $(1+\sqrt{s-1})\sqrt\Delta$，由该次修正和此前修正的和得到。平方求和至多 $2M^2\Delta$。结合静态窗口下界，得 $\Delta\ge p_-\|u\|^2/(8M)$，所以整窗范数因子至多 $e^{-p_-/(16M)}$。其余不足一窗的投影也收缩。取尾和三角不等式得到
$$
D_N\le U_N(\Lambda):=
\min\left\{V,\ \frac V{\sqrt{P_-}}e^{-p_-\lfloor N/M\rfloor/(16M)}
    +H_f(1+d^{-1})\sqrt{\tau_+}\right\}.
\tag{2}
$$
若已按 A-L2.1 取 $M_0=\max(1,\lceil(|\Lambda|-1)/d\rceil)$，可另用其常数 $8M_0$ 的包络，两条都合法。对于周期 $q=|\Gamma|<\infty$，保留全谱则 $\tau=0$；在任意连续 $q$ 槽根单位正交给静态窗口 $q\sum_\gamma|\bar p_\gamma u_\gamma|^2\ge qp_*\|u\|^2$，遂有 $D_N\le V e^{-p_-\lfloor N/q\rfloor/(4q)}$。周期一或 $m=0$ 时第一次更新精确拟合可见目标。

## 完整类的质量阈值与任意固定 \(m\) 的显式率

以下假定 $m\ge1$，且对每个 $h\notin\mathcal L$ 有共同已给的 $\|h\cdot\alpha\|\ge\kappa\|h\|_\infty^{-\sigma}$。对固定系统取合适的 $s_+$，对固定族可预先取正有理 $s_+\ge\max(1,\max_i s_i)$；取 $J_0=\lceil2s_+\rceil$。令
$$
C_+=4m\,2^{\lceil2s_+^2\rceil},\qquad
L_N=\min\{L\in\mathbb N:L\ge J_0,\ C_+s_+^{L+1}/(L+1)!<1/N\},\quad N\ge2 .
$$
Bessel 阶乘界和各坐标并集给原格点盒外总质量小于 $1/N$。上述最小 $L$ 可经有理比较求得，且固定参数下 $L_N=O(\log N/\log\log N)$。例如 $L=\lceil3\log N/\log\log N\rceil$ 最终满足，直接代入 $\log((L+1)!)\ge (L+1)\log(L+1)-(L+1)$ 即得。

在 $L=L_N$ 处只枚举盒的商类像。盒外纯类总质量小于 $1/N$。盒内两不同类可用原盒代表求距，其下界为 $\min(1/2,\kappa(2L)^{-\sigma})$。取有理 $d_L$ 介于这个正下界及其一半之间，设 $M=2\lceil2/d_L\rceil-1,\ n=\lceil\log_2N\rceil,\ u_N=32M^2 n/N$。令 $p_{\rm tar}$ 为潜在目标格点 $0,\pm e_i$ 质量的一个正共同下界，故各对应完整类质量也至少为该值。若在族内还给定 $0<s_-\le \min_i s_i$，可用 $e^{-2m s_+}\min(1,s_-)$ 的正有理下界。对 $2u_N\le p_{\rm tar}$、$N\ge2M$ 的输入，在每个枚举类上交错检验 $\bar p_\gamma>u_N$ 或 $\bar p_\gamma<2u_N$，先成功就分别保留或删除。比较重合处至少一个为严格，计算用完整类质量。所有潜在目标类都保留；$P_-=p_{\rm tar}$ 合法。

每个删除类中的原格点都有 $p_k<2u_N$，盒外纯类亦然。尾估计因此可由原格点的质量阈值给出。对前 $m-1$ 个坐标，任一超出 $[-L,L]$ 的总质量并集不超过 $8(m-1)u_N$。其余固定坐标的每一行，在最后一维的中央 $|k_m|<J_0$ 至多有 $2J_0-1$ 项被删，每项小于 $2u_N$。两侧从首个低于阈值的点起单调以比率至多 $1/2$ 下降，合计至多 $8u_N$。比率由 $\pi_i(j+1)/\pi_i(j)\le s_i/(j+1)$ 逐项比较得到。于是
$$
A_L=4(m-1)+(2L+1)^{m-1}(2J_0+3),\qquad \tau\le2A_Lu_N .
$$
这重用 A-L2.3 的阈值截断，并允许共振下保留完整商原子。由 $H_f^2/V^2\le (2m+1)/p_{\rm tar}$、$p_-=u_N$ 和 $\lfloor N/M\rfloor\ge N/(2M)$，平方 (2) 给
$$
\frac{D_N^2}{V^2}\le
\min\left\{1,\frac{2}{p_{\rm tar}N^2}
+\frac{4(2m+1)}{p_{\rm tar}}(1+d_L^{-1})^2 A_Lu_N\right\}\qquad(V>0).
\tag{3}
$$
前一项用 $e^{-n}\le1/N$。若两项生效条件尚未满足，使用 $D_N\le V$。固定 $m,s_+,\kappa,\sigma,p_{\rm tar}$ 时 $M=O(L^\sigma)$，所以两条件最终满足，(3) 给开头所述平方率。固定族共享这些常数时对每个成员成立。族统一原单位界再给共同的 $V$ 上界，例如 $\|BG^{-1/2}\|_{\rm HS}\le V_+$。固定不存在共同 $\kappa$ 的轨道仍可使用实际有限频距 (2) 和下节的终止证书。该方法给充分上界，常数以及对数幂都随固定频数而定。

## 整数与计算输入

有效输入为实际 $G,B$ 或已认证白化分解和物理系数、可计算频率、精确关系格基或成员接口。合并质量由有限盒精确归类，盒外尾统一给上端修正；正代表项给每个除数的正下界。有限类的正间距可通过外向精度细化认证。有限谱时完整周期可直接给定，或由满秩关系格的指数求得。

对正 HS 容差 $\varepsilon$，已证 $V\le\varepsilon$ 时取 $N=0$，包括零可见目标。若 (1) 的尾上端小于 $\varepsilon/2$，令 $L$ 为任一非负整数使 $(V/\sqrt{P_-})e^{-p_- L/(16M)}\le\varepsilon/2$，取 $N=ML$。取整可用严格通过的更大整数；采用平方 HS 阈值 $t>0$ 时输入 $\sqrt t$。满足有效 (WA) 的耗尽列可以交错搜索先验截断；质量阈值分支 (3) 可按 $N=2^j$ 搜索严格达标，因上界趋零而终止。

在任意固定有效轨道上，按真实归一化标签 $b_t=e^{-R^2/2}y_t$ 和实际 Gram $g_{ts}$ 计算 $d_t=b_t-\sum_{s<t}g_{ts}d_s$。可见平方误差恒等式 $D_N^2=V^2-\sum_{t\le N}\|d_t\|^2$ 给每个有限 $N$ 任意窄的有理区间。$V^2$ 的全类求和可保留可能恰为零的向量分子，避免判定实数相消等号。以初能量上端减累计损失下端，再取非负，给全 $N$ 的可计算上界。给 $\varepsilon>0$，交错前缀和精度，直到某个上端严格小于 $\varepsilon^2$，由 Hardy 尾趋零保证终止；随后用实际 $D_N$ 非增保证后续前缀。所得是已认证的充分标签数。给定固定频率但没有有效表示或关系接口时，保留数学包络和收敛结论，计算性声明限定于上述输入。

三个实际回退和 B2 使用的物理量见 [A 到 B2 的定量表](../checks/A_to_B2_interface.md)。

