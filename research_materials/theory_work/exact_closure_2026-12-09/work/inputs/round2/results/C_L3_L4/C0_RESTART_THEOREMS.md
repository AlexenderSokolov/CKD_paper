# 独立单行重启的完整恢复与均方界

作者 @cobalt。输入为准备提交 **6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e**，清单 SHA-256 为 **cdc8116dd2ef7568cb5a4e8697265e24ff8db0134f6eb90a2b9a01ebce16f23a**。本稿合入 E07、E09、E11。所引原定理和补证已有对应版本的复核记录，本稿待非作者逐式签核。

## 共同设定

固定真实二阶系统 $x_{t+1}=A_1x_t+A_2x_{t-1}$、$B=[A_1\ A_2]$、实际度量 $G\succ0$。记 $p=2d$、$R=G^{1/2}$、$w=Rz$、$\Phi(w)=\bigoplus_{k\ge0}w^{\otimes k}/\sqrt{k!}$，并在实对称 Fock 空间 $\mathcal H$ 中取

$$
\phi(z)=\Phi(Rz),\qquad K_G(z,z')=e^{z^\top Gz'},\qquad
W_g=BG^{-1/2}\pi_1,\qquad
a_0=\|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^\top).
$$

其中 $\pi_1$ 读取一次块，$\iota_1=\pi_1^*$ 作一次块嵌入，$H_1=\iota_1\mathbb R^p$。

每次重启独立抽取一个初始状态对 $Z_i$。用 $W_{i-1}$ 预测后只揭晓一条真实标签 $Y_i=BZ_i$，按零初值、单位增益的原 source 更新。设 $\nu(w)=e^{-\|w\|^2/2}\Phi(w)$、$P_w=I-\nu(w)\otimes\nu(w)$、$E_i=W_g-W_i$，则

$$
\begin{aligned}
W_i&=W_{i-1}+(Y_i-W_{i-1}\phi(Z_i))\frac{\phi(Z_i)^*}{\|\phi(Z_i)\|^2},\\
E_i&=E_{i-1}P_{RZ_i},\qquad E_i^*=P_{RZ_i}\cdots P_{RZ_1}W_g^*,\\
a_i&=\mathbb E\|E_i\|_{\rm HS}^2 .
\end{aligned}\tag{1}
$$

$N$ 同时计新标签、重启和更新，故 $M=N$。以下 L3、L4 的完整目标均为同一 $W_g$。

## 1. L3 的目标覆盖条件（E07）

**L3-OPEN-SUPPORT、REVIEW-L3-IFF。** 对任意固定 Borel 重启分布，令 $\mu_\nu$ 为 $\nu(RZ)$ 的分布，$S=\overline{\operatorname{span}}\operatorname{supp}\mu_\nu$。则 $W_N$ 在 HS 范数下几乎必然及均方收敛到 $W_g\Pi_S$。对指定物理目标，完整恢复的充要条件是

$$
\operatorname{ran}W_g^*\subseteq S .
\tag{2}
$$

若状态分布的支撑包含非空实开集，则 $S=\mathcal H$，所以 (2) 成立。

**证明。** $\mathcal H$ 是可数个有限维空间的正交和，故其闭子空间 $S$ 可分。$\mu_\nu$ 在支撑上有全质量。几乎必然每步 $\nu(RZ_i)\in S$，此时 $P_{RZ_i}$ 保持 $S$ 且在 $S^\perp$ 上恒等。应用 Kwapień–Mycielski（2001，§2，定理 1）于 $S$ 上独立同分布、支撑线性稠密的单位方向。同一个概率一事件上，$P_{RZ_N}\cdots P_{RZ_1}h\to0$ 对每个 $h\in S$ 成立。该事件由方向序列决定，在固定 $G$ 和重启分布下可与读出矩阵 $B$ 无关。逐行用 (1) 得

$$
(W_N-W_g\Pi_S)^*u=-P_{RZ_N}\cdots P_{RZ_1}\Pi_S W_g^*u .
$$

对有限个输出基向量求平方和，得到几乎必然 HS 收敛。各投影收缩，所以该平方和被确定常数 $\|W_g\Pi_S\|_{\rm HS}^2$ 支配，进而由支配收敛得均方收敛。每个有限 $N$ 都有

$$
\|W_N-W_g\|_{\rm HS}^2
 =\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+\|W_N-W_g\Pi_S\|_{\rm HS}^2 .
$$

因此完整误差平方的几乎必然极限及期望极限均为 $\|W_g\Pi_{S^\perp}\|_{\rm HS}^2$。它为零恰当且仅当 $\Pi_{S^\perp}W_g^*=0$，得到 (2)。

若 $h\perp S$，连续函数 $z\mapsto\langle h,\nu(Rz)\rangle$ 几乎处处为零，因而在状态分布支撑上为零。写 $h=\bigoplus_k h_k$。去掉正的归一化因子后，$F_h(w)=\sum_k\langle h_k,w^{\otimes k}\rangle/\sqrt{k!}$ 在白化后的非空实开集上为零。复双线性延拓的级数在复坐标紧集上绝对且一致收敛，因为对 $\|w\|\le r$ 的绝对和以 $\|h\|e^{r^2/2}$ 控制，且同一估计用于尾和时 $\|h\|$ 可换成 $\|h_{>m}\|$。实解析恒等定理给出 $F_h$ 在 $\mathbb R^p$ 上恒零。沿每条直线 $w=tu$ 比较系数，再用对称张量的极化恒等式，得所有 $h_k=0$。故 $S=\mathcal H$。

**替换旧 L3 §4.2 的单轨平稳性表述。** 令 $C=\begin{psmallmatrix}A_1&A_2\\ I&0\end{psmallmatrix}$ 为伴随矩阵。归一化 Gram 为 $\exp(-\|R(z_s-z_t)\|^2/2)$。若 $C^\top GC=G$，则它在 $(s,t)$ 同时平移下不变。给定非守恒系统时应按实际轨道检查。比如 $x_{t+1}=3x_t-2x_{t-1}$，$G=I_2$，$z_1=(1,1)$ 时轨道恒定，Gram 恒为 1，但 $C^\top C=\begin{psmallmatrix}10&-6\\-6&4\end{psmallmatrix}$。本节的随机投影定理使用独立单行重启。连续轨道或一次重启后读多条相关转移时，须另证有序迭代的收敛。

## 2. 开集支撑分布族的样本下界

**REVIEW-L3-NOUNIFORM。** 固定 $B\ne0$、$G$ 和 $R_0>0$，令白化重启分布为

$$
\mu_\eta=(1-\eta)\delta_0+\eta\,\operatorname{Unif}(\mathbb B_p(0,R_0)),
\qquad 0<\eta<1 .
$$

用原状态对 $Z=R^{-1}w$ 取同一系统的标签。前 $N$ 次都抽到原点的概率为 $(1-\eta)^N$。该事件上每条标签为零，从零初值递推得到 $W_N=0$。因此 $a_N(\mu_\eta)\ge (1-\eta)^Na_0$。由 (1) 也有 $a_N(\mu_\eta)\le a_0$，所以对每个有限 $N$，

$$
\sup_{0<\eta<1}a_N(\mu_\eta)=a_0>0 .
$$

各固定 $\eta$ 的分布支撑均含开集，按第 1 节有 $a_N(\mu_\eta)\downarrow0$。上式排除这个分布族共同趋零的均方上界。

## 3. 均匀白化球的两种 L4 界（E11）

**L4-BETA、REVIEW-L4-GAMMA。** 固定 $R_0>0$，所有 $w_i=RZ_i$ 独立并服从 $\mathbb B_p(0,R_0)$ 上的均匀体积分布。定义

$$
\ell=\min(R_0,1/2),\qquad
a=\frac{2}{p+2},\qquad
A=[4(2R_0/\ell)^p]^a,\qquad J=(\sqrt A/\ell+\ell^2)^2 .
$$

原界采用 $\beta=a/(4A+2)$ 和 $b_*=[1+\beta J/(2a/3-\beta)]a_0$。补证允许每个预先固定的 $0<\gamma<2a/3=4/[3(p+2)]$，并用

$$
K_\gamma=1+\frac{\gamma A}{a-\gamma},\qquad
B_{0,\gamma}=1+\frac{\gamma J}{2a/3-\gamma},\qquad
b_\gamma=[B_{0,\gamma}+(K_\gamma-2)_+]a_0 .
$$

对所有整数 $N\ge0$，

$$
a_N\le b_*(1+N/\beta)^{-\beta},\qquad
a_N\le b_\gamma(1+N/\gamma)^{-\gamma}.
\tag{3}
$$

由 (1) 亦有 $a_N\le a_0$。$B=0$ 时全部误差恒零。指数端点 $2a/3$ 与最优率仍开放。

**低谱质量。** 记 $\mathsf C=\mathbb E_w[\nu(w)\otimes\nu(w)]$、$S_\lambda=\mathbf1_{[0,\lambda]}(\mathsf C)$。$\mathsf C$ 为迹 1 的正算子。若 $\mathsf C h=0$，则 $\langle h,\nu(w)\rangle$ 几乎处处为零，由第 1 节的解析性证明得 $h=0$。归一化内积给 $\|\nu(w)-\nu(w')\|\le\|w-w'\|$。取球内任意 $w$、$\operatorname{ran}S_\lambda$ 中单位向量 $v$，令 $u=|\langle v,\nu(w)\rangle|$。当 $u>0$ 时令 $h=\ell u$。以 $(1-h/(2R_0))w$ 为中心、半径 $h/2$ 的球位于 $\mathbb B_p(0,R_0)\cap\mathbb B_p(w,h)$，在该球内 $|\langle v,\nu(w')\rangle|\ge u/2$。于是 $\lambda\ge\langle v,\mathsf C v\rangle\ge (u^2/4)(\ell u/(2R_0))^p$。对 $v$ 取上确界得 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$。

对输入单位向量 $e$，令 $g_e=\iota_1e$、$D_t=[\nu(te)-\nu(-te)]/(2t)$。奇数次张量块给出

$$
\|D_t-g_e\|^2
=(1-e^{-t^2/2})^2+\frac{e^{-t^2}}{t^2}(\sinh(t^2)-t^2)
\le (1/4+1/6)t^4 .
$$

其中用 $1-e^{-t^2/2}\le t^2/2$ 和 $\sinh(s)-s\le s^3e^s/6$（$s\ge0$）。取 $t=\ell\lambda^{a/6}$，$0<\lambda\le1$ 时两节点都在球内。故

$$
\|S_\lambda g_e\|\le \sqrt A\,\lambda^{a/2}/t+t^2\le \sqrt J\,\lambda^{a/3}.
\tag{4}
$$

在单位向量的正谱测度下积分恒等式 $s^{-\gamma}=1+\gamma\int_s^1\lambda^{-\gamma-1}\,d\lambda$，用非负积分换序，得到 $\|\mathsf C^{-\gamma/2}\nu(w)\|^2\le K_\gamma$ 和 $\|\mathsf C^{-\gamma/2}g_e\|^2\le B_{0,\gamma}$。这里 $\lambda^a$ 和 $\lambda^{2a/3}$ 分别保证两个积分有限。实际目标行 $W_g^*u$ 都属于一次块。

**真实二阶矩及截断。** 令 $Q_n=\mathbb E[E_n^*E_n]$、$d_n=\operatorname{tr}(\mathsf C Q_n)$。路径上的 HS 收缩保证 $Q_n$ 正且迹类，$\operatorname{tr}Q_n=a_n$。由 (1) 与下一重启的独立性，

$$
Q_0=W_g^*W_g,\qquad Q_{n+1}=\mathbb E_w[P_wQ_nP_w],\qquad
a_{n+1}=a_n-d_n .
\tag{5}
$$

取 $H_\delta=(\mathsf C\vee\delta I)^{-\gamma}$，$0<\delta\le1$。该有界算子与 $\mathsf C$ 交换且 $H_\delta\succeq I$。展开两个投影，利用 $\langle\nu(w),H_\delta\nu(w)\rangle\le K_\gamma$，有

$$
\mathbb E_w[P_wH_\delta P_w]\preceq
H_\delta-2\mathsf C H_\delta+K_\gamma\mathsf C
\preceq H_\delta+(K_\gamma-2)_+\mathsf C .
$$

与 $Q_n$ 配对并对有界算子和迹类算子循环取迹，得

$$
\operatorname{tr}(H_\delta Q_{n+1})-\operatorname{tr}(H_\delta Q_n)
\le (K_\gamma-2)_+d_n .
$$

初值至多 $B_{0,\gamma}a_0$，由 (5) 求和得 $\operatorname{tr}(H_\delta Q_n)\le B_{0,\gamma}a_0+(K_\gamma-2)_+(a_0-a_n)\le b_\gamma$。令 $\xi_n(D)=\operatorname{tr}(Q_n^{1/2}\mathbf1_D(\mathsf C)Q_n^{1/2})$。这是有限正测度，且 $\ker\mathsf C=\{0\}$ 保证 $\xi_n(\{0\})=0$。对该测度令 $\delta\downarrow0$，单调收敛给出 $\int\lambda^{-\gamma}\,d\xi_n\le b_\gamma$。

**标量递推。** 由 $a_n=\int1\,d\xi_n$、$d_n=\int\lambda\,d\xi_n$ 和 Hölder，

$$
a_n\le d_n^{\gamma/(1+\gamma)} b_\gamma^{1/(1+\gamma)},\qquad
a_{n+1}\le a_n-b_\gamma^{-1/\gamma}a_n^{1+1/\gamma}
\quad (b_\gamma>0).
\tag{6}
$$

当 $a_{n+1}>0$，令 $r_n=a_n/b_\gamma$。由 (6)，$0<r_n^{1/\gamma}<1$ 且 $r_{n+1}\le r_n(1-r_n^{1/\gamma})$。用 $(1-u)^{-1/\gamma}\ge1+u/\gamma$（$0\le u<1$）得

$$
r_{n+1}^{-1/\gamma}\ge r_n^{-1/\gamma}+1/\gamma .
\tag{7}
$$

$a_0\le b_\gamma$，故以 $r_0^{-1/\gamma}\ge1$ 起算得到 (3)。若某步 $a_n=0$，由单调性之后也为零。取 $\gamma=\beta$ 时 $K_\beta=1+A/(4A+1)<5/4$，于是 $b_\beta=b_*$，同时恢复原界。

### 精度、整数与单位盘短步

给定 $\varepsilon>0$，要求平方误差的期望不超过 $\varepsilon$ 时用阈值 $t=\varepsilon$。要求 RMS 不超过 $\varepsilon$ 时用 $t=\varepsilon^2$。若 $t\ge a_0$，取 $N=0$。其余情形，对 (3) 中任一对 $(\vartheta,b_\vartheta)=(\beta,b_*)$ 或 $(\gamma,b_\gamma)$，充分标签数为

$$
N=\left\lceil \vartheta\left[(b_\vartheta/t)^{1/\vartheta}-1\right]_+\right\rceil .
$$

对 $A_1=0$、$A_2=-1$（即 $B=(0,-1)$）、$G=I_2$、$R_0=1$ 的单位盘，有 $a_0=1$、$A=8$、$\beta=1/68$、$J=32+2\sqrt2+1/16$。原界 $b_*=1+(3/65)J$ 对 $t=1/4$ 和 $t=1/2$ 的充分数分别约为 $2.774\times10^{67}$ 和 $9.398\times10^{46}$。固定 $\gamma=1/4$ 时 $b_\gamma=8+3J$，取 RMS $1/2$（即 $t=1/4$）的充分整数为 $10{,}314{,}686{,}547$。这些是由 (3) 反解得到的保证。

同一单位盘的归档区间证书给出 $a_1\in[0.86787944,0.86787945]$、$a_2\in[0.71356242,0.71356243]$。日志使用有理区间和外向小数报告，日志 SHA-256 为 **ac6b3a3e5eb934bdc7d6475e786f820a25e44e1daf8394f8b945964e8344a666**。它覆盖实际前两步完整均方误差。后续有限样本包络可在同一分布和目标下用 (7)，并取认证起点 $U_2=0.71356243$。[两步核验日志](../checks/check_restart_moments_exact.log) · [运行回执](../checks/check_restart_moments_exact.json) · [精确矩推导](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/checks/D-RESTART_two_step_exact.md)

## 4. 球壳勘误（E09）

**HIST-C3-SHELLS。替换核验说明第 120 行的次临界表述。** 在正半径序列 $r_j^2=j/\rho$、$j\ge1$、$0<\rho<1/(2\pi)$ 下，

$$
F(s)=\frac{\sin(\pi\rho s)}{\pi\rho s}
$$

满足 $F(0)=1$，且在每个 $r_j^2$ 为零。对单位向量 $e$，Fock 函数 $(e\cdot w)F(\|w\|^2)$ 的范数有限（快照 §6.13 的径向系数检验）。它在全部壳上为零，一次块为 $\iota_1 e$。因此 $W_g$ 每个非零行的方向可取此见证，完整壳对非零一次块目标留下严格正的平方静态缺口。临界 $\rho=1/(2\pi)$ 另用勘误 D.3 的 $F_J$，以 $J>p/4$ 消去有限个负零点并控制范数。此构造保留全部正壳零点与 $F_J(0)=1$。

**REVIEW-C3-SPARSE。严格超临界覆盖。** 对 $r_j^2=j/\rho$、$\rho>1/(2\pi)$，若每壳只取正负坐标轴点，则 $H_1\subseteq S_{\rm axes}$，而 $w_1w_2$ 给出遗漏的二次方向。若取完整球面，则 $S_{\rm full}=\mathcal H$。具体地，对与采样特征正交的 $h$，沿单位向量 $u$ 写 $F_h(tu)=E_u(t^2)+tO_u(t^2)$。奇偶函数由 Fock 系数的平方可和性满足 $|E_u(s)|,|O_u(s)|\le\|h\|e^{|s|/2}$。在所取方向的 $\pm r_ju$ 上均为零时，两函数均在 $j/\rho$ 为零。平移缩放后，它们在非负整数上为零，指数型至多 $1/(2\rho)<\pi$。勘误 D.2 所用 Carlson 定理给出恒零。对每条坐标轴使用奇部即可令 $h$ 的一次块为零，对完整球面使用所有方向的奇偶两部则得 $h=0$。

完整球面是指定严格超临界壳序列的一次块覆盖充分条件，坐标轴采样也足够。上述结论描述静态覆盖。配有确定访问顺序的在线迭代还需要有序投影的收敛论证。若用独立单行重启且其特征支撑张成相应的 $S$，则可直接用 (2)。

## 替换位置与复核依据

| 勘误 | 原位置与采用段落 | 依据 |
| --- | --- | --- |
| E07 | 原 L3 §§2.3–2.5、§4.2。第 1 节给出共同概率一事件、指定目标的充要条件和守恒的充分性。第 2 节补出分布一致量词的物理反例。 | [原 L3 稿](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/L3-RESTART.md) · [独立补证 C.4、D.1](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md) |
| E09 | 旧核验说明第 120 行及 C3 壳表。第 4 节改正次临界见证的缺口方向，并写明完整球面与坐标轴的静态条件。 | [原核验说明](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/checks/README.md) · [快照 §6.13](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) · [独立补证 D.2–D.3](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md) |
| E11 | 原 D 稿 §§1–6。第 3 节保留原 $\beta$，合入可调 $\gamma$，并列完整目标范数、误差阈值、短步区间和充分整数。 | [原 L4 稿](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/D_full_rate/D-L4_negative_covariance_candidate.md) · [独立复核 §§5–6、§8](../../inputs/audit/CKD_L1-L4_Review_2026-12-07.md) · [独立补证 B.1–B.4](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md) |
