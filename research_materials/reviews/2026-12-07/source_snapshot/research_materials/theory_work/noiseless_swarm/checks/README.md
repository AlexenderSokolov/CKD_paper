# 启动前基线复算

以下脚本均在 Git 基线 `750cd0f4eb2560881828513a13d74d93779d0516` 已存在。从仓库根目录逐个运行，读取脚本直接打印的 JSON。

~~~powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
python -B research_materials/theory_work/2026-11-30/verification/check_t3.py
python -B research_materials/theory_work/2026-11-30/verification/check_t4.py
~~~

本机使用 Python 3.14.4 和 NumPy 2.4.6。T3 的 5 例全部通过，覆盖常值 A5 的 source 与 matched row、指定交替轨道的固定 $T$、固定 $L$ 和联合路径。T4 的 5 例全部通过，覆盖投影顺序、线性共享系统、R1 前缀、Fock 壳见证与指定轨道的有限谱矩。

这些是已有测试的复算。B 的联合界、C 的单频可见率及 D 的完整均方率仍按[研究契约](../00_scope.md)验收。

## C-L2-RATE 四点轨道精确复算

固定 $x_{t+1}=-x_{t-1}$、$z_1=(1,0)^\top$ 和 $G=(\log 2)I_2$。归一化 Gram 元素为 $2^{z_i^\top z_j-1}$，归一化标签的公因子 $1/\sqrt2$ 在最后的平方误差中换回。[复算脚本](check_visible_rate_exact.py)用 Python 标准库分数逐个比较真实 source 的前 16 个更新与谱变换系数，同时检查舍去一个非目标支撑原子后的截断恒等式，以及两种谱模型上各四个完整窗口的收缩。这里核验相位、归一化和更新编号，适用范围是这个周期轨道上的有限步计算。

从仓库根目录运行 [run_visible_rate_exact.sh](run_visible_rate_exact.sh)，Windows 也可直接调用以下命令。复算日志最后一行给出精确有理数结果。

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_visible_rate_exact.py
```

## B-JOINT 强迫项候选

九项检查（[check_joint_forcing_candidate.py](check_joint_forcing_candidate.py)，第 1–2 项为精确有理数，其余 float64 采样）与逐条结论见 [B-JOINT_candidate_check_note.md](B-JOINT_candidate_check_note.md)。另有两个纯标准库脚本，分别精确证明 $F$ 的两个系数不能改、以及 $K$ 不是 sharp 常数（精确值是 $2+e^x$）：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_joint_forcing_candidate.py
python -B research_materials/theory_work/noiseless_swarm/checks/check_f_sharpness.py
python -B research_materials/theory_work/noiseless_swarm/checks/check_k_sharpness.py
```

## REC-08 / REC-10 窗口常数复核

[check_window_constants.py](check_window_constants.py) 在随机与结构化窗口上，对快照 §6.6（REC-08）与 §6.8（REC-10）的窗口常数做独立数值复核，实空间与复空间单位向量都跑：结构恒等式 $U=AT$、$\Gamma=ATT^*A^*$、$AA^*=I-R^*R$、$T+T^*=I+U^*U$，前向 $v^*\Gamma v\le c_m^{\rm aux}(1-\|Rv\|^2)$，反向 $\sigma_{\min}(T)\ge1/2$、$\Gamma\succeq(2\gamma-\gamma^2)I/4$，以及窗口平均 Gram 再除以 $m$ 的版本。$c_m^{\rm aux}$ 与反向 $1/4$ 都是上界/下界而非精确常数：实测前向松 1.9–20 倍，反向比值最小 0.35764。脚本是作者侧复核证据，不是审稿结论。

从仓库根目录运行 [run_window_constants.sh](run_window_constants.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_window_constants.py
```

## DEP-FIXED 固定前缀代数精确复算

[check_dep_fixed.py](check_dep_fixed.py) 用 `fractions.Fraction` 精确有理数与整数组合数核对 [A_foundations/DEP-FIXED.md](../A_foundations/DEP-FIXED.md) 的 58 项断言，无浮点、无容差：组 (a) 首槽与严格过去；组 (b) 单位对角与幂零指数 T；组 (c) 步长阈值 0 < eta < 2/max_t A_tt 与推论 4 的反例及两种修法；组 (d) 四个归一化版本的阈值；组 (e) 幂零不约束瞬态，含 T=64 时最大单元素 binom(62,31) = 465428353255261088 的整数穷举；组 (f) A5 逐层读出；组 (g) 带符号核与零自核。

组 (c) 的后五项对应非作者审查的阻断项：反例 A=[[1/2,0],[-10,1/2]]、eta=1、rho=1/2 落在题设内（0 < eta < 4），无穷、1、2-范数在 l=1 同时违反「常数 1」；闭式 (M^l)_21 = 20 l 2^-l；修法 D=diag(20,1) 给 ||D M D^-1||_inf = 1 = rho + 1/2；修法 (ii) 给 ||M^l||_inf = (20l+1) 2^-l <= 19 (3/4)^l，即 C=19、eps=1/4。这是有限维、固定前缀上的精确代数，不覆盖 T 趋于无穷的稳定性（属 L3/D），也不证明指数核下 kappa_t 的具体形式（属 REP-HS）。

从仓库根目录运行 [run_dep_fixed.sh](run_dep_fixed.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_dep_fixed.py
```

## REC-07 乘序与强收敛量词

[check_rec07_order.py](check_rec07_order.py) 用 `fractions.Fraction` 精确核对快照 §6.5 的 REC-07（行 3212–3228）及其分解式（行 3187–3192）、下游窗口式（行 3302–3303）与证明索引（行 3991–4001）的 32 项断言，无浮点、无容差：组 (a) 误差右乘当步投影、$E_N=-W_gP_1\cdots P_N$ 的乘序；组 (b) 窗口 $E_{t+m-1}=E_{t-1}\mathcal R_{t,m}^\top$ 与 $\mathcal R^\top\ne\mathcal R$，以及去掉 $1/\kappa_t$ 后因子自伴却不再收缩；组 (c) 分解式的两块正交、残差恒等式右端必须写 $\mathcal P_N^*$；组 (d) 全空间强收敛为假而 $\operatorname{ran}W_g^*$ 上成立；组 (e) 有限输出维使求和为 $d$ 项、范围外方向加上去即超出。

三个可判读的数（取 $\mathcal H=\mathbb R^3$、$\nu_1=e_1$、$\nu_2=(3/5,4/5,0)$、$W_g$ 为 $2\times3$）：$\|E_N\|_{\rm HS}^2=1386/25$，静态项 $45$，残差项 $261/25$；残差写 $\mathcal P_N^*$ 得 $261/25$，误写 $\mathcal P_N$ 得 $9/125$；组 (d) 里 $\|E_2\|_{\rm HS}^2=0$ 而 $\mathcal P_N^*e_2=(-12/25,9/25)\ne0$。乘序在两组里都用 $P_1P_2\ne P_2P_1$ 固定：$E_0P_2P_1=(24/25,-18/25)\ne E_2=(0,-6/25)$；且 $P_t$ 自伴给 $\mathcal R^\top=P_1P_2\ne P_2P_1=\mathcal R$，故 $E_0\mathcal R\ne E_2=E_0\mathcal R^\top$。

这是作者侧代数证据，**不是审稿结论**：它不核几乎必然极限（属 L3-RESTART 的 KM 引用），不核 REC-08/10 的窗口常数，也不判定 REC-07 的证明文字是否完备。

从仓库根目录运行 [run_rec07_order.sh](run_rec07_order.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_rec07_order.py
```

## REC-09 §6.7 见证复核
[check_rec09_witnesses.py](check_rec09_witnesses.py) 对快照 §6.7（REC-09）的两族见证逐条数值复核：圆周族里 $\sum_{j<N}\nu_j\nu_j^\top=(N/2)I_2$（$N>2$ 成立，$N\le2$ 秩亏），按 $N_k=8^k$ 排程时 $\liminf_T\lambda_{\min}(\Gamma_T/T)\approx0.276909\ge1/16$（$1/16$ 成立但松约 4.43 倍），固定窗长 $m$ 时 $\lambda_{\min}(\Gamma_{t,m})\le m\sin^2(\pi(m-1)/N_k)\to0$ 且 $\|\mathcal R_{t,m}\|_2\to1$，故 PE-3 与 PE-5 均失效；同一排程下 $\|E_t\|_2\ge e^{-4\pi^2/7}$（有效但松约 12.36 倍，真实无穷乘积极限 0.043912），故 PE-2 成立却不恢复。长驻留族里 $\Gamma_{t,m}=me_1e_1^\top$、$\|M_k\|_2=(k-1)/k$、块乘积 $1/K\to0$、$\lambda_{\min}(\Gamma_T/T)\le2K/(K(K+1)-2)\to0$，三个 PE 条件全部失效而恢复成立，所以三者都不是必要条件。脚本是作者侧复核证据，不是审稿结论。

从仓库根目录运行 [run_rec09_witnesses.sh](run_rec09_witnesses.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_rec09_witnesses.py
```

## C1 有限平方路径变化

[check_c1_exact.py](check_c1_exact.py) 用 `fractions.Fraction` 精确核对快照 §6.12（C1，行 3732–3786）的 51 项断言，无浮点、无容差，按 claims 行 4 记录的三个待核事项组织：组 (a) 相邻投影收缩引理 $|h_t|^2\ge c_t^2|h_{t-1}|^2$ 及其按行、按 HS 求和；组 (b) 纯线性目标的首步非零（交替例 $a=1/2$、$s=1$，$W_g\nu_1=0$ 即 $W_1=0$ 而 $z_2$ 处标签非零）；组 (c) 交替例的平方路径变化闭式与静态覆盖（$\phi(0)\in S$、差商给出 $H_1\subseteq S$）；组 (d) 一般 Schur 推论的适用范围。

三个可判读的数：交替例的 $\sum_{t\ge2}\|z_t-z_{t-1}\|^2=s^2(3+a^4)/(1-a^4)=49/15$、$\|E_1\Pi_S\|_{\rm HS}^2=a^4=1/16$，故 $N$ 步下界指数为 $-49/30$，$\|E_N\Pi_S\|_{\rm HS}\ge\tfrac14 e^{-49/30}$；同一例的静态缺口为 0（$S$ 的一次块被 $z_1,z_2$ 张满）。组 (d) 用两个 Schur 稳定例给出边界：$C=[[5/6,-1/6],[1,0]]$ 的 30 步部分和严格小于有理上界 $106856/567$，而 $x_{t+1}=\tfrac12x_t$、$z_0=(1,2)$ 的轨道落在一条直线上，路径变化有限（$5/3$）却静态缺口 $|b_\perp|^2=1/5\ne0$。**故 Schur 稳定只给出「有限平方路径变化」（单遍 L2 的障碍），不给静态缺口为零。** 非 Schur 反例 $a=1$ 的部分和为 $2s^2(N-1)$，无界。

组 (a) 里有一处结构观察值得记下：若 $\dim S=2$ 且两个特征都落在 $S$ 内，则 $h_{t-1}\in S\cap(\mathrm{span}\,\nu_0)^\perp=\mathrm{span}\{q_1\}$ 恒被迫平行于 $q_1$，收缩**恒取等号**；检查里因此取 $\mathbb H=\mathbb R^4$、$S=\mathrm{span}\{e_1,e_2,e_3\}$ 让不等式可能严格，并单列一项 $h_{t-1}=q_1$ 的等号情形。

这是作者侧代数证据，**不是审稿结论**：它不核 Fock 内积 $\langle\phi(w),\phi(w')\rangle=e^{w\cdot w'}$ 的解析来源（属 REP-HS），不核几乎必然极限，也不判定 C1 正文是否完备。指数核 $e^{t}$ 从不求值，凡涉及它只比较有理指数（$e^t$ 严格单调）。

从仓库根目录运行 [run_c1_exact.sh](run_c1_exact.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_c1_exact.py
```

## C2 raw 有效目标可表示性

[check_c2_exact.py](check_c2_exact.py) 用 `fractions.Fraction` 精确核对快照 §2.6（C2 核对版，行 1022–1056）的 46 项断言，无浮点、无容差，按 claims 行 C2 记录的待核事项「复核齐次归纳及各类量词。一般聚点另论」组织：组 (a) 有限个固定能量壳上的插值机制（$P(w\cdot w)\widetilde Bw$，线性于给定值）；组 (b) 整个实状态空间的阶乘增长障碍；组 (c) 回归方向的齐次分解、单位球上的一致余项界与量词落点；组 (d)「仅有聚点不足」的抛物线反例与 Schur 轨道反例。

三个可判读的数：有限壳插值的节点为 $r_j^2=1,4,9$，范德蒙行列式 $120$（加入原点后 $4320$），三条壳上的多项式只含 1、3、5 次块共 12 项；目标沿单位方向的直线权 $b_k=(2k+1)!/(k!)^2$ 为 $1,6,30,140,630,\dots$，前 5 项部分和 $807$，前 18 项部分和 $107853629643>10^{10}$，故有限范数限制不存在；组 (d) 的伴侣矩阵 $C=[[1,-1/4],[1,0]]$ 有双重特征值 $1/2$、轨道 $x_t=2t\,2^{-t}$，状态方向恒为 $(t,2(t-1))$、与极限方向 $(1,2)$ 的叉积恒为 $2\ne0$，即 Schur 稳定下**每个实际方向都在尾积累集 $D$ 之外**，故「仅有聚点」的宽泛版本不足，回归性要作为独立条件写上。

组 (c) 记下的量词落点值得单列：一致余项界必须写成**部分和**形式（差里扣掉所有 $j\le k$ 的项），不能只扣单项 $\rho^kH_k(\xi)$——后者把低次项也留在差里，$k=2$ 时在 $\xi=(3/5,4/5)$、$\rho=1/2$ 处差为 $17/40$，超过同类界 $1/4$。另有一条：$H_k$ 在 $D$ 上为零只推出它在 $D$ 外的方向**不受约束**（检查里用 $xy+y^2$ 在 $(1,0)$ 为零、在 $(0,1)$ 为 1 固定），这正是 §2.6 行 1056 那句「不足的是仅有聚点、没有方向回归及非零输出条件的宽泛版本」的代数影子。

这是作者侧代数证据，**不是审稿结论**：它不核解析极限那一步（靠连续性，属分析），不核 Fock 内积 $\langle\phi(w),\phi(w')\rangle=e^{w\cdot w}$ 的解析来源（属 REP-HS），也不判定 §2.6 正文是否完备。目标 $h(w)=e^{\|w\|^2}\widetilde Bw$ 的指数核从不求值，凡涉及它只比较阶乘系数（$e^t$ 在实数上严格单调）。

从仓库根目录运行 [run_c2_exact.sh](run_c2_exact.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_c2_exact.py
```

## C3 无限壳：Carlson 条件与临界系数可和性

[check_c3_infinite_exact.py](check_c3_infinite_exact.py) 用 `fractions.Fraction` 精确核对快照 §6.13（行 3789–3891）的 45 项断言，无浮点、无容差，按 claims 行 C3-INFINITE 记录的待核事项「核对 Carlson 条件和临界系数可和性，一般壳仍开放」组织：组 (a) 径向 Gram 的 $d_k$ 递推与闭式、Laplacian 恒等式 $\Delta p_k=4k(k+n/2)p_{k-1}$、多项式见证给出的正缺口；组 (b) sinc 构造的归一化项、可和阈值 $16c^4<1$ 与临界 $c=1/2$ 的奇调和发散；组 (c) Carlson 的型算术 $1/(2\rho)$ 与零点变换 $z=\rho s-1$；组 (d) 临界序列 $r_j^2=2\pi j$ 的增长次数、常数 $(4\pi)^JJ!$ 与可和指数 $n/2-2J-1<-1$。

四个可判读的数：两壳多项式见证 $\|Q_2\|^2/\|b\|^2=408$，故缺口平方 $\ge1/408$；三壳截断 Gram（$M=4$）的 $\delta_m=2543886/83022943$；$c=1/4$（即 $\rho=1/(4\pi)<1/(2\pi)$）的 sinc 级数部分和（$k\le9$）为 $1021484138031760181/999836431952117760$，加几何尾得有理上界 $34049471267726879/33327881065070592\approx1.0216<13/10$，故缺口平方 $\ge33327881065070592/34049471267726879>1/2$；临界 $c=1/2$ 时 $\text{term}_k=1/(2k+1)$ 的前 20 项和超过 2，二进块每块 $>1/4$，级数发散。可和所需的最小整数 $J$ 为 $n=2\to1$、$n=4\to2$、$n=6\to2$、$n=8\to3$。

两处量词与结构落点值得单列。其一，「$H_1\subseteq S_{\rm full}$」的两种证法落在不同的条件上：次临界 $F(s)=\sin(\pi\rho s)/(\pi\rho s)$ 靠**级数直接可和**，超临界一般 $F$ 靠 **Carlson 定理**（型 $\le1/(2\rho)<\pi$ 迫使 $F\equiv0$），脚本只核两者的算术前提——$16c^4<1$ 与 $1/(2\rho)<\pi$ 的夹逼 $1/8<1/(2\pi)<1/6$，不核 Carlson 定理本身。其二，临界构造 $F_J(s)$ 的每个极点都被 sinc 的零点消去（$s=-2\pi j$ 处），这是**可去奇点**而非去掉因子，脚本用 $u=2\pi$ 为符号的幂级数核对 $F_J(0)=1$、次数恰为 $J$、首项 $u^{-J}/J!$、$s$ 系数为调和数 $H_J$，从而确认「$F_J$ 整函数、在全部临界壳为零、常数项非零」这三条同时成立；一般（不规则）半径的壳仍开放。

这是作者侧代数证据，**不是审稿结论**：它不核 Carlson 定理本身，不核 Fock 内积 $\langle\phi(w),\phi(w')\rangle=e^{w\cdot w}$ 的解析来源（属 REP-HS），也不判定 §6.13 正文是否完备。$\pi$ 只以「$3<\pi<4$」出现，从不求值；$e$、Bessel、$\sin$ 都不等值，只比较级数系数与有理指数。

从仓库根目录运行 [run_c3_infinite_exact.sh](run_c3_infinite_exact.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_c3_infinite_exact.py
```

## A-CONSERVATIVE 守恒轨道上的可见极限

[check_a_conservative_exact.py](check_a_conservative_exact.py) 用 `fractions.Fraction` 精确核对快照 §4.2–4.3（白化正交）与 §6.5（$E_N$ 分解、REC-07、守恒轨道上的可见极限、角度减半反例、CE-03）的 54 项断言，无浮点、无容差，按 claims 行 A-CONSERVATIVE 记录的待核事项「核对有效性定理、实际谱支持及固定初始相位」组织。取 $\tau=24/25$、$d=2$，使 $R=\begin{pmatrix}(4/5)I&(3/5)I\\(3/5)I&(4/5)I\end{pmatrix}$ 满足 $R^2=G_\tau$ 且本身有理，于是白化算子 $O=RCR^{-1}$ 及其张量块都可在有理数上逐项检查。组 (a) 白化正交：$R^2=G_\tau$、$C^\top G_\tau C=G_\tau$ 对旋转、无限阶椭圆、反射三种 $Q$ 都成立、$O^\top O=I$、对称张量块上的正交性、$G_\tau$ 与 $Q$ 无关；组 (b) 实际谱支持：能量守恒、归一化特征序列平稳（Toeplitz 型 $w_s\cdot w_t=w_1\cdot w_{t-s+1}$）、白化算子正交；组 (c) $E_N$ 分解：两块算子恒等式、static 项固定、residual 随访问顺序变、$S^\perp$ 不可见；组 (d) 角度减半反例的精确界、CE-03 的 $1-1/e$ 记帐与截断伪影。

三个可判读的数：$E_N$ 的平方范数在乘序 $(1,2)$ 下为 $1$、在 $(2,1)$ 下为 $769/625$（static 恒为 $1$，residual 分别为 $0$ 与 $144/625$）；角度减半链的乘积由并集界 $\prod_{N=2}^{M}(1-4^{-N})>11/12$ 与 $\cos^2a\ge1-a^2$ 给出严格正极限；CE-03 的静态缺口 $1-1/e$ 落在 $(1/2,2/3)$（因 $2<e<3$），而截断 Fock 的 $0.7071718>2/3$ 只是有限截断伪影，不是反证。

组 (b) 有一处结构发现值得单列，它修正了一条容易被默认的推理链。$Q_1$ 是旋转 $\pi/2$（四阶），很容易由此认为伴侣阵也有限阶、从而「小周期 $\Rightarrow$ 纯点谱」；**这一步不成立**。$C_1$ 与 $O_1$ 的特征多项式都是 $\lambda^4+\tfrac{48}{25}\lambda^3+\tfrac{1152}{625}\lambda^2+\tfrac{48}{25}\lambda+1$（LeVerrier 算得，另用 5 个有理点上的置换展开行列式独立复核），在 $\lambda=1,-1,i$ 处分别为 $4802/625$、$2/625$、$98/625$（$i$ 处虚部为 $0$），故没有四次单位根作特征值，$O_1^k\ne I$ 与 $C_1^k\ne I$ 在 $k\le16$ 内全成立。快照「守恒轨道上的可见极限」一段的论证实际靠的是**正交 + 有限维**（有限维正交轨道取离散谱，循环空间恰 4 维，谱测度至多 4 个原子，第 5 个 Gram 行列式必为零），而不是 $Q$ 的阶。同一段里 $Q_2$（$\cos\vartheta=3/5$）的 $O_2^k\ne I$ 在 $k\le60$ 内也成立。

这是作者侧代数证据，**不是审稿结论**：它不核 Kwapień–Mycielski 定理本身（属 L3-RESTART 的引用），不核 Fock 内积 $\langle\phi(w),\phi(w')\rangle=e^{w\cdot w'}$ 的解析来源（属 REP-HS），也不判定 §6.5 正文是否完备。$\cos^2a\ge1-a^2$ 与 Niven 定理是引用的事实，脚本只核它们的有理算术前提；$e$ 只以有理指数比较出现，从不求值。

从仓库根目录运行 [run_a_conservative_exact.sh](run_a_conservative_exact.sh)，或直接：

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_a_conservative_exact.py
```

