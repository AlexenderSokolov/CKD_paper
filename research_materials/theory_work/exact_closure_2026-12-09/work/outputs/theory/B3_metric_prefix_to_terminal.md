# B3.3｜同一真实系统的晚槽差与末槽幂深度

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。本文比较同一固定真实系统中的两个晚槽，允许实际 $G$ 非守恒。由保留真实标签的两个 resolvent 末槽，得相位与新增历史的严格差界。结合已证的加权幂界和实际强迫，在有效多项式小除数域上，证明所有 $0<\beta<2/3$ 的幂深度路径物理收敛。对深度无条件的一致连续性、临界 $\beta=2/3$ 及更深中间区仍待证明。

| 冻结入口或依赖 | 实读版本 |
| --- | --- |
| 工作树 HEAD | `da55a1387b638aecd6501b41c5520513ee90014c` |
| [包清单](../../PACKAGE_MANIFEST.json) | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [B3 主入口](B3.md) | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| [两父题冻结模板](../../templates/CLOSURE_LEDGER.json) | universal `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1`；paths `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` |
| [非保角及前缀均方稿](B3_general_metric_nonconformal.md) | `14e9f62dccdb35e33cbb28622073a833c18ce784b2b10a8bcc1bd4bcf680d44d` |
| [非周期稿](B3_matchedrow_aperiodic.md) | `8d089930a7aee836d114ac5f713009b11334c52c573ec8eece980e220c1c1861` |
| [固定点残差稳定](B3_matchedrow_residual_stability.md) | `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96` |
| [一般度量强迫](B3_matchedrow_general_metric_forcing.md) | `9c500ed74c3003530221df244bd90d98528c7541b91af312d45d18e686750f3f` |
| [prism 联合失谐固定深度](B_PROPAGATION_JOINT_DETUNING_FIXED_DEPTH.md) | `c95481fdfee0e3234846ba49a565a61409fe30b3ce0bd975047ce87845d2e7ca` |

## 1. 物理齐次项的因果 Fock 储存

固定真实系统、实际 $G$、轨道和物理标签 $y_t=Bz_t$，同一槽的所有计算不因延长前缀而改变。令 $\Phi_t=\phi(z_t)$、$\kappa_t=K_G(z_t,z_t)$、$\xi_t=\kappa_t^{-1/2}$、$f_t=\xi_t\Phi_t$。记 $Q_{ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/\kappa_s$、$Z_t=\sum_s Q_{ts}$、$A=D_Z^{-1}Q$、$M=I-A$，加波浪号表示以 $\xi_t$ 作对角相似。由零预测初值的真实两头递推，
$$
r_t^{(L)}=(M^L y)_t+r_t^*-(M^L r^*)_t.
\tag{1}
$$
[固定点残差稳定稿](B3_matchedrow_residual_stability.md)已给
$$
e(S)=\sup_{t\ge S,L\ge0}\|r_t^*-(M^Lr^*)_t\|\longrightarrow0 .
$$
这些量全部为真实物理标签下的残差。

先取一个标量输出，写 $y_t=\langle a,G^{1/2}z_t\rangle$。以 Fock 方向导数特征记 $\Psi_{a,w}$，使 $\langle\Psi_{a,w_s},\Phi_t\rangle=y_t K_G(z_t,z_s)$，其范数在固定紧轨道上一致有界。令 $U^{[s]}=\kappa_s^{-1}\Psi_{a,w_s}$。那么 $Z_t\widetilde y_t=\langle\sum_{s\le t} U^{[s]},f_t\rangle$。这是实际标签乘回实际分母后的精确表达。

令层生成变量 $w$ 位于单位圆，$h=w/(1-w)=-1/2+iv$。在每个固定前缀，令 $g=(I+h\widetilde A)^{-1}\widetilde y$。置 $\mathcal E_t=\sum_{s\le t}U^{[s]}-h\sum_{s<t}g_s f_s$，及 $p_t=h/(Z_t+h)$。真实因果回代给
$$
g_t=\frac{\langle\mathcal E_t,f_t\rangle}{Z_t+h},\qquad
\mathcal E_{t+1}=(I-p_tP_t)\mathcal E_t+U^{[t+1]},\qquad P_t=f_t f_t^* .
\tag{2}
$$
$\mathcal E_1=U^{[1]}$。故物理齐次项的层生成函数为
$$
R_t(w)=[(I-wM)^{-1}y]_t
      =(1+h)\frac{\langle\mathcal E_t,\Phi_t\rangle}{Z_t+h}.
\tag{3}
$$
固定 $t$ 的单位圆 Cauchy 系数合法，因为 $M$ 的有限前缀谱半径小于 1。

从残差稳定稿 §2 的齐次块估计，$I-p_tP_t$ 的任意连续乘积由 $C(t/s)^{3/4}$ 控制，$s$ 为起点、$t$ 为终点，常数不依赖实 $v$。该估计对任意起点成立。到 $s(h)\asymp1+v^2$ 前，先是收缩区，过渡区只积累有界对数长度的 $1+C/t$；之后按固定窗口的平均投影界求乘积。若连续乘积从途中开始，同一划分使过渡段更短。因 $U^{[s]}$ 一致有界，(2) 得 $\|\mathcal E_t\|\le Ct$。当 $S\ge T/2$，也有
$$
\|\mathcal E_T-\mathcal E_S\|\le C\min(T,(T-S)(1+|v|)).
\tag{4}
$$
逐步变化至多 $C+C|p_t|t\le C(1+|v|)$，而两个状态各自 $O(T)$。

## 2. 物理晚槽差与可控制的尺度

令 $\Delta=T-S$、$\delta=d_H(\theta_T,\theta_S)$，其中 $d_H$ 为固定闭包坐标上的平移不变度量。$S\ge T/2$ 时，核和真实 Fock 特征在紧相位集上一致 Lipschitz，故
$$
\|\Phi_T-\Phi_S\|\le C\delta,\qquad |Z_T-Z_S|\le C(T\delta+\Delta).
$$
后式按共有历史上的查询变化和新增 $\Delta$ 项分开。原单位的 (3) 两槽相减，共有状态项的差由
$$
\left|\left\langle\mathcal E_S,\frac{\Phi_T}{Z_T+h}-\frac{\Phi_S}{Z_S+h}\right\rangle\right|
\le C\frac{T(\delta+\Delta/T)}{T+|v|}
$$
控制。时间增量项由 (4) 除以 $T+|v|$ 控制。单位圆测度满足 $|1+h|\,|d\arg w|\asymp dv/(1+|v|)$。为读取第 $L$ 层，先去掉已经知道的第零层，使用 $w^{-L}-1$ 代替 $w^{-L}$。这给额外因子 $C\min(1,L/(1+|v|))$，与实际输入无关。

具体地，令 $\Psi(0)=0$，$\Psi(u)=u(1+\log(1/u))$ 当 $0<u\le1$，$\Psi(u)=1+\log u$ 当 $u\ge1$。则
$$
\boxed{\quad
\|r_T^{(L)}-r_S^{(L)}\|
\le 2e(S)+C(\delta+\Delta/T)\log(2+\min(L,T))
       +C\Psi(L\Delta/T),\qquad L\ge1 .
\quad}
\tag{5}
$$
零层直接用真实标签的相位 Lipschitz 界。证明时间项时，以 $x=1+|v|$ 写相应积分为
$$
\int_1^\infty \frac{\min(1,L/x)\min(T,\Delta x)}{x(T+x)}\,dx .
$$
$\Delta=0$ 项为零。$\Delta\ge1$ 时按 $x=L,T/\Delta,T$ 次序分段。若 $L\Delta/T\le1$，较小两段给 $C L\Delta/T$ 与 $C(L\Delta/T)\log(T/(L\Delta))$，其余段给 $C L\Delta/T$。若 $L\Delta/T\ge1$，中间项至多 $C\log(L\Delta/T)$，其余有界。相位项的同样积分给 $\log(2+\min(L,T))$。最后加回去掉的真实标签差和两槽固定点余项，得到 (5)。

式 (5) 给出已证明的长度尺度 $\Delta=o(T/L)$，及相位尺度 $\delta=o(1/\log(2+\min(L,T)))$。对于整组深度 $0\le L\le L_{\max}$，这两个条件可直接取 $L=L_{\max}$。这些是充分比较尺度，尚无证据表明它们对物理轨迹是最小或必要。特别地，单有 $\Delta/T\to0$ 与 $\delta\to0$ 仍不足以应用本界至所有 $L$。推导没有把任意矩阵输入当作反例。prism 的固定深度失谐极限改变了系统参数，并作用于失谐商输入。式 (5) 始终保留同一真实系统和物理标签。

## 3. 有效小除数域的真实末槽幂路径

设闭包自由维数为 $d_0$，非平凡角色的小除数逆至多 $C(1+|h|)^\sigma$。可任选固定整数 $k>\sigma+d_0/2$。对真实理想层 $h_\ell$，实际标签的半阶 Fock 表示给 $\|h_\ell\|_{L^2}\le C/\sqrt{1+\ell}$。固定条带解析界结合在 $K\asymp\log(2+\ell)$ 处的 Fourier 截断，给
$$
\|h_\ell\|_{H^k(H)}
   \le C\frac{\log^k(2+\ell)}{\sqrt{1+\ell}} .
$$
在低频处直接乘 $K^k$；高频用统一解析尾，选择截断倍数足够大。由同一物理 $(J\mathcal A-AJ)h_\ell$ 的来源 Fourier 几何和，Sobolev 乘子估计和 Cauchy–Schwarz 给
$$
|\widetilde g_\ell(t)|\le B_\ell/t,\qquad
B_\ell=C\log^k(2+\ell)/\sqrt{1+\ell},
$$
其中 $\widetilde g_\ell$ 为实际归一化前缀强迫。绝对和用 $\sum (1+|h|)^{-2(k-\sigma)}<\infty$。这一步不需要强迫的源逆属于整个无权 $\ell^2$。

现在取固定 $0<\eta<1$，使用非周期稿 (3) 的 $w_t\asymp t^{-\eta}$、$\sup_j\|\widetilde M^j\|_w\le C$ 及 $\|\widetilde M^j\widetilde A\|_w\le C(1+j)^{-1/2}$。将真实 $g=\widetilde g_\ell$ 按位置分为 $f=g\mathbf1_{t\le n}$ 和其余。由实际单位 Gram，$\widetilde Q^{-1}$ 在同一权上有界（单调权的前缀组合），所以
$$
f=\widetilde A\widetilde Q^{-1}(Zf),\quad
\|\widetilde Q^{-1}(Zf)\|_w\le C B_\ell n^{(1-\eta)/2},\quad
\|g-f\|_w\le C B_\ell n^{-(1+\eta)/2}.
$$
令 $n=\lfloor\sqrt{1+j}\rfloor$ 并应用幂上界，
$$
\|\widetilde M^j\widetilde g_\ell\|_w
\le C B_\ell(1+j)^{-(1+\eta)/4}.
$$
这是针对实际 $(J\mathcal A-AJ)h_\ell$ 的截断平滑。Duhamel 各层按同一真实轨道顺序，求和得
$$
\|\widetilde M^L\widetilde y-J\widetilde h_L\|_{w,1:T}
\le C(1+L)^{(1-\eta)/4}\log^k(2+L).
\tag{6}
$$
卷积指数 $(1+\eta)/4$ 与 $1/2$ 都小于 1，按 $\ell\le L/2$ 和剩余部分分别估计即可。式中 $J\widetilde h_L$ 表示实际归一化理想层采样。由 $\xi_t^{\pm1}$ 有界，(6) 在原物理单位给同阶估计。

设某个联合子序列的真实末槽残差大于固定 $\varepsilon>0$。取 $m=\lfloor c_\varepsilon T/L\rfloor$、$\delta_\varepsilon=c_\varepsilon/\log(2+L)$，$c_\varepsilon>0$ 固定足够小。对 $S\in[T-m,T]$ 且 $d_H(\theta_S,\theta_T)\le\delta_\varepsilon$，(5) 给真实残差至少 $\varepsilon/2$，当 $L,T\to\infty$ 时 $e(S)$ 可吸收。理想层一致趋零，固定点传播也一致趋零，故 (6) 的 Duhamel 差在这些槽至少为 $\varepsilon/4$（取更小常数也可）。

有效小除数给这个晚窗口中至少 $C_\varepsilon m\delta_\varepsilon^{d_0}$ 个近相位槽，只要 $m\delta_\varepsilon^{d_0+\sigma}\to\infty$。证明是在以 $\theta_T$ 为中心的相位球放一个 $0\le\psi\le1$ 的光滑 bump，支撑于正确的有限分量，积分 $\asymp\delta_\varepsilon^{d_0}$。Fourier 几何和给长度 $m$ 平均误差 $C m^{-1}\delta_\varepsilon^{-\sigma}$；这个界与起点无关，因为平移只改变角色相位。由逐槽 $w_t\asymp T^{-\eta}$ 和 (6)，能有这么大误差的末段槽数最多
$$
C_\varepsilon T^\eta (1+L)^{(1-\eta)/2}\log^{2k}(2+L).
$$
两者矛盾，只要
$$
T^\eta (1+L)^{(3-\eta)/2}\log^{2k+d_0}(2+L)=o(T),
\qquad (T/L)\log^{-(\sigma+d_0)}(2+L)\to\infty.
\tag{7}
$$
特别是任一固定 $0<\beta<2/3$、$L\to\infty$ 且 $L=O(T^\beta)$，可先固定充分小的 $\eta$ 满足 $\eta+\beta(3-\eta)/2<1$，然后 (7) 成立。于是任意实际 $G$（含真实固定非保角模型）在有效多项式小除数域中，末槽物理收敛涵盖此区间和所有对数深度。当前证明尚未到达临界 $\beta=2/3$。源固定点和真实 $T-1$ 门槛在源协议下独立成立；此处没有用 source 来替换 matched row。


### 接近 $T^{2/3}$ 的对数修正路径

有效多项式小除数还允许把权指数选到临界附近。沿[prism 临界尾权稿](B_PROPAGATION_CRITICAL_TAIL.md)的两个有界偏差及其分部求和，取
$
\omega_t=(t-c)^{-1-\eta},\qquad w_t=Z_t\omega_t,\qquad 0<\eta\le1/2 .
$
固定 $c$ 和尾起点 $m_0\ge2c$，两者均可独立于 $\eta$ 选择。记 $h_t=\sum_{s=m_0}^t f_s u_s$，$D=\sum_t\omega_t|\Delta h_t|^2$。其临界稿式 (2) 的证明逐项给
$
\|\widetilde A_+u\|_w^2
 \le\tfrac12D+\sum_t(\omega_t/t)\|h_t\|^2+C\sum_t(\omega_t/t^2)\|h_t\|^2
$
且 $C$ 对 $0\le\eta\le1/2$ 有界。这里 $\omega_t/t$ 的相邻差为 $O(\omega_t/t^2)$，Young 不等式给交叉项同一量，实际分母偏差仍为 $|Z_t-t d_G(\theta_t)|\le J_q$。设 $r=(t-c)/(t-c+1)$。由
$
1-r^{1+\eta}-1/t=(1-r)-1/t+r(1-r^\eta)
               \ge(c-1)/t^2+c_0\eta/t
$
得临界抵消之外还剩 $\eta$ 倍的原 Hardy 能量。取 $c$ 足够大吸收 $C$，得到尾块 $\|I-\widetilde A_+\|_w\le1$ 及
$
\|(I-\widetilde A_+)u\|_w^2
+c_1\eta\|\widetilde A_+u\|_w^2\le\|u\|_w^2 .
$
如非周期稿 §2，把交换后的 $\|\widetilde A_+(I-\widetilde A_+)^j u\|_w$ 的平方和与其非增性结合，再处理固定有限首块，可得全前缀幂一致有界及 $\|\widetilde M^j\widetilde A\|_w\le C\eta^{-1/2}(1+j)^{-1/2}$，其余比较常数对 $\eta$ 一致。此处的有界前缀偏差是有效小除数带来的，故不用于强 Liouville。

在 (6) 前的早晚强迫截断取 $n=\max(1,\lfloor\sqrt{\eta(1+j)}\rfloor)$；若 $\eta(1+j)<1$，用原幂界。得到
$
\|\widetilde M^j\widetilde g_\ell\|_w
 \le C B_\ell \eta^{-(1+\eta)/4}(1+j)^{-(1+\eta)/4}.
$
在前缀 $T$ 取 $\eta=1/\log(2+T)$（有限小 $T$ 可调整）。这个权在 $1:T$ 与无权 $\ell^2$ 的比较常数统一。卷积后，坏槽数至多 $C_\varepsilon (1+L)^{1/2}\log^{2k}(2+L)\sqrt{\log(2+T)}$。因此，只要 $L\to\infty$ 且
$
(1+L)^{3/2}\log^{2k+d_0}(2+L)\sqrt{\log(2+T)}=o(T),
\tag{7a}
$
晚窗口的近相位槽数仍超过这个上界。式 (7a) 还覆盖 $L=O(T^{2/3}/(\log T)^b)$，只需 $b>(4k+2d_0+1)/3$。未由 (7a) 判定的是固定 $c>0$ 的 $L=\lfloor cT^{2/3}\rfloor$。

## 4. 全深度一致连续性的确切剩余条件

对同一固定系统，下面的晚槽一致连续性与 matched row 的任意联合路径末槽结论等价（使用已证的前缀均方）。
$$
\lim_{\epsilon\downarrow0}\limsup_{T\to\infty}
\sup_{\substack{T(1-\epsilon)\le S\le T\\d_H(\theta_T,\theta_S)\le\epsilon}}
\ \sup_{L\ge0}\|r_T^{(L)}-r_S^{(L)}\|=0.
\tag{8}
$$
正向用任一固定小 $\epsilon>0$。均匀遍历给这个相位球和相对长度窗口在末段中占正比例，与 $T$ 无关。如果存在无界物理违例，(8) 会令同一 $L$ 下该窗口内所有这些槽保留正误差，违反[非保角稿式 (5)](B3_general_metric_nonconformal.md)的加权均方。反向用联合结论的尾量词，对所有充分大的 $L,S,T$ 先统一减小残差。余下有限 $L$ 用真实物理固定层的闭包极限与连续性。因而 (8) 本身确实牵涉父题全宽，不能只从有限层复算推出。

式 (3) 还能定位 (8) 的未控层频率。对 $h=-1/2+iv$ 位于任意固定紧区间，设 $S_H=\int P_\theta/d_G(\theta)\,dm_H$，$\bar U=\int U(\theta)\,dm_H$。则
$$
\mathcal E_t(h)/t\ \longrightarrow\ (I+h S_H)^{-1}\bar U
\tag{9}
$$
在该区间一致。证明将右侧记为 $V_h$，从 (2) 减去 $tV_h$。强迫是
$U^{[t+1]}-V_h-(h/d_G(\theta_t))P_tV_h+o(1)$。
前几项的 Haar 均值为零。其前缀和为 $o(t)$，对紧参数 $h$ 一致，因为是一族范数紧的连续相位函数。以齐次乘积分部求和，其相邻差多一个 $O(1/s)$，乘积范数至多 $C(t/s)^{3/4}$。于是总和为 $o(t)$。这也处理了最后的 $o(1)$ 强迫。由 (3)(9)，固定层频率窗内的响应按终点相位连续，因此两近槽的该窗贡献对所有 $L$ 一致小。另一端 $|v|\ge B T$ 的绝对积分至多 $C/B$，由 $\|\mathcal E_t\|\le Ct$ 和单位圆测度直接得到。

所以若 (8) 失败，与真实标签相关的差必须来自扩张的中高层频率窗。式 (5) 的相位项仅有对数累积；在这条证明里，新增历史缺口明确进入
$$
\int \big(w(v)^{-L}-1\big)\,(1+h)
  \frac{\langle\mathcal E_T(h)-\mathcal E_S(h),\Phi_T\rangle}{Z_T+h}
  \,d\arg w .
\tag{10}
$$
严格闭合还需要沿同一轨道的实际带符号时间差估计，或一个固定系统的真末槽违例。当前未证实亦未反驳 (8)，没有用自由输入或跨系统失谐放大代替这个缺口。

## 5. 复算

在共享包根运行 `python -B scripts/verify_package.py`，核验 268 项通过。下面复算使用与非保角稿相同的实际双频交叉度量及真实标签。保留实际 Fock 评价坐标，独立比较四个复层 resolvent 和 72 个真实层系数。有限网格只是诊断核对，(5) 和 (7) 由上述解析证明给出。新稿待独立复核。

```powershell
@'
import numpy as np

# Fixed genuinely nonconformal two-frequency physical system.
omega=2*np.pi*np.array([np.sqrt(2)-1,np.sqrt(3)-1])
T=32
theta=np.arange(T)[:,None]*omega
v=np.column_stack([np.cos(theta[:,0]),np.sin(theta[:,0]),
                   np.cos(theta[:,1]),np.sin(theta[:,1])])
C=np.diag([.35+.19,.35-.19])
G=np.block([[np.eye(2),C],[C,np.eye(2)]])
K=np.exp(v@G@v.T)
Qfull=K/np.diag(K)[None,:]
Q=np.tril(Qfull)
Z=Q.sum(axis=1)
A=Q/Z[:,None]
M=np.eye(T)-A
y=np.cos(theta+omega)
r_star=np.linalg.solve(Q,y)

# Drive the Fock ramp in the actual evaluation coordinates.
N=4096
w=np.exp(2j*np.pi*(np.arange(N)+.5)/N)
h=w/(1-w)
E=Qfull[None,:,0,None]*y[None,:,:]+np.zeros((N,1,1),complex)
R=np.empty((N,T,2),complex)
for t in range(T):
    p=h/(Z[t]+h)
    R[:,t,:]=E[:,t,:]*((1+h)/(Z[t]+h))[:,None]
    if t+1<T:
        E=E-p[:,None,None]*E[:,t,None,:]*Qfull[None,:,t,None]
        E+=Qfull[None,:,t+1,None]*y[None,:,:]
for idx in (9,503,1911,3702):
    direct=np.linalg.solve(np.eye(T)-w[idx]*M,y)
    assert np.max(np.abs(R[idx]-direct))<5e-10
coefs=np.fft.fft(R,axis=0)/N
x=y.copy()
r=y.copy()
pstar=r_star.copy()
for L in range(72):
    coeff=coefs[L]*np.exp(-1j*np.pi*L/N)
    assert np.max(np.abs(coeff-x))<8e-10
    assert np.max(np.abs(r-(r_star+x-pstar)))<2e-14
    x=M@x
    pstar=M@pstar
    r=M@r+y/Z[:,None]
print("PASS: 4 complex resolvents and 72 actual physical-layer coefficient checks")
'@ | python -B -
```
