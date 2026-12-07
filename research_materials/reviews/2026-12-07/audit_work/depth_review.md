# 二阶 CKD 单频联合长度、深度复核

以下引文行号以 `ckd_review_source/research_materials/theory_work/noiseless_swarm/` 为根。审核期间对 `ckd_review_source/` 只读，未改原稿。数学结论独立从同步递推导出。主脚本的统一复跑由总审记录。

## 判断

* `B_exact_depth/B-FORCE-matched-row-forcing.md`，3478fa4，§2(ii) 第44行首个错误尚在；46行又重复乘核。该版本不能整篇签核。末槽联合界、$F$、$K=2+e^x$ 本身均成立，下给完整替换证明。旧稿的非作者意见 `reviews/B-FORCE_review_quartz.md:52–84` 已指明所需修法。
* `B_exact_depth/B-JOINT_forcing_candidate_cobalt.md:5–62` 的较宽界 $K_0=1+2e^{2x}$ 在其明确的固定纯圆单频、丢番图、纯基频物理标签、matched row(source)、单位步长零初值条件下成立。一般周期、共振、多频或可变自核未由该稿覆盖。两种 $K$ 的传播本身只用正行权及范围，适用于任意相位行；频率和物理目标限制用于 $F/t$ 和 $0<q<1$。
* 固定前缀算子与 source 终止的主结论正确。`A_foundations/DEP-FIXED.md:92–94,228` 的辅助几何推论常数遗漏对谱半径余量的依赖，尽管清单记 230975b 在 #121 已确认。修正见下。

## 可直接采用的联合定理及证明

固定真二阶守恒系统，在 $G_0$ 白化下的实际圆轨道为 $s(a\cos\theta_t+b\sin\theta_t)$，$a,b$ 正交归一，$s>0$，$\theta_t=\theta_0+2\pi(t-1)\alpha$。取 $G=\beta G_0$，$\beta>0$，$x=\beta s^2$，假定 $\|m\alpha\|_{\mathbb R/\mathbb Z}\ge c_D|m|^{-\sigma}$ 对所有 $m\ne0$ 成立。真实标签 $y_t=\Re(Ue^{i\theta_t})$，$U=sBG_0^{-1/2}(a-ib)$ 可为输出维复向量。无噪精确算术，两个头使用同一完整行分母，标签头只用严格过去。对角含于值头，$A_{tj}=k(\theta_j-\theta_t)/D_t$ 对 $j\le t$，其他位置为零，其中 $k(\Delta)=e^{x\cos\Delta}$，$D_t=\sum_{j\le t}k(\theta_j-\theta_t)$。含固定偏移的圆若另行使用本式，须说明偏移正交于旋转面且物理输出无直流分量；此时径向常数在归一化核中抵消。若物理输出有非零常数项，须另列常数模。同时原稿第23–25、30行把 $s_1^2$ 写为整条白化轨道的平方范数并允许正交偏移，两者在核的定义中不能混用。若 $w_t=c+s(a\cos\theta_t+b\sin\theta_t)$，则 $h_{tj}=\beta s^2(\cos\Delta-1)$，实际自核平方指数为 $R^2=\beta(\|c\|^2+s^2)$。纯圆避免这一歧义。

定义
$$
 \lambda=I_1(x)/I_0(x),\quad q=1-\lambda,\quad a_m=I_{|m-1|}(x)-\lambda I_{|m|}(x),\quad
 J=(2c_D)^{-1}\sum_{m\ne0}|a_m|\,|m|^\sigma,
 \quad F=\|U\|(e^{2x}+e^xJ),\quad K=2+e^x.
$$
对每个整数 $T\ge1,L\ge0$，从 $v^{(0)}=0$ 以单位增益同步迭代 $v^{(\ell+1)}=(I-A)v^{(\ell)}+A_<y$ 得到
$$
 \bigl\|y_T-v_T^{(L)}-q^L y_T\bigr\|\le \frac{F S_L(K)}{\sqrt T},\qquad
 \|y_T-v_T^{(L)}\|\le q^L\|U\|+\frac{F S_L(K)}{\sqrt T},\qquad
 S_L(K)=\frac{K^L-1}{K-1}.
$$
常数与 $L,T$ 无关。固定 $L$ 的主项随轨道相位转动。

**首槽与强迫。** 记 $D_A=\mathrm{diag}(A),r^{(\ell)}=y-v^{(\ell)}, R^{(\ell)}=r^{(\ell)}-q^\ell y$。代入得 $r^{(0)}=y,\ r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay$，以及 $R^{(0)}=0,\ R^{(\ell+1)}=(I-A)R^{(\ell)}+H^{(\ell)}$。由完整行和等于一，
$$
\begin{aligned}
 H^{(\ell)}_t
 &= [D_Ay+q^\ell(\lambda I-A)y]_t \\
 &= A_{tt}y_t-q^\ell\sum_{j\le t}A_{tj}(y_j-\lambda y_t) \\
 &= A_{tt}(1-q^{\ell+1})y_t-q^\ell\sum_{j<t}A_{tj}(y_j-\lambda y_t).
\end{aligned}
$$
在首行 $A_{11}=1, H^{(\ell)}_1=(1-q^{\ell+1})y_1, r^{(\ell)}_1=y_1$。对于允许的 $x>0,y_1\ne0,\ell=0$，原稿第44行给 $0$，真实强迫为 $\lambda y_1\ne0$。原稿第62、70行将 $q^L\|U\|$ 称为精确首槽项，与此相冲突。它是减去的 Haar 基频的振幅上界。

**行分母与 Fourier。** $te^{-x}\le D_t\le te^x$。若改用把分子、分母都乘 $e^{-x}$ 的修正核 $e^{h}=e^{x(\cos\Delta-1)}$，则 $Z_t=e^{-x}D_t\ge te^{-2x}$，$A_{tt}=1/Z_t=e^x/D_t\le e^{2x}/t$；矩阵 $A$ 相同。把 $te^{-x}$ 的分母下界写给 $Z_t$ 是错误的。原稿第46行的 $A_{ts}k(\Delta)$ 重复乘核。只出现一次的 $k(\Delta)(e^{i\Delta}-\lambda)=\sum_m a_m e^{im\Delta}$，来自 $e^{x\cos\Delta}=\sum_{m\in\mathbb Z} I_{|m|}(x)e^{im\Delta}$。$a_0=0$，两端的 Bessel 阶乘尾保证 $J<\infty$。几何级数及 $|\sin\pi u|\ge2\|u\|_{\mathbb R/\mathbb Z}$ 给每一非零模
$$
 \left|\sum_{j=1}^t e^{im(\theta_j-\theta_t)}\right|\le \frac{1}{|\sin\pi m\alpha|}\le\frac{|m|^\sigma}{2c_D}.
$$
故 $\|[(A-\lambda I)y]_t\|\le\|U\|J/D_t\le\|U\|e^xJ/t$。结合 $0<q<1$ 和对角界得 $\|H^{(\ell)}_t\|\le F/t$。$I_1(x)>0$ 由 $x>0$ 的正级数，$I_0(x)-I_1(x)>0$ 由正积分 $\int e^{x\cos\theta}(1-\cos\theta)d\theta$。

**加权传播的简短积分证明。** 范数为 $\|u\|_*=\max_{j\le T}\sqrt j\|u_j\|$。把一行所有权重同乘 $e^x$，令 $E=e^x,h=1+E,\ b_j=e^x k(\theta_j-\theta_t)\in[1,E^2]$，$d(u)=u^{-1/2}-h$，$g(u)=d(u)+(E^2-1)[d(u)]_+$。$g$ 递减，故右端点 Riemann 和满足
$$
 \sum_{j\le t} b_j d(j/t)\le\sum_{j\le t}g(j/t)\le t\int_0^1 g(u)\,du
 =t\{2-h+(E^2-1)/h\}=0.
$$
其中 $\int_0^1[d(u)]_+du=1/h$。所以 $\sum_{j\le t}A_{tj}\sqrt{t/j}\le h$。第 $t$ 行对 $I-A$ 的加权绝对行和为
$$
 (1-A_{tt})+\sum_{j<t}A_{tj}\sqrt{t/j}
 =1+\sum_{j\le t}A_{tj}\sqrt{t/j}-2A_{tt}<2+e^x.
$$
因而可取 $K=2+e^x$。对任意独立盒权，前 $\lfloor t/h^2\rfloor$ 列取上端、其余列取下端、对角取上端会在 $t\to\infty$ 逼近上述积分等号。这是放宽行权后的上确界，单条真实旋转轨道的最优性不由该构造给出。两个 $F$ 系数的逐项行盒锐性同样不蕴涵整条轨道强迫和的锐性。较简单地使用 $A_{tj}\le e^{2x}/t$、$1-A_{tt}\le1$、$\sum_{j<t}j^{-1/2}\le2\sqrt t$，得到 $K_0=1+2e^{2x}\ge K$。

由逐槽界得 $\|H^{(\ell)}\|_*\le F$；从零初始偏差迭代得 $\|R^{(L)}\|_*\le F S_L(K)$，最后除以 $\sqrt T$。这也消除了原稿第57行未量化的 $t$。

**整数选参。** $U=0$ 时 $y\equiv0$，零层已精确，可取 $T=1,L=0$。对 $U\ne0,\varepsilon>0$，令
$$
 L=\max\!\left(0,\left\lceil\frac{\log(2\|U\|/\varepsilon)}{\log(1/q)}\right\rceil\right),\qquad
 T\ge\max\!\left(1,\left\lceil\left[2F S_L(K)/\varepsilon\right]^2\right\rceil\right).
$$
分别各占 $\varepsilon/2$。若 $\varepsilon\ge2\|U\|$，此规则给 $T=1,L=0$ 可取；若 $\varepsilon\ge\|U\|$，由零层的实际误差已可直接选 $T=1,L=0$。在位置 $T$ 的已揭晓标签数/在线更新数为 $N=M=T-1$，层数 $L$ 独立计数。固定系统的充分深度为 $O(\log(1/\varepsilon))$，相应充分前缀为 $O(\varepsilon^{-2-2\log K/\log(1/q)})$；不能由此推出必要层数、最优长度、每层误差单调、或任意联合路径收敛。原稿第73行的缩减比只适用于固定 $L>0$ 未取整的长度阈值；若由精度选 $L$，该比本身经 $L$ 依赖精度。

**一个可立即分离的边界。** 对正交静态偏移且 $y_t=b_0+\Re(Ue^{i\theta_t})$，归一化核不变，迭代对标签线性。对常数输入 $b_0$，$(I-A)\mathbf1 b_0=0$，故
$$
r_{\rm const}^{(L)}=\mathbf1_{\{L=0\}}\mathbf1 b_0+
 \sum_{j=0}^{L-1}(I-A)^j D_A\mathbf1 b_0.
$$
当 $L\ge1$，末槽范数至多 $e^{2x}\|b_0\|S_L(K)/\sqrt T$。在纯基频定理中附加 $\mathbf1_{\{L=0\}}\|b_0\|$ 并以 $F+e^{2x}\|b_0\|$ 替换 $F$，即严格覆盖有直流标签的固定偏移圆；要求小容差时取 $L\ge1$。若 $U=0,b_0\ne0$，只取 $L=1$ 已得精确表达 $r_T=A_{TT}b_0$ 和 $e^{2x}\|b_0\|/T$。此扩展独立于原文第23–25行对总模长的记法，$x$ 仅用旋转半径。

## 源模型与固定前缀

任意正对角下三角矩阵 $A$，同步迭代 $v^{(\ell+1)}=(I-\eta A)v^{(\ell)}+\eta A_<y$ 的固定目标 $v^*=A^{-1}A_<y$ 满足 $v_1^*=0$；差为 $(I-\eta A)^\ell(v^{(0)}-v^*)$。固定 $T,A,y$，对所有初值收敛当且仅当 $\max_t|1-\eta A_{tt}|<1$，也即 $0<\eta<2/\max_t A_{tt}$。$A_{\rm src,ts}=K_{ts}/\kappa_s$ 在 $s\le t$ 上单位对角，$\eta=1$ 时 $I-A_{\rm src}$ 严格下三角，$T$ 次幂为零。$T\ge2$ 时 $(T-1)$ 次幂支撑仅可能在 $(T,1)$，故零初值（以及误差首槽为零的初值）于 $L\ge T-1$ 达到固定点。$T=1$ 零初已是精确值。任意初值需要的最坏层数为 $T$，零初为 $T-1$；常值轨道 $T\ge2$ 的末槽误差绝对值为 $|y|\binom{T-2}{L}$，可出现很大瞬态。正行缩放保持固定点，一般改变有限层及其迭代谱；row(source) 有 $A_{11}=1,0<A_{tt}\le1$，全初值稳定区间实为 $0<\eta<2$，迭代通常不幂零。

当 $L\ge T-1$ 且为 source，逐槽回代给 $v_t^*=\sum_{s<t}K_{ts}(y_s-v_s^*)/\kappa_s=W_{t-1}\phi(Z_t)$。在 C 的实际固定单频轨道、$R^2=Z_t^\top GZ_t$ 恒定、$\phi(Z_T)\in S$ 下，
$$
 \|y_T-v_T^*\|\le e^{R^2/2}\|W_{T-1}-W_g\Pi_S\|_{\rm HS}.
$$
取 $T=N_C(e^{-R^2/2}\varepsilon)+1$，其中 C §5–6 式 (5) 用 HS 范数精度；可见初始范数为零或低于要求阈值者取 $N_C=0$。纯圆时 $R^2=x$，若含正交静态偏移，则 $R^2$ 包含其物理度量下的平方范数。此 source 桥用 C 相应的无理或周期分支，不额外要求 B 的 Diophantine 幂律。

**另一个已签核文本的量词错误。** `A_foundations/DEP-FIXED.md:92–94,228` 的固定范数界应写 $C=C(M,\|\cdot\|,\delta)$；用作几何衰减时选择 $0<\delta<1-\rho$。文中同一 Jordan 例 $M=\begin{pmatrix}1/2&0\\10&1/2\end{pmatrix}$ 给 $\|M^\ell\|_\infty=(1+20\ell)2^{-\ell}$。若 $C$ 与 $\delta$ 无关，令 $\delta\downarrow0$ 即导出 $1+20\ell\le C$ 对所有 $\ell$。正确的定理来自 Jordan 形用任意正谱半径余量吸收多项式或 Gelfand 公式，与终止层数无冲突。

## 核验覆盖与数值稿勘误

1. `checks/check_matched_row_forcing.py:110–156` 对一个真实二阶系统，以外向有理区间对比两次独立递推的 8 槽 × 4 层；首槽保留 $6/5$，删整个 $D_Ay$ 项的对照产生首残差 0。它验证这一实例的矩阵等式、因果边界和对角项符号，既不实现错误的 3478fa4:44 逐行式，也不估计全局丢番图常数、一般 Fourier 尾、逐行强迫或所有 $T,L$ 的传播范数。漏掉整个 $D_Ay$ 与错误显示式在 $\ell=0,t=1$ 给出零**强迫**是两个不同诊断，后者会产生错误的一层残差 $qy_1$。
2. 另一个辅助脚本 `checks/check_joint_forcing_candidate.py:124–137` 的 $J_{\rm upper}$ 显式求和只含 $m=1,\ldots,26$，原定理需要两侧整数。具体 $x=1/10$ 时，$a_{-1}=I_2-I_1^2/I_0<0$。由正级数得 $I_2\le e^{1/400}/800$、$I_0\le e^{1/400}$、$I_1\ge1/20$，所以 $a_{-1}\le e^{1/400}/800-e^{-1/400}/400<0$。数值约 $-0.0012489606$。该实现所谓尾只累加40项，也未说明该额外量覆盖遗漏的负项和之后的无穷尾；因此它并未认证 $J$ 的总双边上界。这不等于其数值一定偏小；独立数值双边 $J\approx1.84195$。第275–281行比较的是 $\sqrt t|H_t|\le F$ 的有限样本，不是 $t|H_t|\le F$。第252–267行仅抽 400 个方向估计范数，284–293行仅在有限网格比较物理端点。
3. `checks/B-JOINT_candidate_check_note.md:19` 记载 $x=0.1$ 时 $K=1+2e^{2x}$ 上端为 1.5561；由定义应为约 3.4428055163，原脚本第118–120行使用后者。第7行的圆坐标如按原始滞后态且 $G=I$ 读并非黄金角真实标量伴随轨迹：第二坐标应为上一时刻第一坐标。该模拟可作为给定白化圆及其核行的代数测试，另一个 8×4 脚本才明确给出真实伴随系统。`checks/B-JOINT_candidate_check_note.md:70–80` 所示盒松弛范数可用上面的独立积分重证。单轨有限检查与所有行盒证明须分开。

## 原计划完成度

`inputs/01_CKD_Noiseless_Swarm_Plan.md:113–119,179–196` 以固定单频闭包、实际有限层迭代、有来源的频距、强迫和显式 $T(\varepsilon),L(\varepsilon)$ 为 WP5 验收内容。上述修复在声明的正核尺度、固定单频、丢番图、纯基频标签域满足数学目标；无需等待多频、最优阶或有限精度工作。原包的 3478fa4 因错误等式尚不能作为已签核稿，需把正确递推、归一化、证明及整数保护落回下一版本，补齐同版本签核。辅助数值表的误值和范围误述应一并订正。WP5 本线可在修复稿采用定理，整个 G1–G3 应结合其他主张的真实状态判定。
