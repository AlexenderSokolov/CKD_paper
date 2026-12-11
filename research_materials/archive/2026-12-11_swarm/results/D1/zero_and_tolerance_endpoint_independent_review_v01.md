# D1 零点与容差闭端点 v01：同版非作者独立短审

日期：2026-12-11。审阅者：chat_0f057da3-f0c9-a7cb-2340-18e6536a97af；作者为主控 chat_35081e20-aaa9-4698-8f03-a23df9519883。

**裁定：接受指定冻结版本，未发现首个缺式，无需数学修正。** 原稿的全整数零点分类、严格小容差分类及新增闭端点式 (1) 均在所固定的真实 source 上成立。此次独立核验整数接合、端点严格比较及九个小前缀；中段长证明采用已有同版双审的冻结结论，不重新审查。

## 1. 冻结版本与采用范围

共享根为 `E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11`。下表路径相对 `results/D1/`，SHA-256 均由本轮读取实际字节计算，正文及八项直接输入全部与正文、委派所列值相符。

| 实际输入 | 实测 SHA-256 |
|---|---|
| director_zero_and_tolerance_endpoint_v01.md | 6137c206700b4b597edca8ec1bd37a8f8fa38db98db358a05eba43e5b8affeed |
| director_near_terminal_v01.md | f792f25e1ece477f30bba156ab5ccda3303f2e7dad1e7ddf7c105f07c7bab0aa |
| director_middle_threshold_56_v01.md | 3e470d90afe2d70a3a570edc9eec0b20e9ca39e27a29dcf648248f184fbb4fcd |
| middle_threshold_56_equation_review_v01.md | 5951ed0273271f3c45b4ad9174e3d3b9a625ff155dc0899f7631d4e95e355fc9 |
| middle_threshold_56_adversarial_review_v01.md | 0f861ba358712a27db8e98111485ecef630e100389287779aa928a613711c45c |
| director_quadratic_tail_v01.md | a98b5f41e11f8052fe4ea7945f1771b5c1ad077e0a865b0bebab32fa6db21e8f |
| director_range_review_v01.md | f9637a391bf3b383445cdeec3d6cf20f950b3c0217a3e69d2ab37b0698124269 |
| director_terminal_tolerance_v01.md | 8d7783d4ab70589d30f4160d1e1c3e18895f97eaeee6315727cf807caf3bc560 |
| terminal_tolerance_independent_review_v01.md | f164d7312628480429089136e5832d44d4b6fee8e032383ad59a037553b4526b |

正文行号以下记作 L。近端采用 $0\le n\le d+\lfloor(d+1)/2\rfloor$ 的非零结论与系数式；二次尾采用 $L\ge13,n\ge48L^2$ 的非零结论；有限证书只取原 $3\le L\le128$ 中的 $3\le L\le54$。中段两份同版回执均接受全部整数 $d\ge56,d/2<j\le48d^2$ 的严格符号。旧严格容差回执原来保留的全深度条件，在本稿中由上述已双审中段及接合补足。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_zero_and_tolerance_endpoint_v01.md" />

## 2. 真实 source 与全整数接合（L7—L43）

沿用原系统 $x_{t+1}=x_{t-1}$、$(x_0,x_1)=(1,-1)$、$G=(\log2)I_2/4$、$y_t=x_{t+1}$，每前缀零预测、单位增益、严格过去 $n=T-1$ 个标签。实际递推为

$$
r_{n+1}^{(0)}=(-1)^n,\qquad
r_{n+1}^{(L+1)}=(-1)^n-\sum_{i=0}^{n-1}q_{n-i}r_{i+1}^{(L)},
\quad q_{2i}=1,\quad q_{2i+1}=1/2.
$$

该递推与已审容差稿相同，未换标签、初值、增益或核。去符号整数 $t_{n,L}=2^L(-1)^n r_{n+1}^{(L)}$、近端系数式及末端绝对值可直接沿用。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_terminal_tolerance_v01.md" />

固定任意整数 $L\ge55$，令 $d=L+1\ge56$。在近端与尾区以外，剩余整数必满足

$$
d+\lfloor(d+1)/2\rfloor+1\le n\le48(d-1)^2-1.
$$

所以

$$
j=n-d\ge\lfloor(d+1)/2\rfloor+1>d/2,
\qquad j\le48(d-1)^2-1-d<48d^2.
$$

中段覆盖整个剩余闭整数区间；近端右端与二次尾左端分别已纳入原结论，$n=0$ 亦在近端。$L\ge13$ 的尾区条件自动满足。与 $3\le L\le54$ 的冻结有限证书接合，得到全部 $L\ge3,T\ge1$ 无零点。这里仅核验结论接口和整数接合，未把本次短审扩成中段长证明复审。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_middle_threshold_56_v01.md" />

浅层 $L=0$ 无零点。$L=1$ 两个线性式只给 $n=4,7$；$L=2$ 判别式为 $-23,73$，后者满足 $8^2<73<9^2$，故无整数根。全部精确零点恰为 $(T,L)=(5,1),(8,1)$。因此旧严格容差稿在早层零点集合条件下给出的首次达标结论，可在本稿中使用这个完整列表。持续达标的严格容差结论本来就不依赖中段验收。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_zero_and_tolerance_endpoint_v01.md" />

## 3. 新增闭端点的严格比较（L47—L59）

设 $n\ge11$、$0\le L\le n-3$，写 $k=n-L\ge3$、$d=L+1$、$j=k-1$。上述零点分类保证这些层非零。若 $2^k>4(n-1)$，整数性立即给

$$
|r_{n+1}^{(L)}|/a=2^k|t_{n,L}|\ge2^k>4(n-1).
$$

等号 $2^k=4(n-1)$ 已正确放入另一分支。若 $2^k\le4(n-1)$，则 $n+4\ge3k$：$k=3,4,5$ 由 $n+4\ge15$；$k\ge6$ 时由 $n+4\ge2^{k-2}+5$，且 $2^{k-2}+5-3k$ 在 $k=6$ 为 $3$，相邻增量为 $2^{k-2}-3>0$。故

$$
2j\le d+1,\qquad j\le\lfloor(d+1)/2\rfloor.
$$

在此近端范围，$P_1=2d$ 和 $P_j\ge2P_{j-1}$ 给 $C_j\ge P_j/4\ge2^{j-2}d$。若 $j\ge3$，带符号系数式确实给

$$
2^k|t_{n,L}|=|3-(-1)^j2^jC_j|
\ge2^{2j-2}d-3>4(d+j-1).
$$

严格性的余量可明确写成

$$
(2^{2j-2}d-3)-4(d+j-1)
=(2^{2j-2}-4)d-4j+1
\ge4j(d-1)+1\ge1.
$$

所用 $2^{2j-2}-4\ge4j$ 在 $j=3$ 取等，此后差的相邻增量为 $3\cdot2^{2j-2}-4>0$。因此即使内部某个粗界取等，最终比较仍严格。$j=2$ 时，原闭式及严格余量分别是

$$
t_{n,n-3}=1-(n-3)^2,\qquad
8((n-3)^2-1)-4(n-1)=4(2n^2-13n+17)>0
\quad(n\ge11).
$$

由此，$n\ge11$ 时所有 $L\le n-3$ 均严格超出 $\varepsilon_*=4(n-1)a$。$L=n-2$ 恰好等于阈值；$L=n-1$ 的 $2a$ 及所有 $L\ge n$ 的 $3a$ 均小于该阈值。因此首次与持续达标都等于 $n-2$。首次结论在整数性分支使用已冻结的无零点结论；持续结论只须 $L=n-3$ 的显式严格超标和其后全尾达标，仍可独立于中段长证明取得。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_zero_and_tolerance_endpoint_v01.md" />

## 4. 九个小前缀的实际有理递推（L61—L79）

本轮用 Python 标准库 `fractions.Fraction`，从上述真实递推计算 $0\le n\le10$、$0\le L\le10$。每层从完整上一层同时更新，不按槽位原地混用层数。下表列有符号实际残差 $r_{n+1}^{(L)}/a$ 的全部早层值，随后列出闭端点处的全部早层达标集；末两列按首次及全尾量词分别计算。

| $n$ | $r/a$，按 $L=0,\ldots,n-2$ | 达标早层 | $D_{n+1}$ | $n_{n+1}$ |
|---:|---|---|---:|---:|
| 2 | 4 | 0 | 0 | 0 |
| 3 | -8, -8 | 0, 1 | 0 | 0 |
| 4 | 16, 0, 12 | 1, 2 | 1 | 1 |
| 5 | -32, -16, 24, -16 | 1, 3 | 1 | 3 |
| 6 | 64, -32, 64, -64, 20 | 4 | 4 | 4 |
| 7 | -128, 0, 192, -224, 120, -24 | 1, 5 | 1 | 5 |
| 8 | 256, -256, 384, -704, 560, -192, 28 | 6 | 6 | 6 |
| 9 | -512, 256, 1024, -2048, 2080, -1136, 280, -32 | 7 | 7 | 7 |
| 10 | 1024, -1536, 2304, -5376, 7104, -5088, 2016, -384, 36 | 8 | 8 | 8 |

九行与原表逐项一致。本轮还精确核对九个前缀的 $L=n-1,n$ 两层分别为有符号 $(-1)^n2a,(-1)^n3a$。对 $L\ge n$ 的无限后尾，采用生成函数余项最低次数 $L+1>n$ 的精确终止结论；有限表本身不替代这一无限量词。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_zero_and_tolerance_endpoint_v01.md" />

特别地，$T=6$ 对应 $n=5,a=1/32,\varepsilon_*=1/2$。实际 $L=1,2,3$ 的残差依次为 $-1/2,3/4,-1/2$，故首次在 $1$，持续从 $3$ 开始。$L=1$ 由容差等号达标，该层没有产生精确零点。$T=8$ 的零点 $L=1$ 后仍有超标层，故其首次为 $1$、持续为 $5$；$T=5$ 的 $L=1$ 及其后各层均达标，故两者为 $1$。这三种情况没有混淆。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_zero_and_tolerance_endpoint_v01.md" />

## 5. 式 (1) 的量词及可引用范围

把上述九行与 $n\ge11$ 的严格比较合并，恰得原式 (1)：$D_T(\varepsilon_*)$ 在 $T=3,4$ 为 $0$，在 $T=5,6,8$ 为 $1$，其余 $T\ge7$ 为 $n-2$；$n_T(\varepsilon_*)$ 在 $T=3,4$ 为 $0$，在 $T=5$ 为 $1$，全部 $T\ge6$ 为 $n-2$。持续量词是每个整数 $L'\ge L$，允许此前某层已经达标后又超标，表中 $T=6,8$ 正好检验这一点。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_zero_and_tolerance_endpoint_v01.md" />

严格小容差内的两个内部等号也保持正确：$\varepsilon=2a$ 纳入末暂态层首次达标，$\varepsilon=3a$ 纳入全尾持续达标；精确零点 $T=5,8$ 的首次层仍为 $1$。本次新增的上端等号 $\varepsilon=\varepsilon_*$ 改变早层分类，不能把旧严格区间公式直接延拓过去。最短前缀的实际序列为 $T=1$ 恒为 $1$，$T=2$ 从 $-1$ 变成恒定 $-3/2$，也与正文第 4 条的首达、全尾阈值一致。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/D1/director_terminal_tolerance_v01.md" />

可引用的是固定真实系统、$q=1/2$、所列标签协议下的全部整数零点分类、$0\le\varepsilon<\varepsilon_*$ 的分类及闭端点 $\varepsilon=\varepsilon_*$ 的式 (1)，连同 $T=1,2$ 的单独阈值。任意其他系统、核参数或 $\varepsilon>\varepsilon_*$ 的一般分类不在本稿声明域。此次只有九个小前缀使用标准库精确递推；无零点全域采用绑定版本的既有证明及本次整数接合。首个缺式：未发现。最小修正：无需。
