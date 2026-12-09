# A2.2 近共振见证

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。状态为作者稿，待两名非作者复核。

原问题 A2.2（A2-LF）。对每个整数 $N\ge1$，取
$$
\theta_N=\frac{2\pi\sqrt2}{128N^2}.
$$
在下述固定核和原 source 更新下，这个角给出 $D_N(\theta_N)\ge c$，其中 $c=e^{-1}/\sqrt2$。$D_N$ 是可见 HS 范数。

## 固定对象与随样本数变化的量

令 $e_1,e_2$ 为 $\mathbb R^2$ 的标准基，$R_\beta$ 为逆时针平面旋转。对每个实角 $\theta$，置 $x_t=R_{t\theta}e_1$（$t\ge0$），$Z_t=(x_t,x_{t-1})$（$t\ge1$）。取 $A_1=0$、$A_2=R_{2\theta}$、$B_\theta=[0\ R_{2\theta}]$，于是 $x_{t+1}=R_{2\theta}x_{t-1}$，$Z_{t+1}=(x_{t+1},x_t)$，$y_t=B_\theta Z_t=R_{(t+1)\theta}e_1$。伴随矩阵 $\begin{psmallmatrix}0&R_{2\theta}\\I_2&0\end{psmallmatrix}$ 对实际度量 $G=I_4$ 正交。

使用同一指数 Fock 核 $K_G(Z,Q)=\exp(Z^\top Q)$，特征 $\phi(Z)=\bigoplus_{m\ge0}Z^{\otimes m}/\sqrt{m!}$，物理目标 $W_g(\theta)=B_\theta G^{-1/2}\pi_1$，其中 $\pi_1$ 取一次块。固定输出维数 2、状态维数 4、核、度量、初态范数 $\|Z_1\|=\sqrt2$、读出范数 $\|W_g\|_{\rm HS}=\sqrt2$、标签范数 $\|y_t\|=1$ 和更新规则。$N$ 改变时，只选不同的 $\theta_N$，由它确定 $A_2$、$Z_1=(R_\theta e_1,e_1)$、轨道和物理目标。角域为 $\theta/(2\pi)\notin\mathbb Q$。该族在上述角列上没有共同的正丢番图下界常数，因为 $j=1$ 时 $\|\theta_N/(2\pi)\|_{\mathbb R/\mathbb Z}\to0$。

记 $\phi_t=\phi(Z_t)$、$S_\theta=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$。先预测后揭晓标签，从 $W_0=0$ 用单位增益更新 $W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$，其中 $r_t=y_t-W_{t-1}\phi_t$，$\kappa_t=\|\phi_t\|^2=e^2$。每步只访问当前标签一次。定义 $\nu_t=e^{-1}\phi_t$、$V(\theta)=\|W_g(\theta)\Pi_{S_\theta}\|_{\rm HS}$、$D_N(\theta)=\|W_N-W_g(\theta)\Pi_{S_\theta}\|_{\rm HS}$。令 $d_t=e^{-1}r_t$。A0 的 E05 与 E06 给出
$$
D_N(\theta)^2=V(\theta)^2-L_N(\theta),\qquad
L_N(\theta)=\sum_{t=1}^N\|d_t(\theta)\|^2 .
$$
一步的理由是 $W_g\phi_t=y_t$，故 $W_g-W_t=(W_g-W_{t-1})(I-\nu_t\nu_t^*)$。该正交投影只在 $S_\theta$ 内去掉 $\nu_t$ 方向，平方 HS 减量恰为 $\|(W_g-W_{t-1})\nu_t\|^2=\|d_t\|^2$。从 $W_0=0$ 求和得到上式。

## 无理轨道的可见初能量

$Z_t^\top Z_s=2\cos((t-s)\theta)$。归一化 Gram 项为
$$
g_{st}=\langle\nu_s,\nu_t\rangle=\exp\bigl(2\cos((t-s)\theta)-2\bigr).
$$
将 $\exp(e^{iu})\exp(e^{-iu})$ 的两个绝对收敛级数相乘，按指数 $k\in\mathbb Z$ 合并，得到
$$
\exp(2\cos u-2)=\sum_{k\in\mathbb Z}p_k e^{iku},\qquad
p_k=e^{-2}\sum_{j=0}^\infty\frac{1}{j!(j+|k|)!}.
$$
因此 $p_k>0$、$p_{-k}=p_k$，且取 $u=0$ 得 $\sum_k p_k=1$。特别地，$0<p_1<1/2$。

复化特征空间，取内积对第一变量线性。令 $\ell^2(p)$ 的范数平方为 $\sum_kp_k|f(k)|^2$，置 $b_n(k)=e^{ikn\theta}$（$n\ge0$）。$b_n$ 与 $\nu_{n+1}$ 的 Gram 矩阵相同，故 $\nu_{n+1}\mapsto b_n$ 延拓为 $S_{\theta,\mathbb C}$ 到这些序列的闭张成的等距映射。若 $\theta/(2\pi)$ 无理，对固定 $j$，向量
$$
M^{-1}\sum_{n=0}^{M-1}e^{-ijn\theta}b_n
$$
在 $k=j$ 的坐标为 $1$，其余坐标由有限几何和趋于 $0$。各坐标绝对值至多 $1$，$\sum_k p_k=1$，故收敛也在 $\ell^2(p)$ 中成立。每个单坐标向量都在闭张成中，有限支撑序列稠密，等距映射因而满射。

对 $n=t-1$，记 $u=R_{2\theta}e_1$、$v=R_{2\theta}e_2$。归一化物理标签为
$$
a_{n+1}=e^{-1}y_{n+1}
=e^{-1}(u\cos n\theta+v\sin n\theta)
=\sum_{k=\pm1}v_k e^{-ikn\theta},\qquad v_{\pm1}=\tfrac{e^{-1}}2(u\pm i v).
$$
有 $\|v_1\|^2=\|v_{-1}\|^2=e^{-2}/2$。对每个输出坐标 $\ell$，$\Pi_{S_\theta}W_g^*e_\ell$ 与 $\nu_{n+1}$ 的内积是 $(a_{n+1})_\ell$。在 $\ell^2(p)$ 中，与每个 $b_n$ 有同样内积的向量在 $k=\pm1$ 取值 $(v_k)_\ell/p_k$，其余坐标为零。因 $b_n$ 的闭张成为全空间，这唯一确定了目标行的谱像。等距性及对输出坐标求和给出
$$
V(\theta)^2=\frac{\|v_1\|^2+\|v_{-1}\|^2}{p_1}
=\frac{e^{-2}}{p_1}\qquad\left(\frac{\theta}{2\pi}\notin\mathbb Q\right).
$$
$p_1$ 只由归一化 Gram 轮廓决定，$v_{\pm1}$ 的长度由旋转等距性决定，所以该值与无理角无关。

## 有限递推、零角与严格余量

设 $a_t=e^{-1}y_t$。由 $W_{t-1}=\sum_{s<t}d_s\nu_s^*$，
$$
d_t=a_t-\sum_{s<t}g_{st}d_s.
$$
对每个固定 $t$，$a_t$、$g_{st}$ 关于实角连续，递推从 $d_1=a_1$ 开始，每步用有限和归纳出 $d_t$ 连续。因此固定 $N$ 的 $L_N$ 连续。$\theta=0$ 时所有 $Z_t=(e_1,e_1)$，$g_{st}=1$，$a_t=e^{-1}e_1$，故 $d_1=e^{-1}e_1$，$d_t=0$（$t\ge2$），$L_N(0)=e^{-2}$（$N\ge1$）。此时 $S_0=\operatorname{span}\{\nu_1(0)\}$，$V(0)^2=e^{-2}$，$D_N(0)=0$。无理角时 $S_\theta$ 由上述等距映射可知是无限维，其可见初能量的极限为 $e^{-2}/p_1$。于是对每个固定 $N\ge1$，
$$
\lim_{\theta\to0,\ \theta/(2\pi)\notin\mathbb Q}D_N(\theta)^2
=e^{-2}(p_1^{-1}-1)>e^{-2}.
$$
这里的极限来自无理域的精确恒值与有限损失的连续性。

## 显式选角

对 $N\ge2$，把首步 $d_1=a_1$ 移到右端。以 $s,t\in\{2,\dots,N\}$ 为行列索引，令 $T_{ts}=g_{st}$（$s<t$）、$T_{tt}=1$、$T_{ts}=0$（$s>t$），令 $b_t'=a_t-g_{1t}a_1$。此时 $T(d_2,\dots,d_N)^\top=b'$。归一化 Gram 子矩阵 $H=(g_{st})_{s,t=2}^N$ 半正定且对角为 $1$，故 $T+T^\top=I+H\succeq I$。用欧氏内积对每个输出坐标求和，任意输出向量列 $z$ 满足 $\|z\|^2/2\le\langle z,Tz\rangle\le\|z\|\|Tz\|$，所以
$$
L_N(\theta)-e^{-2}=\sum_{t=2}^N\|d_t\|^2\le4\sum_{t=2}^N\|b'_t\|^2.
$$
令 $\delta_t=(t-1)\theta$，则 $\|y_t-y_1\|=2|\sin(\delta_t/2)|\le|\delta_t|$。另有 $1-g_{1t}\le2(1-\cos\delta_t)\le\delta_t^2$，第一步用 $1-e^{-x}\le x$（$x\ge0$）。当 $(N-1)|\theta|\le1$ 时，$\|b'_t\|\le e^{-1}(|\delta_t|+\delta_t^2)\le2e^{-1}|\delta_t|$，因此
$$
L_N(\theta)-e^{-2}\le16e^{-2}\theta^2\sum_{j=1}^{N-1}j^2\le16e^{-2}N^3\theta^2 .
$$
$N=1$ 时首项损失恒为 $e^{-2}$，此界也成立。所选 $\theta_N/(2\pi)=\sqrt2/(128N^2)$ 无理，且 $\theta_N<1/(8N^2)$，故 $(N-1)\theta_N<1$，末项至多 $e^{-2}/(4N)$。 合并得
$$
D_N(\theta_N)^2>e^{-2}\left(1-\frac1{4N}\right)\ge \tfrac34 e^{-2}
>\tfrac12 e^{-2}=c^2 .
$$
存在同一个 $c$，对每个 $N$ 取上式给出的合法角。这个量词给出无共同算术常数的族上，可见 HS 误差无统一趋零。

## 版本与复核入口

实读项目 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。从包根运行 `python -B scripts/verify_package.py`，268 个冻结文件通过校验。下表记录冻结版本的 SHA-256。任务消息所列注册表哈希漏写了片段 `cdacba` 中的 `ac`，表中实测值与冻结清单的注册表条目一致。

| 文件 | SHA-256 | 本稿用途 |
| --- | --- | --- |
| [PACKAGE_MANIFEST.json](../../PACKAGE_MANIFEST.json) | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` | 冻结输入核验 |
| [plan/04_QUESTION_REGISTER.json](../../plan/04_QUESTION_REGISTER.json) | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` | A2.2 原合同 |
| [tasks/A_L1_L2_ALL_REMAINING.md](../../tasks/A_L1_L2_ALL_REMAINING.md) | `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72` | §2.1、§5.3 的物理对象及验收 |
| [A0_errata.md](../../inputs/round2/results/A_L1_L2/A0_errata.md) | `fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547` | E05、E06 的有限能量恒等式 |
| [A_review.md](../../inputs/audit_round2/A_review.md) | `fe0d7c800684ccb90e60f4962a6807776b0dae9e68b7a87713014359ef0bd4b0` | §§2.1–2.2 对有限接口的复核 |
| [C-L2-RATE.md](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/C_visible_rate/C-L2-RATE.md) | `0bf3c8b04f59271958f6840bf845a805670061202916b462ba3966ad12a2e13d` | §2 的单频 Gram 与谱像约定，本稿重推 |
| [原 A 卡](../../inputs/round2/plan/TASK_A_L1_L2_BOUNDARIES.md) | `bf9956b9507d64a92dc2969aaabaf9f5cab29f734567dcb4db7a060d7e82234a` | 对照原 A2 的频率族量词 |

作者证明内各式已闭合。复核时可独立核对 $e^{-2}/p_1$ 中正负频的两个能量份额，以及 $T+T^\top=I+H$ 给出的有限损失上界。
