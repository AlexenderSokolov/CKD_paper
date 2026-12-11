# A2 基础稿 v01：非作者逐式审阅

审阅日期：2026-12-11。审阅者：非作者 Codex 席，chat_18a433b9-7978-8b69-c173-20bb5a345730。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。本席未参与作者 @pulsar 的本稿撰写。

**裁定：PASS（限定范围的解析接受）。接受内域局部极值二择、整数 $\sigma>2$ 的无穷近饱和、指定合法固定实现的匹配峰值子列、所述 $d\ge4$ 几何下的极值非空性，以及冻结族上式 (7) 与式 (8) 的条件等价。式 (9) 在已说明的近物理极点条件下成立。未发现这些声明域内的硬缺式，无需改动冻结原稿。式 (8) 对每个大整数的可行性仍未证明，故不据此接受原 A-FAMILY 的全域匹配率。**

本次按 02_RESEARCH_PLAN.md §4、05_SOURCE_GUIDE.md §7，审读基础稿与实际依赖，逐式复推关键估计。既有 quartz 对抗回执用于核对同版与范围，裁定依据为下面的独立推导。未审覆盖稿或半整数稿，未运行原实验、检查脚本或新参数扫描。历史记忆只提醒冻结族和峰值／逐整数量词的区别，公式与版本均以本次直接输入核验。

## 1. 冻结版本与核验输入

共享根记为 P：
E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/。

记 W=P/sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work，
R=W/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266。

所有下列哈希为实测 SHA-256。

| 输入 | 哈希 |
|---|---|
| R/pulsar/A2/proof_v01.md | 7d443885699728345838b6257c6b37771de0b78d1350582a5252a05589c2af7f |
| R/pulsar/A2/manifest_v01.json | 728e2eba28ba7427565fb834a2f4bcc77076ca1af096e3cca2ff871733415002 |
| R/reviews/A2-extremal-v01/adversarial-quartz/review.md | 075742ddba669181b5c49dcddf76f419f5c36a321b240c75d2111de6990ac7e6 |
| 同目录 receipt.json | 95c365be2c15dc3dcd1420adc0d839d0ac4021acfe01f1a12d1dda2c86022ce1 |
| W/inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |
| W/outputs/theory/A_L2_two_frequency_target_tail_remainders.md，以下记 FS | ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301 |
| W/outputs/continuation_20261209/run07/arithmetic/primitive_shell_v01.md | 22c7b9d6368f73b36c88b620d4eeefa5e53c0a8fa9835482ad3a283de4013019 |
| W/outputs/continuation_20261209/run08/arithmetic/critical_primitive_v01.md | 340849125c8f388bc1e3a41e4436c967a81f7e00f055be6a044884f2991db43e |

作者 manifest 所列 10 项依赖逐项重算哈希，10/10 相符，包括原合同、任务卡、注册表与 run07/run08 集成文件。已有对抗回执绑定相同正文哈希及作者提交 514def727b060a3c3fdb6b26c2d9ee60db1cb1c1。

本次重点实际审读 A1 §2 的谱质量及物理系数、FS (2)–(4)、(7)–(10)，primitive-shell 的记录间隙和删带推导、critical-primitive §7 的几何构造，以及原合同 §10.1。采用既有 FS 的真实无限谱—Hardy 尾定理为依赖，核对其调用条件；本回执不另行签发 FS 整稿的新审阅。

任务入口实测哈希：
02_RESEARCH_PLAN.md 为 26e4ff82489782ea0c6811a87f4b71a76d80d284f1c9bb7c521cd7fe0241dfa1；
05_SOURCE_GUIDE.md 为 e1daa52c76fdb0d3a24fb15f8673af23e1c495f22de278131c26354766d2e181。
背景07导读及 arithmetic_review.md 已读与本次范围相关部分，其哈希分别为 dc522c6121394bb8117ea714c5b1d51124a77076b7c6b0e94035a6091a262f69、7709dc22079b0ec279bc87a7889ae63ad161fe244ccd6127981ae936fa2fb9fe。

## 2. 算术极值：式 (1)–(4)

### 2.1 局部仿射、活跃集和记录间隙

固定 $\sigma>2$、$\alpha\in U$、$b(\alpha)=\kappa>0$。若 $h\cdot\alpha$ 是有理数，取其分母倍频即可使某非零整数形式取整数，违反共同下界。因此 $1,\alpha_1,\alpha_2$ 有理独立；整数和半整数拐点均被排除。每条活跃约束在共同小邻域中仿射，梯度为 $H(h)^\sigma s_hh$。

若高度趋无穷的下极限严格大于 $\kappa$，取尾部固定间隙，再对有限低高度约束取最小正间隙，得非空有限活跃集 J 及式 (2) 的统一 $\epsilon>0$。不需要假设整个无限下确界在邻域内连续。

删带所用记录间隙不依赖严格见证 $b>\kappa$。独立复核如下：若最终 $m_R\le CR^{-\sigma}$，令 $H_n$ 为严格纪录高度，误差为 $e_n$，则
$$
\kappa H_n^{-\sigma}\le e_n\le C(H_{n+1}-1)^{-\sigma}.
$$
于是相邻高度比有界。纪录无限延续，因为某坐标无理；相邻整数三元组 $(h_n,p_n)$ 独立，否则较大高度对应的绝对误差不可能严格下降。对连续三组，从最后一列减去前两列与 $\alpha$ 的线性组合，整数行列式成为 $O(H_n^{2-\sigma})\to0$，最终为零。相邻对始终独立，故晚期三元组落在同一有理平面。

其叉积是该平面固定原始整数法向量的非零整数倍。把最后坐标换为 $h_n\cdot\alpha$，叉积改变 $O(H_n^{1-\sigma})=o(1)$，并平行于 $(-\alpha,1)$，或为零。若两直线不同，非零整数倍到后一条直线的距离有固定正下界，矛盾；若相同，则迫使 $\alpha$ 有理，亦矛盾。因此 $\limsup R^\sigma m_R=\infty$，可在先定任意大 $B_0$ 后继续选择无界 R。原稿这一调用成立。

### 2.2 共同提升方向和高高度删带

若 $0\notin\operatorname{conv}\{s_hh:h\in J\}$，严格分离给所有活跃约束的共同正斜率。有限性允许固定 $\lambda,\eta>0$，使内方块 $Q'_r$ 上式 (3) 成立。

非活跃低高度的绝对距离损失不超过 $2Rr$。原稿选择
$$
2Rr\le\frac{\epsilon}{2(\kappa+\epsilon)}m_R
$$
后，因每个原距离至少为 $m_R$，有
$$
a_h(\beta)\ge
a_h(\alpha)\left(1-\frac{\epsilon}{2(\kappa+\epsilon)}\right)
\ge\kappa+\epsilon/2.
$$
这验证了低高度统一余量，避免把缩放后的损失错误地直接估为 $2Rr$。再取 $\eta r\le\epsilon/2$ 即可与活跃项共用目标 $\kappa_r=\kappa+\eta r$。

对壳 $H<H(h)\le2H$，命中方块的坏带要求原相位距至多 $5rH$。当 $rH\le1$，用边长 $T=(rH)^{-1/\sigma}$ 的系数小方块分组，同块两系数之差高度至多 T，共同下界给圆上相位分离至少 $\kappa rH$。故每块候选 $O_\kappa(1)$，总数至多
$$
C_\kappa(rH^{\sigma+1})^{2/\sigma}.
$$
每条带的相对面积至多 $C\kappa_rH^{-\sigma}/(rH)$，壳代价为 $C_\kappa(rH^{\sigma+1})^{2/\sigma-1}$。当 $rH>1$，横切多周期后壳代价为 $O(H^{2-\sigma})$。两组 dyadic 求和给式 (4)：
$$
C_{\kappa,\sigma}B_0^{2/\sigma-1}+O_\sigma(r^{\sigma-2}).
$$
因 $2/\sigma-1<0$、$\sigma-2>0$，可以先定足够大 $B_0$，再沿允许 R 取大，使总面积严格小于 $Q'_r/Q_r=\lambda^2$。$\kappa_r\le1$ 可由高度一约束给 $\kappa\le1/2$，再取小 r 保证。故存在避开全部高高度开带的点，且 $b(\beta)\ge\kappa+\eta r$，反驳局部极大。

### 2.3 有限平衡和整数指数

所以在没有尾饱和时，$0$ 属于活跃有符号整数向量的凸包。最小支撑给 2 或 3 个仿射独立向量，归一化组合系数为正有理数。注意这里平衡的是 $s_ih_i$；梯度中的正因子 $H_i^\sigma$ 不改变是否存在正平衡。加权活跃等号直接给
$$
0-\sum_iq_is_ip_i=\kappa\sum_iq_iH_i^{-\sigma},
$$
即式 (1)。若参与的 $H_i^\sigma$ 均有理，便有 $\kappa\in\mathbb Q$，继而 $h_i\cdot\alpha\in\mathbb Q$，与正 b 矛盾。故整数 $\sigma>2$ 的内部局部极大点必尾饱和。

反方向也成立：在共同仿射邻域中，平衡向量的有符号斜率不可能全部正，至少一条活跃约束不超过 $\kappa$，因此 b 局部不超过 $\kappa$。接受原稿的非严格局部极大表述。非整数指数的有限平衡没有被本论证一概排除。

## 3. 合法伴随几何、物理系数和式 (5)–(6)

尾饱和提供无界 h，使式 (5) 成立；不提供相邻高度比、密度或指定质量窗。

取实现该频率的同一实际伴随矩阵与度量。令 $F=G^{-1/2}$，上下块行为 P、Q，$O=G^{1/2}C_{\rm sys}G^{-1/2}$。由 $C_{\rm sys}F=FO$ 的底行和顶行分别得
$$
QO=P,\qquad BF=PO.
$$
在每个 O 不变正交旋转平面 $E_i$ 上，右乘 O 保持 Hilbert–Schmidt 范数，所以
$$
\|BF|_{E_i}\|_{\rm HS}^2
=\|P|_{E_i}\|_{\rm HS}^2
=\|Q|_{E_i}\|_{\rm HS}^2
=\tfrac12\|F|_{E_i}\|_{\rm HS}^2
\in[1/g_+,1/g_-].
$$
此式确保真实物理投影非消失，不能用任意观测向量代替。

两个白化半径取 $r_-$、其他分量取零后，经 F 反白化得到合法相邻状态。A1 §2 给
$$
\|v_{\pm e_i}\|^2
=e^{-2r_-^2}\frac{r_-^2}{4}\|BF|_{E_i}\|_{\rm HS}^2>0.
$$
所有初相仅引入单位模相位因子，不损失此下界。由投影恒等式
$$
V^2=\sum_{a\in E}\|v_a\|^2/p_a,\qquad V\le L
$$
得 $V$ 共同正下界。任意允许半径、常值分量时，统一系数下界仍成立，例如
$$
\|v_{\pm e_i}\|^2\ge
e^{-(c_+^2+2r_+^2)}r_-^2/(4g_+).
$$
质量 $p_a$ 在有限 E 上也共同有正下界。这同时验证归一化与绝对平方误差族上确界的同域常数比较。

令 $a=-e_1,k=a+h,K=H(k)\asymp H(h)$。角距 $t\asymp_{\mathcal P}K^{-\sigma}$；FS 给位移 $O(p_k)=o(t)$、$cp_kK^{-2\sigma}\le\delta_k\le Cp_k$。五个物理角之间的低高度频距为统一正数，故其余物理分子为 $O_{\mathcal P}(V)$，a 项至少为 $c_{\mathcal P}V/t$。充分大 K 时三角不等式保证
$$
\|B_{\rm phys}(z_k)\|\ge c_{\mathcal P}VK^\sigma.
$$
这里同一固定系统承担整个序列，未重新选择系统。

取 $N_k=\lceil\delta_k^{-1}\rceil$。FS 的双侧阶乘质量界和径向界给 $\log N_k\asymp K\log K$，因此 $M_{N_k}\asymp K$。并有
$$
1\le N_k\delta_k\le1+\delta_k,\qquad
(1+\delta_k)^{-N_k}\ge e^{-(1+\delta_k)}.
$$
代入 FS (7) 的真实单点下界，得到基础稿式 (6)。$\delta_k\to0$ 允许抽取严格递增 $N_k$；统一上界由 FS 给出，故接受同一固定实现的正且有限的满幂 limsup。此结论只保证峰值子列。

## 4. 极值非空和有限截断

在 $d\ge4,L^2\ge d/g_+$、其余元组约束合法时，critical-primitive §7 的构造可直接使用：$G=g_+I,A_1=0$，$A_2$ 在两个分离输出坐标对上取角 $4\pi\alpha_i$ 的旋转，其他块为恒等。整个伴随矩阵正交，读出平方范数为 $d/g_+$。状态子空间
$$
v\longmapsto(R_iv,v)/\sqrt2
$$
上实现角 $2\pi\alpha_i$。因此所有频率均几何可实现，有理独立两频属于 U；允许半径和零常值可在此前几何上实现。

b 是连续约束的下确界，故上半连续并在紧环面取最大值。高度 j 有 $8j$ 个向量，坏带总测度至多 $16c\sum j^{1-\sigma}$；取小正 c 使其小于 1，即有 $\kappa_*>0$。最大化点因正 b 而有理独立。故此几何下算术非空范围为 $0<\kappa\le\kappa_*$。

有限截断 $b_R$ 单调下降。取各截断最大化点的紧致子列，对任一固定 h 传极限，给 $\max b_R\downarrow\kappa_*$。整数 $\sigma>2$ 时若某截断已等于 $\kappa_*$，全局最大化点同时局部最大化有限约束最小值；有限平衡和上一节的有理性矛盾排除此事。因此每个有限截断都严格高估真实极值。以上均为解析结论，没有用有限样本向无限高度外推。

## 5. 式 (7)–(9) 的可引用条件

本节是供后续独立覆盖稿审阅引用的接口说明。

固定一次合法非空元组
$$
\mathcal P=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma),\quad
0<r_-\le r_+,\quad\kappa>0,\quad\sigma>2.
$$
成员始终满足原真实守恒伴随、实际 G、读出、两半径和常值约束，且对全部非零整数 h 有共同算术下界。令
$$
X=M_N,\quad
p_k=e^{-r_1^2-r_2^2}I_{|k_1|}(r_1^2)I_{|k_2|}(r_2^2),\quad
\zeta_k=e^{2\pi ik\cdot\alpha}.
$$
$N$ 为实际已用标签数，$v_a$ 为 A1 的真实物理系数，$E=\{0,\pm e_1,\pm e_2\}$，$V^2=\sum_E\|v_a\|^2/p_a$。相位因子与常值分量均按原对象保留。

接受的等价命题是
$$
\begin{aligned}
&\exists c>0,N_0\quad
\forall N\in\mathbb Z,\ N\ge N_0:\quad
\sup_{\mathfrak F_2(\mathcal P),V>0}ND_N^2/V^2\ge cX^{2\sigma}\\
&\quad\Longleftrightarrow\\
&\exists u,C>0,N_1\quad
\forall N\in\mathbb Z,\ N\ge N_1:\quad
\exists\,\text{同族合法成员},\,a\in E,\,k\ne a:\\
&\hspace{22mm}
\|v_a\|/V\ge u,\quad
|\zeta_k-\zeta_a|\le CX^{-\sigma},\quad
uX^{2\sigma}\le Np_k\le CX^{2\sigma}.
\end{aligned}
$$
常数和整数阈值可依固定元组及所要求的下界常数，不能随 N 改变。成员、a、k 允许随 N 选择。式 (8) 并不要求 a 为非零索引：若 a=0，则必须仍满足实际 $\|v_0\|/V\ge u$，不能凭潜在支撑含 0 就忽略物理系数条件。

式 (9)
$$
\delta_k\asymp_{\mathcal P,u,C}p_k|\zeta_k-\zeta_a|^2
$$
只在本推导抽出的、或式 (8) 提供的近物理极点情形使用：$H(k)\asymp X$、$t=|\zeta_k-\zeta_a|\asymp X^{-\sigma}$，冻结的正半径下界及有限上界保证 $p_a$ 下界（允许 $r_-<r_+$），FS 零点阈值及统一余量已经满足。它不是对所有谱原子无条件成立的径向公式；任意原子只能先用 FS 的较宽双侧径向界。

### 5.1 必要方向逐式检查

由式 (7) 的上确界，每个大 N 可选达到一半下界的同族成员，无需求上确界取到。FS (2)、(8) 对冻结族的余项一致，故可限于主谱
$$
\mathcal J_N=\{k:p_k<N^{-4/5},\ H(k)\le8X\},\qquad H(k)\asymp X.
$$
有限物理和用 Cauchy–Schwarz 上界，得到原稿的
$$
ND_N^2/V^2\le C_{\mathcal P}
\sum_{k\in\mathcal J_N}f_k\sum_{a\in E}w_{a,k}+o(1),
$$
$$
f_k=N\delta_k(1+\delta_k)^{-N},\quad
w_{a,k}=\frac{\|v_a\|^2}{V^2|1-z_k\bar\zeta_a|^2}.
$$
主谱有 $\delta_k\le1$，故 $f_k\le y e^{-y/2}$，$y=N\delta_k$，共同有界。零点角位移 $O(N^{-4/5})$ 远小于共同角分离 $cX^{-\sigma}$。按到物理角的短弧距排序（左右两侧改变常数即可），有
$$
w_{a,k}\le C_{\mathcal P}X^{2\sigma}/j_a(k)^2.
$$
秩 $>J$ 的总贡献至多 $C_{\mathcal P}X^{2\sigma}/J$。先固定大 J，剩余至多 $5J$ 对之一满足 $f_kw_{a,k}\gtrsim X^{2\sigma}$。因为两因子分别有上界 $C$、$CX^{2\sigma}$，两因子也各有正下界量级：
$$
f_k\gtrsim1,\qquad w_{a,k}\gtrsim X^{2\sigma}.
$$
第一项将 $N\delta_k$ 限在固定正下界与有限上界之间；第二项连同分母下界 $cX^{-\sigma}$ 和 $\|v_a\|/V\le1$，给物理系数比例下界及 $|1-z_k\bar\zeta_a|\lesssim X^{-\sigma}$。移回 $\zeta_k$ 得 $t\lesssim X^{-\sigma}$；共同频距补上 $t\gtrsim X^{-\sigma}$。

为从径向窗转质量窗，必须重建背景，而不能直接将 $\delta_k$ 换成 $p_k$。在 FS (4) 的背景中分离 a 项。对 $l\ne a,H(l)\le\log H(k)$，三角不等式和到 a 的频距给逆弦距至多 $C_{\mathcal P}(1+H(l))^\sigma$，乘阶乘质量后可和；对 $\log H(k)<H(l)\le6H(k)$，逆弦距至多 $C_{\mathcal P}H(k)^\sigma$，由阶乘尾吸收。因此
$$
b_k=\frac{p_a}{1-\zeta_k\bar\zeta_a}+O_{\mathcal P}(1),\qquad
|b_k|\asymp t^{-1}.
$$
FS (4) 的 $1-\tau_{6H(k)}-p_k$ 有正下界且相对误差趋零，遂给式 (9)。结合 $N\delta_k\asymp1$、$t^2\asymp X^{-2\sigma}$，得到式 (8) 的质量窗 $Np_k\asymp X^{2\sigma}$。必要方向成立。

### 5.2 充分方向逐式检查

若给定式 (8)，则
$$
\log(1/p_k)=\log N-2\sigma\log X+O(1).
$$
FS 的双侧阶乘界迫使 $H(k)\asymp X$，因而 k 进入大原子零点定理的合法域；还满足 $p_k<N^{-4/5}$。角距共同下界给 $t\asymp X^{-\sigma}$，上节背景估计重用，得到式 (9)，从而 $N\delta_k\asymp1$。

$\|v_a\|/V\ge u$、位移 $O(p_k)=o(t)$ 及其他物理角统一分离保证
$$
\|B_{\rm phys}(z_k)\|\ge c_{\mathcal P,u,C}VX^\sigma.
$$
这是主物理项压过其余 $O_{\mathcal P}(V)$ 项的三角不等式，未假设带符号项自动相加。FS (7) 的真实单点下界给
$$
ND_N^2/V^2\ge
c\,N\delta_k(1+\delta_k)^{-N}X^{2\sigma}
\ge c'X^{2\sigma}.
$$
充分方向成立。全族 $0<v_{\min}\le V\le L$，所以同一等价也可用于绝对平方误差的满幂族下界，仅改变共同常数。

## 6. 可用命题、证据身份和第一项未完成工作

| 项目 | 本次裁定 | 引用时必须保留 |
|---|---|---|
| 内域局部极大二择、有限平衡式 (1) | 接受 | $\alpha\in U,b(\alpha)=\kappa>0,\sigma>2$ |
| 整数指数排除有限平衡 | 接受 | 整数 $\sigma>2$；更一般仅在参与的 $H_i^\sigma$ 均有理时 |
| 高高度删带式 (2)–(4) | 接受 | 先定 $B_0$，再沿无界记录间隙取 R；$\sigma>2$ |
| 尾饱和式 (5) → 同一系统峰值式 (6) | 接受 | 合法固定实现、物理系数非零；仅峰值子列 |
| 极值非空、截断上逼近 | 接受 | 指定 $d\ge4,L^2\ge d/g_+$ 几何；严格高估另需整数指数 |
| 满幂逐整数族下界式 (7) ⇔ 联合窗式 (8) | 接受条件等价 | 同一冻结元组；每个大整数都需合法见证；共同 u、C |
| 径向—质量转换式 (9) | 接受近极点公式 | 角距 $\asymp X^{-\sigma}$、高度 $\asymp X$、合法物理支撑及冻结的正半径上下界（允许半径变化） |
| 原 A-FAMILY 全域匹配率 | 仍未解决 | 未证明剩余元组中式 (8) 的逐整数可行性 |

解析证据：本回执第 2–5 节及绑定的 FS/A1/几何依赖。小样本证据：本次未采用、未生成、未复算有限样本；作者其他 checks/ 证书不在本次签核范围。任何有限壳核验均不能替代这里的全高度和逐整数量词。

冻结稿声明范围内的首个硬缺式：未发现。必要的数学修正：无。为后续覆盖稿提供的最小引用规范，是连同第 5 节列出的对象、统一常数、逐 N 见证及近极点条件一起引用式 (7)–(9)。

第一项尚需新数学的工作是：在一个已经冻结的剩余参数族中，证明式 (8) 对每个充分大整数可行，或证明其在同一对象无界尺度上失败并另给匹配率。内部极值只给无穷近饱和，不能自行完成质量窗配对。几何边界专属域、非整数有限平衡分类和 $\sigma=2$ 余域仍保留；本回执不审覆盖稿，也不关闭其余父题。

