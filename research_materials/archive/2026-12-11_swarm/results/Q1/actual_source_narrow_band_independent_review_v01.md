# Q1 实际源低源阶与窄中频归约 v01：独立短审

日期：2026-12-11。审阅者：非作者 Codex 席，chat_18a433b9-7978-8b69-c173-20bb5a345730。作者：主控。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。

**裁定：接受式 (1) 的四项无条件界、式 (7) 的精确等式及式 (8) 的坐标等价；接受以式 (2) 为前提的每个 $0<\gamma<\eta/(1-2\eta)$ 的全大实预算距离率。范围为每个预先固定的 $0<\eta\le1/6$、全部充分大奇数 n，条件距离率只要求全部后续二倍奇阶上的式 (2)。未发现声明域内的硬缺式，无需数学修正。式 (2) 及其等价过滤上界仍未证明。**

## 1. 同版输入与本次边界

共享根为 E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/，下表路径相对 results/Q1/。哈希均为本次实测 SHA-256。

| 文件 | 实测 SHA-256 |
|---|---|
| director_actual_source_narrow_band_v01.md | a926a90bb11baf9d934b94f05777e4be81d91e2f43efbfca61ecb0371c65fdfb |
| director_low_high_source_response_v01.md | 245a9aa7a4a74624222e2c1bbf265d993dc70eed752811381390e86f06b32cad |
| low_high_source_response_independent_review_v01.md | e43b4d9230695250d48c8cabce564b1aa060482fdf0507fdb1f0b70bd65d4dd9 |
| director_actual_source_middle_band_v01.md | 286191da1c1546ba71831102c92cc484cb70f1ba70a03d8fa7bc3c650ace8f38 |
| actual_source_middle_band_independent_review_v01.md | 0e46b54de1779401e47fd8aba2843448e291ca2c143fc93f0b06a132aa4ddac5 |
| middle_band_coupling_attempt_v01.md | 5575e30648ca1f0a65f99cf9395eb7674df5786c06a8808e94d7a570a650b0d6 |
| director_four_parity_gram_v02.md | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| cobalt_fock_budget_v01/method_v01.md | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |

正文与任务指定值一致，正文表列五项直接依赖均匹配。沿用本席已接受的实际端点、完整源尾和二倍预算接口，不重审分块全稿。对 middle_band_coupling_attempt_v01.md 只采用并短推其实际 Jacobi／Bernstein 坐标恒等式；本回执不签核该篇的其余分析结论，也不使本稿式 (1)–(3) 依赖那些结论。

固定原实际混合核、B、Haar/Fock 范数和物理读出，x 始终为 1。所有 $\eta$ 依赖常数与起点在先固定 $\eta$ 后选取，不声称对 $\eta\downarrow0$ 一致。此次未运行实验、扫描或证书，未操作其他活动，只新增本回执。

## 2. 取整、支撑和四项指数

记
$$
m=(1-2\eta)n+O(1),\quad
\ell=(1-4\eta)n+O(1),\quad
R_n=\eta n+O(1),\quad
\beta=\frac12-\eta.
$$
$\eta\le1/6$ 保证 $\ell$ 的比例至少 $1/3$；充分大 n 时两个 oddfloor 均存在且 $\ell<m<n$。另有 $R_n\le N$、$R_n\ge5$ 及
$$
2R_n-1\le m,
$$
因为 $2\eta<1-2\eta$。所有有限门槛可依 $\eta$ 合并。源阶 j 与 Fock 阶 $2j+1$、Fourier 字长不可混同。

对实际 Fock 源 V，令 $h^V=T_n^{-1}E_{\le n}^*V$。能量及完整球逆界给
$$
\|\Pi_{\le p}h^V\|
\le\sqrt{14p!\mu^p}\|V\|,
\qquad p\le n,\ p\ {\rm odd}.
\tag{A}
$$
同一 Schur 界给
$$
\|D_G^{-1}J^*v\|
\le e^{O_\eta(n)}
\sqrt{\frac{n!}{(m+2)!}}\,\|v\|,\qquad v\in L.
\tag{B}
$$
这里低块尾从 m+2 阶开始，$D_G$ 是实际正交压缩。取任意 V 时的能量界允许之后分别取完整源、低源阶或高源阶，不能换成低阶方程的解。

四项的阶乘账如下：

| 式 (1) 项 | 直接得到的阶乘部分 | 主指数 |
|---|---|---|
| $\|h_L\|$ | $\sqrt{m!}$ | $(1-2\eta)/2=\beta$ |
| $\|D_G^{-1}F_G\|$ | $n!/(m+1)!$ | $2\eta$ |
| $\|D_G^{-1}J^*\Pi_{\le\ell}h\|$ | $\sqrt{n!\ell!/(m+2)!}$ | $[1+(1-4\eta)-(1-2\eta)]/2=\beta$ |
| $\|D_G^{-1}J^*\Pi_Uh^{\ge}\|$ | $\sqrt{n!m!/((m+2)!(2R_n+1)!)}$ | $(1-2\eta)/2=\beta$ |

对固定正比例 a，$\log((an+O(1))!)=a\log n!+O_a(n)$，故所有取整和固定指数因子只进入 $e^{O_\eta(n)}$。第二项满足 $2\eta\le\beta$ 恰因 $\eta\le1/6$；这正是本四项共同目标的上端限制，等号允许。

直接高阶项沿用 $YC_pB$ 字长至多 $p+1$，其首个允许偶阶为 p=m+1。核界和正项尾给
$$
\|F_G\|\le10\nu^{m+1}/(m+1)!,\qquad
\|D_G^{-1}\|\le14n!\mu^n.
$$
这在 x=1 成立，没有使用衰减小半径因子。

## 3. 完整高源阶尾经 Schur 的界

真实源层满足
$$
\|U'_d\|\le5d\,\nu^{(d-1)/2}/\sqrt{d!},\qquad \nu=11/2.
$$
允许奇阶 d 到 d+2 的平方上界比为
$$
\nu^2\frac{d+2}{d^2(d+1)}.
$$
当 $d\ge11$，用 $(d+2)/(d+1)\le13/12$、$d^2\ge121$，该比至多 $13/48<1/2$。因此 Fock 层正交求和给
$$
\|V_{\ge}\|
\le10(2R_n+1)\nu^{R_n}/\sqrt{(2R_n+1)!}.
\tag{C}
$$
有限上限 N 可扩大到无限奇尾，故这里控制整段高源阶，而非某一个代表层。再用 (A) 的 p=m：
$$
\|\Pi_Uh^{\ge}\|\le\sqrt{14m!\mu^m}\|V_{\ge}\|,
$$
与 (B)、(C) 合并即得到上表第四项。多项式 $2R_n+1$ 和 $\nu^{R_n}$ 不增加阶乘指数。因此式 (1) 的四项之和可由同一 $e^{C_\eta n}(n!)^\beta$ 控制，必要时增大 $C_\eta$ 吸收有限项数。

## 4. 剩余项、式 (7) 与等价上界

全阶高频行精确为
$$
h_G=D_G^{-1}F_G-D_G^{-1}J^*\Pi_{\le\ell}h
-D_G^{-1}J^*\Pi_Uh^{\ge}
-D_G^{-1}J^*\Pi_Uh^{<}.
$$
前三个高频贡献及 $h_L$ 已由式 (1) 支付。因此当前唯一新增假设正是最后一个实际向量的式 (2)。

低源阶 $V_<$ 的最大 Fock 层为 $2R_n-1$，其实际 Fourier 评价也至多此字长，且 $2R_n-1\le m$，故
$\Pi_GE_{\le n}^*V_<=0$。低源方程的 G 行因而给正文式 (7)：
$$
\Pi_Gh^<=-D_G^{-1}J^*\Pi_{\le\ell}h^<
-D_G^{-1}J^*\Pi_Uh^<.
\tag{D}
$$
由 $\|V_<\|\le\|U'\|$，(A)、(B) 已给第一个耦合项的 $e^{O_\eta(n)}(n!)^\beta$ 界。对 (D) 两个方向分别用三角不等式，得式 (2) 与
$$
\|\Pi_Gh^<\|\le e^{C_\eta n}(n!)^\beta
$$
等价，允许改变固定指数常数和有限起点。等价在每个充分大奇数上是代数性的；若只要求二倍奇阶，则在同一子序列上等价。

这并未证明任一上界。已知能量和一般 Schur 界对低源阶总范数仍可只给临界阶乘指数 $1/2$。

## 5. 实际 Jacobi 过滤式 (8) 的短推

只固定一个实际四反射块。其带权空间为 $\nu_u\otimes\nu_v$，使用真正正交归一基
$$
\Psi_{ab}=2q_{u,a}(s)q_{v,b}(t),\quad
q_{0,a}=T_{2a+1}(\sqrt s)/\sqrt s,\quad
q_{1,a}=U_{2a}(\sqrt s).
$$
各一维 q 的实际权范数平方为 $1/2$，故二维前因子 2 给单位范数。基函数原 Fourier 字长为 $2\max(a,b)+1$，所以 $P_G$ 必须选择
$\max(a,b)>(m-1)/2$ 的正交坐标；不能沿用另一稿的旧 m 截点，也不能裁剪 Bernstein 系数代替正交投影。

令 Bernstein 基列为 $\mathcal B$，$\Psi=C_N\mathcal B$，其实际 Gram 为 $W_N$。正交性给
$$
C_NW_NC_N^{\mathsf T}=I,\qquad
W_NC_N^{\mathsf T}=C_N^{-1}.
$$
实际核的 Bernstein 系数矩阵为 $M_N$，因此其正交坐标矩阵为
$$
A_N=C_N^{-\mathsf T}M_NC_N^{-1}.
$$
若右端的 Bernstein 系数为 c，则右端正交系数是 $C_N^{-\mathsf T}c$，解的正交系数为
$$
A_N^{-1}C_N^{-\mathsf T}c=C_NM_N^{-1}c.
$$
对实际低源阶
$c=\sum_{j=0}^{R_n-1}c_{N,j}$，恰有
$$
\|\Pi_Gh^<\|
=\left\|P_GC_NM_N^{-1}\sum_{j<R_n}c_{N,j}\right\|_2.
\tag{E}
$$
这就是式 (8) 的范数对象，其 Euclidean 范数合法是因为坐标已正交归一。$c_{N,j}$ 使用真实 B 的指数矩；四块各自的 $C_N,M_N$ 不能互换。式 (8) 的上界经 (D)、(E) 与式 (2) 等价，仍未证明。上述坐标推导对所选任意 m、$\ell$ 有效，不依赖 middle_band_coupling_attempt_v01.md 的其他分析结论。

## 6. 条件距离率与示例

若式 (2) 在两个原扇区、全部充分大的 $n=2^{k+1}-1$ 上成立，由式 (1) 和高频精确行得
$$
\|H_n(1)\|\le e^{O_\eta(n)}(n!)^\beta,\qquad \beta=\tfrac12-\eta.
$$
沿用已审的同一 x=1 匹配元 $g_n=e^{-4}H_n(1)/b$，头部评价为零而投影消失，完整源尾与合成尾给
$$
\|g_n\|_{\mathcal H}\le e^{\beta n\log n+O_\eta(n)},\qquad
\|\bar U_1-P^*g_n\|\le e^{-\eta n\log n+O_\eta(n)}.
$$
这里没有节点插值的额外指数损失，两扇区仍按原物理系数正交合并。

取
$$
\beta<a<\eta/(2\gamma)
$$
可行，当且仅当
$$
0<\gamma<\eta/(2\beta)=\eta/(1-2\eta).
$$
预算包络 $\widetilde R_n=e^{a n\log(n+2)}$ 最终包住实际预算。任一大实 R 位于
$[\widetilde R_n,\widetilde R_{2n+1})$，使用较低阶 n 的同一逼近元后，归一化误差的主指数为
$(2a\gamma-\eta)n\log n<0$。故全大实预算延拓正确，因子 2 不能省去，严格端点未覆盖。

当 $\eta=1/24$：
$$
m=\operatorname{oddfloor}(11n/12),\quad
\ell=\operatorname{oddfloor}(5n/6),\quad
R_n=\lceil n/24\rceil,\quad
\beta=11/24.
$$
剩余假设仅涉及源阶 $j<R_n$ 经实际全逆落入 U 再耦合到 G 的响应；允许奇字长的 U 恰为 $(5n/6,11n/12]$。条件距离率为每个 $0<\gamma<1/22$。当 $\eta=1/6$，恢复 $m\approx2n/3,\ell\approx n/3,\beta=1/3$，但已另行支付高源阶 $j\ge\lceil n/6\rceil$ 的中频路径，条件率为 $\gamma<1/4$。这两个示例均与正文一致。

## 7. 验收边界

四项指数、完整源层 Schur 界、低源高频等式和实际正交过滤坐标均接受；$0<\eta\le1/6$ 的端点范围准确。式 (2)、等价的低源高频范数上界及式 (8) 的过滤估计保留为欠缺。其统一性须覆盖两个扇区和全部后续二倍奇阶，不能以有限阶或一个源层见证代替。

声明的已证推导中未发现硬缺式，无需数学修正。本回执不接受无条件距离率、谱端点或物理窗口率，也不把中阶尝试稿的其他结果一并签核。唯一新增产物为本回执；未改输入、未重跑实验、未中断任何其他活动。

