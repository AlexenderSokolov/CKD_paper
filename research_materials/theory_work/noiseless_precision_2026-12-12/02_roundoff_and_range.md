# 无噪 CKD 的计算精度充分条件：静态核、明确运算顺序与闭合误差界

更新：2026-12-12。本稿给出本轮完成的明确算术路径、局部误差、状态反馈闭合、有效位数与数值范围条件。传播定理由 [01](01_GENERAL_PROPAGATION.md) 给出；更强的 source 终点定理见 [03](03_SOURCE_STRUCTURAL_PRECISION.md)；推导复核记录见 [05](05_PROOF_REVIEW.md)。

**完整数制选择：** 本文先把相对误差和层下溢分开推导；[06](06_PREPARATION_AND_UNDERFLOW.md) 已进一步把全部准备下溢纳入闭式的 p、最小指数和最大范围条件。实际使用可直接采用 06 第 5 节。

## 0. 已核对的历史输入及本轮新增部分

已通过 GitHub 读取提交 8ba581570ae71d0e1644cdf8f48521382fa79854 中：

- [原有限精度文稿](https://github.com/AlexenderSokolov/CKD_paper/blob/8ba581570ae71d0e1644cdf8f48521382fa79854/research_materials/theory_work/2026-11-30/03_finite_precision.md) 的 T2-FP-01、T2-FP-02；
- [数值实现合同](https://github.com/AlexenderSokolov/CKD_paper/blob/8ba581570ae71d0e1644cdf8f48521382fa79854/research_materials/next_work/2026-11-30/02_numerics.md)；
- [当前无噪保障汇总](https://github.com/AlexenderSokolov/CKD_paper/blob/8ba581570ae71d0e1644cdf8f48521382fa79854/research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md)，尤其 §9。

历史输入已有：严格过去 source 覆写的精确等价；静态确定性算术在零初值的 T−1 层结构稳定；指定实现的缺陷传播与后验证书。本文补全的内容为：字段和指数计算的显式准备误差；逐层 gamma 常数；状态反馈的小增益闭合；p 的充分选择；source 稳定终点的多项式精度条件；动态范围和 underflow 的单独条件。学习误差与深度误差以已证理论为输入，不在本文重新证明。

## 1. 对象、范数与严格因果边界

令状态维度为 d，拼接维度 m=2d，标签 y_s∈R^d。给定理想固定前缀 z_1,…,z_T、G≻0，以及可见标签 y_1,…,y_{T−1}。最后槽 Y_T=0 只是占位，任何运算不得读取未揭晓的 y_T。

$$
q_{ts}=\exp(z_t^\top Gz_s-z_s^\top Gz_s),\qquad s\le t,\qquad q_{tt}=1,
$$
$$
Q=I+Q_<,\quad Z_t=1+\sum_{s<t}q_{ts},\quad D_Z=\operatorname{diag}(Z_t).
$$

source 使用 A=Q；matched row(source) 使用 A=D_Z^{-1}Q，步长均为 1：

$$
V^{\ell+1}=(I-A)V^\ell+A_<Y,\qquad V^0=0.
$$

令 \(\kappa_t=\exp(z_t^\top Gz_t)\)，\(H=\operatorname{diag}(\sqrt{\kappa_t})\)，并定义归一化量

$$
C=H^{-1}QH,\quad B=C_<,\quad U=H^{-1}Y,\quad X^\ell=H^{-1}V^\ell.
$$

于是 \(C_{ts}=\langle\nu_t,\nu_s\rangle\)（s≤t），其中 \(\nu_t=\phi(z_t)/\sqrt{\kappa_t}\) 是单位指数核特征。特别地，\(0<C_{ts}\le1\)，且 C 的对角为 1。本文的向量矩阵范数 \(\|\cdot\|\) 为时间和输出坐标上的 Euclidean/Frobenius 范数；时间系数矩阵使用诱导 2 范数。逐项绝对值另写 |·|。物理末槽误差不超过 \(\sqrt{\kappa_T}\) 乘归一化末槽误差。

记

$$
\kappa_-=\min_{t\le T}\kappa_t,\quad \kappa_+=\max_{t\le T}\kappa_t,\quad
q_*=\max_{s<t\le T}q_{ts}.
$$

T=1 时两种指定实现均恒为零，以下非平凡结论以 T≥2 为主。若只有 G-能量上界 \(\|z_t\|_G\le R\)，则可用

$$
\kappa_+\le e^{R^2},\quad \kappa_-\ge1,\quad
e^{-2R^2}\le q_{ts}\le e^{R^2/4}.
$$

上界来自 \(rR-r^2\le R^2/4\)，其中 r=\(\|z_s\|_G\)。另外总有 \(q_{ts}\le\sqrt{\kappa_t/\kappa_s}\)。在同一 G-能量壳上可用 q_*≤1。这些只用于尺度与范围界，不是假设特定周期轨道。

## 2. 浮点合同与指定实现

设 p 为二进制有效位数，单位舍入 \(u=2^{-p}\)，round-to-nearest。先在没有 underflow/overflow 的相对误差模型下证明，再在 §8 给出 gradual underflow 的显式附加项和充分指数范围。

$$
\gamma_n=\frac{nu}{1-nu},\qquad nu<1.
$$

非融合乘法、加减和除法均各舍入一次；求和采用固定来源顺序。算法不依赖 BLAS 自由归约顺序。静态权重、标签与系数在进入层迭代前准备一次，之后复用。每层使用独立输出数组，全部行读取同一个旧快照。

### 2.1 输入字段与核准备

将真实 z_t、G、Y 的每个字段舍入为 p 位数，记 \(\bar z_t,\bar G,\bar Y\)，且先要求字段储存符合逐字段相对误差 ≤u；零字段精确存为零。不存在观测噪声，这里只是表示误差。

对每个 s 先计算并存储
$$
w_s=\mathrm{fl}(\bar G\bar z_s).
$$
内积均按坐标固定顺序逐次乘加，随后
$$
h_{ts}=\mathrm{fl}(\bar z_t^\top w_s),\qquad
\hat\sigma_{ts}=\mathrm{fl}(h_{ts}-h_{ss}),\qquad
\bar q_{ts}=\operatorname{exp}_p(\hat\sigma_{ts})\quad(s<t).
$$
强制赋值 \(\bar q_{tt}=1\)，而不是依赖两次独立 exp/除法计算单位对角。

要求指数例程对所需范围满足
$$
|\operatorname{exp}_p(x)/e^x-1|\le c_{\exp}u
$$
并输出有限正数；正确舍入且结果为 normal 时可取 \(c_{\exp}=1\)。未声明误差合同的设备 exp 不自动满足本定理。若采用实际 prepared-token Q/K 投影，应另外证明其 score 误差半径，再接入 §3；本文上述直接核准备已构成一个明确可实现的算法。

### 2.2 source：严格过去覆写

对每层和每个来源先算
$$
\hat r_s^\ell=\mathrm{fl}(\bar Y_s-\widehat V_s^\ell).
$$
对第 t 行按 s=1,…,t−1 计算乘积并顺序累加：
$$
\widehat V_t^{\ell+1}
=\operatorname{seqsum}_{s<t}\mathrm{fl}(\bar q_{ts}\hat r_s^\ell).
$$
第 1 行为空和，直接写精确零。不得再额外加旧的 \(\widehat V_t^\ell\)。

### 2.3 matched row(source)：共同分母和缓存自项

对每行从精确常数 1 开始，依次加 \(\bar q_{t1},…,\bar q_{t,t-1}\)，得 \(\bar Z_t\)。随后
$$
\bar a_{ts}=\mathrm{fl}(\bar q_{ts}/\bar Z_t),\quad s\le t,\qquad
\bar b_t=\mathrm{fl}(1-\bar a_{tt}).
$$

使用同一 \(\bar a_{ts}\) 同时处理标签和旧预测的过去项。每行先计算 \(\mathrm{fl}(\bar b_t\widehat V_t^\ell)\)，再按来源顺序加
\(\mathrm{fl}(\bar a_{ts}\hat r_s^\ell)\)。第一行直接写零。

这个算法在实数中是
$$
(1-Z_t^{-1})V_t+\sum_{s<t}q_{ts}Z_t^{-1}(Y_s-V_s).
$$
自项残留是 matched-row 的必要部分。共同分母中的 1 对应负头对角及正头零分数零值 BOS；不得把正头分母改成只有过去项之和。

正数顺序求和保证 \(\bar Z_t\ge1\)，故 \(0<\bar a_{tt}\le1\) 且 \(0\le\bar b_t\le1\)。这里利用舍入的单调性。

## 3. 准备误差的显式常数

### 命题 P1：score 与 source 权重准备

设
$$
B_z=\max_t\|z_t\|_\infty,\quad G_1=\sum_{i,j}|G_{ij}|,\quad
H_{\rm sc}=2B_z^2G_1,\quad n_{\rm sc}=2m+4.
$$
在准备过程满足相对误差模型且 \(n_{\rm sc}u<1\) 时，
$$
|\hat\sigma_{ts}-(z_t^\top Gz_s-z_s^\top Gz_s)|
\le H_{\rm sc}\gamma_{n_{\rm sc}}.
$$
因此
$$
|\bar q_{ts}-q_{ts}|\le\beta_q q_{ts},\qquad
\beta_q=\exp(H_{\rm sc}\gamma_{n_{\rm sc}})(1+c_{\exp}u)-1.
$$

证明：对已存字段，矩阵向量后接内积的误差不超过
\(\gamma_{2m}|\bar z_t|^\top|\bar G||\bar z_s|\)；最后减法增加一次舍入，得到 \(\gamma_{2m+1}\) 乘两个绝对双线性式之和。输入的两个 z 和一个 G 字段贡献至多三次乘法型相对扰动。用 gamma 乘积法则合并得 \(\gamma_{2m+4}\)。两个绝对双线性式之和不超过 \(2B_z^2G_1\)。指数函数把 score 绝对误差转为乘性误差，最后再乘指数例程自身的误差因子。

若
$$
u\le\frac1{2n_{\rm sc}},\qquad
u\le\frac1{4H_{\rm sc}n_{\rm sc}},\qquad
c_{\exp}u\le\frac12,
$$
其中 H_sc=0 时第二条件删除，则
$$
\boxed{\beta_q\le C_q u,\qquad C_q=4H_{\rm sc}n_{\rm sc}+2c_{\exp}.}
$$
因为 \(\gamma_n\le2nu\)、\(H_{\rm sc}\gamma_n\le1/2\)，且 \(e^x-1\le2x,\ e^x\le2\) 在 0≤x≤1/2 上成立。

归一化后同样有
$$
|\bar C_<-C_<|\le\beta_q C_<,
\quad \bar C_<=H^{-1}\bar Q_<H.
$$
H 在这里用于分析，算法无需实际计算或舍入它。

### 命题 P2：matched-row 的共同分母与 b 系数

令
$$
\zeta_Z=\beta_q+\gamma_T(1+\beta_q),\qquad \zeta_Z<1.
$$
则
$$
|\bar Z_t-Z_t|\le\zeta_Z Z_t,
$$
并且
$$
|\bar a_{ts}-a_{ts}|\le\beta_A a_{ts},\qquad
\boxed{\beta_A=\frac{(1+\beta_q)(1+u)}{1-\zeta_Z}-1.}
$$
对角同样满足这个保守界。若 \(b_t=1-a_{tt}\)，则
$$
\boxed{|\bar b_t-b_t|\le\beta_A+u.}
$$

证明：正和准备误差由权重准备与最多 T−1 次加法组成，使用 gamma_T 是保守上界。除法的分子、分母及最后一次舍入逐项组合得到 beta_A。最后
$$
|\bar b_t-b_t|
\le|\bar a_{tt}-a_{tt}|+u|1-\bar a_{tt}|
\le\beta_A+u.
$$
第一行全部相关误差实际为零。

为了得到 p 的封闭公式，令
$$
C_Z=C_q+4T,\qquad C_A=4C_q+8T+4.
$$
在 \(\beta_q\le C_qu\)、\(C_qu\le1\)、\(u\le1/(2T)\)、\(C_Zu\le1/2\) 下，
$$
\zeta_Z\le C_Zu,\qquad \beta_A\le C_Au.
$$
再要求 \(C_Au\le1\)，即 \(\beta_A\le1\)。

## 4. 层局部舍入界

令 \(e_Y=\|H^{-1}(\bar Y-Y)\|\)。逐字段相对存储时
$$
e_Y\le u\|U\|.
$$

### 命题 P3-source

对 source 的同一个旧浮点快照，令纯算术缺陷
$$
d_{\rm ar}
=H^{-1}\widehat V^{\ell+1}
-\bar C_<\bigl(H^{-1}\bar Y-H^{-1}\widehat V^\ell\bigr).
$$
则逐项
$$
|d_{{\rm ar},t}|
\le\gamma_t\sum_{s<t}\bar C_{ts}
\left|H^{-1}\bar Y_s-H^{-1}\widehat V_s^\ell\right|,
$$
从而
$$
\boxed{\|d_{\rm ar}\|
\le\gamma_T(1+\beta_q)(T-1)
\|H^{-1}(\bar Y-\widehat V^\ell)\|.}
$$

操作计数：n=t−1 个项；每项差值一次舍入，乘法一次舍入，固定顺序 n 项 dot 的乘加路径最多 n 次舍入，加上差值共 n+1=t 次。空和精确为零。故 gamma_T 足够，gamma_{T+1} 亦可保守使用。该界允许严重抵消，因为它相对的是每个真实差值，绝不要求差值相对标签本身准确。

### 命题 P3-row

记
$$
B_A=\left(\sum_{t=1}^{T}\frac{t}{Z_t^2}\right)^{1/2}.
$$
由于 \(C_{ts}\le1\)，
$$
\|(D_Z^{-1}C)_<\|\le
\|D_Z^{-1}C\|_F\le B_A.
$$

令 \(\gamma=\gamma_{T+1}\)、\(\widehat X=H^{-1}\widehat V\)。相对于理想 matched-row 映射，整层缺陷满足
$$
\boxed{\|\delta_\ell\|\le\eta_p\|\widehat X^\ell\|+\zeta_p,}
$$
其中
$$
\boxed{\eta_p=(\beta_A+u)+\beta_A B_A
+\gamma[1+(1+\beta_A)B_A],}
$$
$$
\boxed{\zeta_p=
B_A[\beta_A+\gamma(1+\beta_A)]\|U\|
+(1+\gamma)(1+\beta_A)B_Ae_Y.}
$$

证明：缓存 b 自项及 t−1 个过去项构成 t 个 term，差值、乘法、顺序累加的最坏路径共 t+1 次舍入。因此
$$
\|d_{\rm ar}\|
\le\gamma\{\|\widehat X\|+
(1+\beta_A)B_A[\|U\|+e_Y+\|\widehat X\|]\}.
$$
第一项使用 \(\|\operatorname{diag}\bar b\|\le1\)。系数准备额外给
\((\beta_A+u)\|\widehat X\|+\beta_A B_A(\|U\|+\|\widehat X\|)\)，标签准备给 \((1+\beta_A)B_Ae_Y\)。合并即得。

显式线性常数：在 §3 小量条件、\(u\le1/[2(T+1)]\)、\(\beta_A\le1\)、\(e_Y\le u\|U\|\) 下，
$$
\eta_p\le C_\eta u,\quad
\zeta_p\le C_\zeta u\|U\|,
$$
其中
$$
\boxed{C_\eta=C_A(1+B_A)+1+2(T+1)(1+2B_A),}
$$
$$
\boxed{C_\zeta=B_A[C_A+4(T+1)+4].}
$$

## 5. 任意有限深度的状态反馈闭合

以下抽象命题适用于两种实现，不止是 Duhamel 恒等式。

### 命题 P4：闭合前向误差

设 \(M=I-\widetilde A\)，其中 \(\widetilde A=H^{-1}AH\)。零初始化的精确层为 \(X^\ell\)。假定对 0≤ell≤L 已有
$$
\|X^\ell\|\le R_L.
$$
设两个传播常数满足
$$
\left\|\sum_{j=0}^{n-1}M^{n-1-j}d_j\right\|
\le G_{T,L}\max_{j<n}\|d_j\|,
$$
$$
\left\|e_T^\top\sum_{j=0}^{L-1}M^{L-1-j}d_j\right\|
\le G^{\rm out}_{T,L}\max_{j<L}\|d_j\|.
$$
例如取 \(G_{T,L}=\sum_{k=0}^{L-1}\|M^k\|\) 和
\(G^{\rm out}_{T,L}=\sum_{k=0}^{L-1}\|e_T^\top M^k\|\) 即充分。

若每层
$$
\|\delta_\ell\|\le\eta_p\|\widehat X^\ell\|+\zeta_p,
\qquad \eta_pG_{T,L}<1,
$$
则
$$
\boxed{
\max_{\ell\le L}\|\widehat X^\ell-X^\ell\|
\le\frac{G_{T,L}(\eta_pR_L+\zeta_p)}
{1-\eta_pG_{T,L}},
}
$$
$$
\boxed{
\|\widehat V_T^L-V_T^L\|
\le\sqrt{\kappa_T}\,
\frac{G^{\rm out}_{T,L}(\eta_pR_L+\zeta_p)}
{1-\eta_pG_{T,L}}.
}
$$
中间浮点状态得到同时闭合的界
$$
\boxed{
\max_{\ell\le L}\|\widehat X^\ell\|
\le\frac{R_L+G_{T,L}\zeta_p}
{1-\eta_pG_{T,L}}.
}
$$

证明：令 E 为所有中间层误差的最大值。局部缺陷不超过
\(\eta_p(R_L+E)+\zeta_p\)。传播给
\(E\le G[\eta_p(R_L+E)+\zeta_p]\)，直接移项。随后用相同闭合缺陷界作用于末槽传播常数，得到第二式。第三式由 R_L+E 直接整理。这里没有把未知的计算幅值留在右侧。

若只需要完全通用的有限 L 可计算界，可取
$$
R_L\le\|\widetilde A_<\|\,\|U\|G_{T,L}.
$$
source 还可用 \(\|B^k\|\le\binom{T-1}{k}\)（k≤T−1），从而
$$
G_{T,L}\le
\sum_{k=0}^{\min(L-1,T-1)}\binom{T-1}{k}\le2^{T-1}.
$$
这些是保守一般界，不声称最优。

### matched-row 的显式 p 接口

如另一个已证明的传播命题提供
$$
\|\widetilde M^k\|\le B_T r^{-k},\quad
\|e_T^\top\widetilde M^k\|\le C_T r^{-k},\quad r>1,
$$
令
$$
G_T=B_T\frac r{r-1},\quad G_T^{\rm out}=C_T\frac r{r-1}.
$$
§6 的核 Gram 结构给 \(\|X^*\|\le\|U\|\)，所以
$$
R_L\le(1+B_T)\|U\|\quad\hbox{对所有 L 成立}.
$$
由 P4 和 P3-row，只需
$$
u\le\frac1{2C_\eta G_T},
\quad
u\le
\frac{\varepsilon_{\rm num}}
{2\sqrt{\kappa_T}G_T^{\rm out}
[C_\eta(1+B_T)+C_\zeta]\|U\|},
$$
以及 §3–4 的小量条件，即可对每个 L 保证物理末槽数值误差≤ε_num。

把所有小量条件的倒数汇总为
$$
K_{\rm prep}=
\max\{2,\ 2n_{\rm sc},\ 4H_{\rm sc}n_{\rm sc},\
2c_{\exp},\ C_q,\ 2(T+1),\ 2C_Z,\ C_A\}.
$$
于是一个显式充分有效位数为
$$
\boxed{
p\ge
\left\lceil\log_2
\max\left\{
K_{\rm prep},\
2C_\eta G_T,\
\frac{2\sqrt{\kappa_T}G_T^{\rm out}
[C_\eta(1+B_T)+C_\zeta]\|U\|}
{\varepsilon_{\rm num}}
\right\}\right\rceil.
}
$$
该命题的证明不依赖 B_T、C_T 的来源。可把有限深度 \(G_{T,L}\)、\(G^{out}_{T,L}\)、\(R_L\) 直接代入获得 p(T,L,ε)，而使用全深度界得到对全部 L 的统一精度条件。

[一般传播定理](01_GENERAL_PROPAGATION.md) 已证明以下显式接口：
$$
r=1+(4Z_*)^{-1},\quad b_c=r/(1+r),\quad
P_T=\prod_{j=2}^{T-1}(1-b_c/Z_j)^{-1},
$$
$$
C_T=(20/9)P_T(\sum_sZ_s^2)^{1/2},\quad B_T=\sqrt T C_T,
\quad G_T=B_T(4Z_*+1),\quad G_T^{out}=C_T(4Z_*+1).
$$
将这些已证明的常数代入 P4，得到本文对全部层数的完整精度保障。传播与舍入两部分已分别推导并交叉审读，详见 [复核记录](05_PROOF_REVIEW.md)。

## 6. source 稳定终点的核结构界

### 引理 P5：因果 Gram 矩阵的逆与预测映射

令 \(J=C^{-1}\)、\(S=I-J\)。则
$$
\boxed{\|S\|\le1,\qquad \|J\|\le2,\qquad
\|e_t^\top J\|\le\sqrt2.}
$$

证明（无需可实现标签）：给任意 f，令 r=Jf，且
$$
w_t=\sum_{s\le t}r_s\nu_s,\qquad
p_t=\langle w_{t-1},\nu_t\rangle.
$$
Cr=f 给 \(f_t=p_t+r_t\)。由于 \(\|\nu_t\|=1\)，
$$
\|w_t\|^2-\|w_{t-1}\|^2
=2r_tp_t+r_t^2=f_t^2-p_t^2.
$$
逐 t 相加得到 \(\sum p_t^2\le\sum f_t^2\)。p=Sf，故 S 收缩；J=I−S 给 \(\|J\|\le2\)。S 严格下三角，其第 t 行在坐标 t 为零，因此
$$
\|e_t^\top J\|^2=1+\|e_t^\top S\|^2\le2.
$$
多输出情形在 Hilbert–Schmidt/Frobenius 内积下相同。这个引理也说明 source 与 matched-row 的共同精确固定点
\(X^*=SU\) 满足 \(\|X^*\|\le\|U\|\)。

物理坐标的一个独立推论为
$$
\|Q^{-1}\|_\infty
\le\max_t\left[1+\sqrt{\kappa_t\sum_{s<t}\kappa_s^{-1}}\right]
\le1+\sqrt{(T-1)\kappa_+/\kappa_-}.
$$
后续使用更强的归一化 2 范数版本。

### 命题 P6：结构稳定本身及其精度含义

对 §2.2 的静态、确定性、有限值 source 覆写，零初值时第 t 行自第 t−1 层起恒定，整个前缀自第 T−1 层起恒定。该恒定输出等于使用同一浮点行公式和同一求和顺序的逐行前代结果。

证明：第 1 行从初始就为零。第 t 行只读严格过去行；若这些行从各自 s−1 层起恒定，则第 t−2 层时其输入已全部恒定，第 t−1 层及以后计算同一确定性函数，输出相同。零初值的行 1 稳定为归纳基；任意初始值只保证第 1 层后稳定，故一般上界是 T。

这个事实只保证计算结果停止改变。其接近理想固定点必须由下列前向误差命题证明；有限终止不等于条件数为一或舍入误差为零。

### 命题 P7：source 全部深度尾的明确前向误差

令 \(\widehat V^\dagger\) 为稳定输出。只取前 T−1 项的归一化差值
$$
\bar r_< = H_<^{-1}(\bar Y_<-\widehat V^\dagger_<),
$$
并记理想 source 在线残差为
\(r^*_< = H_<^{-1}(Y_<-V^*_<)\)。
设
$$
R_*=\|r^*_<\|,\qquad e=\|H_<^{-1}(\bar Y_<-Y_<)\|,
$$
$$
\boxed{\rho=(T-1)[\beta_q+\gamma_T(1+\beta_q)].}
$$
若 \(2\rho<1\)，则
$$
\boxed{\|\bar r_<\|\le\frac{R_*+2e}{1-2\rho},}
$$
并且全部 L≥T−1 上
$$
\boxed{
\|\widehat V_T^L-V_T^*\|
\le\sqrt{\kappa_T}\left[
e+\frac{\sqrt2\rho(R_*+2e)}{1-2\rho}\right].
}
$$

证明：稳定浮点行公式可写为
$$
\widehat X^\dagger=B(U+\epsilon-\widehat X^\dagger)+d,
$$
其中
$$
d=(\bar B-B)(U+\epsilon-\widehat X^\dagger)+d_{\rm ar},
\quad \epsilon=H^{-1}(\bar Y-Y),
$$
最后标签占位误差为零。d 只依赖前 T−1 项 residual。由 P3-source 和
\(\|B\|\le T-1\) 得 \(\|d\|\le\rho\|\bar r_<\|\)。
前 T−1 项残差差满足
$$
\bar r_<-r^*_< =J_<(\epsilon_<-d_<).
$$
用 P5 的 \(\|J_<\|\le2\) 得
$$
\|\bar r_<\|\le R_*+2e+2\rho\|\bar r_<\|,
$$
完成幅值闭合。整个输出误差为
$$
\widehat X^\dagger-X^*=S\epsilon+Jd.
$$
用 \(\|e_T^\top S\|\le1,\ \|e_T^\top J\|\le\sqrt2\) 即得末槽式。整个前缀的归一化 Frobenius 误差还满足
$$
\|\widehat X^\dagger-X^*\|
\le e+\frac{2\rho(R_*+2e)}{1-2\rho}.
$$

这里使用的是正确前缀残差能量。若把最后的零占位也当成真实标签再套无噪能量定理，会产生逻辑错误；本证明没有这样做。

对本题的无噪可实现标签，已有 source 能量恒等式给
$$
\boxed{R_*^2=\sum_{s<T}\frac{\|y_s-v_s^*\|^2}{\kappa_s}
\le a_0=\|W_g\|_{\rm HS}^2.}
$$
因而 \(R_*\le\sqrt{a_0}\) 是无需知道末位真实标签的理论上界。这一步是接入历史已证学习定理，不是新的学习结论。即使不调用可实现性，也可用 P5 得到
\(R_*\le2\|U_<\|\)。

### 显式 source 有效位数

令
$$
C_\rho=(T-1)(C_q+4T),\qquad U_< =\|H_<^{-1}Y_<\|.
$$
在 \(\beta_q\le C_qu,\ C_qu\le1,\ u\le1/(2T)\) 下有
\(\rho\le C_\rho u\)。若
$$
C_\rho u\le1/4,
$$
则 P7 进一步给
$$
\boxed{
\|\widehat V_T^L-V_T^*\|
\le\sqrt{\kappa_T}\,u
\bigl[(1+\sqrt2)U_<+2\sqrt2 C_\rho R_*\bigr],
\qquad L\ge T-1.
}
$$
推导：分母≥1/2，并且
\(e+2\sqrt2\rho R_*+4\sqrt2\rho e
\le(1+\sqrt2)e+2\sqrt2\rho R_*\)。

令
$$
K_{\rm src}=
\max\{2,\ 2n_{\rm sc},\ 4H_{\rm sc}n_{\rm sc},\
2c_{\exp},\ C_q,\ 2T,\ 4C_\rho\}.
$$
以下是可直接选取的充分精度：
$$
\boxed{
p\ge\left\lceil\log_2
\max\left\{
K_{\rm src},\
\frac{\sqrt{\kappa_T}
[(1+\sqrt2)U_<+2\sqrt2 C_\rho R_*]}
{\varepsilon_{\rm num}}
\right\}\right\rceil.
}
$$
可取 \(R_*=\sqrt{a_0}\)。对固定字段尺度、固定维度、固定有界 κ 和目标能量，\(C_\rho=O(T^2)\)，而 \(U_<\le \sqrt{T-1}\max_s\|y_s\|/\sqrt{\kappa_-}\)。因此该充分有效位数为 \(O(\log T+\log\varepsilon_{\rm num}^{-1})\)，且对全部 L≥T−1 与 L 无关。

这是有效位数的充分增长量，不等于运行中的指数范围只需 \(O(\log T)\)；下面的暂态范围仍可能随 T 指数增长。

## 7. source 终点精度为何不受早期暂态误差累积支配

P7 通过稳定计算图的三角残差闭合得到结论。每个最终行只依赖已经稳定的严格过去行，早先瞬态在有限个因果层后不再被最终计算图读取。因此不需要用全部早期舍入误差的无符号 Duhamel 和去界终点。

但以下限制不可省略：

1. 静态核、标签、确定性行运算和同步读旧快照是结构稳定的条件。
2. source 单位对角必须在代数层面准确消掉。原双头若仍通过旧自槽做相减，浮点计算图会重新出现自反馈，P6–P7 不自动成立。
3. row(source) 保留 \(1-1/Z_t\) 的自反馈，没有 T−1 的这一结构终止。
4. 稳定输出误差不会一般为零；P7 用核 Gram 结构和小增益证明其大小。
5. 若早期产生 NaN/Inf，即使理想终点精度条件满足，P6 的有限值前提失败。必须同时控制指数范围。

## 8. 动态范围与 gradual underflow

### 8.1 不应把 p 与 exponent range 混为一谈

p 控制相对舍入。最大指数、最小指数控制 overflow/underflow。单凭 p(T,L,ε) 不构成完整机器实现保证。

若采用有渐进下溢的二进制数制，其每次基本运算可以统一满足
$$
|\mathrm{fl}(x)-x|\le u|x|+\lambda,\qquad
\lambda=\tfrac12(\hbox{最小正 subnormal}).
$$
若最小 normal 为 \(2^{e_{\min}}\)，则 \(\lambda=2^{e_{\min}-p}\)。

以下附加界仅允许层迭代运算发生 underflow；核、共同分母 Z、a 权重、缓存 b=fl(1−a_tt) 以及输入标签的准备仍需满足 §3 的相对误差合同（非零基本运算结果为 normal，零结果允许），可用更宽指数范围准备并认证它们。这是明确的准备假设，P8 的层 underflow 常数不包含准备阶段；若准备也使用会下溢的硬件，必须先将其附加误差并入 β_q、β_A、|bbar−b| 及 e，然后再使用 P4/P7。若输入标签本身发生 underflow，只需使用实际认证 e，或用
\(e\le u\|U\|+\lambda\sqrt{d(T-1)/\kappa_-}\)。

### 命题 P8：局部 underflow 项

对 source 令
$$
s_{\rm src}=\max_t\sum_{s<t}\bar q_{ts}
\le(1+\beta_q)(T-1)q_*,
\quad N=T.
$$
对 matched-row 令
$$
s_{\rm row}=\max_t\sum_{s<t}\bar a_{ts}
\le1+\beta_A,\quad N=T+1.
$$
在相应 gamma_N 有定义时，可在上述纯相对误差缺陷界右侧增加
$$
\boxed{\nu_{\rm uf}
=\lambda(1+\gamma_N)(s+2T)
\sqrt{\frac{dT}{\kappa_-}}.}
$$

证明：将每次运算写成精确结果乘以 (1+δ) 再加 η，其中 |δ|≤u，|η|≤λ。source 一项先得 d_s=r_s(1+δ_ds)+η_ds，再得 p_s=qbar_ts r_s(1+δ_ds)(1+δ_ps)+qbar_ts η_ds(1+δ_ps)+η_ps。逐次展开后续顺序加法，真实 r_s 的乘性路径仍最多 N 次舍入，因此相对部分仍由原 gamma_N 界控制。差值舍入 η_ds 的后续系数绝对值至多 qbar_ts(1+gamma_N)；所有来源求和至多 s(1+gamma_N)。source 一行有 n=t−1 个乘法绝对误差和 n−1 个非平凡加法绝对误差；row 再加自项乘法并用 n 次加法，合计最多 2t−1≤2T。每项后续乘性因子绝对值至多 (1+u)^N≤1/(1−Nu)=1+gamma_N。因此一行一坐标的附加物理误差至多 λ(1+gamma_N)(s+2T)。再除以 sqrt(κ_t)，对 T 行、d 坐标取 Frobenius 范数，得到所述 ν_uf。

在 \(\gamma_N\le1,\beta_q\le1,\beta_A\le1\) 下，可进一步用
$$
\nu_{\rm uf}^{src}\le C_{\rm uf}^{src}\lambda,\qquad
C_{\rm uf}^{src}=4\sqrt{dT/\kappa_-}\,[(T-1)q_*+T],
$$
$$
\nu_{\rm uf}^{row}\le C_{\rm uf}^{row}\lambda,\qquad
C_{\rm uf}^{row}=4(T+1)\sqrt{dT/\kappa_-}.
$$

对 P4，直接把 \(\zeta_p\) 换为 \(\zeta_p+\nu_{\rm uf}\)，全部闭合成立。

对 source 终点，证明给
$$
\boxed{
\|\widehat V_T^\dagger-V_T^*\|
\le\sqrt{\kappa_T}\left[
e+\sqrt2\,\frac{\rho(R_*+2e)+\nu_{\rm uf}}{1-2\rho}
\right].
}
$$
因此 \(\rho\le1/4\) 时，
$$
\|\widehat V_T^\dagger-V_T^*\|
\le\sqrt{\kappa_T}
[(1+\sqrt2)e+2\sqrt2\rho R_*+2\sqrt2\nu_{\rm uf}].
$$
例如将相对舍入部分配置为 ε_num/2，再要求
$$
\lambda\le
\frac{\varepsilon_{\rm num}}
{4\sqrt2\sqrt{\kappa_T}C_{\rm uf}^{src}}
$$
即可使总误差≤ε_num。

matched-row 若 \(\eta_pG_T\le1/2\)，underflow 对物理末槽的贡献不超过
\(2\sqrt{\kappa_T}G_T^{out}\nu_{\rm uf}\)。配置相对舍入部分为 ε_num/2，并要求
$$
\lambda\le
\frac{\varepsilon_{\rm num}}
{4\sqrt{\kappa_T}G_T^{out}C_{\rm uf}^{row}},
$$
即足够。把所需 \(\lambda_{\rm req}\) 转为指数条件：
$$
e_{\min}\le\left\lfloor p+\log_2\lambda_{\rm req}\right\rfloor.
$$
若标签准备也允许 underflow，应再将它的 e 项分配到同一容差预算，不能遗漏。

### 8.2 source 全层幅值与充分最大指数

以下用于排除早期暂态溢出，独立于 P7 的终点精度估计。

设 \(\beta_q\le1,\gamma_T\le1\)，令
$$
c=4q_*,\quad
Y_b=\max_{s<T,j}|\bar Y_{s,j}|,\quad
d_{\rm uf}=4\lambda[(T-1)q_*+T].
$$
逐项舍入界给
$$
|\widehat V^{\ell+1}|
\le K(|\bar Y|+|\widehat V^\ell|)+d_{\rm uf}{\bf1},
\quad K=(1+\gamma_T)\bar Q_<,\quad K_{ts}\le c.
$$
K 严格下三角。因此零初值下对全部层数
$$
\boxed{
\|\widehat V^\ell\|_{\max}
\le (Y_b+d_{\rm uf})(1+c)^{T-1}.
}
$$
证明：展开这个正矩阵递推，K^T=0；严格下三角全 1 矩阵的第 t 行路径计数给
\(\sum_{j=0}^{T-1}(K^j{\bf1})_t\le(1+c)^{t-1}\)。

一个覆盖差值、乘积和全部顺序部分和的保守物理幅值上界为
$$
\boxed{
R_{\rm ar}^{src}
=16(1+Tq_*)(Y_b+d_{\rm uf}+\lambda)(1+4q_*)^{T-1}.
}
$$
若所有这些运算的可表示最大有限幅值大于该上界，则通过逐运算/逐层归纳排除 overflow。若 \(\lambda=0,Y_b=0\)，实际运算全为零，可单独处理。

因此在固定 q_* 下，足够的最大二进制指数是 O(T+log(1+Y_b))，而足够有效位数仍可为 O(log T+log ε^{-1})。两种需求控制不同的数值风险。

### 8.3 matched-row 全层幅值与范围

P4 本身给已经闭合的
$$
X_{\max}=
\frac{R_L+G_{T,L}(\zeta_p+\nu_{\rm uf})}
{1-\eta_pG_{T,L}},
\quad
V_{\max}=\sqrt{\kappa_+}X_{\max}.
$$
设 \(Y_b=\|\bar Y\|_{\max}\)。过去系数行和≤2，缓存 b≤1，所以每行差值、乘积及其绝对部分和可由常数倍 \(Y_b+V_{\max}+T\lambda\) 控制。比如
$$
\boxed{R_{\rm ar}^{row}=16(Y_b+V_{\max}+T\lambda)}
$$
为保守充分运算范围。若使用全深度 G_T、R_L，则范围也对所有 L 一致。

核准备还须有单独的有限范围合同。状态和 G 字段本身有限；矩阵向量、双线性式与 score 的绝对规模由 \(B_z,G_1,H_{\rm sc}\) 控制；source 权重在
\([e^{-2R^2-H_{\rm sc}\gamma_n}(1-c_{\exp}u),
  e^{R^2/4+H_{\rm sc}\gamma_n}(1+c_{\exp}u)]\)
内。共同分母不超过
\((1+\gamma_T)[1+(1+\beta_q)(T-1)q_*]\)。
选择指数范围同时容纳这些准备量和相应 \(R_{\rm ar}\)，并使用满足 §2 指数误差合同的 exp 例程，构成完整实现条件。不能把普通硬件的 exp 内部安全性未经核查地当成定理结论。

## 9. 与学习误差、深度误差的接口

令可接受总预测容差为 ε，分配
\(\varepsilon_{\rm learn}+\varepsilon_{\rm depth}+\varepsilon_{\rm num}\le\varepsilon\)。
若已有理论在同一理想前缀上保证
$$
\|V_T^*-y_T\|\le\varepsilon_{\rm learn},\qquad
\|V_T^L-V_T^*\|\le\varepsilon_{\rm depth},
$$
本文的 p 与范围条件保证
$$
\|\widehat V_T^L-y_T\|
\le\varepsilon_{\rm learn}+\varepsilon_{\rm depth}+\varepsilon_{\rm num}.
$$
source 在规定零初值的 L≥T−1 上，精确深度误差为零，且 P7 对整个 L 尾给相同精度保证。matched-row 的深度由其已证定理选择，再用 P4 的有限深度或全深度传播常数接入。

输入准备舍入已经计入 numerical 部分。这些结果没有引入物理或观测噪声，没有把计算层数当作新标签数，也没有把浮点固定点误称为未知真实目标。

## 10. 审查提示

需要独立审查的关键点：

- score 的 \(2m+4\) 计数与指数例程的明确相对误差合同；
- matched-row b 的绝对误差项 \(\beta_A+u\)，不能偷换为相对 b 的误差；
- source 空和、单位对角消除、同步旧快照与 T−1/T 的区别；
- P5 的收缩是 \(S=I-C^{-1}\)，不是声称 source 层矩阵 \(I-C\) 收缩；
- source 终点闭合只对前 T−1 个真实已见残差调用无噪能量预算；
- 传播常数属于另外的数学输入，P4 已将状态幅值与舍入反馈闭合，不能删去小增益分母；
- 有效位数、上溢范围和下溢绝对项是三个不同要求。

## 11. 保留旧自槽的 source 双头路径：直接精度接口

为覆盖源论文的双头残差计算，另外固定以下算术顺序：先计算过去标签头 $P_t=\operatorname{seqsum}_{s<t}\mathrm{fl}(\bar q_{ts}\bar Y_s)$，再计算预测头 $N_t=\operatorname{seqsum}_{s\le t}\mathrm{fl}(\bar q_{ts}\widehat V_s)$，最后按历史实现计算 $\widehat V_t^+=\mathrm{fl}(\mathrm{fl}(\widehat V_t-N_t)+P_t)$。两头共享静态权重，$\bar q_{tt}=1$；初值为零。另一种括号顺序 $\mathrm{fl}(\widehat V_t+\mathrm{fl}(P_t-N_t))$ 也由下述相同常数覆盖。

这是与 source 实数映射一致的另一个浮点计算图。其局部误差仍由实际理想 source 矩阵传播。设

$$
a_T=\sqrt{T(T+1)/2},\qquad b_T=\sqrt{T(T-1)/2},\qquad
\gamma=\gamma_{T+3}.
$$

直接展开两个头的乘加路径和最后两次加减，归一化算术缺陷至多

$$
\gamma\{\|\widehat X\|+(1+\beta_q)[a_T\|\widehat X\|+b_T(\|U\|+e_Y)]\}.
$$

证明中每个头的项至多经历 $T$ 次 dot 乘加舍入以及最后两次加减；取 $\gamma_{T+3}$ 保守覆盖全部乘性路径。额外旧自槽项的系数偏差也被该 $\gamma$ 控制。准备误差的精确实数映射仍是 $\bar C_<(\bar U-\widehat X)$，故只需对过去系数计入准备偏差。合并给

$$
\eta_p^{\rm dual}=\beta_qb_T+\gamma[1+(1+\beta_q)a_T],
$$

$$
\zeta_p^{\rm dual}=b_T[\beta_q+\gamma(1+\beta_q)]\|U\|
+(1+\gamma)(1+\beta_q)b_Te_Y.
$$

取 $\beta_q\le C_qu\le1$、$u\le1/[2(T+3)]$、$e_Y\le u\|U\|$，便有

$$
\eta_p^{\rm dual}\le C_\eta^{\rm dual}u,\qquad
\zeta_p^{\rm dual}\le C_\zeta^{\rm dual}u\|U\|,
$$

$$
C_\eta^{\rm dual}=C_qb_T+2(T+3)(1+2a_T),\qquad
C_\zeta^{\rm dual}=b_T[C_q+4(T+3)+4].
$$

使用 [01 的 source 路径界](01_GENERAL_PROPAGATION.md)，可取

$$
G=G^{\rm out}=2^{T-1},\qquad
B_{\rm src}=\max_{0\le k<T}\binom{T-1}k,\qquad
\mathcal V=(1+B_{\rm src})\|U\|.
$$

因此命题 P4 给出全部层数上的前向误差，并有明确充分条件

$$
u\le\min\left\{\frac1{2C_\eta^{\rm dual}G},
\frac{\varepsilon_{\rm num}}
{2\sqrt{\kappa_T}G[C_\eta^{\rm dual}(1+B_{\rm src})+C_\zeta^{\rm dual}]\|U\|}\right\},
$$

再加准备的小量条件与运算范围条件。有限深度时可把 $G$ 换成有限路径和，得到相应 $p(T,L,\varepsilon)$。这个一般充分界保留了自槽舍入影响；严格过去覆写采用 [03](03_SOURCE_STRUCTURAL_PRECISION.md) 的更强终点保障。

允许下溢时，两个头每行的绝对误差项可以使用

$$
\nu_{\rm dual}=\lambda(1+\gamma_{T+3})(4T+2)\sqrt{dT/\kappa_{\min}},
$$

因为此算术图没有预先计算差值，每个乘法、加法及最后加减的绝对误差后续只乘舍入因子；一行最多 $4T+2$ 个此类来源。将 $\zeta_p^{\rm dual}$ 换为 $\zeta_p^{\rm dual}+\nu_{\rm dual}$ 即可，标签与核准备误差仍按各自入口处理。中间幅值由 P4 的已闭合状态界及两个头的绝对求和界给出。
