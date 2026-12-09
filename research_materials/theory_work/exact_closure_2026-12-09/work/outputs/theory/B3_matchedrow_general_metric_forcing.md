# B3.3｜一般实际度量的非周期强迫

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。本文只研究已送审残差稳定稿的式 (6)。对固定一般实际 $G$ 和有效的小除数条件，得到真实 matched row 的全层强迫界，覆盖全部对数深度及一段超对数深度。直接的层 resolvent 另给任意联合路径的充分条件。一般非周期路径的全称判定仍开放。

| 原题或输入 | 版本 |
| --- | --- |
| 实读工作树 HEAD | `da55a1387b638aecd6501b41c5520513ee90014c` |
| [包清单](../../PACKAGE_MANIFEST.json) SHA-256 | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [注册表](../../plan/04_QUESTION_REGISTER.json) SHA-256 | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| [冻结模板](../../templates/CLOSURE_LEDGER.json)中的 B3.3-universal 原题 | `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1` |
| 同一模板中的 B3.3-paths 原题 | `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` |
| [已送审残差稳定稿](B3_matchedrow_residual_stability.md) SHA-256 | `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96` |
| [非周期稿](B3_matchedrow_aperiodic.md) SHA-256 | `8d089930a7aee836d114ac5f713009b11334c52c573ec8eece980e220c1c1861` |
| [一般实际度量 B2.3](B_METRIC_ORBIT.md) SHA-256 | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| [prism 的第一层预像实例](../checks/B_BP3_first_forcing_preimage.md) SHA-256 | `af71cdcbee00e1dfc7d452329b642eb49d29ba294f0d30d9f77e8c537ecd938a` |

两题的冻结直接依赖是 R0.1 和 R0.2，协议见[任务卡 §2、§7.3](../../tasks/B_DEPTH_ALL_REMAINING.md)。本文的量化多层证明与 prism 的单层实例分别推导。

## 1. 真实行差的相位与源逆表示

固定实际 $G\succ0$，记 $w(\theta)=G^{1/2}z(\theta)$、$\Phi_\theta=\phi(z(\theta))$、$\xi_\theta=\|\Phi_\theta\|^{-1}$、$f_\theta=\xi_\theta\Phi_\theta$。轨道闭包 $H$ 书成环面和有限循环群的乘积，平移步为 $\alpha$。把初相位并入 $z(\theta)$，取 $\theta_t=(t-1)\alpha$。$H$ 上的角色 $\chi_h$ 已按关系格合并，$\lambda_h=\chi_h(\alpha)$，非平凡 $h$ 有 $\lambda_h\ne1$。$|h|$ 是自由角色的整系数 $\ell^1$ 长度加上一个有界的有限群指标。这个坐标来自原相位群的商对偶，故任何有限角色都是有限个实际旋转相位及负一相位的整幂乘积。

用物理坐标定义
$$
q_G(\theta,\varphi)=\xi_\varphi^2\langle\Phi_\varphi,\Phi_\theta\rangle,\quad
d(\theta)=\int_H q_G(\theta,\varphi)\,dm(\varphi),\quad
\mathcal A H_1(\theta)=d(\theta)^{-1}\int_H q_G(\theta,\varphi)H_1(\varphi)\,dm(\varphi).
$$
此处 $m$ 为 Haar 概率测度。令 $J$ 为沿固定轨道采样。$Q_{ts}=\mathbf1_{s\le t}q_G(\theta_t,\theta_s)$，$Z_t=\sum_{s\le t}Q_{ts}$，$A=D_Z^{-1}Q$，$M=I-A$。标签头只用 $s<t$，预测头含对角。$h_\ell=(I-\mathcal A)^\ell y$，$a_\ell=\mathcal A h_\ell$，初始 $y(\theta)=Bz(\theta)$。令 $g_\ell=Ja_\ell-AJh_\ell$，则
$$
Z_tg_\ell(t)=\sum_{s\le t}\mathcal F_\ell(\theta_t,\theta_s),\qquad
\mathcal F_\ell(\theta,\varphi)=q_G(\theta,\varphi)\big(a_\ell(\theta)-h_\ell(\varphi)\big).
\tag{1}
$$
$\mathcal F_\ell$ 在来源变量的 Haar 均值为零。它的第 $h$ 个来源 Fourier 系数可写作
$$
c_{\ell,h}(\theta)=a_\ell(\theta)\langle V_h,\Phi_\theta\rangle
 -\langle V_{\ell,h},\Phi_\theta\rangle,
\qquad
(V_h,V_{\ell,h})=\int_H \overline{\chi_h(\varphi)}\,\xi_\varphi^2
       (1,h_\ell(\varphi))\Phi_\varphi\,dm(\varphi).
\tag{2}
$$
复化的 Fock 内积取第一变量线性，解析延拓按实坐标双线性进行。因果和的严格有限角色版本是
$$
b_\ell(\theta_t)=Z_tg_\ell(t)
 =\sum_{h\ne0}c_{\ell,h}(\theta_t)\,
      \frac{1-\lambda_h\chi_h(\theta_t)}{1-\lambda_h}.
\tag{3}
$$
对有限角色盒可逐项核查。盒外无需先除小除数，在槽 $t$ 用 $\min(t,2/|1-\lambda_h|)$ 控制几何和。真实标签的正负频率、本时刻行分母和同一组 $h_\ell$ 都保留在 (1)–(3) 中。

为连接层传播，记 $\Xi=\operatorname{diag}(\xi_t)$，$\widetilde Q=\Xi Q\Xi^{-1}$，$\widetilde A=D_Z^{-1}\widetilde Q$，$\widetilde M=I-\widetilde A$，$\widetilde g_\ell=\Xi g_\ell$。令 $\zeta_\ell=\widetilde Q^{-1}\Xi b_\ell$。逐槽因果源逆为
$$
\zeta_{\ell,t}=\xi_t b_\ell(\theta_t)-\langle W_{\ell,t-1},f_t\rangle,\quad
W_{\ell,t}=W_{\ell,t-1}+\zeta_{\ell,t}f_t,\quad W_{\ell,0}=0.
\tag{4}
$$
这等价于 $\widetilde g_\ell=\widetilde A\zeta_\ell$。这里的 $b_\ell$ 是强迫本身的预像输入。若将其近似为同一真实 Fock 空间的固定读出，(4) 的误差比较可用源能量恒等式。实际 matched row 的计算始终使用原物理标签 $y$。

## 2. 有效算术下的全层截断与增长路径

假设该固定系统的非平凡角色满足
$$
|1-\lambda_h|\ge c(1+|h|)^{-\sigma}\quad(c>0,\ \sigma<\infty).
\tag{5}
$$
下证也适用于每个 $\varepsilon>0$ 都有 $\sum_{h\ne0}e^{-\varepsilon|h|}/|1-\lambda_h|<\infty$ 的条件。对于固定代数单位圆旋转数，先取固定辐角，取关于这些对数及 $\log(-1)$ 的线性形式，把辐角和归到 $[-\pi,\pi]$。系数长度 $O(1+|h|)$，非平凡角色给非零形式。Baker–Wüstholz 的线性对数下界给 (5)。这适用于 prism 的 $(3+4i)/5$，因若它是单位根，则其与共轭的和 $6/5$ 应为代数整数。有效常数通过 [Baker–Wüstholz 定理](https://doi.org/10.1515/crll.1993.442.19) 取得。

B2.3 的同一个物理理想层 $h_\ell$ 在固定复条带上统一有界，并满足 $\|h_\ell\|_{L^2(m)}\le C(1+\ell)^{-1/2}$。在较窄条带上有 $\|h_\ell\|_{\infty,\mathrm{strip}}\le C(1+\ell)^{-\tau}$，其中可任选固定 $0<\tau<1/2$，条带宽依 $\tau$ 选择。具体地，每个 Fourier 系数同时受 $C(1+\ell)^{-1/2}$ 与 $Ce^{-s|h|}$ 控制。对两个界作几何插值，再在较窄条带逐项求和。该操作在 $H$ 的环面及有限分量坐标中进行。$a_\ell$ 的同类界由积分核和 $d$ 的条带下界得到。式 (2) 同时保有来源变量的指数 Fourier 尾和查询条带界。代入 (3)，缩窄查询条带以吸收 $\chi_h(\theta)$ 的延拓增长，再用 (5)，故 $b_\ell$ 在同一条带具有 $C(1+\ell)^{-\tau}$ 的全层统一界。所有层共享同一个 $\mathcal A$ 与真实初值。

用长度不超过 $K$ 的角色截断 $b_\ell$ 得 $p_{\ell,K}$，误差至多 $C(1+\ell)^{-\tau}e^{-sK}$，$s>0$ 可以略小于条带宽。该截断在轨道上是实际白化状态 $w$ 的复多项式，次数 $O(K+1)$。理由是每个原旋转相位的 $\cos$、$\sin$ 和每个负一相位的符号可从实际 $w$ 作固定仿射线性读出。选定 $H$ 角色生成元在原相位群的有限个代表，任一长度 $K$ 的角色只需 $O(K+1)$ 次乘法。多项式系数绝对和至多 $C(1+\ell)^{-\tau}C_0^{K+1}$，因为每个乘子只有固定有限个系数，且角色个数多项式增长。把各齐次系数乘回 $\sqrt{n!}$，得到实际 Fock 读出 $U_{\ell,K}$，满足
$$
\|U_{\ell,K}\|\le C(1+\ell)^{-\tau}e^{C_1(K+1)\log(K+2)}.
$$
对 $\xi p_{\ell,K}$ 的源逆，由能量恒等式在无权 $\ell^2$ 上控制为 $\|U_{\ell,K}\|$。剩余时序用因果 $\widetilde Q^{-1}$ 的 $\ell^2$ 前缀范数至多 2。这来自 $\widetilde Q+\widetilde Q^*=\operatorname{Gram}(f)+I$。用单调权 $t^{-\delta}$ 的前缀正组合，及 $w_t=Z_t t^{-1-\delta}\asymp t^{-\delta}$（固定 $0<\delta<1$），得到
$$
T^{-(1-\delta)/2}\|\zeta_{\ell,1:T}\|_w
\le C(1+\ell)^{-\tau}
\left[T^{-(1-\delta)/2}e^{C_1(K+1)\log(K+2)}+e^{-sK}\right].
\tag{6}
$$
这是 prism 第一层范数的全层量化版本。选 $K$ 为 $\log T/\log\log T$ 的足够小固定倍数并向下取整。由非周期稿 (4) 的一重值域末槽平滑，存在固定 $a>0$ 使任意 $j,\ell\ge0$ 满足
$$
\|(\widetilde M^j\widetilde g_\ell)_T\|
 \le C(1+\ell)^{-\tau}\exp\!\left(-a\frac{\log T}{\log\log T}\right)
\qquad(T\text{ 足够大}).
$$
Duhamel 合成真实地沿同一模型逐层计算，因此在三角上界下
$$
\left\|\sum_{\ell=0}^{L-1}(\widetilde M^{L-1-\ell}\widetilde g_\ell)_T\right\|
 \le C(1+L)^{1-\tau}\exp\!\left(-a\frac{\log T}{\log\log T}\right).
\tag{7}
$$
故在 (5) 下，所有 $L=\max(1,\lfloor c\log T\rfloor)$（任意固定 $c>0$）以及满足 $\log(1+L)\le b\log T/\log\log T$ 且 $b<a/(1-\tau)$ 的深度均使式 (6) 的合成强迫趋零。若 $L(T)\to\infty$，结合理想层点值衰减及前稿的真实 $r^*$ 项，即得物理收敛。该界不覆盖固定正幂的深度路径。BP.3 的足够大深度仍给独立的长尾。

## 3. 跳过逐层求和的 resolvent 接口

令 $w$ 为层生成变量，$p=w/(1-w)$（与前节相位多项式无关），$F_p=(I+p\mathcal A)^{-1}y$。按 (1)–(3) 以 $F_p$ 替代 $h_\ell$，所得复强迫分母乘回后记为 $b_p$，即 $g_p=J\mathcal A F_p-AJF_p$ 和 $b_p(\theta_t)=Z_tg_p(t)$。定义
$$
B(v)=\sup_{\theta\in H}|b_{-1/2+iv}(\theta)|.
$$
在物理标签下，理想初始属于 $\mathcal A^{1/2}$ 的值域。因此对 $\operatorname{Re}p\ge-1/2$，$\|F_p\|_{L^2(m)}\le C(1+|p|)^{-1/2}$。理由是 $|1+p\lambda|\ge c(1+|p|\lambda)$ 对 $0\le\lambda\le1$ 一致成立，且 $F_p$ 在 B2.3 的 Fock 表示中有同一全宽条带上界。和 §2 一样作窄条带插值，得 $B(v)\le C_s(1+|v|)^{-s}$ 对每个 $s<1/2$。 
   
令 $N=I-\mathcal A$。resolvent 恒等式逐系数保留同一层初值
$$
(I-wM)^{-1}Jy-J(I-wN)^{-1}y
=p(1+p)(I+pA)^{-1}g_p .
\tag{8}
$$
对右侧归一化。设 $U_t$ 为 $(I+p\widetilde A)^{-1}\Xi g_p$ 的第 $t$ 槽，$d_t(p)=p/(Z_t+p)$，则
$$
U_t=\frac{\xi_t b_p(\theta_t)-\langle H_{t-1},f_t\rangle}{Z_t+p},\quad
H_t=(I-d_t(p)P_t)H_{t-1}+d_t(p) f_t\,\xi_t b_p(\theta_t),\quad H_0=0 .
\tag{9}
$$
这是复层频率上的真实因果源逆。取 $w=e^{i\vartheta}$、$p=-1/2+iv$，有 $|p(1+p)|\,|d\vartheta|=dv$，故合成强迫的每个层系数最多为常数乘
$$
\int_{\mathbb R}\frac{B(v)+\|H_{T-1}\|}{\sqrt{(Z_T-1/2)^2+v^2}}\,dv .
\tag{10}
$$
对固定 $T$，式 (8) 的有限前缀 resolvent 在闭盘解析。理想采样项在 $w=1$ 邻域由上述窄条带衰减至多增长 $O(|1-w|^{-1+s})$，其中 $s>0$。圆盘内同一界给可积支配，故由径向极限取边界 Fourier 系数合法。

**低层频率。** 取 $K_0$ 固定且充分大。在 $|v|\le K_0\sqrt T$，残差稳定稿 §2 的齐次乘积论证给从尺度 $s(v)\asymp 1+v^2$ 往后的乘积范数至多 $C(\max(t,s(v))/\max(a,s(v)))^{3/4}$，其中 $a$ 是乘积起点。$Z_t\le |p|^2/2$ 的首段有收缩耗散。沿 $f_t$ 方向把 (9) 配平方，能量增量至多
$$
\frac{|d_t(p)|^2}{1-|1-d_t(p)|^2}\,|\xi_t b_p|^2
=\frac{|p|^2}{|p|^2-Z_t}|\xi_t b_p|^2.
$$
故首段 $O(1+v^2)$ 个槽的范数至多 $C(1+|v|)B(v)$。在首段末到 $s(v)$ 之间，对于 $|v|$ 足够大，有 $|d_t(p)|\le C/(1+|v|)$ 且乘积范数有界，逐项累加仍给同阶。$v$ 有界时这段长有统一上界。对 $t>s(v)$，$|d_t(p)|\le C(1+|v|)/t$，乘积上界和 $\sum_{t>s(v)}t^{-1-3/4}\le C s(v)^{-3/4}$ 得
$$
\|H_{T-1}\|\le C(1+|v|)B(v)
  \max\left(1,\left(\frac{T}{1+v^2}\right)^{3/4}\right).
$$
将任意固定 $s\in(0,1/2)$ 的 $B(v)$ 衰减代入 (10)，此段为 $O(T^{-s/2})$。

**高层频率。** 当 $|v|\ge K_0\sqrt T$，每个 $Z_t\le |p|^2/2$，同一配平方给 $\|H_{T-1}\|\le C\sqrt T B(v)$。用 Cauchy–Schwarz 和 $\int_{\mathbb R}T/(cT^2+v^2)\,dv=O(1)$，高频积分不超过
$$
C\left(\int_{|v|\ge K_0\sqrt T} B(v)^2\,dv\right)^{1/2}.
\tag{11}
$$
从而若真实共轭强迫族 $B$ 在层频率上平方可积，父题的该系统任意联合路径即闭合，且整个 Duhamel 和对 $L$ 一致趋零。一个更强而易核查的充分条件是物理 $y\in\operatorname{ran}\mathcal A^{1/2+\nu}$ 对某 $\nu>0$（可取 $\nu<1/2$）。此时 $F_p$ 的实相位 $L^2$ 衰减改善到 $(1+|p|)^{-1/2-\nu}$，仍可在条带插值后取 $s>1/2$，(11) 成立。冻结一般 $G$ 基线只给 $y\in\operatorname{ran}\mathcal A^{1/2}$。有效小除数已消掉几何和的有界性障碍，物理初值的高层频率可积性仍缺证明。式 (11) 是充分估计，也允许证明带符号高频积分而避开它。

## 4. 固定非守恒 Liouville 的方法边界

取 $a_1=4$，$q_j=3^{a_j}$，$a_{j+1}=q_j^2$，固定 $\alpha=1/9+\sum_{j\ge1}3^{-a_j}$，$\omega=2\pi\alpha$。令 $x_t=\cos((t-1)\omega)$，其真实 AR(2) 为 $x_{t+1}=2\cos\omega\,x_t-x_{t-1}$，$x_0=\cos\omega,x_1=1$。写
$$
C_z=\begin{pmatrix}1&0\\ \cos\omega&\sin\omega\end{pmatrix},\qquad
G=C_z^{-\top}\operatorname{diag}(1,2)C_z^{-1}.
$$
实际白化相位可正交重排为 $(\cos\varphi,\sqrt 2\sin\varphi)$，真实标签为 $y(\varphi)=\cos(\varphi+\omega)$，实际度量非守恒。轨道在整圆稠密，$q_j$ 为奇数且 $|1-e^{iq_j\omega}|\le C q_j3^{-a_{j+1}}$。

取查询相位 0。$q_G(0,\varphi)=e^{-3/2}\exp(\cos\varphi+\tfrac12\cos 2\varphi)$ 为偶函数。设其 Fourier 系数为 $k_h$。第一层 $\mathcal F_0(0,\varphi)$ 的奇部来自实际 $-\cos(\varphi+\omega)$，故
$$
|\operatorname{Im}c_{0,2j+1}(0)|=\tfrac12|\sin\omega|\,(k_{2j}-k_{2j+2}).
$$
$e^{3/2}k_{2j}$ 是序列 $(I_{2|l|}(1))_l$ 与 $(I_{|l|}(1/2))_l$ 的 convolution。将第一个序列分解成对称区间指示函数的正组合，区间 $[-r,r]$ 对相邻差的贡献是 $I_{|j-r|}(1/2)-I_{j+r+1}(1/2)\ge0$。取其中 $r=0$ 的项，得
$$
k_{2j}-k_{2j+2}\ge e^{-3/2}(I_0(1)-I_2(1))(I_j(1/2)-I_{j+1}(1/2)).
$$
单调性及正下界可直接用 Bessel 幂级数验证，因为 $I_{j+1}(x)\le x I_j(x)/(2(j+1))$，而 $I_j(1/2)\ge(1/4)^j/j!$。所以沿 $h=q_j$，$|c_{0,h}(0)|$ 至少为 $\exp[-O(q_j\log q_j)]$。相应小除数远小于该系数，故 $|c_{0,q_j}(0)/(1-e^{iq_j\omega})|\to\infty$。若查询相位 0 有连续来源共轭势，其 Fourier 系数必须恰为这些比值，矛盾。

这是同一个真实非守恒系统上的第一层共轭势障碍。完整尾项还包含沿同一轨道的查询变化、有限几何和、源逆及各层合成，所以该见证尚未给出物理末槽的无界违例。下一步可直接用实际 $t$ 封顶的几何和控制 (9) 的高层频率，保留最接近共振的有限角色及其与理想谱 $(I+p\mathcal A)^{-1}y$ 的相位关系。

## 5. 路径与复算

实际 $G$ 下，有效小除数域内的 B3.3-paths 对数路径全部通过 (7)，其中 $c>0$ 可任取。固定 $L$ 的实际理想相位 $\limsup$、固定 $T$ 的固定点和较大 $L$ 全尾沿用已送审稿。任意正幂路径的一般中间区和全联合路径仍开放。有额外源条件时，(11) 同时覆盖冻结的所有正幂与临界等号。所述 Liouville 方法障碍不改变已有守恒域的全路径正结论。

在共享包根运行 `python -B scripts/verify_package.py`，实读冻结包 268 项通过。下列独立检查使用 prism 的同一 $(6/5)x_t-x_{t-1}$ 真实非圆轨道。它对比直接行差、Fourier 几何和及源逆相似关系，并复算三个复层参数下的 (8)。通过 4 个实层与 3 个复 forcing 检查。256 点 Fourier 网格及舍入误差只用于这项数值代数诊断，全范围估计由上面的解析推导给出。

```powershell
@'
import numpy as np

omega = np.arccos(0.6)
alpha = omega / (2*np.pi)
G = np.diag([2.0, 1.0])
n, T = 256, 48
grid = 2*np.pi*np.arange(n)/n
query = omega*np.arange(T)
def z(theta):
    return np.stack([np.cos(theta)+0.75*np.sin(theta), 1.25*np.sin(theta)], axis=1)
def qtheta(theta, phi):
    x, v = z(theta), z(phi)
    energy = np.einsum("ij,ij->i", v@G, v)
    return np.exp(x@G@v.T-energy)
def label(theta):
    x = z(theta)
    return 1.2*x[:,0]-x[:,1]

grid_q = qtheta(grid, grid)
A_H = grid_q/grid_q.sum(axis=1,keepdims=True)
cross = qtheta(query, grid)
A_P = cross/cross.sum(axis=1,keepdims=True)
Q = np.tril(qtheta(query, query))
Z = Q.sum(axis=1)
A = Q/Z[:, None]
M = np.eye(T)-A
def checked_forcing(grid_v, query_v):
    a = A_P@grid_v
    b = Z*a-Q@query_v
    centered = cross*(a[:,None]-grid_v[None,:])
    fc = np.fft.fft(centered,axis=1)/n
    k = np.arange(-24,25)
    k = k[k!=0]
    lam = np.exp(1j*omega*k)
    geom = (1-np.exp(1j*(query[:,None]+omega)*k))/(1-lam)
    reconstructed = np.sum(fc[:,k % n]*geom,axis=1)
    assert np.max(np.abs(reconstructed-b)) < 2e-9
    xi = np.exp(-0.5*np.einsum("ij,ij->i",z(query)@G,z(query)))
    Qhat = xi[:,None]*Q/xi[None,:]
    assert np.linalg.norm(np.linalg.solve(Qhat,xi*b)-xi*np.linalg.solve(Q,b),np.inf) < 1e-11
    return b/Z

grid_v, query_v = label(grid), label(query)
for ell in range(4):
    checked_forcing(grid_v,query_v)
    query_v = query_v-A_P@grid_v
    grid_v = grid_v-A_H@grid_v

for w in (-1+0j, 0.6+0.8j, 0.8+0.6j):
    h = w/(1-w)
    fv = np.linalg.solve(np.eye(n)+h*A_H,label(grid))
    f_query = label(query)-h*(A_P@fv)
    g = checked_forcing(fv,f_query)
    R_diff = np.linalg.solve(np.eye(T)-w*M,label(query))-(1+h)*f_query
    R_rhs = h*(1+h)*np.linalg.solve(np.eye(T)+h*A,g)
    assert np.linalg.norm(R_diff-R_rhs,np.inf) < 2e-10

print("PASS: 4 real-layer forcing checks, 3 complex forcing/resolvent checks")
'@ | python -B -
```
