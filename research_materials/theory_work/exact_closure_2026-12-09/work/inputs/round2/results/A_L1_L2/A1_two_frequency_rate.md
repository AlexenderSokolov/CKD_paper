# A1｜守恒两频轨道的显式可见恢复率

候选 `PLAN-A1`，作者 Director，待非作者核对。基线为 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`。采用 [A0 的可见误差与窗口接口](A0_errata.md)，以及[已复核单频稿 §§2–5](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/C_visible_rate/C-L2-RATE.md)中的 Kaczmarz–Hardy 系数尾、保留目标支撑的归一化 Cauchy 截断。本稿重新推导两频谱质量、分离窗口和选阶；窗口用初等几何和，不要求额外的大筛结果。

## 1. 固定对象与结论

固定真实实值 AR(2) 系统 $Z_{t+1}=C_{\rm sys}Z_t$，其中 $Z_t=(x_t,x_{t-1})$、$C_{\rm sys}=\begin{psmallmatrix}A_1&A_2\\ I&0\end{psmallmatrix}$，$y_t=BZ_t$、$B=[A_1\ A_2]$。固定实际 $G\succ0$，且 $C_{\rm sys}^{\top} G C_{\rm sys}=G$。记 $D=BG^{-1/2}$、$O=G^{1/2}C_{\rm sys}G^{-1/2}$。假设固定白化初态 $w_1$ 的非零旋转分量恰位于两个正交平面，允许一个正交的恒定分量 $c$。取 $Oc=c$、$r_i>0$，在第 $i$ 个平面取实标准正交基 $a_i,b_i$，令 $O$ 的正向转角为 $2\pi\alpha_i$、$a_i$ 沿初始分量。于是

$$
w_{n+1}=c+\sum_{i=1}^2 r_i\big(a_i\cos(2\pi n\alpha_i)+b_i\sin(2\pi n\alpha_i)\big),\quad
R^2=\|c\|^2+r_1^2+r_2^2,\quad n\ge0 .
$$

对固定的 $\alpha=(\alpha_1,\alpha_2)$，假定已给定 $\kappa>0$、$\sigma>0$，使得

$$
\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa\|h\|_\infty^{-\sigma},
\qquad 0\ne h\in\mathbb Z^2 .
\tag{A1.1}
$$

这是对固定频率向量的假设。使用原指数 Fock 核、同一 $W_g=D\pi_1$、零初值、单位在线增益，先预测再揭晓真实标签；单轨单遍，$M=N$。令 $S$ 为整条轨道特征的闭张成，$D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$。

**结论。** 下文 (A1.3) 给任意 $N\ge0$ 和整数 $K\ge1$ 的可计算上界，(A1.4) 给每个正 HS 容差的充分整数标签数。对每个固定 $0<\eta<1/2$，

$$
D_N^2=O_\eta(N^{-1/2+\eta})\qquad(N\to\infty).
$$

常数可依赖固定轨道、实际 $G$、物理读出、给定的 $\kappa,\sigma$ 和 $\eta$；目标是可见 $W_g\Pi_S$。证明中的谱截断不会改变实际 source 更新或标签数。

## 2. 两频谱像与物理目标

记 $x_i=r_i^2$、$s_i=x_i/2$、$\zeta_k=\exp(2\pi i\, k\cdot\alpha)$，$k\in\mathbb Z^2$。归一化特征 $\nu_{n+1}=e^{-R^2/2}\phi(Z_{n+1})$ 满足

$$
\langle\nu_{n+1},\nu_{l+1}\rangle
=\prod_{i=1}^2 e^{-x_i+x_i\cos(2\pi(n-l)\alpha_i)}
=\sum_{k\in\mathbb Z^2}p_k\zeta_k^{\,n-l},\qquad
p_k=e^{-x_1-x_2}I_{|k_1|}(x_1)I_{|k_2|}(x_2).
\tag{A1.2}
$$

第一等式由实平面正交、白化状态常范数和指数核直接得出；恒定分量在归一化的 Gram 中抵消。第二等式对两个因子分别展开 $\exp(s_i e^{iu})\exp(s_i e^{-iu})$；绝对收敛允许相乘合并。$p_k>0$，令 $n=l$ 得 $\sum_k p_k=1$。(A1.1) 保证所有 $\zeta_k$ 不同，故 $\mu=\sum_kp_k\delta_{\zeta_k}$ 是奇异概率测度。

采用内积对第一变量线性的复化。把 $\nu_{n+1}$ 送到 $e_n(\zeta)=\zeta^n$ 由 Gram 等式给出等距 $J:S_{\mathbb C}\to L^2(\mu)$。对固定原子 $\zeta_k$，多项式 $M^{-1}\sum_{n=0}^{M-1}(\bar\zeta_k\zeta)^n$ 在原子上逐点收敛到 $\mathbf1_{\{\zeta_k\}}$，均以 1 支配，故 $L^2(\mu)$ 收敛。有限原子支撑的函数稠密，所以 $J$ 满射。

令 $\mathbf e_1,\mathbf e_2$ 为 $\mathbb Z^2$ 的坐标向量。归一化物理标签的负指数展开为 $e^{-R^2/2}y_{n+1}=\sum_k v_k\zeta_k^{-n}$，其中

$$
v_0=e^{-R^2/2}Dc,\qquad
v_{\pm\mathbf e_i}=e^{-R^2/2}\frac{r_i}{2}D(a_i\pm i b_i),
\qquad v_k=0\quad\big(k\notin\{0,\pm\mathbf e_1,\pm\mathbf e_2\}\big).
$$

正负频率成对给出实输出。定义向量值谱像 $f(\zeta_k)=v_k/p_k$。对每个输出正交基向量 $u_j$，$\Pi_SW_g^*u_j$ 的内积序列由上面的实际标签给定，与 $f_j$ 对 $e_n$ 的内积一致；由密性得 $J(\Pi_SW_g^*u_j)=f_j$。因而

$$
V=\|W_g\Pi_S\|_{\rm HS}=\left(\sum_k\frac{\|v_k\|^2}{p_k}\right)^{1/2},
\qquad H=\sum_k\frac{\|v_k\|}{p_k}.
$$

此处求和只需上述五个潜在非零系数。复化保持各实际实输出行的范数。

## 3. 截断尾与全前缀的显式界

对整数 $K\ge1$，记盒 $\Lambda_K=\{k:\|k\|_\infty\le K\}$，$D_K^{\rm box}=(2K+1)^2$。记保留质量 $P_K=\sum_{k\in\Lambda_K}p_k$，盒外质量 $\tau_K=1-P_K$，并设

$$
\begin{aligned}
d_K &= \kappa(2K)^{-\sigma},&
m_K &= \left\lceil(D_K^{\rm box}-1)/d_K\right\rceil,\\
\underline p_K
&=e^{-x_1-x_2}\frac{(\min(1,s_1)\min(1,s_2))^K}{(K!)^2},&
\bar\tau_K
&=2\sum_{i=1}^2 e^{-x_i+s_i^2+s_i}\frac{s_i^{K+1}}{(K+1)!}.
\end{aligned}
$$

盒内任两个不同频点模 1 间距至少 $d_K$，弦距至少 $4d_K$，因为 $2|\sin(\pi u)|\ge4\|u\|_{\mathbb R/\mathbb Z}$。Bessel 级数首项给 $I_n(x_i)\ge s_i^n/n!$；对 $0\le n\le K$，$s_i^n\ge\min(1,s_i)^K$ 且 $n!\le K!$，故每个保留质量至少 $\underline p_K$。上界为 $I_n(x_i)\le e^{s_i^2}s_i^n/n!$。$\mu$ 的权重是两个归一化序列的乘积，盒外是两个坐标尾的并集。对每个坐标用 $(K+1+j)!\ge (K+1)!j!$ 后求和，得到 $\tau_K\le\bar\tau_K$。另有 $P_K\ge p_0>0$。

定义 $C_\lambda h(z)=\int h(\zeta)/(1-z\bar\zeta)\,d\lambda(\zeta)$，$F=V_\mu f=C_\mu f/C_\mu1$。对每个输出行，实际 source 的伴随误差在等距下恰是对 $e_0,\ldots,e_{N-1}$ 依序更新后的 Kaczmarz 残差。Herr–Weber 的奇异概率测度等距与 Kaczmarz 系数公式给 $D_N=\|\mathcal T_NF\|_{H^2}$，其中 $\mathcal T_N$ 从第 $N$ 个系数保留尾部。这里满足奇异、概率及 $f\in L^2(\mu)$ 的假设；有限截断测度归一化后仍满足这些条件。参见 [单频稿 §3 的公式和原文索引](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/C_visible_rate/C-L2-RATE.md)。

**盒外项。** 记 $\mu_{\rm in}=\mu|_{\{\zeta_k:k\in\Lambda_K\}}$、$\widehat\mu_K=\mu_{\rm in}/P_K$、$F_K=V_{\widehat\mu_K} f$。由于 $K\ge1$ 保留全部目标支撑，$F-F_K=-F_K V_\mu\mathbf1_{\rm tail}$，由等距得 $\|F-F_K\|_{H^2}\le\|F_K\|_{H^\infty}\sqrt{\tau_K}$。为界 $F_K$，写 $B_k(z)=p_k/(1-z\bar\zeta_k)$、$A(z)=\sum_{k\in\Lambda_K}B_k(z)$，$\rho_K$ 为保留原子最小弦距。对盘内 $z$，$\Re A(z)\ge P_K/2$。若 $|z-\zeta_k|\ge\rho_K/2$，则 $|B_k/A|\le4/\rho_K$；否则其余原子与 $z$ 的距离至少 $\rho_K/2$，$|(A-B_k)/A|\le4/\rho_K$，所以 $|B_k/A|\le1+4/\rho_K$。对 $F_K=\sum_k f(\zeta_k)B_k/A$ 取范数，并用 $\rho_K\ge4d_K$，盒外项至多 $H(1+d_K^{-1})\sqrt{\bar\tau_K}$。

**盒内项。** 在 $L^2(\widehat\mu_K)$ 中，用坐标 $U_k=\sqrt{p_k/P_K}\,u(\zeta_k)$ 表示任意向量 $u$，令 $a_k=\sqrt{p_k/P_K}\,U_k$。对任意窗口起点 $t\ge0$，展开 $\sum_{n=t}^{t+m-1}|\sum_k a_k\bar\zeta_k^n|^2$。对角项为 $m\sum_k|a_k|^2$，非对角相位和有模至多 $1/(2d_K)$。Cauchy–Schwarz 给 $\sum_{k\ne l}|a_k||a_l|\le(D_K^{\rm box}-1)\sum_k |a_k|^2$。取 $m=m_K$，于是

$$
\sum_{n=t}^{t+m_K-1}|\langle u,e_n\rangle|^2\ge
\frac{m_K}{2}\sum_{k\in\Lambda_K}|U_k|^2\frac{p_k}{P_K}
\ge \frac{m_K\underline p_K}{2}\|u\|^2 .
$$

盒内复 Hilbert 空间的投影收缩按 REC-08：对单位起始向量，一窗总能量损失 $\Delta$ 是各次修正的模平方和；第 $j$ 项的初始内积至多 $(1+\sqrt{j-1})\sqrt\Delta$，平方求和至多 $c_m\Delta$，其中 $c_m\le2m^2$。故每窗误差范数乘至多 $\sqrt{1-\underline p_K/(4m_K)}\le\exp[-\underline p_K/(8m_K)]$。未满一窗的投影亦不增误差。截断度量下原初始范数为 $V/\sqrt{P_K}$，再用同一个系数尾等式和 $P_K\ge p_0$。

把盒内尾与盒外差相加，对所有整数 $N\ge0,K\ge1$ 得

$$
D_N\le
\frac V{\sqrt{p_0}}\exp\!\left(-\frac{\underline p_K}{8m_K}
          \left\lfloor\frac{N}{m_K}\right\rfloor\right)
+ H(1+d_K^{-1})\sqrt{\bar\tau_K}.
\tag{A1.3}
$$

实际投影还给 $D_N\le V$。例如对给定 $N$，可将右侧在 $1\le K\le\max(1,N)$ 和 $V$ 中取最小，得到显式 $R(N)$。

## 4. 整数选参与平方误差率

$V=0$ 时所有 $D_N=0$。给定 $\varepsilon>0$，若 $\varepsilon\ge V$，取 $N(\varepsilon)=0$。否则选任一整数 $K\ge1$ 使 $H(1+d_K^{-1})\sqrt{\bar\tau_K}<\varepsilon/2$。这个选择只需一维搜索：左侧受阶乘压过任意固定幂，严格不等式最终成立。再取

$$
N(\varepsilon)=m_K\left\lceil
\frac{8m_K}{\underline p_K}
\log\frac{2V}{\varepsilon\sqrt{p_0}}\right\rceil .
\tag{A1.4}
$$

对每个 $N\ge N(\varepsilon)$，盒内项不超过 $\varepsilon/2$，故 $D_N\le\varepsilon$。这是充分的新标签数；单遍更新次数等于该数。

对固定 $0<\eta<1/2$ 取 $u=1/2-\eta/2$，足够大 $N$ 时选 $K=\lfloor u\log N/\log\log N\rfloor$。此时 $K\log K=(u+o(1))\log N$、$K=o(\log N)$。由 $\log(K!)=K\log K+O(K)$，可得 $\underline p_K=N^{-2u+o(1)}$，$\bar\tau_K\le N^{-u+o(1)}$。$m_K=O(K^{2+\sigma})$、$d_K^{-1}=O(K^\sigma)$ 都是 $N^{o(1)}$。当 $N\ge2m_K$ 时，(A1.3) 的盒内项的指数绝对值至少 $\underline p_K N/(16m_K^2)=N^{\eta+o(1)}$，所以该项比任意固定负幂都小。盒外项的平方至多 $N^{-u+o(1)}$；用 $(a+b)^2\le2a^2+2b^2$ 和 $u>1/2-\eta$ 得所述平方 HS 率，同时证明 $R(N)\to0$。HS 范数本身由开平方得到 $O_\eta(N^{-1/4+\eta/2})$。

## 5. 边界及复核点

**一个满足假设的真实 AR(2)。** 取 $d=2$、$\alpha_1=\sqrt2-1$、$\alpha_2=2-\sqrt3$，$A_1=\operatorname{diag}(2\cos(2\pi\alpha_i))$、$A_2=-I_2$，$x_1=(1,1)^\top$、$x_0=0$。按每个坐标的两期滞后重排，固定 $G$ 为两个 $G_i=\begin{psmallmatrix}1&-\cos(2\pi\alpha_i)\\-\cos(2\pi\alpha_i)&1\end{psmallmatrix}$ 的块对角阵。两角在 $(0,\pi)$，故 $G_i\succ0$，且直接相乘有 $C_i^\top G_i C_i=G_i$；白化后每块旋转，初态两幅度均为 1。对任意 $h\ne0$，取最近整数 $m$，令 $z=h\cdot\alpha-m=a+b\sqrt2+c\sqrt3$，其中 $a=-h_1+2h_2-m$、$b=h_1$、$c=-h_2$。$z$ 的四个符号共轭均非零，因为若 $a+b\sqrt2+c\sqrt3=0$ 且 $bc\ne0$，平方会使 $2bc\sqrt6$ 有理；$bc=0$ 则由单根无理性排除，且同样适用于翻号。四者之积是非零整数，其他三个的绝对值至多 $1/2+2|h_1|\sqrt2+2|h_2|\sqrt3<7\|h\|_\infty$。因此此系统满足 (A1.1)，可取 $\kappa=7^{-3},\ \sigma=3$。

该定理不对共振频率或零旋转振幅应用 (A1.1) 的双频窗口。一个振幅为零时可单列既有单频结果；共振时需先合并同一谱原子的质量与物理系数，再核查合并后间距。固定目标的完整 HS 误差还含静态缺口，不能用可见率代替。这里没有最优速率或必要样本数结论。

建议独立复核的第一层接口为 (A1.2) 的物理谱像与负指数配对、(A1.3) 的有限谱归一化和一窗能量损失、以及 (A1.4) 中盒角的两次阶乘与盒外的一次阶乘。现有四点周期核验只支持原单频证据，这里没有用有限仿真认证双频定理。
