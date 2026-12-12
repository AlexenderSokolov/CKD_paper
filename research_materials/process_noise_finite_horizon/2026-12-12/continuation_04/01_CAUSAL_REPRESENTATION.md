# 原 source 的因果权重表示：过去窗口复用、可见缺口与低维精确表示障碍

日期：2026-12-12。状态：**作者完整证明稿，待非作者独立复核。**

本稿接续 continuation_03 的 OPEN-REPRESENTATION。始终保持自然二阶轨迹、共享 $G$、完整指数 Fock 核、$W_0=0$、原单位增益 source，以及第 $H$ 次查询只使用 $H-1$ 个过去标签。没有新随机样本、训练、特殊频率计算、核替换或实际预测器变更。

本稿给出一条可见的、复杂度为一个末次缩放的条件性表示，并证明一般类中固定低维精确表示的障碍。结论分开表述如下。

1. **因果窗口表示。** 末次权重的最后 $m$ 个分量只依赖最后 $m+1$ 个状态。把一个已经观察完毕的前一窗口的 source 权重，按相同相对位置复用到最后 $m$ 个标签，得到合法可预见参照。整个参照在所有非零参照项的创新开始之前冻结，因此条件化之后可以直接使用其实际平方预算，无需给一个标量缩放支付行列式或字典复杂度。
2. **结构性近似条件。** 在无噪共享等距轨迹上，相邻等长窗口有相同的核矩阵，因此上述参照精确匹配末次权重的最后 $m$ 个分量。受扰后，实际两个窗口的核差、自核尺度差和最终系数差均可见；本稿给出从核差到表示残差的明确上界。被截去的早期标签权重始终按幅度计入。
3. **精确表示障碍。** 在原族的 $d=1,\tau=0,Q=1$ 子类及有界独立均匀创新下，对于任意 $p<n=H-1$ 维可预见设计 $\Psi$，即使允许末次系数 $\beta$ 任意依赖完整前缀，仍有 $\Pr\{\vartheta_H\in\operatorname{range}\Psi\}=0$。原因是最后一个连续创新使原 source 权重曲线具有完整的 $n$ 维线性张成空间，而整个设计在这个创新之前已经冻结。
4. **有限范围。** 这不排除良好的低维近似，也不证明窗口参照在任意参数下缩紧。实际收益由尾部权重的分散程度、窗口变化和早期权重质量共同决定；原末端脉冲障碍保持。

概率工具沿用 [continuation_03 的 PA-L1a 与 PA-T1-scale](../continuation_03/01_PREDICTABLE_ANCHOR.md)。本稿新增的是原 CKD 的可见因果参照、其精确结构和不可能性量词；条件鞅浓缩和凸分段线性最小化本身不作新方法声明。

## 0. 对象、过滤与允许输入

令 $n=H-1$，保持

$$
z_t=(x_t,x_{t-1}),\qquad
z_{t+1}=Cz_t+J\xi_t,
$$
$$
C=\begin{pmatrix}\tau(Q-I)&Q\\I&0\end{pmatrix},\quad
J=\binom I0,\quad Q\in O(d),\quad |\tau|<1,
$$
$$
G=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\qquad
K(z,q)=e^{z^\top Gq},\qquad \kappa_t=K(z_t,z_t).
\tag{CR.1}
$$

原 source 满足

$$
W_t=W_{t-1}+\frac{(y_t-W_{t-1}\phi_t)\phi_t^*}{\kappa_t},
\qquad W_0=0,\qquad y_t=x_{t+1}.
\tag{CR.2}
$$

状态 $z_s$ 在 $\mathcal F_s^-$ 可测，创新 $\xi_s$ 在 $\mathcal F_s$ 可测，且

$$
\mathcal F_s^-\subseteq\mathcal F_s\subseteq\mathcal F_{s+1}^- ,\qquad
\mathbb E[\xi_s\mid\mathcal F_s^-]=0,\qquad
\|\xi_s\|\le b_s.
\tag{CR.3}
$$

幅度 $b_s\ge0$ 是给定的确定数。可见输入为状态 $z_1,\ldots,z_H$、$G$、幅度日程和事先固定的构造规则；真实 $Q,B$、创新实现和真实同系统无噪轨迹都不进入证书。

记

$$
P_t=I-\frac{\phi_t\phi_t^*}{\kappa_t},\quad
\vartheta_{s,H}=\frac{\phi_s^*P_{s+1}\cdots P_n\phi_H}{\kappa_s},
$$
$$
\mathcal Z_H=\sum_{s=1}^n\vartheta_{s,H}\xi_s,\qquad
\mathcal L_H=\sum_{s=1}^n b_s|\vartheta_{s,H}|.
\tag{CR.4}
$$

空历史按空和解释。上述是原 source 的系数；其物理误差仍为

$$
e_H=B\zeta_H-\mathcal Z_H,
\qquad \zeta_H=z_H-\sum_{s=1}^n\vartheta_{s,H}z_s.
\tag{CR.5}
$$

## 1. CR-L1：原权重的三角公式与末段独立性

### 1.1 未归一化三角公式

固定任意历史状态 $z_1,\ldots,z_n$，定义下三角矩阵

$$
L_{ts}=\begin{cases}K(z_t,z_s),&s\le t,\\0,&s>t,\end{cases}
\qquad k(q)_s=K(z_s,q).
\tag{CR.6}
$$

则 $L$ 的对角元为正数 $\kappa_s$，因而可逆，且原 source 对任意查询 $q$ 的标签权重满足

$$
\boxed{\vartheta(q)=L^{-\top}k(q).}
\tag{CR.7}
$$

**证明。** 写更新系数

$$
\alpha_t=\frac{y_t-W_{t-1}\phi_t}{\kappa_t}.
$$

由 $W_0=0$，归纳得 $W_t=\sum_{s\le t}\alpha_s\phi_s^*$，因此

$$
\kappa_t\alpha_t+\sum_{s<t}K(z_t,z_s)\alpha_s=y_t.
$$

对每个输出坐标，这就是 $L\alpha=y$。所以

$$
W_n\phi(q)=\sum_s k(q)_s\alpha_s
=k(q)^\top L^{-1}y
=(L^{-\top}k(q))^\top y.
$$

向量输出逐坐标相同，证明完成。该公式与 (CR.4) 的有序投影展开一致。

### 1.2 末段独立性

对任何固定 $r\in\{1,\ldots,n}$，令 $m=H-r$。从局部状态窗口

$$
z_r,z_{r+1},\ldots,z_{H-1},z_H
$$

按相同核和同样的单位增益规则计算局部末次权重 $\vartheta^{\rm tail}\in\mathbb R^m$。则

$$
\boxed{\vartheta^{\rm tail}_j=\vartheta_{r+j-1,H},\qquad 1\le j\le m.}
\tag{CR.8}
$$

**证明。** 在 (CR.4) 中，分量 $\vartheta_{s,H}$ 只使用 $z_s,z_{s+1},\ldots,z_H$，没有任何 $s$ 之前的状态。原 source 在 $r$ 之前的所有标签影响都包含在较早的系数中，不改变 $s\ge r$ 的标签系数。因此相同的有序投影公式直接给出 (CR.8)。也可以把 (CR.7) 的下三角系统分块；最后一块的转置系统完全独立于第一块。证毕。

这里的“局部计算”只用于读取权重，没有把实际预测器重置，也没有丢弃实际预测器的任何标签。

## 2. CR-T1：一个事先固定切点的过去窗口参照

### 2.1 可见构造

事先固定整数 $m\ge1$，满足

$$
2m\le H-1.
$$

定义

$$
r=H-m,\qquad \ell=r-m=H-2m\ge1.
\tag{CR.9}
$$

参考窗口与目标末段窗口分别为

$$
(z_\ell,z_{\ell+1},\ldots,z_r),\qquad
(z_r,z_{r+1},\ldots,z_H).
\tag{CR.10}
$$

两者均有 $m$ 个历史状态加一个查询状态；共享状态 $z_r$ 是第一个窗口的查询和第二个窗口的初始状态。

令 $a=(a_1,\ldots,a_m)\in\mathbb R^m$ 为**参考窗口**的原 source 局部末次权重，即

$$
a_j=\frac{\phi_{\ell+j-1}^*
P_{\ell+j}\cdots P_{r-1}\phi_r}{\kappa_{\ell+j-1}}.
\tag{CR.11}
$$

这个向量仅由 $z_\ell,\ldots,z_r$ 及 $G$ 决定，所以整体在 $\mathcal F_r^-$ 可测。将其用于最后 $m$ 个创新，定义

$$
g_s=\begin{cases}
0,&s<r,\\
a_{s-r+1},&r\le s\le H-1.
\end{cases}
\tag{CR.12}
$$

每个 $g_s$ 都在 $\mathcal F_s^-$ 可测，而且全部非零系数在第一个可能的非零参照项开始之前已经确定。这是一个预先声明规则生成的随机参照；它不是使用真实 $Q$ 的无噪参照。

### 2.2 实际条件平方预算

令 $0<\delta<1$，定义

$$
V_r(a)=\sum_{j=1}^m b_{r+j-1}^2a_j^2,
\qquad
R_r(a;\delta)=\sqrt{2\log(2/\delta)V_r(a)}.
\tag{CR.13}
$$

$V_r$ 和 $R_r$ 都在 $\mathcal F_r^-$ 可测。再定义完整末次可见的早期幅度项

$$
\mathcal L_H^{\rm head}=\sum_{s<r}b_s|\vartheta_{s,H}|.
\tag{CR.14}
$$

**定理 CR-T1。** 至少以条件概率 $1-\delta$，给定 $\mathcal F_r^-$，同一个事件对全部末次选择 $c\in\mathbb R$ 同时满足

$$
\boxed{
\|\mathcal Z_H\|
\le \mathcal L_H^{\rm head}
+|c|R_r(a;\delta)
+\sum_{j=1}^m b_{r+j-1}
|\vartheta_{r+j-1,H}-ca_j|.
}
\tag{CR.15}
$$

因此定义

$$
\boxed{
B_H^{\rm win}(\delta)
=\mathcal L_H^{\rm head}
+\min_{c\in\mathbb R}\left\{
|c|R_r(a;\delta)
+\sum_{j=1}^m b_{r+j-1}|\vartheta_{r+j-1,H}-ca_j|
\right\},
}
\tag{CR.16}
$$

则

$$
\Pr\{\|\mathcal Z_H\|\le B_H^{\rm win}(\delta)
\mid\mathcal F_r^-\}\ge1-\delta\quad\text{a.s.},
\qquad 0\le B_H^{\rm win}(\delta)\le\mathcal L_H.
\tag{CR.17}
$$

这也给出无条件概率至少 $1-\delta$ 的结论。条件化的时刻是**末段创新开始之前**，不是已经看到 $z_H$ 的时刻。

**证明：条件概率事件。** 令

$$
M=\sum_{j=1}^m a_j\xi_{r+j-1}.
$$

给定 $\mathcal F_r^-$，系数 $a_j$ 和所有增量幅度上界 $b_{r+j-1}|a_j|$ 都已确定。未来创新仍满足各自过滤下的条件零均值，因此 PA-L1a 的逐步条件证明可以从 $\mathcal F_r^-$ 开始。明确地，其径向双曲余弦不等式给出，对任何给定于 $\mathcal F_r^-$ 的 $\lambda>0$，

$$
\mathbb E[\cosh(\lambda\|M\|)\mid\mathcal F_r^-]
\le\exp\{\lambda^2V_r(a)/2\}.
\tag{CR.18}
$$

若 $V_r>0$，用 $\cosh(\lambda t)\ge e^{\lambda t}/2$ 和条件 Markov 不等式，再在给定 $\mathcal F_r^-$ 后取

$$
\lambda=\sqrt{2\log(2/\delta)/V_r},
$$

得到

$$
\Pr\{\|M\|>R_r(a;\delta)\mid\mathcal F_r^-\}\le\delta.
\tag{CR.19}
$$

若 $V_r=0$，每个 $a_j\xi_{r+j-1}$ 都逐路径为零，结论也成立。这个条件化步骤不要求未来创新相互独立。

**证明：同时表示。** 在事件 $\|M\|\le R_r$ 上，对任意实际 $c\in\mathbb R$，路径代数恒等式为

$$
\mathcal Z_H=
\sum_{s<r}\vartheta_{s,H}\xi_s
+cM
+\sum_{j=1}^m(\vartheta_{r+j-1,H}-ca_j)\xi_{r+j-1}.
\tag{CR.20}
$$

使用幅度合同及三角不等式，即得 (CR.15)。同一个事件支持所有 $c$，故可以末次优化。取 $c=0$ 得到 $\mathcal L_H$，所以 (CR.17) 的数值比较逐路径成立。证毕。

**为什么可以使用随机但实际已知的 $V_r$。** 这里不是把一个一般的随机终点预算未经证明地塞入确定预算尾界。所有非零参照增量都位于 $r$ 及以后；全部系数和预算在共同的开始信息 $\mathcal F_r^-$ 已确定。先条件化、后优化 Chernoff 参数是上面证明的一部分。

### 2.3 精确有限候选与零解诊断

最小化目标是连续凸分段线性函数。一个数学最小值可在以下有限集合取得：

$$
\{0\}\cup
\left\{\frac{\vartheta_{r+j-1,H}}{a_j}:
b_{r+j-1}>0,\ a_j\ne0\right\}.
\tag{CR.21}
$$

如果没有有效非零 $a_j$，整个有效残差与 $c$ 无关，取零即可。否则 $V_r>0$，故 $R_r>0$，目标在 $c\to\pm\infty$ 时趋于无穷；最小值在折点或一个平坦线段的端点取得。

还可直接诊断零解。记 $\theta_j=\vartheta_{r+j-1,H}$，$b'_j=b_{r+j-1}$，并令

$$
A=\sum_{j:\theta_j\ne0}b'_ja_j\operatorname{sign}(\theta_j),
\qquad D_0=\sum_{j:\theta_j=0}b'_j|a_j|.
\tag{CR.22}
$$

则 $c=0$ 是全局最小点当且仅当

$$
\boxed{|A|\le R_r+D_0.}
\tag{CR.23}
$$

**证明。** 目标在零处的次梯度区间为

$$
[-R_r,R_r]-A+[-D_0,D_0].
$$

凸函数在零处最小当且仅当该区间包含零，即 (CR.23)。证毕。这个诊断不依赖浮点优化器报告的“最优”。浮点计算候选及次梯度余量仍需要与严格定向舍入认证区分。

### 2.4 一条明确固定规则

用于一次声明后的单证书诊断，可固定

$$
m=\lfloor(H-1)/2\rfloor,
\qquad r=H-m,\qquad \ell=H-2m.
\tag{CR.24}
$$

在 $H\le2$ 时 $m=0$，约定 $B_H^{\rm win}=\mathcal L_H$，不计算空参考窗口的非零参照。对多个切点、多种参考规则或多个 $H$ 观察后取最小值，不能重复使用未分摊的同一个 $\delta$；需要各自合法的同时概率安排。本稿只证明事先固定的一个切点，未声明自由后选切点。

## 3. CR-T2：原共享几何为什么支持这个表示

### 3.1 完全可见的核平移条件

若两个窗口满足

$$
K(z_{r+i},z_{r+j})
=K(z_{\ell+i},z_{\ell+j}),
\qquad 0\le i,j\le m,
\tag{CR.25}
$$

则其局部三角矩阵、查询向量及自核相同。由 (CR.7)–(CR.8)，

$$
\boxed{\vartheta_{r+j-1,H}=a_j,\qquad 1\le j\le m.}
\tag{CR.26}
$$

条件 (CR.25) 可由实际已见状态检查，不要求输入任何系统参数。

**无噪共享等距轨迹上的精确性。** 原族满足 $C^\top GC=G$。如果区间 $\ell,\ldots,H-1$ 的创新为零，则

$$
z_{r+j}=C^m z_{\ell+j},\qquad0\le j\le m.
$$

所以

$$
z_{r+i}^\top Gz_{r+j}
=z_{\ell+i}^\top(C^m)^\top GC^m z_{\ell+j}
=z_{\ell+i}^\top Gz_{\ell+j},
$$

证明 (CR.25)。更早的创新可以非零；这里只要求所比较的这一段是同一等距演化。证明用 $C$，证书不输入 $C$。

这没有声称整个 $n$ 维最终权重等于一个参照倍数：早期分量仍由 (CR.14) 支付。原 source 在长时域是否具有足够小的早期权重质量，是另一个需要实际检查的条件。

### 3.2 两个实际窗口之间的可见扰动上界

对任意局部状态窗口 $q_0,\ldots,q_m$，设

$$
\Gamma_{ij}=e^{-\|q_{i-1}-q_{j-1}\|_G^2/2},\quad 1\le i,j\le m,
\quad T=\operatorname{tril}(\Gamma),
\quad\gamma_j=e^{-\|q_m-q_{j-1}\|_G^2/2},
$$
$$
w=T^{-\top}\gamma,
\qquad \Lambda_{jj}=
\exp\{(\|q_m\|_G^2-\|q_{j-1}\|_G^2)/2\}.
\tag{CR.27}
$$

该窗口的原 source 权重为 $\Lambda w$。对参考窗口使用上标 $\mathrm{ref}$，对末段窗口使用上标 $\mathrm{tail}$；于是

$$
a=\Lambda^{\rm ref}w^{\rm ref},\qquad
\theta^{\rm tail}=\Lambda^{\rm tail}w^{\rm tail}.
\tag{CR.28}
$$

定义

$$
\Delta_w=
\min\left\{2,
2\big(\|\gamma^{\rm tail}-\gamma^{\rm ref}\|_2
+\|T^{\rm tail}-T^{\rm ref}\|_{\rm op}\|w^{\rm ref}\|_2\big)\right\},
$$
$$
\lambda_{\max}^{\rm tail}=\max_j\Lambda^{\rm tail}_{jj},\qquad
\Delta_\theta=
\lambda_{\max}^{\rm tail}\Delta_w
+\|(\Lambda^{\rm tail}-\Lambda^{\rm ref})w^{\rm ref}\|_2.
\tag{CR.29}
$$

则

$$
\boxed{
\|\theta^{\rm tail}-a\|_2\le\Delta_\theta,
\qquad
\Delta_{\rm win}:=\sum_{j=1}^m b'_j|\theta_j-a_j|
\le\|b'\|_2\Delta_\theta.
}
\tag{CR.30}
$$

所有右侧量都由两个实际状态窗口和已知幅度计算。直接计算的 $\Delta_{\rm win}$ 一般更紧；(CR.29) 用于解释哪个核或尺度变化造成表示误差。

**证明。** 令 $\nu(q)=\phi(q)/\sqrt{K(q,q)}$。其 Gram 矩阵就是 $\Gamma$，因此

$$
T+T^\top=I+\Gamma\succeq I.
$$

对任意 $u$，

$$
\|Tu\|\|u\|\ge u^\top Tu\ge\tfrac12\|u\|^2,
$$

故 $\|T^{-1}\|_{\rm op}\le2$。两个三角系统相减给

$$
(T^{\rm tail})^\top(w^{\rm tail}-w^{\rm ref})
=(\gamma^{\rm tail}-\gamma^{\rm ref})-(T^{\rm tail}-T^{\rm ref})^\top w^{\rm ref},
$$

因而得到 (CR.29) 中的第二个候选。

另外，对末次单位查询依次反向投影，每一步删除的正交分量恰为相应 $w_j$，因此

$$
\sum_j w_j^2
=1-\|P(q_0)\cdots P(q_{m-1})\nu(q_m)\|^2\le1.
$$

所以两组 $w$ 的距离至多为 2，证明 $\|w^{\rm tail}-w^{\rm ref}\|_2\le\Delta_w$。最后

$$
\theta^{\rm tail}-a
=\Lambda^{\rm tail}(w^{\rm tail}-w^{\rm ref})+(\Lambda^{\rm tail}-\Lambda^{\rm ref})w^{\rm ref},
$$

取二范数，再对加权绝对值和应用 Cauchy–Schwarz，即得 (CR.30)。证毕。这是 continuation_03 的 DG2 在两个**可见相邻窗口**上的应用，投影次序没有交换。

### 3.3 非空的缩紧条件与复杂度限制

记

$$
L_{\rm tail}=\sum_j b'_j|\theta_j|,\qquad
L_a=\sum_j b'_j|a_j|,\qquad
q_\delta=\sqrt{2\log(2/\delta)}.
\tag{CR.31}
$$

在 (CR.16) 中选 $c=1$，得到明确的充分条件

$$
\boxed{R_r(a;\delta)+\Delta_{\rm win}<L_{\rm tail}
\ \Longrightarrow\ B_H^{\rm win}(\delta)<\mathcal L_H.}
\tag{CR.32}
$$

因为 $L_{\rm tail}\ge L_a-\Delta_{\rm win}$，更结构化的充分条件是

$$
\boxed{
q_\delta\|b'\odot a\|_2+2\Delta_{\rm win}
<\|b'\odot a\|_1.
}
\tag{CR.33}
$$

可以用 (CR.30) 的可见核差上界替代这里的 $\Delta_{\rm win}$，保留充分性。当 $\Delta_{\rm win}=0$ 时，该条件正是

$$
N_{\rm eff}(b'\odot a)
:=\frac{\|b'\odot a\|_1^2}{\|b'\odot a\|_2^2}
>2\log(2/\delta),
\tag{CR.34}
$$

其中分母为零时没有非零参照，不使用这个比值。这里的“有效分量数”仅是一个明确的范数比，不是样本独立性假设。

一个同时有用的负面判据为

$$
R_r\ge L_a\quad\Longrightarrow\quad
B_H^{\rm win}=\mathcal L_H.
\tag{CR.35}
$$

证明只需逐项三角不等式：

$$
\sum_jb'_j|\theta_j-ca_j|
\ge L_{\rm tail}-|c|L_a,
$$

所以目标至少为 $L_{\rm tail}+|c|(R_r-L_a)$，零点达到 $L_{\rm tail}$。由 $L_a\le\sqrt m\|b'\odot a\|_2$，

$$
m\le2\log(2/\delta)
\quad\Longrightarrow\quad B_H^{\rm win}=\mathcal L_H
\tag{CR.36}
$$

对所有数据成立。在 $\delta=0.05$ 下，$2\log40\approx7.37776$，所以 $m\le7$ 的这个窗口证书不可能缩紧。特别地，固定规则 (CR.24) 在 $H=8$ 时必然返回幅度项；这可以在任何数值诊断之前推出。

式 (CR.33) 解释了原 source 中该表示能起作用的准确情形：参考窗口的权重必须足够分散，且两个实际窗口的变化不能耗尽概率增益。它不要求知道真实 $Q$，也没有断言任意轨迹都满足这些条件。

## 4. CR-T3：任意低维可预见精确表示的一般障碍

### 4.1 最后创新的指数曲线

固定 $n\ge1$，条件于 $\mathcal F_n^-$，所以全部历史输入 $z_1,\ldots,z_n$ 已知。原末次查询为

$$
z_H=Cz_n+Ju,\qquad u=\xi_n.
$$

由 (CR.7)，

$$
\vartheta_H(u)=L^{-\top}k(u),\qquad
k_s(u)=c_s\exp(\alpha_s^\top u),
\tag{CR.37}
$$

其中

$$
c_s=\exp(z_s^\top GCz_n)>0,\qquad
\alpha_s=J^\top Gz_s=x_s+\tau x_{s-1}.
\tag{CR.38}
$$

$c_s$ 中的真实 $C$ 只用于不可能性证明，不是证书输入。

**引理 CR-L2。** 如果 $\alpha_1,\ldots,\alpha_n\in\mathbb R^d$ 两两不同，则在任意非空开球 $U\subset\mathbb R^d$ 上，向量函数 $\{k(u):u\in U\}$ 的线性张成空间为 $\mathbb R^n$。同样，$\{\vartheta_H(u):u\in U\}$ 的线性张成空间为 $\mathbb R^n$。

**证明。** 选一个向量 $v$，避开有限个超平面

$$
\{v:(\alpha_s-\alpha_t)^\top v=0\},\qquad s\ne t.
$$

其补集非空，故各斜率 $\alpha_s^\top v$ 两两不同。在 $U$ 内取线段 $u_0+tv$。如果某个 $h\in\mathbb R^n$ 满足 $h^\top k(u)=0$ 对所有 $u\in U$，则在线段上

$$
\sum_s h_sc_se^{\alpha_s^\top u_0}e^{(\alpha_s^\top v)t}=0.
$$

不同实斜率的指数函数线性无关。可在某个内点连续求导 $0,\ldots,n-1$ 次：得到以斜率为节点的 Vandermonde 系统，其行列式为非零的两两差之积，因此全部 $h_s=0$。不存在非零正交向量，张成空间就是 $\mathbb R^n$。最后用 $L^{-\top}$ 可逆，得到关于 $\vartheta_H$ 的结论。证毕。

### 4.2 从满张成到几乎处处不可能

一个 $p$ 维可预见设计指任意规则

$$
g_s\in\mathbb R^p,\quad g_s\text{ 在 }\mathcal F_s^-\text{ 可测},
\qquad
\Psi=\begin{pmatrix}g_1^\top\\\vdots\\g_n^\top\end{pmatrix}.
\tag{CR.39}
$$

由于过滤嵌套，**整个 $\Psi$ 在 $\mathcal F_n^-$ 可测**。允许末次 $\beta$ 任意依赖所有已见状态、全部设计和额外末次随机性；所讨论的精确表示是

$$
\vartheta_H=\Psi\beta.
\tag{CR.40}
$$

**定理 CR-T3a。** 在给定的历史上，若 $\alpha_s$ 两两不同、$\operatorname{rank}\Psi<n$，且最后创新条件分布具有绝对连续密度，则

$$
\Pr\{\vartheta_H\in\operatorname{range}\Psi\mid\mathcal F_n^-\}=0.
\tag{CR.41}
$$

特别地，若条件密度在某个非空开球为正，则该障碍既有满张成解释，也有上述概率为零的精确形式。

**证明。** 条件化之后，$S=\operatorname{range}\Psi$ 是一个固定真子空间。取任何非零 $h\in S^\perp$。若 $\vartheta_H(u)\in S$，必有

$$
f(u):=h^\top\vartheta_H(u)
=\sum_s (L^{-1}h)_sc_se^{\alpha_s^\top u}=0.
\tag{CR.42}
$$

至少一个系数不为零，因为 $L$ 可逆、$h\ne0$。选择 CR-L2 证明中具有不同斜率的方向 $v$。沿任何与 $v$ 平行的直线，$f$ 都是一个非零、具有不同实斜率的指数多项式；其非零项的系数只乘了非零的正指数因子。

含 $k$ 个非零、不同实斜率项的指数多项式在实线上至多有 $k-1$ 个不同零点。完整归纳证明如下：$k=1$ 时没有零点；按斜率排序，除以最小斜率的指数函数，不改变零点。如果剩余函数有 $k$ 个不同零点，Rolle 定理给其导数至少 $k-1$ 个不同零点；导数只剩 $k-1$ 个非零不同斜率指数项，按归纳假设至多有 $k-2$ 个零点，矛盾。

因此 $f$ 在每条平行直线上零点的单维 Lebesgue 测度为零。对横截方向使用 Fubini 定理，

$$
\operatorname{Leb}\{u:f(u)=0\}=0.
$$

由于条件创新分布绝对连续，其落入这个零集的概率为零。

这里可以直接把 $S$ 的正交投影写成 $\Psi\Psi^\dagger$，使相关事件为可测事件；逐个条件历史的论证不依赖选定一个跨历史连续的正交向量。证明完成。

### 4.3 原系统族内部的完整合法例子

**定理 CR-T3b。** 固定 $H\ge3$、$n=H-1$、$b>0$。取

$$
d=1,\quad\tau=0,\quad Q=1,\quad x_0=x_1=0,
\quad \xi_1,\ldots,\xi_n\ \text{独立同分布于 }\operatorname{Unif}[-b,b].
\tag{CR.43}
$$

使用自然过滤，也允许加入独立的初始随机种子。对任意 $p<n$ 的可预见特征规则，

$$
\boxed{\Pr\{\vartheta_H\in\operatorname{range}\Psi\}=0.}
\tag{CR.44}
$$

因此不存在一个普遍适用于原 B-MDS 类的 $p<n$ 维精确可预见表示，即使允许完全自由的末次系数。

**证明。** 该系统为

$$
x_{t+1}=x_{t-1}+\xi_t,
$$

创新独立、零均值且绝对值不超过 $b$，完全满足原合同。对任意 $s<t\le n$，最新创新 $\xi_{t-1}$ 以系数 1 进入 $x_t$，但不进入 $x_s$。给定其他创新后，$x_t-x_s=\xi_{t-1}+c$，其中 $c$ 与 $\xi_{t-1}$ 独立，所以连续分布给

$$
\Pr\{x_t=x_s\}=0.
$$

有限并集说明 $x_1,\ldots,x_n$ 几乎必然两两不同。这里 $\alpha_s=x_s$。最后创新 $\xi_n$ 在给定 $\mathcal F_n^-$ 后仍均匀分布于 $[-b,b]$，而 $\operatorname{rank}\Psi\le p<n$。对几乎所有历史应用 CR-T3a，再取全期望，得到 (CR.44)。证毕。

若只希望一个具有正概率的离散前史，也可以先用对称两点创新并在全正支路上取互异历史状态，最后一步仍取连续均匀创新；上面的全连续例子更强，直接给几乎必然的互异性和零成功概率。

### 4.4 定量残差及其准确限度

在上一节的一维例子中，给定历史，写 $\alpha_s=x_s$、$c_s>0$ 如 (CR.38)。最后创新为均匀分布，因而条件二阶矩矩阵为

$$
M_\vartheta
:=\mathbb E[\vartheta_H\vartheta_H^\top\mid\mathcal F_n^-]
=L^{-\top}\mathcal K L^{-1},
$$
$$
\mathcal K_{st}
=c_sc_t\,\operatorname{sinhc}\big(b(\alpha_s+\alpha_t)\big),
\qquad
\operatorname{sinhc}(u)=
\begin{cases}\sinh(u)/u,&u\ne0,\\1,&u=0.\end{cases}
\tag{CR.45}
$$

矩阵 $M_\vartheta$ 严格正定：对任意非零向量 $h$，(CR.42) 是非零指数多项式，因此其平方在区间上的积分严格为正。

令 $P_S$ 为 $S=\operatorname{range}\Psi$ 的正交投影。对于任意末次 $\beta$，逐路径有

$$
\|\vartheta_H-\Psi\beta\|_2^2
\ge\|(I-P_S)\vartheta_H\|_2^2.
$$

故

$$
\boxed{
\mathbb E[\|\vartheta_H-\Psi\beta\|_2^2\mid\mathcal F_n^-]
\ge \operatorname{tr}((I-P_S)M_\vartheta)
\ge(n-p)\lambda_{\min}(M_\vartheta)>0.
}
\tag{CR.46}
$$

第二步使用 $M_\vartheta\succeq\lambda_{\min}(M_\vartheta)I$ 和

$$
\operatorname{tr}(I-P_S)=n-\operatorname{rank}\Psi\ge n-p.
$$

所有幅度相等为 $b$ 时，表示残差 $\Delta=b\|\vartheta_H-\Psi\beta\|_1$ 也满足

$$
\mathbb E[\Delta^2\mid\mathcal F_n^-]
\ge b^2(n-p)\lambda_{\min}(M_\vartheta).
\tag{CR.47}
$$

这不是一个均匀于 $H,b$ 或历史的正常数下界。$\lambda_{\min}(M_\vartheta)$ 可以很小，尤其当创新幅度很小时，指数曲线可以很好地接近低维空间。故 CR-T3 排除的是**一般类中无残差的低维精确表示**，没有排除固定有限时域小噪声近似、条件性概率缩紧或有效的过去窗口参照。

## 5. CR-T4：重复状态对状态特征的特殊障碍

低维障碍并不只来自复杂的核轨迹。即使允许无限维状态特征，忽略时序也可能完全失去表示能力。

取 $d=1,\tau=0,Q=1$，$H=n+1$，$n\ge2$，$x_0=x_1=a\ge0$。令

$$
\xi_s=0\quad(s<n),\qquad
\xi_n=\varepsilon b,\quad
\Pr\{\varepsilon=1\}=\Pr\{\varepsilon=-1\}=\tfrac12,
\tag{CR.48}
$$

给定相同名义幅度 $b_s=b>0$。则全部历史输入 $z_1,\ldots,z_n$ 等于 $(a,a)$，而

$$
\vartheta_H=Ae_n,\qquad A=e^{a\varepsilon b}>0.
\tag{CR.49}
$$

**证明。** 对 $s<n$，有序乘积中至少包含一次投影 $P_n=P(z_s)$，且所有投影相同，故 $\phi_s^*P_{s+1}=0$，相应权重为零。最后一个系数为

$$
\vartheta_{n,H}=\frac{K((a,a),(a+\varepsilon b,a))}{K((a,a),(a,a))}
=e^{a\varepsilon b}.
$$

若使用一个固定的、只依赖当前状态的特征映射 $g_s=f(z_s)$，所有设计行完全相同，因此任意末次线性读出只能产生某个常数向量 $c\mathbf1_n$。无论特征维数多大，

$$
\begin{aligned}
\sum_{s=1}^n b|\vartheta_{s,H}-c|
&=b\{(n-1)|c|+|A-c|\}\\
&\ge bA=\mathcal L_H.
\end{aligned}
\tag{CR.50}
$$

其中 $n\ge2$ 时由 $|c|+|A-c|\ge A$ 得到。取 $c=0$ 达到等号。因此任何“概率项加这种状态特征表示残差”的证书都只能回退到原幅度项。

这个结论明确限于同一个时间不变的状态特征映射，不涵盖加入时间索引或过去历史的可预见特征。过去窗口参照保留了 source 的位置结构：在此例它只在窗口最后一项非零，表示残差可以用末次缩放消去，但 $N_{\rm eff}=1$，概率半径仍阻止虚假的噪声缩紧。原末端脉冲边界因此得到保留。

## 6. 物理接口、输入隔离与接收边界

对任意以上合法噪声证书，在同一个概率事件上仍有

$$
\|Bz_H-v_H^*\|
\le D_\tau(\zeta_H)+B_H^{\rm win}(\delta),
\qquad
D_\tau(u,v)=\|v+\tau u\|+|\tau|\|u\|.
\tag{CR.51}
$$

如已有原预测计算误差认证，再加 $\delta_H^{\rm comp}$。证书自身的权重、范数与求和误差外包络仍属 OPEN-NUMERIC；本稿的精确实数定理和浮点诊断应分列。

| 对象 | 可用输入或条件 | 结论范围 |
| --- | --- | --- |
| 过去窗口参照 $a$ | 两个实际状态窗口、$G$、事先固定切点 | 原可见信息；不输入真实 $Q$、创新、无噪参考 |
| 条件半径 $R_r$ | 在 $\mathcal F_r^-$ 已冻结的参照及确定幅度 | 先条件化再使用实际预算，允许任意后选单一缩放 |
| 核平移精确性 | 两个窗口的可见核矩阵相同 | 只匹配末段权重，早期项保持幅度代价 |
| 核差残差上界 | 两个实际归一化 Gram、查询核与自核尺度 | 有限窗口逐路径，不假设真实参数可得 |
| 满张成障碍 | 不同 $x_s+\tau x_{s-1}$、最后连续创新 | 任意秩小于 $n$ 的可预见精确表示几乎处处失败 |
| 原族合法例子 | $d=1,\tau=0,Q=1$、有界独立均匀创新 | 对任意 $p<n$ 的可预见规则，精确成功概率为零 |
| 状态特征重复行障碍 | 相同历史状态、时间不变状态特征映射 | 无限维状态特征也不能消除末端位置残差 |

边界核对：$H=1$ 没有历史创新；$H\le2$ 的固定窗口规则返回幅度项；零幅度项不参与折点除法；所有幅度为零时噪声证书为零；一般 MDS 无需独立；末次权重可以任意依赖历史创新；多个切点或时刻不能无代价后选；没有推出固定非零噪声下 $H\to\infty$ 的末次衰减。

## 7. 本稿命题与来源

| claim_id | 内容 | 作者结论 |
| --- | --- | --- |
| CR-L1 | 原 source 的 $L^{-\top}k$ 公式与精确末段独立性 | 已证明 |
| CR-T1 | 固定切点的过去窗口参照、实际条件预算、全部末次缩放 | 已证明；单规则、单时刻概率合同 |
| CR-T1-zero | 有零末次权重时仍成立的精确零解判据 | 已证明；凸诊断 |
| CR-T2 | 共享等距下的窗口核平移与可见核差残差 | 已证明；条件性表示 |
| CR-T2-gain | 分散度加窗口变化的严格缩紧条件 | 已证明；不保证任意轨迹满足 |
| CR-T3a | 最后连续创新下的满张成与低秩精确失败 | 已证明；一般条件定理 |
| CR-T3b | 原 $d=1$ 族中的有界 MDS 完整实例 | 已证明；任意 $p<n$ 可预见规则 |
| CR-T3-residual | 条件二阶矩正定与历史相关的残差下界 | 已证明；不是统一正常数下界 |
| CR-T4 | 重复状态下所有时间不变状态特征的残差障碍 | 已证明；允许无限维状态特征 |

直接前置来源：

- [上一批完整概率证明](../continuation_03/01_PREDICTABLE_ANCHOR.md)：PA-L1a、PA-T1、PA-T1-scale、PA-T2 的同时表示逻辑。
- [上一批完整几何证明](../continuation_03/02_DEPENDENCE_AND_GEOMETRY.md)：归一化 Fock 核、反向投影能量、$\|T^{-1}\|\le2$、共享等距。
- [原末次分解](../continuation_02/01_TERMINAL_CERTIFICATE.md)：原物理目标、严格过去标签与历史噪声的精确分解。
- [原末端脉冲障碍](../continuation_02/02_TERMINAL_OBSTRUCTION.md)：没有普遍末次衰减的范围。

本稿尚无独立审阅接收声明；最终接受范围应以匹配本文件哈希的非作者审阅为准。
