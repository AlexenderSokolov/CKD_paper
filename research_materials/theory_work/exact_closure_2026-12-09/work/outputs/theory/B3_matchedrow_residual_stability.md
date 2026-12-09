# B3.3｜真实固定点残差的全深度末槽稳定性

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。本稿证明整个冻结紧致有限频域中，真实源残差经 matched row 层传播后的末槽对深度一致趋零。结合 Duhamel 的商群谱估计，实际 $G$ 在活动轨道上守恒的所有固定紧致有限频系统均物理恢复，含固定 Liouville、多频与共振。一般实际 $G$ 的非周期有限前缀 Duhamel 仍待控制。

## 1. 冻结合同与物理递推

| 项目 | 版本 |
| --- | --- |
| 实读工作树 HEAD | `da55a1387b638aecd6501b41c5520513ee90014c` |
| [包清单](../../PACKAGE_MANIFEST.json) SHA-256 | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [注册表](../../plan/04_QUESTION_REGISTER.json) SHA-256 | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| [任务卡 §2、§7.3](../../tasks/B_DEPTH_ALL_REMAINING.md) SHA-256 | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| B3.3-universal 原题，[冻结账本模板](../../templates/CLOSURE_LEDGER.json) | `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1` |
| B3.3-paths 原题，同一模板 | `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` |
| [已送审非周期稿](B3_matchedrow_aperiodic.md) SHA-256 | `8d089930a7aee836d114ac5f713009b11334c52c573ec8eece980e220c1c1861` |
| [周期联合稿](B3_matchedrow_joint.md) SHA-256 | `b3d8df9b168cb1acf08efd886c064847071b14e975c35bbdbe18125881c54443` |
| [常值物理稿](../checks/B3_source_necessity.md) SHA-256 | `76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e` |

两道题的冻结直接依赖均为 R0.1 和 R0.2。本证明采用周期联合稿 §2 已推导的固定窗口经验平均与 $S\preceq I$。没有要求实际 $G$ 守恒。

固定真实 AR(2)、固定初态、固定实际 $G\succ0$，取 $y_t=Bz_t$。记 $\kappa_t=K_G(z_t,z_t)$，$f_t=\phi(z_t)/\sqrt{\kappa_t}$，$P_t=f_t f_t^*$，$\widetilde y_t=y_t/\sqrt{\kappa_t}$。先取一个标量输出，$\widetilde y_t=\langle W,f_t\rangle$。向量输出逐坐标施用，再取 Euclidean 范数。内积对第一个变量线性。记实际 source 矩阵与行分母
$$
Q_{ts}=\mathbf1_{s\le t}\frac{K_G(z_t,z_s)}{\kappa_s},\qquad
Z_t=\sum_{s\le t}Q_{ts}.
$$
归一化坐标下 $\widetilde Q_{ts}=\mathbf1_{s\le t}\langle f_s,f_t\rangle$，$\widetilde A=D_Z^{-1}\widetilde Q$，$\widetilde M=I-\widetilde A$。两头共用原来的 $Z_t$，标签头只用 $s<t$，预测从零初始化且步长为 1。于是
$$
\widetilde r^{(L)}=\widetilde r^*+\widetilde M^L(\widetilde y-\widetilde r^*),
\qquad \widetilde Q\widetilde r^*=\widetilde y .
\tag{1}
$$
单位投影更新 $E_t^*=(I-P_t)E_{t-1}^*$，$E_0^*=W$，给 $\widetilde r_t^*=\langle E_{t-1}^*,f_t\rangle$ 与 $\sum_t|\widetilde r_t^*|^2\le\|W\|^2$。紧致性给 $c_0t\le Z_t\le c_1t$ 和有界的 $\kappa_t^{\pm1/2}$。

## 2. 直接对真实残差做层 resolvent

固定前缀 $T$，令 $w$ 为层生成变量，$h=w/(1-w)$，$p_t(h)=h/(Z_t+h)$。定义由同一真实读出初始化的复投影乘积
$$
E_0(h)=W,\qquad E_t(h)=(I-p_t(h)P_t)E_{t-1}(h).
$$
因为 $\widetilde A\widetilde r^*=D_Z^{-1}\widetilde y$，设置 $g=(I+h\widetilde A)^{-1}D_Z^{-1}\widetilde y$ 后，逐槽回代得
$$
(Z_t+h)g_t=\widetilde y_t-h\sum_{s<t}\langle f_s,f_t\rangle g_s,\qquad
g_t=\frac{\langle E_{t-1}(h),f_t\rangle}{Z_t+h}.
$$
由 $(I-w\widetilde M)^{-1}=(1+h)(I+h\widetilde A)^{-1}$，有恒等式
$$
\begin{aligned}
[(I-w\widetilde M)^{-1}\widetilde r^*]_T
&=\frac{\widetilde r_T^*}{1-w(1-1/Z_T)}
+(1+h)p_T(h)\langle E_{T-1}^*-E_{T-1}(h),f_T\rangle .
\end{aligned}
\tag{2}
$$
第一项来自 $(1+h)(1-p_T(h))=1/(1-w(1-1/Z_T))$。每个固定 $T$ 的层谱半径小于 1，因果回代保证左侧及第一项在闭单位盘上解析。因此在 $w=e^{i\vartheta}$ 取 Fourier 系数。在圆周上 $h=-1/2+i v$，$v=\frac12\cot(\vartheta/2)$，而 $|(1+h)p_T(h)|\,|d\vartheta|=dv/|Z_T+h|$（积分按 $v$ 升序）。记 $\Delta_t(h)=E_t(h)-E_t^*$，得到
$$
\sup_{L\ge0}
\left|(\widetilde M^L\widetilde r^*)_T-(1-1/Z_T)^L\widetilde r_T^*\right|
\le
\frac1{2\pi}\int_{\mathbb R}\frac{|\langle\Delta_{T-1}(-1/2+i v),f_T\rangle|}
{\sqrt{(Z_T-1/2)^2+v^2}}\,dv .
\tag{3}
$$
这一差式保留了物理源读出。接下来区分 $v$ 的两个范围，不对任意源残差预像施加附加范数条件。

### 低层频率

令 $a_t(h)=1-p_t(h)=Z_t/(Z_t+h)$。沿单次复投影的平方范数变化为
$$
\|(I-p_tP_t)u\|^2=\|u\|^2+\beta_t|\langle u,f_t\rangle|^2,\qquad
\beta_t=|a_t|^2-1=\frac{Z_t-|h|^2}{|Z_t+h|^2}.
$$
对所有 $t$ 有 $\beta_t^+\le C/t$，而 $t\le |h|^2/c_1$ 时更新收缩。取 $s(h)=\lceil K(1+v^2)\rceil$，其中固定 $K$ 充分大。到 $s(h)$ 为止，收缩区之后最多积累 $\sum_{|h|^2/c_1<t\le s(h)}C/t=O(1)$。当下界小于 1 时，$v$ 有界且这一段长度有统一上界。故 $\|E_t(h)\|\le C\|W\|$ 对所有 $t\le s(h)$ 成立。

在 $t\ge s(h)$，$|p_t|\le C/\sqrt t$。记 $d_t$ 为该相位的 Haar 行分母，$Z_t/t-d_t\to0$。对充分大的 $K$，$\beta_t^+\le(1+\epsilon)/(t d_t)$。选固定窗口 $n$ 使
$$
\frac1n\sum_{t=a}^{a+n-1}P_t/d_t\preceq(1+\epsilon) I\qquad(a\ge1).
$$
该式由一致滑窗平均和 $S\preceq I$ 得到。对从 $a\ge s(h)$ 开始的一窗，以 $u$ 记窗前向量。窗内每步与恒等的差为 $O(a^{-1/2})$，故任一窗内状态与 $u$ 相差至多 $C_n a^{-1/2}\|u\|$。将同一个 $u$ 代入各投影平方项，误差不超过 $C_n a^{-1/2}\|u\|^2$。在这一窗求和得
$$
\|E_{a+n-1}(h)\|^2\le
\left(1+(1+\epsilon)^2\frac{n}{a}+C_n a^{-3/2}\right)\|u\|^2 .
$$
先取足够小的 $\epsilon$，再增大固定 $K$，使括号至多 $1+3n/(2a)$。沿完整窗口求乘积，利用 $\sum_{j=0}^{k-1}n/(s+jn)\le n/s+\log((s+kn)/s)$，其余不足一窗的步数有有界倍率。因此
$$
\|E_t(-1/2+iv)\|\le C\|W\|
\max\left(1,\left(\frac{t}{1+v^2}\right)^{3/4}\right).
\tag{4}
$$
在 $|v|\le K_0\sqrt T$ 上，(3) 的分母至少为 $cT$。将 (4) 和 $\|E^*_{T-1}\|\le\|W\|$ 代入，因 $\int_{\mathbb R}(1+v^2)^{-3/4}dv<\infty$，这一段的积分为 $O(T^{-1/4})$。

### 高层频率

取固定 $K_0$ 使 $v^2\ge K_0^2 T$ 时 $|h|^2\ge 2Z_t$ 对所有 $t\le T$ 成立。此时两条投影轨迹均收缩，$\|\Delta_t(h)\|\le2\|W\|$。它们的差满足
$$
\Delta_t=(I-p_tP_t)\Delta_{t-1}+a_t P_t E_{t-1}^*,\qquad \Delta_0=0.
$$
沿 $f_t$ 方向，对任意复数 $x,b$ 和 $|a|<1$，有 $|a|^2|x+b|^2-|x|^2\le |a|^2|b|^2/(1-|a|^2)$，由配平方得到。正交方向无变化，故
$$
\|\Delta_t(h)\|^2-\|\Delta_{t-1}(h)\|^2
\le\frac{Z_t^2|\widetilde r_t^*|^2}{|h|^2-Z_t}.
$$
令 $U_T^2=\sum_{t<T}Z_t^2|\widetilde r_t^*|^2$、$\eta_T=U_T/T$。在高层频率区 $\|\Delta_{T-1}(h)\|\le\min(2\|W\|,C U_T/|v|)$。先积 $K_0\sqrt T\le |v|\le T$，分母至少为 $cT$。令 $u=|v|/T$，由 $\int_0^1\min(2\|W\|,C\eta_T/u)du\le C_W\eta_T(1+\log_+(1/\eta_T))$ 得该段界。再积 $|v|\ge T$，分母至少为 $|v|$，用 $O(U_T/v^2)$ 得 $O(\eta_T)$。这里 $\log_+(x)=\max(0,\log x)$，乘积在 $\eta_T=0$ 时取零。最后 $\eta_T^2\le c_1^2\sum_{t<T}(t/T)^2|\widetilde r_t^*|^2\to0$，因为真实源残差平方可和。以上与 (3)(4) 合并得
$$
\boxed{\quad
\sup_{L\ge0}|(\widetilde M^L\widetilde r^*)_T|
\le|\widetilde r_T^*|+C\big[T^{-1/4}+\eta_T(1+\log_+(1/\eta_T))\big]\longrightarrow0 .
\quad}
\tag{5}
$$
此处 $T$ 足够大，增加 $C$ 可包含有限小槽。对固定 $T$，$\eta_T$ 由真实因果回代计算。若已有源尾能量包络，则 $\eta_T\le C[(n/T)\|\widetilde r^*\|_{\ell^2}+\mathcal E(n)]$ 给可认证的大前缀尾。式 (5) 无需源尾的幂率或可见 HS 强收敛。

## 3. 联合极限及 B3.3-paths 独立检查接口

### Matched row

于任意固定无理守恒单频轨道，非周期稿 §4 已证明 $\widetilde M^L\widetilde y-Jh_L$ 的真实末槽在 $T\to\infty$ 时对所有 $L$ 一致趋零。理想物理模式中零角色第一层消失，非零物理旋转角色具有固定 $0<q<1$ 的衰减。式 (1) 和 (5) 补上任意深度的固定点传播，故 $\|r_T^{(L)}\|\le C q^L+\varepsilon_T$，其中 $\varepsilon_T\to0$ 与 $L$ 无关。固定 Liouville 频率也满足此结论，因此本子域的 $\beta=1/2$、$1/2<\beta\le1$ 和任意联合路径均成立。先前的周期界和守恒丢番图双频界继续适用。

### 守恒有限多频与共振

若实际 $G$ 在活动轨道上守恒，归一化核是相位差函数，$\kappa_t$ 恒定。在各正交旋转平面展开 Bessel 系数；存在活动负一分量时，再乘该两点相位的正 Fourier 质量。静态部分在 Gram 归一化中相消。将活动角色群写为 $\Gamma_0=\mathbb Z^m$，或 $\mathbb Z^m\times\mathbb Z/2$（有负一分量）。记 $p_h$ 为乘积质量，把在旋转步上有相同取值的角色按关系子群 $\Lambda$ 合并。对 $\gamma\in\Gamma_0/\Lambda$，令
$
P_\gamma=\sum_{h\in\gamma}p_h,\qquad c_j=\sum_\gamma P_\gamma\lambda_\gamma^j.
$
$\lambda_\gamma$ 是该角色在旋转步上的值，合并后互异。核在真实闭包上严格正，因此 $P_0>|P_\gamma|$ 对每个非平凡角色成立，由 Fourier 积分的严格三角不等式得出。实际线性物理读出只支撑在有限个合并角色上。

非周期稿 (6)–(9) 逐角色成立，改用合并质量 $P_\gamma$。关键可和性由每个同类内的 Cauchy–Schwarz 给出
$
\sum_\gamma \frac{P_\gamma^2}{P_{\gamma+m}}
\le \sum_{h\in\Gamma_0}\frac{p_h^2}{p_{h+\widehat m}} <\infty ,
\tag{6a}
$
其中 $\widehat m$ 为角色 $m$ 的任一固定代表。末式由 Bessel 阶乘尾支配，有限二点因子只改变常数。谱测度 $\sum_\gamma P_\gamma\delta_{\lambda_\gamma}$ 为离散奇异概率测度。单位指数序列的 Kaczmarz 有效性使谱空间中的源读出强恢复，此定理的假设与前稿的模型等距完全相合。故每个真实标签角色的因果 Duhamel 预像仍趋零，其一致层估计由非周期稿 (4)(9) 保留。实际 $G$ 在活动轨道上守恒的所有固定紧致有限频系统因此满足 $C q^L+\varepsilon_T$ 型物理联合界，$\varepsilon_T\to0$，无须小除数率。这包括任意多频、共振、零频、负一与零振幅分支。单位指数有效性的原文见 [Herr–Weber, Theorem 1](https://www.mdpi.com/2075-1680/6/2/7)。

### Source

在任意冻结系统上，原 source 的层传播 $I-Q$ 严格下三角。真实零初值的固定点预测向量为 $y-r^*$，首槽为零，因此 $L\ge T-1$ 时真实物理残差等于 $r_T^*$。在线投影的能量恒等式给 $\sum_t\|\widetilde r_t^*\|^2<\infty$，紧致性遂给 $\|r_T^*\|\to0$。

对同一个固定合法常值 $x_{t+1}=x_{t-1}$、$x_0=x_1=b\ne0$、$G=I_2$，严格过去使 $T\ge2$ 时
$$
r_{T,\mathrm{src}}^{(L)}=(-1)^L\binom{T-2}{L}b\quad (0\le L\le T-2),
\qquad r_{T,\mathrm{src}}^{(L)}=0\quad (L\ge T-1).
$$
路径计数从槽 $T$ 向前选 $L$ 个槽，取自 $\{2,\ldots,T-1\}$。首槽的固定点预测为零，落在槽 1 的路径不贡献。因而在任何 $L\le T-2$ 的无界前缀子序列上，该固定物理系统的残差至少 $|b|$。对所有固定系统的路径保证，充分条件是最终 $L\ge T-1$，必要条件也由同一常值系统给出。由此直接检查下表的临界等号。

| 冻结路径 | source：全域保证的必要与充分边界 | matched row：已判定范围 |
| --- | --- | --- |
| 固定 $T$，$L\to\infty$ | $L\ge T-1$ 精确到 $r_T^*$，$T=1$ 残差恒为真标签。 | $0\le1-1/Z_t<1$，故收敛至 $r_T^*$。 |
| 固定 $L$，$T\to\infty$ | 同一非零常值系统对所有固定 $L$ 均违例。 | 全域的物理 $\limsup$ 如非周期稿，为实际理想层在轨道闭包上的相位最大值。 |
| $L=\max(1,\lfloor c\log T\rfloor)$，$c>0$ | 最终 $L\le T-2$，所有 $c>0$ 用同一常值系统违例。 | 所有固定周期，以及实际 $G$ 在活动轨道上守恒的固定紧致有限频轨道，对所有 $c>0$ 收敛。一般实际 $G$ 仍需 Duhamel 的同域增长层判定。 |
| $L=\max(1,\lfloor cT^\beta\rfloor)$，$c>0,0<\beta\le1$ | $\beta=1,c\ge1$ 最终 $L\ge T-1$，全域成立，含 $c=1$。其余取值最终 $L\le T-2$，同一常值违例。 | 前一行两类系统对所有 $(c,\beta)$ 收敛，含 $\beta=1/2$、$\beta=1$。一般非周期实际 $G$ 的中间区仍待判定。 |
| 固定点精度门槛后的大 $L$ 全尾 | $L\ge T-1$ 保留固定点精度；常值例给最坏物理首层。 | BP.3 的有限前缀整数全尾和非周期稿的吸收余量均可接固定点物理门槛。 |
| 任意 $T,L\to\infty$ | 取同一常值系统 $L(T)=T-2$，幅值恒 $|b|$，原全称为假。 | 周期或实际 $G$ 在活动轨道上守恒时成立；全冻结父域仍开放。 |

## 4. 完整父域的首个未证式

式 (5) 已在任意实际 $G$ 的整个冻结域覆盖真实 $r^*$ 传播。保留非周期稿的 Haar 记号 $h_0=\widetilde y(\theta)$、$h_\ell=(I-\mathcal A)^\ell h_0$、$J$ 为采样。固定点偏差和理想层的真实点值均已趋零。一般非周期的唯一剩余联合项是
$$
\lim_{\substack{T\to\infty\\L\to\infty}}
\left[\sum_{\ell=0}^{L-1}\widetilde M^{L-1-\ell}
       (\widetilde M J-J(I-\mathcal A))h_\ell\right]_T .
\tag{6}
$$
需在同一真实系统上证明此极限为零，或构造无界路径使其有非零末槽下界。守恒轨道的商群 Toeplitz 源谱卷积已解决 (6)，因此该子域的 Liouville 频率也不会产生违例。任意实际 $G$ 的前缀差和层间动态仍需一个以真实读出初始化的替代表示。

## 5. 核验

共享包根运行 `python -B scripts/verify_package.py`，实读 268 项通过。下列命令使用任意实际 $G$ 的真实四周期例，精确回代因果层 resolvent、辅助投影和有符号分解 (2)。实跑 420 项通过。无限频率积分及统一层界由前述解析证明给出。本稿待独立复核。

```powershell
@'
from fractions import Fraction as F

# Physical four-cycle: x_{t+1}=-x_{t-1}, z_1=(0,1),
# G=diag(log(2),log(4)), y_t=-x_{t-1}.
phases = [(0,1),(-1,0),(0,-1),(1,0)]
labels = [F(-b) for a,b in phases]
def log2_kernel(z,v):
    return z[0]*v[0]+2*z[1]*v[1]
Q = [[F(2)**(log2_kernel(z,v)-log2_kernel(v,v)) for v in phases]
     for z in phases]
T = 28
Z = [sum(Q[t%4][s%4] for s in range(t+1)) for t in range(T)]
r = []
for t in range(T):
    r.append(labels[t%4]-sum(Q[t%4][s%4]*r[s] for s in range(t)))

count = 0
for h in (F(-1,2),F(0),F(1,5),F(1),F(2)):
    w = h/(1+h)
    E_source, E_complex = labels[:], labels[:]
    R, g = [], []
    for t in range(T):
        i = t%4
        p = h/(Z[t]+h)
        R_t = ((r[t]-w/Z[t]*sum(Q[i][s%4]*R[s] for s in range(t)))
                /(1-w+w/Z[t]))
        g_t = ((labels[i]-h*sum(Q[i][s%4]*g[s] for s in range(t)))/(Z[t]+h))
        assert E_source[i] == r[t]
        assert g_t == E_complex[i]/(Z[t]+h)
        assert R_t == r[t]/(1-w*(1-1/Z[t]))+(1+h)*p*(E_source[i]-E_complex[i])
        E_source = [E_source[j]-Q[j][i]*E_source[i] for j in range(4)]
        E_complex = [E_complex[j]-p*Q[j][i]*E_complex[i] for j in range(4)]
        g.append(g_t)
        R.append(R_t)
        count += 3
print(f"PASS: {count} exact assertions")
'@ | python -B -
```
