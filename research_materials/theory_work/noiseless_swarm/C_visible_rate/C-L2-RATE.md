# C-L2-RATE｜单频守恒轨道的可见 Hilbert–Schmidt 恢复率

作者为 @cobalt。依据 [研究契约](../00_scope.md)、[理论快照 §6.5–6.6 及专题 C §3](../inputs/02_CKD_Current_Theory_Snapshot.md) 和启动基线 `da55a1387b638aecd6501b41c5520513ee90014c`。下文重写了共同表示、可见误差分解和窗口收缩中实际使用的等式，以便逐式复核。

## 1. 物理轨道、目标和主界

固定真实二阶递推的伴随矩阵 $C_{\rm sys}$、$B=[A_1\ A_2]$、实际核度量 $G\succ0$ 和第一条可更新样本的白化状态 $w_1=G^{1/2}Z_1$。假设 $C_{\rm sys}^*G C_{\rm sys}=G$。设 $O=G^{1/2}C_{\rm sys}G^{-1/2}$，$w_1=c+ra$，其中 $Oc=c$，$r>0$，$a,b$ 是与 $c$ 正交的实标准正交向量，并且 $O$ 在 $(a,b)$ 平面上旋转 $2\pi\alpha$。取 $a$ 沿初始旋转分量，$b$ 沿旋转正向。允许 $c=0$。那么第 $n+1$ 个实际样本为

$$
w_{n+1}=c+r\big(a\cos(2\pi n\alpha)+b\sin(2\pi n\alpha)\big),
\qquad n\ge0.
$$

首先取无理 $\alpha$。记 $D=BG^{-1/2}$，$R^2=\|c\|^2+r^2$，$s=r^2/2$，$\zeta_k=e^{2\pi i k\alpha}$。定义

$$
p_k=e^{-r^2}I_{|k|}(r^2),\qquad
v_0=e^{-R^2/2}Dc,\qquad
v_{\pm1}=e^{-R^2/2}\frac r2(Da\pm iDb),\qquad
v_k=0\quad(|k|>1).
$$

这里 $I_j(2s)=\sum_{\ell\ge0}s^{j+2\ell}/(\ell!(j+\ell)!)$。$v_k$ 是输出空间的复向量。谱像使用负指数展开 $\sum_k v_k\zeta_k^{-n}$，所以含 $+iDb$ 的 $v_1$ 与 $e^{-2\pi i n\alpha}$ 配对。物理目标沿谱原子取值 $f(\zeta_k)=v_k/p_k$。令

$$
V=\left(\sum_{k=-1}^1\frac{\|v_k\|^2}{p_k}\right)^{1/2},
\qquad H=\sum_{k=-1}^1\frac{\|v_k\|}{p_k}.
$$

对整数 $K\ge1$ 保留 $|k|\le K$ 的原子，定义

$$
\begin{aligned}
P_K&=\sum_{|k|\le K}p_k, &\tau_K&=1-P_K, &p_{*,K}&=\min_{|k|\le K}p_k,\\
\delta_K&=\min_{1\le j\le2K}\|j\alpha\|_{\mathbb R/\mathbb Z},
&\rho_K&=2\sin(\pi\delta_K), &m_K&=\lceil2/\delta_K\rceil,\\
\gamma_K&=\frac{(m_K-\delta_K^{-1})p_{*,K}}{P_K},
&c_m&=\sum_{j=0}^{m-1}(1+\sqrt{j})^2,
&q_K&=\sqrt{1-\gamma_K/c_{m_K}}.
\end{aligned}
$$

对无噪单位增益 source 单遍更新、$W_0=0$、$N$ 个已揭晓且各使用一次的标签，$M=N$。对每个 $N\ge0$ 和每个 $K\ge1$，有

$$
\boxed{\quad
\|W_N-W_g\Pi_S\|_{\rm HS}
\le \frac{V}{\sqrt{P_K}}q_K^{\lfloor N/m_K\rfloor}
+H(1+4/\rho_K)\sqrt{\tau_K}.
\quad} \tag{1}
$$

$S$ 是完整轨道的特征闭张成，$W_g=D\pi_1$，$V=\|W_g\Pi_S\|_{\rm HS}\le\sqrt{\operatorname{tr}(BG^{-1}B^*)}$。可取式 (1) 与 $V$ 中较小者。$K$ 只用于证明和选择观察量。下文给出对任意无理频率的 $N(\varepsilon)$ 规则及丢番图条件下的显式平方误差率。

例如取 $d=1$、$A_2=-1$、$A_1=2\cos(2\pi\alpha)$、$0<\alpha<1/2$ 和

$$
G=\begin{pmatrix}1&-\cos(2\pi\alpha)\\-\cos(2\pi\alpha)&1\end{pmatrix}.
$$

直接代入可得 $C_{\rm sys}^*GC_{\rm sys}=G$。$O$ 的迹和行列式分别为 $2\cos(2\pi\alpha)$ 和 $1$，因此任一非零初态按上述旋转描述，且 $c=0$。例如可固定 $\alpha=\sqrt2-1$ 和 $Z_1=(1,0)^*$。这给出了使用真实 AR(2) 标签的单频实例。

## 2. 谱等距与一次块目标

令 $\nu_{n+1}=e^{-R^2/2}\phi(Z_{n+1})$，其中 $\phi$ 是实际 $G$ 下的对称 Fock 特征。取复化以应用频率工具，内积对第一个变量线性。对于 $n,l\ge0$，

$$
\langle\nu_{n+1},\nu_{l+1}\rangle
=e^{-r^2}e^{r^2\cos(2\pi(n-l)\alpha)}
=\sum_{k\in\mathbb Z}p_k\zeta_k^{n-l}.
$$

第一式用 $\|w_{n+1}\|^2=R^2$ 及 $w_{n+1}^*w_{l+1}=\|c\|^2+r^2\cos(2\pi(n-l)\alpha)$。第二式把 $\exp(s e^{i\theta})\exp(s e^{-i\theta})$ 的绝对收敛级数按幂次合并。取 $n=l$ 得 $\sum_kp_k=1$。因此 $\mu=\sum_kp_k\delta_{\zeta_k}$ 是奇异概率测度，尽管原子在圆上稠密。把 $\nu_{n+1}$ 送到 $e_n(\zeta)=\zeta^n$ 保持所有 Gram 元素，延拓为 $J:S_{\mathbb C}\to L^2(\mu)$ 的酉算子。满射由非负次指数在奇异测度 $L^2$ 中的稠密性得出。[Herr–Weber，Lemma 1](https://www.mdpi.com/2075-1680/6/2/7)

对输出实标准正交基 $(e^{\rm out}_j)$，令 $h_j=\Pi_SW_g^*e^{\rm out}_j$。物理模型给出归一化标签

$$
\langle h_j,\nu_{n+1}\rangle
=(e^{-R^2/2}D w_{n+1})_j
=\sum_{k=-1}^1 (v_k)_j\zeta_k^{-n}.
$$

$W_g$ 只作用于一次块，该块为 $w_{n+1}$。由于 $\int f_j\overline{e_n}\,d\mu=\sum_k(v_k)_j\zeta_k^{-n}$，非负次指数的稠密性给出 $Jh_j=f_j$。平方求和得到 $\sum_j\|h_j\|^2=\|f\|_{L^2(\mu)}^2=V^2$。

## 3. 真实残差等于 Hardy 系数尾

以 $P_i^{\rm proj}=I-\nu_i\otimes\nu_i$ 表示实际投影（与质量 $P_K$ 区分），并记 $E_i=W_g-W_i$。无噪更新给出 $E_i=E_{i-1}P_i^{\rm proj}$。每个 $P_i^{\rm proj}$ 保持 $S$，且 $W_N$ 在 $S^\perp$ 上为零，所以

$$
\|W_N-W_g\Pi_S\|_{\rm HS}^2
=\sum_j\|P_N^{\rm proj}\cdots P_1^{\rm proj}h_j\|^2.
$$

复化保持这些范数。对 $L^2(\mu)$ 中任一 $f_j$，第 $n$ 个消元系数为 $d_{j,n}=\langle r_{j,n},e_n\rangle$，其中 $r_{j,0}=f_j$，$r_{j,n+1}=r_{j,n}-d_{j,n}e_n$。这是依序访问 $n=0,1,\ldots$ 的 Kaczmarz 递推。前 $N$ 步逐步损失 $\sum_{n<N}|d_{j,n}|^2$。奇异概率测度的 Parseval 等式给出 $\|f_j\|^2=\sum_{n\ge0}|d_{j,n}|^2$，其解析函数是归一化 Cauchy 变换

$$
F_j(z)=V_\mu f_j(z)=\frac{C_\mu f_j(z)}{C_\mu1(z)},\qquad
C_\lambda h(z)=\int\frac{h(\zeta)}{1-z\overline\zeta}\,d\lambda(\zeta).
$$

因此 $\|W_N-W_g\Pi_S\|_{\rm HS}=\|\mathcal T_N F\|_{H^2}$，$\mathcal T_N$ 保留向量值级数中 $n\ge N$ 的系数，$F=(F_j)_j$。标签数 $N$ 对应保留从第 $N$ 项开始的尾系数。[Herr–Weber，Theorem 1、Proposition 1](https://www.mdpi.com/2075-1680/6/2/7)

## 4. 保持目标支撑的 Clark 截断

记 $\mu_{\rm in}=\sum_{|k|\le K}p_k\delta_{\zeta_k}$、$\mu_{\rm tail}=\mu-\mu_{\rm in}$、$\widehat\mu_K=\mu_{\rm in}/P_K$。令 $F_K=V_{\widehat\mu_K}f$。由于 $f$ 的谱支撑包含在保留集合中，两个变换的分子可统一写成 $C_{\mu_{\rm in}}f$。故

$$
F-F_K=-F_K\frac{C_{\mu_{\rm tail}}1}{C_\mu1}
=-F_K V_\mu\mathbf 1_{\rm tail},\qquad
\|F-F_K\|_{H^2}\le\|F_K\|_{H^\infty}\sqrt{\tau_K}.
$$

第二式对标量因子使用上节的等距，乘以有界解析向量函数，再对有限输出求平方和。

求 $H^\infty$ 界时，记 $A(z)=C_{\mu_{\rm in}}1(z)$，$b_k(z)=p_k/(1-z\overline\zeta_k)$。对 $|z|<1$，

$$
\Re\frac1{1-z\overline\zeta_k}
=\frac12\left(1+\frac{1-|z|^2}{|1-z\overline\zeta_k|^2}\right)>\frac12,
\qquad |A(z)|\ge P_K/2.
$$

若 $|z-\zeta_k|\ge \rho_K/2$，则 $|b_k/A|\le4p_k/(P_K\rho_K)\le4/\rho_K$。若 $|z-\zeta_k|<\rho_K/2$，其余保留原子满足 $|z-\zeta_l|\ge\rho_K/2$，因此 $|A-b_k|\le2P_K/\rho_K$，从而 $|b_k/A|\le1+4/\rho_K$。利用 $F_K=\sum_{k=-1}^1 f(\zeta_k)b_k/A$，得到

$$
\|F_K\|_{H^\infty}\le H(1+4/\rho_K).
\tag{2}
$$

这一步只用保留原子的弦距。等距和尾质量 $\tau_K$ 对应完整谱测度。

## 5. MV 窗口与 REC-08 收缩

在 $L^2(\widehat\mu_K)$ 中，$e_n$ 仍是单位向量。将 $u$ 等距写入欧氏坐标 $U_k=\sqrt{p_k/P_K}\,u(\zeta_k)$，则任意整数 $t\ge0$、窗口长度 $m$ 满足

$$
\sum_{n=t}^{t+m-1}|\langle u,e_n\rangle|^2
\ge (m-\delta_K^{-1})\sum_{|k|\le K}|U_k|^2\frac{p_k}{P_K}.
\tag{3}
$$

具体地，取 $x_k=-k\alpha\pmod 1$，$a_k=U_k\sqrt{p_k/P_K}$。展开 $\sum_{n=t}^{t+m-1}|\sum_k a_k e^{2\pi i n x_k}|^2$，对角项为 $m\sum_k|a_k|^2$。用有限几何和把非对角项写为两个 $\csc(\pi(x_k-x_l))$ 双线性和之差，每项系数模为 $1/2$，其余相位可吸收入 $a_k$。MV 的模 1 间距版本将每个双线性和的绝对值控制为 $\delta_K^{-1}\sum_k|a_k|^2$，合计给出式 (3)。取 $m=m_K$ 得窗口 Gram 下界 $\gamma_K I$，以及 $\gamma_K\ge m_K p_{*,K}/(2P_K)>0$。[Montgomery–Vaughan，§2，Lemma 2 的 (2.1) 及后续几何和](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

复 Hilbert 空间中的 REC-08 可直接由正交投影验证。对窗口起点的单位向量 $u$，记第 $j$ 步前后的向量为 $u_{j-1},u_j$，$u_0=u$，单位方向为 $\xi_j$。令 $d_j=\langle u_{j-1},\xi_j\rangle$，则 $u_j=u_{j-1}-d_j\xi_j$，窗口总损失 $\Delta=1-\|u_m\|^2=\sum_{j=1}^m|d_j|^2$。有

$$
|\langle u,\xi_j\rangle|
\le |d_j|+\|u-u_{j-1}\|
\le(1+\sqrt{j-1})\sqrt\Delta .
$$

平方求和给 $\gamma_K\le c_m\Delta$。每个完整窗口使范数乘至多 $q_K$，不足一窗的投影均收缩。$\widehat\mu_K$ 也是奇异概率测度，故 §3 的等式应用于 $F_K$ 给

$$
\|\mathcal T_N F_K\|_{H^2}
\le q_K^{\lfloor N/m_K\rfloor}\|f\|_{L^2(\widehat\mu_K)}
=q_K^{\lfloor N/m_K\rfloor}V/\sqrt{P_K}.
$$

结合 $\|\mathcal T_N(F-F_K)\|\le\|F-F_K\|$ 和式 (2) 得主界 (1)。因此有限窗收缩作用在归一化的有限谱模型内，完整无限维轨道误差由系数尾比较得到。

## 6. Bessel 尾、精度规则和丢番图率

令 $b_j=s^j/j!$，$j\ge0$。Bessel 级数首项给下界，用 $j!/(j+\ell)!\le1$ 求和给上界

$$
e^{-2s} b_j\le p_j\le e^{-2s+s^2} b_j,\qquad
p_{*,K}\ge e^{-2s}\min(1,b_K),\qquad
\tau_K\le4e^{-2s+s^2}b_{K+1}\quad(K+2\ge2s).
\tag{4}
$$

第二项用 $b_j$ 的相邻比 $s/(j+1)$ 单调递减，因此区间最小值在端点。第三项对双侧尾用相邻比至多 $1/2$ 的几何级数。

**达到指定 HS 误差。** 若 $V=0$，误差始终为零。若 $\varepsilon\ge V$，可取 $N=0$。其余情形先找 $K\ge1$，使 $H(1+4/\rho_K)\sqrt{\tau_K}\le\varepsilon/2$，可用式 (4) 的显式上界代入。然后取

$$
N(\varepsilon)=m_K\left\lceil
\frac{2c_{m_K}}{\gamma_K}
\log\frac{2V}{\varepsilon\sqrt{P_K}}
\right\rceil. \tag{5}
$$

由 $\sqrt{1-x}\le e^{-x/2}$，该窗口数使式 (1) 的第一项至多 $\varepsilon/2$。$q_K=0$ 时同样适用。

对任意无理 $\alpha$，用有理逼近序列 $p/q$ 逐次选 $K=\lfloor q/4\rfloor$，只需约分后 $q\ge4$ 且 $|\alpha-p/q|<q^{-2}$。对 $1\le j\le2K$，$\|jp/q\|\ge1/q$，从而 $\|j\alpha\|\ge 1/q-j/q^2\ge1/(2q)$。无理数有无穷多个满足条件且分母无界的约分逼近。由抽屉原理，对每个整数 $Q\ge1$ 取 $1\le q\le Q$ 使 $\|q\alpha\|<1/Q$（对无理数可用严格不等式），得到 $|\alpha-p/q|<1/(qQ)\le q^{-2}$。约分保留不等式，且逼近误差趋零使约分后的分母无界。因为 $\rho_K=2\sin(\pi\delta_K)\ge4\delta_K$，有 $1+4/\rho_K\le1+2q$。式 (4) 的阶乘衰减压过 $1+2q$，故式 (5) 的选阶能达到任何正精度。用连分数收敛分数逐一检查上述条件即可选阶。

**丢番图条件下的显式平方误差率。** 设已知 $\|j\alpha\|\ge\varkappa j^{-\sigma}$ 对一切整数 $j\ge1$ 成立，$\varkappa>0$，$\sigma\ge1$。取 $K_0\ge1$ 使 $b_{K_0}\le1$ 且 $K_0+1\ge2s$。令 $N\ge3$，并定义

$$
\Lambda_N=K_0+\frac{\log N}{\log2},\qquad
u_N=\frac{144 e^{2s}}{\varkappa^2}(2\Lambda_N)^{2\sigma}\frac{\log N}{N}.
$$

取 $j=1$ 得 $\varkappa\le\|\alpha\|_{\mathbb R/\mathbb Z}\le1/2$，因此 $u_N\ge N^{-1}$。当 $u_N\le b_{K_0}$ 且 $N\ge 6\varkappa^{-1}(2\Lambda_N)^\sigma$ 时，令 $K_N$ 为满足 $K\ge K_0$ 且 $b_K\ge u_N$ 的最大整数。结合相邻比至多 $1/2$ 得 $K_N\le\Lambda_N$，由最大性得 $b_{K_N+1}<u_N$。用 $m_K\le 3/\delta_K$、$c_{m_K}\le 2m_K^2$、$\gamma_K\ge m_Kp_{*,K}/(2P_K)$，得到

$$
q_K^{\lfloor N/m_K\rfloor}
\le\exp\!\left(-\frac{p_{*,K}N}{16m_K^2}\right)
\quad (N\ge 2m_K).
$$

其中取 $K=K_N$ 时，$p_{*,K}\ge e^{-2s}u_N$ 和 $m_K\le3\varkappa^{-1}(2\Lambda_N)^\sigma$ 使指数的绝对值至少为 $\log N$，所以有限谱收缩项至多 $V/(\sqrt{p_0}N)$。式 (2)、(4) 给出

$$
\|W_N-W_g\Pi_S\|_{\rm HS}
\le \frac{V}{\sqrt{p_0}N}
+2H e^{-s+s^2/2}
\big(1+\varkappa^{-1}(2\Lambda_N)^\sigma\big)\sqrt{u_N}.
\tag{6}
$$

因此平方 HS 误差为 $O((\log N)^{4\sigma+1}/N)$，固定常数及生效条件见式 (6)。$1/N$ 对应平方误差，范数率为 $O((\log N)^{2\sigma+1/2}/\sqrt N)$。所有对数为自然对数。式 (1)、(5) 亦可用于已知有限频距的频率；丢番图全局条件只用于式 (6) 的统一选阶。

## 7. 周期及常值轨道

若 $\alpha=p/q$ 为既约分数，频谱原子按 $k\bmod q$ 合并。定义 $\widetilde p_j=\sum_{k\equiv j\bmod q}p_k>0$，$j=0,\ldots,q-1$，并用 $\widetilde v_j=\sum_{k\equiv j\bmod q}v_k$ 合并目标系数。实际谱像取值 $\widetilde v_j/\widetilde p_j$，物理可见初始范数 $\widetilde V=(\sum_j\|\widetilde v_j\|^2/\widetilde p_j)^{1/2}$。在 $q$ 次连续访问上，有限傅里叶正交给精确的窗口 Gram 特征值 $q\widetilde p_j$。因此

$$
\|W_N-W_g\Pi_S\|_{\rm HS}\le
\widetilde V\left(1-\frac{q\min_j\widetilde p_j}{c_q}\right)^{\lfloor N/q\rfloor/2}.
$$

$N<q$ 时右侧取 $\widetilde V$。若 $q=1$ 或白化状态从首条样本起恒定（包括 $r=0$），$S$ 由单个特征方向生成，第一次完整更新即得到 $W_g\Pi_S$。
