# T4｜从可见空间到指定算子的恢复

本文固定无噪标签时序。第 $t\ge1$ 次更新使用 $z_t=(x_t,x_{t-1})^\top$、$y_t=x_{t+1}$，先用 $W_{t-1}\phi_t$ 预测，再揭晓标签并更新 $W_t$。使用精确 source 归一化、单位增益和实 Hilbert 特征空间 $\mathcal H$，输出有限维。除非特别注明，$W_0=0$，$W_g$ 为有界线性算子，$y_t=W_g\phi_t$，$\phi_t=\phi(z_t)\ne0$。设 $S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$。$\Pi_S$ 及 $\Pi_{S^\perp}$ 均为所讨论特征空间内的正交投影。

| 命题 | 复核结果 | 恢复层级 |
| --- | --- | --- |
| REC-06 | 在统一白化坐标和对称 Fock 归一化下，有限点和单壳一次块分离均成立 | L3 的静态障碍 |
| REC-07 | 当且仅当伴随积在指定目标伴随值域上消去可见部分时，误差极限取静态下界 | L2 判据及 L3 条件 |
| REC-10 | Gram 和的反向常数为 $(1-q^2)/4$，Gram 平均值再除以窗口长度 | L4 的有限维窗口工具 |
| T4-LIN-FRAME | 共同尺度族的首 $r$ 个 Krylov 向量给每个长度 $r$ 的窗口显式下界 | 逐轨 L2 几何率，满足目标条件时给 L4 |
| T4-LIN-STRUCT | 对本族实际物理目标 $B$，全空间恢复也要求完整物理覆盖 | 线性 L3 |
| T4-R1-INTERVAL | 原 R1 初态下，根 $1,\rho$ 的每个 $0<\rho<1$ 都留下实际全前缀正误差 | L1 与 L2/L3 的分离 |
| T4-EXP-LIMIT | 守恒指数特征的零初值迭代在 HS 范数中趋于 $W_g\Pi_S$ | L2 极限，指定一次块有 L3 缺口 |

表列范围经过本任务推导和所列回归核对。作者定稿与本任务推导者之外的复核状态由汇总复核表记录。

<a id="claim-rec-07"></a>

## REC-07｜静态下界的取等条件

令 $\kappa_t=\|\phi_t\|^2$、$\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$ 及 $E_t=W_g-W_t$。由 S03 的 source 固定点在线式，
$$
W_t=W_{t-1}+(y_t-W_{t-1}\phi_t)\phi_t^*/\kappa_t,
\qquad E_t=E_{t-1}P_t.
$$
因此行误差右乘 $\mathcal P_N=P_1\cdots P_N$，伴随列误差左乘 $\mathcal P_N^*=P_N\cdots P_1$。$P_t$ 保持 $S$ 不变，在 $S^\perp$ 上恒等。取输出正交基 $(e_j)_{j=1}^d$ 并逐行分解，得到
$$
\begin{aligned}
\|E_N\|_{\rm HS}^2
&=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+\|E_N\Pi_S\|_{\rm HS}^2,\\
\|E_N\Pi_S\|_{\rm HS}^2
&=\sum_{j=1}^d\|(\mathcal P_N^*-\Pi_{S^\perp})W_g^*e_j\|^2 .
\end{aligned}
$$
各步正交投影令误差范数非增，极限存在。上式第二行趋零恰当且仅当每个非负项趋零。对这 $d$ 个生成向量取有限线性组合，得到静态下界取等的充要条件
$$
\mathcal P_N^*h\longrightarrow\Pi_{S^\perp}h
\quad\text{对每个 }h\in\operatorname{ran}W_g^* .
$$
同一论证适用于非零在线初值，把这里的 $W_g$ 换成 $E_0=W_g-W_0$。从零开始且第二行趋零时，$W_N\to W_g\Pi_S$。在这个可见收敛条件下，完整恢复指定 $W_g$ 恰当且仅当 $W_g\Pi_{S^\perp}=0$。任一与全部标签相容的有界算子在 $S$ 上和 $W_g$ 一致，故这个极限也是最小 HS 范数的相容延拓。范围是 S06 §6.5 和 S11 的指定目标判据。R1 下文提供静态项为零且取等失败的真实轨道。

<a id="claim-rec-10"></a>

## REC-10｜窗口 Gram 与有序投影积

取含有全部窗口方向的实有限维空间 $S$，一个窗口内重新编号 $1,\ldots,m$。设 $U=[\nu_1\ \cdots\ \nu_m]$、$\Gamma=UU^*$、$\mathcal R=P_m\cdots P_1$。取单位上三角阵 $T$，令 $T_{ij}=\nu_i^*\nu_j$ 对 $i<j$，并置 $V_j=P_1\cdots P_{j-1}\nu_j$、$V=[V_1\ \cdots\ V_m]$。望远镜展开 $I-P_1\cdots P_{j-1}=\sum_{i<j}V_i\nu_i^*$ 得 $U=VT$。对初始列向量 $v$，第 $j$ 次投影损失的长度平方为 $|V_j^*v|^2$。求和后
$$
I-\mathcal R^*\mathcal R=VV^*,\qquad \Gamma=VTT^*V^* .
$$
由 $T+T^*=I_m+U^*U\succeq I_m$，对 $x\ne0$ 有
$2\|Tx\|\|x\|\ge 2x^*Tx\ge\|x\|^2$，故 $TT^*\succeq I_m/4$。因此每窗 $\|\mathcal R|_S\|\le q<1$ 推出
$$
\Gamma|_S\succeq\frac{1-q^2}{4}I_S.
$$
若收缩因子写作 $q=1-\gamma$，常数是 $(2\gamma-\gamma^2)/4$。若报窗口平均 $\Gamma/m$，常数再除以 $m$。对同一窗口，$\|T\|^2\le\|T\|_F^2\le m(m+1)/2=:c_m$，故也有
$$
\Gamma\preceq c_m(I-\mathcal R^*\mathcal R).
$$
由每窗 $\Gamma|_S\succeq\mu I_S$，得到前向收缩 $q\le\sqrt{1-\mu/c_m}$。这是与 S06 REC-08 同型的前向估计，用同一三角恒等式给出显式常数。顺序须用 $E_{t+m-1}=E_{t-1}\mathcal R^*$。若 $m<\dim S$，公共法向使 Gram 下界为零，且积在该方向恒等。此障碍也适用于有限窗口中的无限维 $S$。

Haller–Szwarc §2 Proposition 1 的有限截断给出相应的三角逆阵控制，第 1 节给出有限维周期投影收缩。本文把三角结构与当前窗口的能量恒等式接合。反向常数在本文是充分界，未主张最优。来源：[Haller–Szwarc](https://www.math.uni.wroc.pl/~szwarc/ps/rainis.pdf)。

<a id="claim-t4-lin-frame"></a>

## T4-LIN-FRAME｜首个 Krylov 窗口给出全时覆盖

固定 $d\ge1$、$Q\in O(d)$、$a>0$、$|\tau|<1$ 和 $z_1\ne0$。记
$$
A_1=a\tau(Q-I),\quad A_2=a^2Q,\quad B=[A_1\ A_2],\quad
C_a=\begin{pmatrix} A_1&A_2\\ I&0\end{pmatrix},\quad
G_\tau=\begin{pmatrix}I&\tau I\\ \tau I&I\end{pmatrix}.
$$
采用线性特征 $\phi_t=z_t$ 及精确更新。设 $R=G_\tau^{1/2}$、$D_a=\operatorname{diag}(aI,I)$、$M=D_aR^{-1}$。由 S04 的 $C_1^\top G_\tau C_1=G_\tau$，矩阵 $O=RC_1R^{-1}$ 正交。比较伴随块得 $C_a=aD_aC_1D_a^{-1}=aMOM^{-1}$。设 $u=M^{-1}z_1$、$u_t=O^{t-1}u$、$s=\|u\|>0$。则
$$
z_t=a^{t-1}Mu_t,\qquad \nu_t=Mu_t/\|Mu_t\|.
$$
这是共同缩放在逐点归一化中消去的确切形式。

令 $\mathcal V=\operatorname{span}\{u_t:t\ge1\}$、$r=\dim\mathcal V$，因此 $S=M\mathcal V$。若某个 $u_{j+1}$ 首次落入前 $j$ 个向量张成的空间，该空间对 $O$ 不变，后续所有向量留在其中。故首 $r$ 个向量就张成 $\mathcal V$，而且 $O\mathcal V=\mathcal V$（$O$ 可逆且维数有限）。以
$$
K=[u\ Ou\ \cdots\ O^{r-1}u],\qquad \sigma=\sigma_r(K)>0
$$
记首窗及其最小非零奇异值。每个后续长 $r$ 白化窗口为 $O^{t-1}K$，在同一个 $\mathcal V$ 上的帧下界均为 $\sigma^2$。令 $m_-$、$m_+$ 为 $M|_{\mathcal V}:\mathcal V\to S$ 的最小和最大奇异值。每点满足 $m_-s\le\|Mu_t\|\le m_+s$。对 $v\in S$，由限制映射伴随 $\Pi_{\mathcal V}M^*|_S$ 的最小奇异值仍为 $m_-$，得到
$$
\begin{aligned}
v^*\Gamma_{t,r}v
&=\sum_{j=0}^{r-1}\frac{|\langle \Pi_{\mathcal V}M^*v,u_{t+j}\rangle|^2}{\|Mu_{t+j}\|^2}\\
&\ge\frac{\sigma^2}{m_+^2s^2}\|\Pi_{\mathcal V}M^*v\|^2
\ge\frac{\sigma^2m_-^2}{m_+^2s^2}\|v\|^2 .
\end{aligned}
$$
因此可以只用全空间条件数取
$$
\mu=\frac{\sigma^2}{\kappa_2(M)^2s^2}>0,\qquad
\kappa_2(M)\le\max(a,a^{-1})\sqrt{\frac{1+|\tau|}{1-|\tau|}} .
$$
用限制条件数得到更大或相同的下界。需要更紧时，可把归一化分母上界 $m_+s$ 换成已证明的更小全时上界。初态的整体幅度在 $\sigma/s$ 中约掉，常数仍依赖初态方向、$Q,\tau,a$。

由 REC-10 前向式及每窗列积的伴随关系，切分为长 $r$ 的完整块和不足 $r$ 的余段。置 $q=\sqrt{1-\mu/c_r}$（当 $q=0$ 时首个整窗后可见误差为零），则对所有 $N\ge0$，
$$
\begin{aligned}
\|(W_N-B)\Pi_S\|_{\rm HS}&\le q^{\lfloor N/r\rfloor}\|B\Pi_S\|_{\rm HS},\\
\|W_N-B\|_{\rm HS}^2&\le\|B\Pi_{S^\perp}\|_{\rm HS}^2
+q^{2\lfloor N/r\rfloor}\|B\Pi_S\|_{\rm HS}^2 .
\end{aligned}
$$
故 L2 有逐轨几何率，$W_N\to B\Pi_S$。若 $B\Pi_{S^\perp}=0$，第二式就是指定完整 $B$ 的 L4 率。自然下一步误差满足
$$
\|y_t-W_{t-1}z_t\|\le a^{t-1}m_+s\,q^{\lfloor(t-1)/r\rfloor}\|B\Pi_S\|_{\rm HS}.
$$
因此 $0<a\le1$ 给 L1 的绝对收敛。一般 $a>1$ 仍有归一化下一步残差收敛，绝对收敛可由 $a q^{1/r}<1$ 保证。

### 统一率与边界例

固定 $d$、控制 $a,a^{-1}$、令 $|\tau|$ 严格远离 1 并给定 $\sigma_r(K)/s\ge\delta>0$，即可统一控制 $\mu,r,q$。一个充分的紧性版本是取去幅度后的紧参数集且 $r$ 恒定，此时首 $r$ 列的归一化最小奇异值连续且严格正。即使系统矩阵固定，若允许满覆盖初态趋近低秩初态，统一率一般失效。

| 初态 $(x_1,x_0)$ 与标量系统 | 覆盖和迭代 | 直接参照 |
| --- | --- | --- |
| $Q=-1,\ \tau=0,\ a=4/5,\ z_1=(1,0)^\top$ | $r=2$，方向交替正交，步 2 后完整恢复 | 两窗 Gram 和等于 $I_2$，窗口积为零 |
| $Q=1,\ \tau=0,\ a=4/5,\ z_1=(4/5,1)^\top$ | $r=1$，步 1 后可见恢复，指定 $B=(0,16/25)$ 有静态缺口 | $z_1$ 为特征向量，$\lVert B\Pi_{S^\perp}\rVert^2=4096/25625$ |
| $Q=1,\ \tau=0,\ a=1,\ z_1=(1,1+\epsilon)^\top,\ \epsilon>0$ | 每个 $\epsilon$ 均 $r=2$，后续两方向交替 | Gram 最小特征值 $\epsilon^2/(2+2\epsilon+\epsilon^2)$，精确两步收缩为 $1-\epsilon^2/(2+2\epsilon+\epsilon^2)$ |

末例中 $B=(0,1)$ 固定。首步误差范数为 $1/\sqrt{2+2\epsilon+\epsilon^2}$，每新增一个投影乘 $1-\epsilon^2/(2+2\epsilon+\epsilon^2)$。对任意固定 $N\ge1$，取 $\epsilon\downarrow0$ 时实际误差趋于 $1/\sqrt2$，所以完整覆盖子族上也没有趋零的一致包络。

S06 §6.6 和 R01 已给出正交轨道和固定相似变换的论证。这里落实首个可计算窗口、全部起点的常数，以及无统一率的真实二阶退化族。它适用于精确算术和实际访问的方向，应用到有限精度时还需单独控制阻尼引起的下溢和归一化误差。

<a id="claim-t4-lin-struct"></a>

## T4-LIN-STRUCT｜指定物理矩阵与已知结构

对固定设计及任意无结构读出，$W_N\to B\Pi_S$ 给出逐目标条件 $B\Pi_{S^\perp}=0$。若要求这个设计恢复**所有**无结构读出，条件恰是 $S=\mathbb R^{2d}$。这里的几何判据本身并未对某个受约束的 $B$ 推出 $S$ 的维数。

对于本族的实际 $B=[A_1\ A_2]$，可用额外的伴随结构证明 $B\Pi_{S^\perp}=0\Rightarrow S=\mathbb R^{2d}$。若 $S^\perp\ne0$，由 $C_aS=S$ 可知 $C_a^*S^\perp\subseteq S^\perp$。在其复化上选非零特征向量 $(p,h)$，满足 $C_a^*(p,h)^\top=\bar\lambda(p,h)^\top$，其中 $|\lambda|=a$。下面的计算都在复化欧氏空间中进行。第二块给 $A_2^*p=\bar\lambda h$，故 $p\ne0$ 且 $\|h\|=a\|p\|$。由 $B\Pi_{S^\perp}=0$ 得 $A_1p=-A_2h=-a^4p/\bar\lambda$。$A_1$ 正规，所以其伴随在该特征向量上给 $A_1^*p=-a^4p/\lambda$。第一块继而给
$$
h=(\bar\lambda+a^4/\lambda)p,\qquad \|h\|=(a+a^3)\|p\|,
$$
与第二块矛盾。逆方向由 $S$ 为全空间直接得到。这一特定物理目标的结论属于线性 source 迭代。

若利用已知 $a,\tau$ 并只在 $Q\in O(d)$ 中作批量辨识，R01 的等式 $y_t+a\tau x_t=Q(a\tau x_t+a^2x_{t-1})$ 给出另一个判据。右侧输入张满 $\mathbb R^d$ 时 $Q$ 唯一。若未张满，可在它们的正交补上反射，得到另一个正交矩阵并保持同历史标签。上表第二例的 $d=1$ 右侧输入非零，故已知结构足以唯一识别 $Q$，而零初值 source 的物理行仍有静态缺口。

<a id="claim-t4-r1-interval"></a>

## T4-R1-INTERVAL｜真实初始误差经过完整前缀

保留 R1 的 $x_0=3/10,x_1=1$，令 $0<\rho<1$，二阶递推系数 $B=(1+\rho,-\rho)$。闭式为
$$
x_t=c-b\rho^t,\qquad c=\frac{1-3\rho/10}{1-\rho},\qquad b=\frac{7}{10(1-\rho)} .
$$
代入初值和递推验证闭式。每个 $\rho$ 上 $x_t>0$ 严格增加，最终趋于 $c>0$，且 $x_t-x_{t-1}=(7/10)\rho^{t-1}$。$z_1=(1,3/10)^\top$、$z_2=(1+7\rho/10,1)^\top$ 的列行列式为 $7/10-21\rho/100>0$。对同一历史，使用前两个或任意更多精确标签的线性 OLS 已唯一返回 $B$。此处是无噪信息参照。

写 $v=(1,1)^\top/\sqrt2$、$w=(1,-1)^\top/\sqrt2$，并置 $\theta_t=\arctan((x_t-x_{t-1})/(x_t+x_{t-1}))$。则 $\nu_t=\cos\theta_t\,v+\sin\theta_t\,w$，其连续选择的单位法向 $\xi_t=-\sin\theta_t\,v+\cos\theta_t\,w$。$\theta_1=\arctan(7/13)$，且 $\theta_t\downarrow0$。首个完整投影作用于真实初始误差 $E_0=B$，得到 $E_1=(B\xi_1)\xi_1^\top$，其中 $B\xi_1=(3+13\rho)/\sqrt{109}>0$。连续右乘 $P_t=\xi_t\xi_t^\top$ 给出每个前缀的准确行误差
$$
E_N=\frac{3+13\rho}{\sqrt{109}}
\left(\prod_{t=1}^{N-1}\cos(\theta_t-\theta_{t+1})\right)\xi_N^\top .
$$
对于非负角增量，其总和小于 $\theta_1<\pi/2$。反复用 $\cos(A+B)\le\cos A\cos B$，可知乘积自上单调趋于至少 $\cos\theta_1>0$，因此 $E_N\to\lambda w^\top$，其中
$$
\lambda\ge\frac{3+13\rho}{\sqrt{109}}\cos(\arctan(7/13))>0.
$$
由 $z_t\to c(1,1)^\top$，自然下一步误差 $E_{t-1}z_t\to0$，而冻结早期查询 $E_Nz_1\to 7\lambda/(10\sqrt2)>0$。$S=\mathbb R^2$，所以失败来自可见空间内剩余误差。本推导沿用 S06 REC-01–03、S11 与 R01 的锚点，并将结论扩到上述完整参数区间。模长 $1,\rho$ 不同，故与共同尺度族的定理兼容。

对原锚点 $\rho=1/5$，任意前缀给
$$
\|E_N\|\cos\theta_N\le\lambda\le\|E_N\|
$$
（对余段沿用总角控制）。用 $N=60$ 的有理数行误差比较平方，脚本严格验证 $0.487148824464937867947365430250639933<\lambda<0.487148824464937867947365430250639934$。两个数值端点分别外包有理数给出的极限下界和上界。

<a id="claim-rec-06"></a>

## REC-06｜同一白化坐标中的一次块分离

令 $n=2d$、$G\succ0$、$R=G^{1/2}$，$w=Rz$。采用对称 Fock 空间 $\mathcal H=\bigoplus_{m\ge0}\operatorname{Sym}^m(\mathbb R^n)$，每阶使用完整张量积诱导的欧氏内积及特征 $w^{\otimes m}/\sqrt{m!}$。于是 $\langle\phi(z),\phi(q)\rangle=e^{z^\top Gq}$。齐次多项式 $\langle T_m,w^{\otimes m}\rangle$ 的表示向量是 $\sqrt{m!}T_m$，其中 $T_m$ 为对称张量。不同次数正交，物理一次函数 $b^\top z$ 的唯一一次块为 $R^{-1}b$。

若多项式 $q(z)$ 沿轨道为零且 $q(0)\ne0$，那么 $f(z)=q(z)b^\top z$ 在每个轨道点取零，表示向量在 $S^\perp$。它与 $b^\top z$ 的 Fock 内积为 $q(0)\|R^{-1}b\|^2\ne0$ 对任意 $b\ne0$ 成立，故 $S\cap H_1=\{0\}$。单非零能量壳取 $q(z)=z^\top Gz-s^2$ 且 $s^2>0$。有限轨迹点也可统一处理。取 $q(z)=\prod_{z_i\ne0}(1-z_i^\top z/\|z_i\|^2)$。该式在非零点为零，$f$ 在原点也为零，且 $q(0)=1$。全零轨迹则只有常数块被访问。

对非零壳还可定量。若 $v\in H_1$ 代表一次函数 $v^\top w$，取 $f_v(z)=(\|w\|^2-s^2)v^\top w$。其一次块为 $-s^2v$，三次块是 $\sqrt{6}\operatorname{Sym}(I\otimes v)$，其中
$$
\operatorname{Sym}(I\otimes v)_{ijk}=(\delta_{ij}v_k+\delta_{ik}v_j+\delta_{jk}v_i)/3
$$

逐项平方求和得张量范数平方 $(n+2)\|v\|^2/3$。由 $f_v\in S^\perp$ 与 Cauchy–Schwarz，
$$
\|\Pi_{S^\perp}v\|^2\ge\frac{s^4}{s^4+2(n+2)}\|v\|^2.
$$
给定非零 $W_g=BR^{-1}\pi_1$，逐输出行相加便得 $\|W_g\Pi_{S^\perp}\|_{\rm HS}^2\ge [s^4/(s^4+2(n+2))]\|W_g\|_{\rm HS}^2>0$。这里系数是一个显式下界，实际缺口取决于访问子空间。分离是 S06 §6.4 与 S11 REC-06 的同坐标复核，定量式由此处的三次张量展开给出。

<a id="claim-t4-exp-limit"></a>

## T4-EXP-LIMIT｜守恒指数特征的可见极限

固定 $a=1$ 以及上述 $Q,\tau,z_1$。此处改用核 $K_G(z,q)=e^{z^\top G_\tau q}$ 和同一 Fock 坐标。$Rz_t=O^{t-1}Rz_1$，其半径 $s>0$ 恒定，自核为 $e^{s^2}$。令 $\mathcal U=\bigoplus_{m\ge0}\operatorname{Sym}^m O$，包括常数块上的恒等。归一化方向满足 $\nu_t=\mathcal U^{t-1}\nu_1$，故是平稳单位序列。复化后每个次数块有限维酉可对角化，取这些块的特征基之并就是全 Fock 空间的一组可数特征基。于是 $\nu_1$ 的谱测度是 $\sum_j|\langle\nu_1,e_j\rangle|^2\delta_{\lambda_j}$，重特征值可合并，总质量为 1，且相对于圆周 Lebesgue 测度奇异。

在 $S$ 上，单边序列按定义线性稠密。Kwapień–Mycielski 定理 2 因此给出 $P_N\cdots P_1h\to0$（$h\in S$）。可以在复化空间应用定理后限制到实空间。由于每步在 $S^\perp$ 上恒等，REC-07 给出
$$
W_N\longrightarrow W_g\Pi_S\quad\text{于 HS 范数},\qquad
\lim_N\|W_N-W_g\|_{\rm HS}=\|W_g\Pi_{S^\perp}\|_{\rm HS}.
$$
此处 $W_g=BR^{-1}\pi_1$ 在全输入域给出物理函数 $z\mapsto Bz$。极限算子同意所有轨道函数值，且对轨迹闭包中的输入也同意，由特征映射连续性得到。REC-06 给指定指数核算子的正静态缺口，即便线性特征的物理秩已满。自核恒定且 $\phi_t\in S$，故 L2 也给自然 L1 收敛。

一个可复算的例子是 $d=1$、$a=1$、$Q=-1$、$\tau=0$、$z_1=(1,0)^\top$。轨迹按顺序访问 $e_1,e_2,-e_1,-e_2$，标签列 $Y=(0,-1,0,1)^\top$ 是指数 Gram 矩阵 $K$ 对应特征值 $e-e^{-1}$ 的特征向量。样本特征线性独立，故可见平方范数为 $Y^\top K^{-1}Y=1/\sinh(1)$。指定一次块表示的平方范数等于 1，故静态平方缺口为 $1-1/\sinh(1)\approx0.149082$，大于 REC-06 的下界 $1/9$。

平稳奇异谱的有效性归于 Kwapień–Mycielski。Sander–Peyré 的定理 3 与附录 A.6 已在一阶正交轨道的指数核中使用平稳谱方法，并在可见空间上对目标伴随给出收敛。这里以对称张量块直接验证纯点谱，将其用于二阶状态对并显式记录完整 Fock 延拓的缺口。此证明给一般守恒轨道的逐目标极限。若轨迹周期有限，有限窗口在 $S$ 上给几何率。对无限维 $S$，任意有限前缀积在某个可见单位方向恒等，故没有对全部可见单位向量的算子范数收缩率。此论证未给一般非周期守恒轨道的指定目标速率，也未给 $a\ne1$ 的指数核有效性。来源：[Kwapień–Mycielski，定理 2](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=)、[Sander–Peyré，定理 3 与附录 A.6](https://arxiv.org/html/2410.03011v2)。

## 后续核对接口

冻结同一前缀后线性模型可分别查询 $S$ 的正交基和 $S^\perp$ 的正交基，直接测可见误差与静态缺口。自然尾部残差另外用 $\|z_t\|$ 归一化并记录原单位误差。共同尺度轨道报告 $r$、$\sigma_r(K)/s$、$\kappa_2(M)$、每窗最小非零 Gram 特征值以及实际窗口积的范数。R1 同历史 OLS 和探针误差使用相同已揭晓前缀。对训练网络，只有具备冻结、独立查询和受控线性读出的接口时，有限基查询才能转换成算子误差。本任务的精确速率只适用于 source 迭代。

与本章对应的复算见 [check_t4.py](verification/check_t4.py)。T4-01 核对非交换窗口的行列乘序、静态分解和两个 Gram 界。T4-02 核对表中的三个标量系统及一个 $d=2$ 的非平凡旋转，包含各自前 20 个方向中的全部完整窗口。T4-03 以有理算术复核 R1 的全前缀、同历史 OLS 与极限夹逼。T4-04 以有理算术核对 Fock 壳多项式及张量范数。T4-05 检查四周期的静态缺口，并有限复算另一守恒轨道的平稳 Gram 和谱矩。一般有效性与全窗口下界由正文证明。
