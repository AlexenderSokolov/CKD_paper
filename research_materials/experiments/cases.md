# 09｜实例与反例

← [08｜实验与后续研究](README.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [10｜原论文与新增成果](../reference/original-paper.md) →

[返回首页](../README.md) · [理论主线](../theory/01_representation.md) · [实现与深度](../theory/07_realization.md) · [实验与证据](README.md) · [状态与勘误](../reference/versions-and-open-questions.md) · [来源](../provenance/README.md)

这里收录主线使用的具体实例。每张卡先给出**身份、结果与用途**，展开后可查参数、精确计算和数据来源。同一轨迹的换核、换目标或行归一化变体分别登记，便于把一个数字准确接回它支持的命题。


## CASE-INDEX｜实例导航与共同记号

| 实例 | 核心结果 |
|---|---|
| CASE-LIN3 / CASE-AFF3 | 同三周期换特征：raw 从 $9/7$ 残差变为零残差 |
| CASE-AFF6 | 六周期 affine：raw 残差 $\pm4/5$，source 修复 |
| CASE-GAP12 | 满秩 source AR(2)：预测残差趋零，算子范数趋正值 |
| CASE-SHARED / CASE-G-METRIC | 共享指数核族 / 原图线性度量控制 |
| CASE-A5 | 常值共享轨迹的固定深度精确终止边界 |
| CASE-EXP-PER | 相异有限周期点上的指数核零残差控制 |
| CASE-PE-SLOW / CASE-PE-LONG / CASE-PE-CONST | 平均覆盖、窗口 PE 与恢复的三个边界 |
| CASE-GAP-CE03 / CASE-GAP-CE04 | 指数核截断观测 / 有限维严格缺口反例 |


<a name="page-detail-01"></a>

<details>
<summary>更新前残差、两种投影与范数约定</summary>


未另写时，$p_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$、$W_0=0$。两种在线表达为

$$
\text{raw: }v_t^*=\frac{W_{t-1}\phi_t}{\kappa_t},\quad
r_t=y_t-v_t^*,\quad W_t=W_{t-1}+r_t\phi_t^*;
$$

$$
\text{source: }v_t^*=W_{t-1}\phi_t,\quad
r_t=y_t-v_t^*,\quad W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*.
$$

$r_t$ 一律在**更新前**计算。两种规则都是正交投影，当前约束目标分别为 $\kappa_ty_t$ 与 $y_t$；更新后恒等式分别是 $W_t\phi_t=\kappa_ty_t$、$W_t\phi_t=y_t$。预测一致性由更新前残差判断。

有限前缀长度为 $T$、网络层数为 $\ell$、在线累计访问时间为 $t$。算子误差统一为 $E_t=W_g-W_t$；源文件若用相反差值，范数相同而矩阵符号相反。Fig12 的 $\lambda$ 是**范数极限**，预算缺口 $\Delta$ 是**平方 HS 误差极限**。

精确等式、解析证明与截断数值在各卡内分别标明；归档标题中的 `counterexample` 沿用其文件身份。


</details>


## CASE-LIN3｜原三周期的 $9/7$ 残差

**身份。** $x_{t+1}=-x_t-x_{t-1}$，$(x_0,x_1)=(1,2)$；齐次线性核，raw 规则。

**结果。** 缩放标签与二维线性特征不相容，更新前残差趋向 $9/7$。固定前缀的深度迭代收敛到这一固定点。

**用途。** 原稿 Proposition 2 的失败机制，与 CASE-AFF3 的同轨迹成功控制、CASE-G-METRIC 的几何修复成对阅读。


<a name="page-detail-02"></a>

<details>
<summary>完整身份与 $9/7$ 的精确计算</summary>


$A_1=A_2=-1$，$W_0=0$；$K(p,q)=p^\top q$，$\phi=p\in\mathbb R^2$，无 row-normalization。一个周期为

$$
p=((2,1),(-3,2),(1,-3)),\quad y=(-3,1,2),
$$

$$
\kappa=(5,13,10),\quad h=D_\kappa y=(-15,13,20),\quad W_g=(-1,-1).
$$

残差为 $r_t=y_t-W_{t-1}p_t/\kappa_t$，按标量绝对值记录。原稿固定前缀深度步长为 $\eta=1/13$；每个固定 $T$ 随 $\ell\to\infty$ 收敛。Fig.1 记录 **400 个**固定点预测位置。

三个输入满足 $p_1+p_2+p_3=0$，而 $h_1+h_2+h_3=18$。因此缩放标签离开特征评价值域。Gram 矩阵为

$$
G=\begin{pmatrix}5&-4&-1\\-4&13&-9\\-1&-9&10\end{pmatrix}.
$$

在周期稳态，净更新 $\sum_{i=1}^3r_ip_i=0$。输入之间唯一的线性关系由 $(1,1,1)$ 张成，所以 $r_1=r_2=r_3=\rho$。把周期三步写成 $h=\Phi_PW_{\rm start}^{\top}+(D+L)r$，其中 $D=\operatorname{diag}G$、$L$ 为 $G$ 的严格下三角部分，左乘 $(1,1,1)$ 得

$$
4r_{3m+2}+10r_{3m+3}=18,\qquad 14\rho=18,\qquad \rho=\frac97.
$$

周期映射为仿射压缩，R04 的周期初态行为 $(-310/49,-430/49)$。source 控制保留同一线性核、把约束目标恢复为 $y$；CASE-G-METRIC 则改变几何。这里的失败条件由具体低秩特征与缩放标签共同给出。

来源：[原稿 Proposition 2 与附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；[实验页 EXP-01](README.md)；[T3 档案](../provenance/modules/periodic-compatibility-r04.md) `T3/results.json` 的 `A_9_7_linear`。


</details>


## CASE-AFF3｜同三周期增加常数特征后的成功控制

**身份。** 保留 CASE-LIN3 的轨迹与初态，改用 $K(p,q)=1+p^\top q$，仍执行 raw。

**结果。** 三个 affine 特征行满秩，缩放标签可实现，周期更新前残差为 $(0,0,0)$；raw 稳态行为 $(6,-8,-8)$。

**用途。** 隔离特征评价值域的作用：非常数自核可以与正确的周期预测同时出现。


<a name="page-detail-03"></a>

<details>
<summary>满秩计算、插值行与参数含义</summary>


$A_1=A_2=-1$，$(x_0,x_1)=(1,2)$，$W_0=0$；$\phi=(1,p_1,p_2)\in\mathbb R^3$，无 row-normalization。目标 $y=(-3,1,2)$，自核 $\kappa=(6,14,11)$，raw 约束为 $h=(-18,14,22)$；真实目标行为 $W_g=(0,-1,-1)$。

评价矩阵与行列式为

$$
\Phi_P=\begin{pmatrix}1&2&1\\1&-3&2\\1&1&-3\end{pmatrix},\qquad
\det\Phi_P=21\ne0.
$$

故 $\operatorname{rank}\Phi_P=3=P$。直接代入 $W_{\rm raw}=(6,-8,-8)$ 得

$$
\Phi_PW_{\rm raw}^{\top}=(-18,14,22)^\top=h.
$$

raw 的预测器用当前 $\kappa_t$ 除回，所以得到零预测残差；其参数对应缩放目标，真实 $W_g$ 对应原目标。结论对象是 **3 相周期稳态的更新前残差**，有限前缀层数另行研究。

来源：[T3 档案](../provenance/modules/periodic-compatibility-r04.md) `T3/{results.json,counterexamples.json,T3_REPORT.md}`，`A_prime_9_7_affine` / CE-02；与 [CASE-LIN3](cases.md) 对照。真实行的源误写见页末 CASE-AFF3-ERR。


</details>


## CASE-AFF6｜六周期 affine 的 $\pm4/5$ 与 source 修复

**身份。** $x_{t+1}=x_t-x_{t-1}$，$(x_0,x_1)=(2,1)$；affine 核，raw/source 共用轨迹、标签与零初值。

**结果。** raw 稳态残差交替为 $\pm4/5$，六步精确映射严格收缩；source 残差趋零，归档加权预算为 2。

**用途。** 支持同核目标校正机制，也展示加深至固定点后仍可保留目标预测偏差。


<a name="page-detail-04"></a>

<details>
<summary>完整轨迹、六步有理矩阵与残差证书</summary>


$A_1=1,A_2=-1$，$W_0=0$；$K(p,q)=1+p^\top q$，$\phi=(1,p)$，raw/source 均无 row-normalization。周期数据为

$$
p=((1,2),(-1,1),(-2,-1),(-1,-2),(1,-1),(2,1)),
$$

$$
y=(-1,-2,-1,1,2,1),\quad \kappa=(6,3,6,6,3,6),
$$

$$
W_g=(0,1,-1),\qquad h=(-6,-6,-6,6,6,6).
$$

source 约束目标为原 $y$。两者记录更新前标量残差；source 预算使用 $\sum r_t^2/\kappa_t$。在线 CSV 长度为 **$T=600$**；有限层网格另取 raw $\eta=.25$、source $\eta=1$，包含 $T=24,\ell\le512$。

记 $S_n$ 为每个周期开始前参数行的转置。由六次 raw 更新得到 $S_{n+1}=MS_n+c$，精确矩阵为

$$
M=\begin{pmatrix}
-1399/11664&1151/11664&31/2916\\
31/2916&-359/2916&41/729\\
1151/11664&1721/11664&-359/2916
\end{pmatrix},\qquad
c=\begin{pmatrix}113/1944\\2407/486\\-7705/1944\end{pmatrix}.
$$

逐行或逐列求绝对值和得

$$
\lVert M\rVert_\infty=\lVert M\rVert_1=\frac{359}{972}<1,\qquad
(I-M)\begin{pmatrix}2/5\\64/15\\-44/15\end{pmatrix}=c.
$$

唯一周期初态因此为 $(2/5,64/15,-44/15)$。按上述六个输入代入，残差精确等于

$$
(-4/5,4/5,-4/5,4/5,-4/5,4/5).
$$

affine 特征 rank 为 **3**，周期为 **6**。严格收缩把有限矩阵证书连接到渐近周期；600 步浮点轨迹提供附加一致性。AFFINE_DEEP 中，深度误差趋零时，目标预测误差趋向该前缀的固定点残差。此卡的结论限于登记的轨迹与算法。

来源：[R03 脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/matched_affine_counterexample.py)；[实验档案](../provenance/modules/experiments-r03.md) `R03/D_experiments/outputs/affine_counterexample.{csv,json}`；[T3 档案](../provenance/modules/periodic-compatibility-r04.md) `B_pm4_5_affine`。


</details>



<a name="page-detail-05"></a>

<details>
<summary>CASE-AFF6-LIN · 同轨迹的 homogeneous-linear 变体</summary>


只去掉常数特征、保留六周期轨迹，得到 $\kappa=(5,2,5,5,2,5)$。R04 精确结果为残差 $(-1,1,-1,1,-1,1)$，周期初态 $(10/3,-5/3)$。来源为[T3 档案](../provenance/modules/periodic-compatibility-r04.md) `B_prime_pm4_5_linear`。R03 的旧数值与采用规则见页末。


</details>


## CASE-GAP12｜满秩 source AR(2) 的预测与恢复分离

**身份。** $x_{t+1}=\frac65x_t-\frac15x_{t-1}$，$(x_0,x_1)=(3/10,1)$；source 线性核，在线投影步长 1。

**结果。** 更新前 $r_t\to0$，而 $\lVert E_t\rVert_2\downarrow\lambda\approx0.4871488244649378679$。R04 候选解析证明给出 $\lambda>364/(545\sqrt2)$ 及可计算夹逼。

**用途。** 前两条 pair 已满秩，仍保留单遍投影误差；这把数据可辨识性与算法恢复条件区分开。


<a name="page-detail-06"></a>

<details>
<summary>轨迹、满秩与预算的精确计算</summary>


闭式为 $x_t=47/40-(7/8)5^{-t}$，$W_0=0$。核 $K(p,q)=p^\top q$，$\phi=p\in\mathbb R^2$，source-only，无 row-normalization。真实行为 $W_*=(6/5,-1/5)$，$r_t=y_t-W_{t-1}p_t$，$E_t=W_*-W_t\in\mathbb R^{1\times2}$。

$$
p_1=(1,3/10),\quad p_2=(57/50,1),\quad
\det[p_1\ p_2]=1-\frac3{10}\frac{57}{50}=\frac{329}{500}\ne0.
$$

全 pair span 为 $\mathbb R^2$。本例的 Euclidean 行范数、谱范数与 Frobenius 范数相同。令 $u_t=p_t/\sqrt{\kappa_t}$，则

$$
E_t=E_{t-1}(I-u_tu_t^\top),\qquad
\sum_{s=1}^t\frac{r_s^2}{\kappa_s}
=\frac{37}{25}-\lVert E_t\rVert_2^2.
$$

旧公开诊断用 $T=400$；R02 高精度 CSV 有 **120 行**；R03 B1 包含有限层/row 变体及固定点 $T$-sweep。公开终值预算约 **1.242686**，与正算子误差满足同一账本。

设 $w=(1,-1)^\top/\sqrt2$，极限为

$$
E_t\longrightarrow\lambda w^\top,\qquad
W_t\longrightarrow(0.8555337627738,0.1444662372262).
$$

该极限是 $1\times2$ 行向量，$\lambda$ 是范数；预算中的极限扣除项为 $\lambda^2$。

来源：[公开诊断](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/residual_operator_summary.json)；[实验页 EXP-04/05](README.md)。


</details>



<a name="page-detail-07"></a>

<details>
<summary>候选解析证明：首步坐标、余弦乘积与严格夹逼</summary>


取 $v=(1,1)^\top/\sqrt2$、$w=(1,-1)^\top/\sqrt2$，写 $p_t=\alpha_tv+\beta_tw$，$u_t=k_tv+s_tw$，$E_t=A_tv^\top+B_tw^\top$。投影代数给出

$$
A_t=s_t^2A_{t-1}-k_ts_tB_{t-1},\qquad
B_t=k_t^2B_{t-1}-k_ts_tA_{t-1}.
$$

其中 $A_0=1/\sqrt2$、$B_0=7/(5\sqrt2)$，首步

$$
k_1^2=\frac{169}{218},\quad k_1s_1=\frac{91}{218},\quad s_1^2=\frac{49}{218},
$$

$$
A_1=-\frac{196}{545\sqrt2},\qquad
B_1=\frac{364}{545\sqrt2},\qquad
\lVert E_1\rVert_2=\frac{28\sqrt{109}}{545}.
$$

R04 的归纳利用 $s_t/s_{t-1}<1/5$ 与 $k_tk_{t-1}\ge169/218>1/5$，得到 $A_t<0$、$B_t\ge B_1$；进一步得到 $B_t\uparrow\lambda$、$A_t\to0$。方向角 $\theta_t=\operatorname{atan2}(\beta_t,\alpha_t)$ 递减至零。二维投影给

$$
\lVert E_t\rVert_2=\lVert E_1\rVert_2
\prod_{s=1}^{t-1}\left|\cos(\theta_{s+1}-\theta_s)\right|.
$$

转角平方和有限，乘积保留正值。坐标界 $|A_t|\le(7\sqrt{37}/65)5^{-(t-1)}$ 又给出

$$
B_t\le\lambda\le\lVert E_t\rVert_2,\qquad
0\le\lVert E_t\rVert_2-B_t
=\frac{A_t^2}{\lVert E_t\rVert_2+B_t}
\le11.4\,25^{-t}.
$$

因此可用有理坐标逐步夹逼极限。$364/(545\sqrt2)$ 在首步坐标 $B_1$ 取到；范数极限的下界严格大于它。完整归纳、误差界及审签状态见[T1C 档案](../provenance/modules/operator-depth-r04.md) `T1C/{statement.md,proof.md,ERRATA.md,results.json}` 与[状态页](../reference/versions-and-open-questions.md)。


</details>


## CASE-SHARED｜共享 $G_\tau$ 族的统一预算

**身份。** $Q\in O(d)$，$A_2=Q$、$A_1=\tau(Q-I)$，$|\tau|<1$；度量指数核与 source 规则。

**结果。** 单位能量轨迹自核为 $e$，残差平方和上界为 $ed/(1-\tau^2)$。每个前缀 $T$ 用深度 $T$ 的构造，参数只依赖 $d,\tau$。

**用途。** 把共享二阶几何接到 $Q$ 无关的预测预算与网络族；原尺度和归一化尺度分别登记。


<a name="page-detail-08"></a>

<details>
<summary>几何、表示范数与两个尺度的计算</summary>


$p_1\ne0$，$s_\tau^2=p_1^\top G_\tau p_1$，

$$
G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\qquad
C^\top G_\tau C=G_\tau.
$$

核 $K_G(p,q)=e^{p^\top G_\tau q}$。取 $R^\top R=G_\tau$、$B_Q=[\tau(Q-I)\ Q]$，指数特征的一次块投影记为 $\pi_1$，则 $W_g=B_QR^{-1}\pi_1$。令 $A=\tau(Q-I)$，有

$$
G_\tau^{-1}=\frac1{1-\tau^2}
\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix},
$$

$$
B_QG_\tau^{-1}B_Q^\top
=\frac{AA^\top+I-\tau(AQ^\top+QA^\top)}{1-\tau^2}
=\frac{I}{1-\tau^2},
$$

因为 $AA^\top=\tau^2(2I-Q-Q^\top)$、$AQ^\top+QA^\top=\tau(2I-Q-Q^\top)$。取迹得 $\lVert W_g\rVert_{\rm HS}^2=d/(1-\tau^2)$。

| 运行尺度 | 目标与自核 | 残差平方和上界 |
|---|---|---|
| 先除以 $s_\tau$ 的单位能量输入 | $\bar x_{t+1}$；$\kappa=e$ | $ed/(1-\tau^2)$ |
| 原尺度输入与其指数核 | $x_{t+1}$；$\kappa=e^{s_\tau^2}$ | $e^{s_\tau^2}d/(1-\tau^2)$ |

两种尺度对应不同的指数核矩阵。若运行单位能量协议后把预测乘回 $s_\tau$，输出残差平方和界相应乘 $s_\tau^2$。

Cor2 使用 exact tokens、source-only 指数头、$\eta=1$，每个 $T$ 使用深度 $T$；row-softmax 另列为有限层变体。Cor2 的范围为固定 $0<|\tau|<1$，几何分类本身允许 $\tau=0$。$Q=I$ 或 $\tau=0$ 时第一 lag 系数为零；展示两 lag 同时作用时需选非退化参数。

Table1 在 $d=4$、三个 $\tau$、每个 **16 个** $Q$/初态上核对恒等式。该表承担构造核验；高维预测性能、训练识别 $Q$ 与算子恢复由各自协议回答。

来源：[原稿共享几何与协议](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；[Cor2 档案](../provenance/modules/attention-realization-r02.md)；[来源目录](../provenance/README.md) `R02/C_budget_scale/`；[实现页 IMP-05](../theory/07_realization.md)。


</details>


## CASE-G-METRIC｜原 Fig.1 的线性度量控制

**身份。** $d=1,\tau=1/2,Q=-1$，三周期初态 $(x_0,x_1)=(1,2)$；线性度量核 $p^\top G_{1/2}q$，raw 规则。

**结果。** 自核恒为 7，raw 约束目标为 $7y$，常比例标签可实现。

**用途。** 展示共享几何对原反例的修复，对应 Fig.1 的 `metric` 曲线。


<a name="page-detail-09"></a>

<details>
<summary>线性 metric 与两种指数尺度的身份</summary>


实际使用特征 $Rp$、$R^\top R=G_{1/2}$，输入保留原能量。三个 pair 的 $p^\top G_{1/2}p$ 都等于 **7**，故周期约束 $Wp=7y$ 可由原坐标行 $(-7,-7)$ 实现。

本图登记的是线性 metric 自核 **7**。若在原能量上改用指数核，自核为 $e^7$；若先归一化至单位能量再用指数核，自核为 $e$。后两者属于 CASE-SHARED 的尺度协议。

来源：[原稿共享几何与协议](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；[实验页 EXP-01](README.md)；[T3 档案](../provenance/modules/periodic-compatibility-r04.md) CK-14。


</details>


## CASE-A5｜常值轨迹的固定深度边界

**身份。** $d=1,Q=1,A_1=0,A_2=1$，$x_0=x_1=a=[2(1+\tau)]^{-1/2}$；source-only、步长 1、零预测初值。

**结果。** $[v^{(\ell)}-v^*]_t=(-1)^{\ell+1}a\binom{t-2}{\ell}$。任意固定 $\ell$ 取 $T=\ell+2$，末位误差绝对值为 $a$；本族在 $T-1$ 层精确终止。

**用途。** 明确“每个 $T$ 配置相应深度”的量词，并给出可精确核对的深度误差；R03 已核对 **117 项**。


<a name="page-detail-10"></a>

<details>
<summary>从全 1 下三角矩阵到二项式公式</summary>


$|\tau|<1$，度量指数核的 source-corrected 分数全为零，$L_{ts}=\mathbf1_{s\le t}$；$\eta=1$，$v^0=0$。真实下一状态恒为 $a$，三角右端使用 $\widehat y_s=a$（$s<T$），$\widehat y_T$ 未使用。对象是 $v^{(\ell)}-v^*$ 的坐标或最大范数。

固定点方程 $Lv^*=(L-I)\widehat y$ 逐行相减给出

$$
v^*=a(0,1,\ldots,1)^\top,\qquad
v_t^*=\widehat y_{t-1}\quad(t\ge2).
$$

写 $L=I+N$，其中 $N_{ij}=\mathbf1_{i>j}$。层误差满足

$$
v^{(\ell)}-v^*=(-N)^\ell(-v^*).
$$

严格递增中间索引的计数给出

$$
(N^\ell)_{ij}=\binom{i-j-1}{\ell-1}\quad(i-j\ge\ell),
$$

其余位置为零。对 $j=2,\ldots,t-\ell$ 求和并用曲棍球棒恒等式，得到

$$
[v^{(\ell)}-v^*]_t
=(-1)^{\ell+1}a\sum_{j=2}^{t-\ell}\binom{t-j-1}{\ell-1}
=(-1)^{\ell+1}a\binom{t-2}{\ell}.
$$

公式适用于 $T\ge2,\ell\ge1,2\le t\le T$，约定越界二项式为零。取 $T=\ell+2$ 得末位绝对误差 $a$；取 $\ell=T-1$ 则全向量为零。适用条件是常值轨迹、全 1 下三角矩阵、零初值与步长 1。

完整证明见[IMP-06](../theory/07_realization.md)；来源：[T1C 档案](../provenance/modules/operator-depth-r04.md) `T1C/proof.md` §8–9、`ERRATA.md`；[实验档案](../provenance/modules/experiments-r03.md) `R03/D_experiments/outputs/a5_exact_check.csv`。


</details>



<a name="page-detail-11"></a>

<details>
<summary>CASE-A5-ALIGN · 读出对齐与 conditional 的含义</summary>


R04 定义 D1 为全向量固定点精确终止，D2 为前 $T-1$ 位与固定点相等。$T=6,\ell=4$ 时

$$
v^{(4)}-v^*=(0,0,0,0,0,-a),
$$

所以 D2 成立而 D1 失败。固定点实际读出为 $v_t^*=\widehat y_{t-1}$；更换标签对齐后，末位也可能对应已观察标签。常值轨迹无法区分这些语义，R04 将这项分离标为 **`conditional`**。引用时保留“与固定点相等”的定义，真实下一状态的预测结论另按读出核对。


</details>


## CASE-EXP-PER｜指数核的有限周期成功控制

**身份。** 两两相异的有限点 $p^{(1)},\ldots,p^{(P)}$ 按固定顺序周期重复，$K_G(p,q)=e^{p^\top Gq}$、$G\succ0$；raw 规则。

**结果。** 严格正定 Gram 阵使任意周期缩放标签可插值，周期稳态更新前残差为零。R04 对 $P=3,5$ 的检查给出 $10^{-16}$ 量级残差。

**用途。** 为周期可实现性判据提供正面控制，定位线性/affine 低秩反例的适用边界。


<a name="page-detail-12"></a>

<details>
<summary>Gram 可逆性、插值与检查范围</summary>


$W_0=0$，目标 $y_t=W_g\phi_t$，无额外 row-normalization。残差为 $y_t-W_{t-1}\phi_t/\kappa_t$。严格正定性使有限 Gram 阵 $G_P$ 可逆；给定 $h=D_\kappa y$，取核展开系数 $\alpha=G_P^{-1}h$ 即得到逐点插值。评价矩阵满行秩，再结合周期投影结论，得到周期稳态零残差。

R04 CK-05 核对 $P=3,5$ 的浮点满秩与零残差。误差对象为有限周期残差向量的坐标最大值等；本卡登记一般周期特征输入，未指定统一 AR(2) 系数或有限网络深度。非周期情形另行分析。含重复点时先按相异点合并并核对标签一致性，特征秩按合并后的评价矩阵计算。

来源：[T3 档案](../provenance/modules/periodic-compatibility-r04.md) `T3/results.json` CK-05、`proof.md`、`limitations.md`；[EXP-06](README.md)；推广状态见[状态页](../reference/versions-and-open-questions.md)。


</details>


## CASE-PE-SLOW｜慢转方向中的平均覆盖与恢复

**身份。** 抽象二维单位特征方向，线性核、source 投影；SLOW4 与 SLOW8 分别采用长度 $4^k$、$8^k$ 的旋转块。

**结果。** 两者都有长期平均覆盖而缺少一致固定窗口 PE。SLOW8 配合 $E_0=e_2^\top$ 保留正误差；SLOW4 用于覆盖条件的分离。

**用途。** 说明平均覆盖与窗口覆盖回答不同问题，并给出平均覆盖不足以保证恢复的具体初值。


<a name="page-detail-13"></a>

<details>
<summary>SLOW4 / SLOW8 的构造与余弦乘积</summary>


$u_t\in\mathbb R^2$ 为单位方向，$\kappa_t=1$，$P_t=I-u_tu_t^\top$，行误差按

$$
E_t=E_{t-1}P_t=E_0P_1\cdots P_t
$$

递推，使用谱/行 Euclidean 范数。时间为累计访问次数；本构造无 row-normalization、无网络深度，输入身份是抽象方向序列。

**SLOW4。** 第 $k$ 块长 $N_k=4^k$，依次访问角度 $2\pi j/N_k$，$j=0,\ldots,N_k-1$。每整块 Gram 等于 $(N_k/2)I$，长期前缀平均最小特征值有正下界。任意固定窗口长度 $L$ 在晚期块中均能遇到任意接近共线的方向，故一致滑动窗口 Gram 下界失败。这分离 PE-2 与 PE-3/5；第一块有正交相邻方向，因此该变体专用于条件分离。

**SLOW8。** 改取 $N_k=8^k$，首方向 $u_1=e_1$、初误差 $E_0=e_2^\top$。相邻转角避开正交零因子，误差范数为相邻法向夹角余弦的乘积。块内转角平方总和满足

$$
\sum_k N_k\left(\frac{2\pi}{N_k}\right)^2
=4\pi^2\sum_k\frac1{N_k}<\infty,
$$

块间转角平方和也有限，故余弦乘积保留正值。取 $W_0=0,W_g=e_2^\top,y_t=W_gu_t$ 即为线性可实现 source 问题。这里给出构造与候选证明，尚无对应训练或 AR(2) 相邻 pair 实验。

来源：[来源目录](../provenance/README.md) `R04/T1A/{statement.md,proof.md}` §4.3；初误差及乘序修正见页末 CASE-PE-SLOW-ERR。


</details>


## CASE-PE-LONG｜长驻留方向仍可恢复

**身份。** 第 $k\ge2$ 块先重复 $k$ 次 $e_1$，再重复 $k$ 次 $u_k=((k-1)/k,\sqrt{2k-1}/k)$；source 线性投影。

**结果。** 每个固定窗口长度都会遇到秩 1 窗口；完成第 $K$ 块后，误差上界为 $\lVert E_0\rVert/K\to0$。

**用途。** 说明一致窗口 PE 是恢复的充分条件之一，其必要性由这个构造排除。


<a name="page-detail-14"></a>

<details>
<summary>块乘子与望远镜上界</summary>


输入为抽象单位方向，$\kappa=1$，无 row-normalization；可取 $E_0=e_2^\top$、$W_0=0,W_g=E_0$、$y_t=W_gu_t$。行误差 $E_t=E_{t-1}P_t$，$K$ 为已完成的块编号。

重复同一方向的投影满足 $P^k=P$，因此第 $k$ 块乘子为 $P_{e_1}P_{u_k}$。二维秩一投影的乘积范数为方向夹角余弦，故

$$
\lVert P_{e_1}P_{u_k}\rVert_2
=\frac{k-1}{k},\qquad
\lVert E\rVert_2
\le\lVert E_0\rVert_2\prod_{k=2}^{K}\frac{k-1}{k}
=\frac{\lVert E_0\rVert_2}{K}.
$$

任意固定 $L$ 在足够长的 $e_1$ 驻留段遇到秩 1 窗口，因此 PE-3/5 失败。该结论引用构造与候选证明；逐块预测原始数据尚未提供。它与 CASE-PE-SLOW 分别对应窗口条件的非必要性、平均条件的不充分性。

来源：[来源目录](../provenance/README.md) `R04/T1A/proof.md` §4.4、`statement.md` R6；旧摘要的等号口径见页末。


</details>


## CASE-PE-CONST｜常值 AR 的预测与系数识别

**身份。** $A_1=3/2,A_2=-1/2$，$x_0=x_1=1$；source 线性核与零初值。

**结果。** 一步得到 $W_1=(1/2,1/2)$，此后预测残差为零；真实 $W_*=(3/2,-1/2)$，误差范数为 $\sqrt2$。

**用途。** 数据只覆盖一个方向，展示恢复问题中轨道覆盖条件的作用；与 CASE-GAP12 的满秩数据相对照。


<a name="page-detail-15"></a>

<details>
<summary>一步更新、误差方向与数据可辨识性</summary>


$x_t\equiv1$、$p_t=(1,1)$、$y_t=1$，$\kappa=2$，无 row-normalization。首步 $r_1=1$，所以

$$
W_1=0+\frac12(1,1)=(1/2,1/2),\qquad
r_t=0\quad(t\ge2).
$$

统一用 $E=W_*-W$，则

$$
E_t=(1,-1),\qquad \lVert E_t\rVert_2=\sqrt2.
$$

窗口 Gram 始终秩 1，全空间 PE 失败；两组系数对该数据给出相同标签。本卡比较更新前逐样本预测与真实系数范数，有限层网络及前缀训练性能另行定义。

来源：[来源目录](../provenance/README.md) `R04/T1A/statement.md` §7（X3）及相关精确检查；源文件差值符号见页末。


</details>


## CASE-GAP-CE03｜指数核：解析投影距离与截断缺口观测

**身份。** $p_t=(1,2^{-t})$，$t\ge1$，指数核 $e^{p^\top q}$，source，目标 $y_t=1$。

**结果。** 解析投影距离为 $1-e^{-1}\approx0.6321205588$；400 步特征截断计算观察到缺口约 **0.7071718039**，更新前残差趋近浮点零。

**用途。** 研究一般指数核 source 投影的非周期边界，并把可解析量与待认证的数值极限分别保留。


<a name="page-detail-16"></a>

<details>
<summary>解析投影量的推导与截断协议</summary>


$G=I_2$，$p_1=(1,1/2)$；$W_g$ 为指数特征一次块首坐标泛函，$\lVert W_g\rVert_{\rm HS}^2=1$。$W_0=0$，无 row-normalization，$r_t=1-W_{t-1}\phi(p_t)$，$\kappa_t=e^{1+4^{-t}}$。记

$$
V=\overline{\operatorname{span}}\{\phi(p_t)\},\qquad
\Delta=\lim_t\lVert W_g-W_t\rVert_{\rm HS}^2.
$$

自核有界且目标有限范数可实现，source 预算给出 $r_t\to0$。令 $p_\infty=(1,0)$、$\nu_\infty=\phi(p_\infty)/\sqrt e$，用 $e_1$ 表示一次块首坐标向量。特征连续性给 $\nu_\infty\in V$，而对每个 $t$，

$$
\left\langle e_1-e^{-1/2}\nu_\infty,\phi(p_t)\right\rangle
=1-e^{-1}e^{p_\infty^\top p_t}=0.
$$

因此 $e_1-e^{-1/2}\nu_\infty\in V^\perp$，正交分解得到

$$
\lVert W_g(I-P_V)\rVert_{\rm HS}^2
=1-e^{-1}\approx0.6321205588.
$$

数值协议以总次数 **$M=10,12,14,16$** 截断多项式特征，每次 **$T=400$**。$M=14,16$ 均报告 $\Delta_N\approx0.7071718039$，在报告精度内稳定。脚本分母保留完整自核 $e^{p_t^\top p_t}$，预算两侧做浮点容差比较；有限 $M$ 的更新因此使用完整核分母与截断特征。无限维截断尾项尚缺严格误差证书，$0.7071718$ 保留数值标签。

输入为非周期收敛特征序列，未满足同一标量 AR(2) 相邻 pair 的跨时一致性；$G=I$ 的首坐标目标亦非 shared companion 的 $B_Q$。本卡范围为一般指数核 source 投影，无网络层数或 AR 训练协议。

来源：[来源目录](../provenance/README.md) `R04/T1B/{counterexamples.py,counterexamples.log,limitations.md,proof.md}` CE-03；[状态页](../reference/versions-and-open-questions.md)。原机制解释的修正见页末 CASE-GAP-CE03-ERR。


</details>


## CASE-GAP-CE04｜满空间慢旋转的严格正缺口

**身份。** $\mathcal H=\mathbb R^2$，$\nu_t=(\cos\theta_t,\sin\theta_t)$，$\theta_1=0$，$\theta_{t+1}-\theta_t=2^{-(t+1)}$；线性核与 source。

**结果。** 前两方向已张成 $V=\mathbb R^2$，仍有 $\Delta=\prod_{j\ge2}\cos^2(2^{-j})\approx0.9193953883>0$。

**用途。** 给出无投影积收敛前提时，单凭目标落在观测空间无法保证预算耗尽的严格反例。


<a name="page-detail-17"></a>

<details>
<summary>二维投影乘积、正性与闭式计算</summary>


$\phi_t=\nu_t$，$\kappa=1$，$W_0=0$，$W_g=e_2^\top$，$y_t=\sin\theta_t$，无 row-normalization。raw 在 $\kappa=1$ 时与 source 同式。更新前残差为 $r_t=y_t-W_{t-1}\nu_t$，$E_t\in\mathbb R^{1\times2}$，$\Delta$ 为平方范数极限；此卡无 AR 系数或网络深度设定。

首方向 $\nu_1=e_1$ 与 $E_0=e_2^\top$ 正交，首步误差不变。之后每次投影把误差范数乘以相邻方向夹角的余弦，故

$$
\lVert E_t\rVert_2^2=\prod_{j=2}^{t}\cos^2(2^{-j}),\qquad
\Delta=\prod_{j\ge2}\cos^2(2^{-j})>0.
$$

正性由转角平方可和且各因子为正得到。倍角恒等式还给出一项直接计算：

$$
\prod_{j=2}^{n}\cos(2^{-j})
=\frac{\sin(1/2)}{2^{n-1}\sin(2^{-n})}
\longrightarrow2\sin(1/2),
$$

$$
\Delta=4\sin^2(1/2)=2(1-\cos1)\approx0.9193953883.
$$

该闭式由既有余弦乘积等价化简而来，保留同一归一化 $\kappa=1$、初误差 $E_0=e_2^\top$ 和平方误差缺口 $\Delta$。归档模拟为 **$N=200$**，用于数值一致性。由于 $V=\mathbb R^2$，有 $\operatorname{ran}(W_g^*)\subseteq V$、$\lVert W_g(I-P_V)\rVert=0$，但投影积未趋向 $P_{V^\perp}=0$。因此需要保留投影积条件，才能使用 `$\Delta=0\iff\operatorname{ran}(W_g^*)\subseteq V$` 一类判据。

本例缺口是初始目标平方范数为 1 时的平方误差极限；CASE-GAP12 的 $\lambda\approx0.4871$ 则来自另一轨迹的范数极限。

来源：[来源目录](../provenance/README.md) `R04/T1B/counterexamples.py` 的 `ce04()`、`counterexamples.log`、`proof.md` CE-04。上面的倍角化简补全了乘积到数值的计算。


</details>


## CASE-AUDIT｜引用与版本沿革


<a name="page-detail-18"></a>

<details>
<summary>跨例引用时保留的身份字段</summary>


| 内容 | 引用方式 |
|---|---|
| Fig.1 / Fig12 | Fig.1：normalization 三曲线；Fig12：预测残差与算子分离 |
| raw / 无分母指数头 | raw 指隐含目标规则；无 row 分母的指数头仍可实现 source |
| $9/7$ / $\pm4/5$ / $\pm1$ | 随各自轨迹与核引用 |
| 自核 7 / $e$ / $e^7$ | 分别对应线性 metric、单位能量指数、原尺度指数协议 |
| 更新后插值 / 更新前预测 | 前者是投影恒等式，后者衡量预测一致性 |
| $\lambda$ / $\Delta$ / projection gap | 分别为范数极限、平方误差极限、指定投影距离 |
| 数据 rank / 窗口 PE / 算子恢复 | 分别登记可辨识性、局部覆盖条件与算法结果 |
| 有限检查 / 解析证明 / 截断数值 | 按每一条具体结果保留证据级别与前提 |

新增实例复用本页字段，分配稳定 ID，并回链[理论](../theory/01_representation.md)、[实验](README.md)和[勘误](../reference/versions-and-open-questions.md)。修改核、初态、读出或归一化时保留旧卡，新变体单列。


</details>



<a name="page-detail-19"></a>

<details>
<summary>源版本冲突与当前采用表达</summary>


以下记录统一回链[状态与勘误](../reference/versions-and-open-questions.md)，原档案按冻结版本保留。

**CASE-AFF3-ERR。** R04 `T3_REPORT.md` §7 等位置写真实行 `W_g=(0,1,-1)`。轨迹目标是 $-p_1-p_2$，应为 **$(0,-1,-1)$**：旧行在 $(2,1)$ 上给 1，真实目标为 $-3$。此文字修正保持 $h$、Gram、rank、raw 稳态行及零残差结果。

**CASE-AFF6-LIN 的数值沿革。** R03 边注写“$\pm2/3$”；R04 精确 JSON 给同六周期 homogeneous-linear 残差 **$\pm1$**。affine 主例采用 **$\pm4/5$**。

**CASE-GAP12-ERR。** 旧句以“更新后 $W_tp_t=y_t$”论证预测一致。当前论证使用更新前残差 $r_t$ 与精确账本。$364/(545\sqrt2)$ 是首步误差坐标可取到的下界，范数极限的锐值为 $\lambda$；误差行极限写 **$\lambda w^\top\in\mathbb R^{1\times2}$**，旧写法 $\lambda ww^\top\in\mathbb R^{2\times2}$ 属维度误写。预算缺口的空间解释依赖投影积条件。

**CASE-PE-SLOW-ERR。** R04 `T1A/proof.md` §4.3 一处将行递推换成反向积，并将非恢复写成“任意 $E_0\ne0$”。采用顺序 **$E_t=E_0P_1\cdots P_t$**，存在性反例固定 **$E_0=e_2^\top$**；若初误差平行首方向，首步归零。

**CASE-PE-LONG。** 旧摘要的 $\lVert E_K\rVert=1/K$ 采用为由次乘性推出的**上界** $\lVert E\rVert\le\lVert E_0\rVert/K$。

**CASE-PE-CONST。** 原 T1A 写 `(-1,1)`，对应相反差值；本页统一 $E=W_*-W$ 后为 **$(1,-1)$**，范数仍为 $\sqrt2$。

**CASE-GAP-CE03-ERR。** 原文曾把额外误差解释为在 $V^\perp$ 上继续改变。每个 $P_t$ 在 $V^\perp$ 上恒等，且 $W_t$ 在该空间上恒为零；若严格确认总缺口超过 $\lVert W_gP_{V^\perp}\rVert^2$，多出的误差位于 **$V$ 内尚未恢复部分**。当前截断数值与待认证状态保留。

**CASE-GAP-CE04。** 原文末将极限投影积与 $I$ 比较。本例恢复要求的比较对象为 **$P_{V^\perp}=0$**，正缺口对应投影积未趋向零。


</details>

---

← [08｜实验与后续研究](README.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [10｜原论文与新增成果](../reference/original-paper.md) →
