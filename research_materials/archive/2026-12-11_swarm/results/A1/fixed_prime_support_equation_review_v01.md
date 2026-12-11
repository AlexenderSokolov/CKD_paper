# A1a 固定素支撑方法障碍：逐式审阅回执 v01

日期：2026-12-11。审阅角色：本轮独立逐式复核；未参与冻结原稿及 quartz 对抗稿的撰写。

**结论：接受冻结稿的限定命题。** 投影恒等式、全部退化分支、固定 S-单位下界及两项对数极限均成立。没有发现阻断该命题的数学缺口。可引用的成果是固定支撑构造的必要条件及直接构造的排除；固定根式普通端点的正性、零性仍未判定。下文给出完整假设、逐式依据、原始化高度关系及建议补入正文的最小说明。

## 1. 输入与版本绑定

本回执中的路径均相对共享交接包根目录。记

```text
R = sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266
```

所有 SHA-256 均对本次实际读取的原始文件字节计算；正文与委派指定 SHA 一致。

| 输入 | 实测 SHA-256 |
|---|---|
| R/A1/A1a/proof_v01.md | 7120804fb98fd55c8f12b247394b519ee538bc8835ee3f39268daff8535def97 |
| R/reviews/A1a-fixed-prime-v01/adversarial_audit-quartz/review.md | b2bfbc100f4a9d579295591ffcabd1669b935f4d4d0dd24ec32fbc34dfaa0bb0 |
| R/reviews/A1a-fixed-prime-v01/adversarial_audit-quartz/receipt.json | a3089ffbe30c8640b7760fe1893f2891908e05a738d46209935d78b643bdc261 |
| R/A1/A1a/checks/check_projection_subsums.py | 6d790e39e8c02cd08b2c0c2711f0e9f60ab33cac0a99638223beed4fb5bdca1a |
| R/A1/A1a/checks/terminal_log.txt | 12edf0b82f59c220a809981b1debd28ac3e5f4912d52e56270c18c007f3743c3 |
| 02_RESEARCH_PLAN.md，重点 §4 | 26e4ff82489782ea0c6811a87f4b71a76d80d284f1c9bb7c521cd7fe0241dfa1 |
| 05_SOURCE_GUIDE.md，重点 §6 | e1daa52c76fdb0d3a24fb15f8673af23e1c495f22de278131c26354766d2e181 |
| sources/review/arithmetic_review.md，A101—A103 及端点范围说明 | 7709dc22079b0ec279bc87a7889ae63ad161fe244ccd6127981ae936fa2fb9fe |

冻结正文的行号以下记为 L1—L52。现有对抗稿与本回执对数学结论的判断一致；对抗回执中的历史提交、运行和依赖核验仅作为其来源记录，本回执不将其转述为本轮重新完成的验证。<file path="artifacts/CKD_Research_Handoff_2026-12-11/sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/A1/A1a/proof_v01.md" />

## 2. 固定对象、支撑与整数性（L3—L16、L33）

固定数域为 $K=\mathbb Q(\sqrt2,\sqrt3)$，次数为 4，四个嵌入全为实嵌入。对 $u\ne0$，写唯一的有理基展开

$$
u=m+a\sqrt2+b\sqrt3+d\sqrt6\in\mathcal O_K.
$$

假设投影 $\pi(u)=m+a\sqrt2+b\sqrt3\in\mathbb Z+\mathbb Z\sqrt2+\mathbb Z\sqrt3$，故 $m,a,b\in\mathbb Z$。无需假定整个整数环等于这四个基元素的整数张成，也无需额外假定 $d\in\mathbb Z$；$d\in\mathbb Q$ 已足以完成全部坐标核验。

先固定有限**有理素数**集合 $S$，再让 $u$ 变化，并要求非零整数 $|N_{K/\mathbb Q}(u)|$ 的所有素因子均属 $S$。设

$$
\mathcal S_f=\{\mathfrak p\subset\mathcal O_K:\mathfrak p\mid p\mathcal O_K,\ p\in S\cup\{3\}\}.
$$

对 $(u)=\prod\mathfrak p^{v_{\mathfrak p}(u)}$，整数性给 $v_{\mathfrak p}(u)\ge0$；若 $\mathfrak p\mid(u)$ 且位于 $p$ 上方，则 $p^{f_{\mathfrak p}}=N\mathfrak p$ 整除绝对范数。因此 $(u)$ 的支撑在 $S$ 上方。Galois 自同构只置换同一个 $p$ 上方的素理想，乘以 3 只加入 3 上方的理想，乘以 $-1$ 不改支撑。

所以以下四项均为同一个固定 $\mathcal S_f$ 上的非零整数 S-单位：

$$
x_0=3u,\quad x_1=\sigma_2u,\quad x_2=\sigma_3u,\quad x_3=-\sigma_2\sigma_3u.
$$

这一步不需要额外把有理素数 2 加入支撑：分歧不改变上述理想论证，除以 4 发生在估计四项和之后。若使用含所有无穷位的位集合版本，再取 $\mathcal S=\mathcal S_f\cup\mathcal S_\infty$。定理作用于 $x_i$，并不要求 $u/g$ 为代数整数。

## 3. 投影及全部 15 个非空子和（L20—L29）

按 $(m,a,b,d)$ 的顺序，四项的对角作用为

$$
D_0=(3,3,3,3),\quad D_1=(1,-1,1,-1),\quad
D_2=(1,1,-1,-1),\quad D_3=(-1,1,1,-1).
$$

故 $D_0+D_1+D_2+D_3=(4,4,4,0)$，逐坐标得到原式 (2)：

$$
4\pi(u)=3u+\sigma_2u+\sigma_3u-\sigma_2\sigma_3u.
$$

本轮从符号自同构重新生成下表，并与冻结日志逐项精确比较，15 项全部相同。表中“消失条件”在有理基线性独立性下给出；$u=0$ 已被假设排除。

| 子集 | 对角系数 | 消失条件 |
|---|---|---|
| 0 | (3,3,3,3) | 仅 $u=0$ |
| 1 | (1,-1,1,-1) | 仅 $u=0$ |
| 2 | (1,1,-1,-1) | 仅 $u=0$ |
| 3 | (-1,1,1,-1) | 仅 $u=0$ |
| 01 | (4,2,4,2) | 仅 $u=0$ |
| 02 | (4,4,2,2) | 仅 $u=0$ |
| 03 | (2,4,4,2) | 仅 $u=0$ |
| 12 | (2,0,0,-2) | $m=d=0$ |
| 13 | (0,0,2,-2) | $b=d=0$ |
| 23 | (0,2,0,-2) | $a=d=0$ |
| 012 | (5,3,3,1) | 仅 $u=0$ |
| 013 | (3,3,5,1) | 仅 $u=0$ |
| 023 | (3,5,3,1) | 仅 $u=0$ |
| 123 | (1,1,1,-3) | 仅 $u=0$ |
| 0123 | (4,4,4,0) | $m=a=b=0$ |

$H=\max(|a|,|b|)/g\ge1$ 排除最后一行。因此确有且仅有三种可出现的退化真子和，均要求 $d=0$。有限精确核验仅认证这张表；无穷结论仍依赖以下解析及算术证明。<file path="artifacts/CKD_Research_Handoff_2026-12-11/sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/A1/A1a/checks/terminal_log.txt" />

## 4. S-单位下界的归一化与适用条件（L33—L38）

本轮联网读取了 [Ouaknine–Worrell, Theorem 4.1，PDF 第 7—8 页](https://arxiv.org/pdf/1309.1914)。该定理针对固定数域、固定有限素理想集合及固定项数的整数 S-单位，要求**所有非空子和**非零；其形式为 $|\sum x_i|\ge CXY^{-\eta}$，其中 $X$ 取当前嵌入最大模，$Y$ 取所有嵌入和所有项的最大模，常数依赖这些固定数据及 $\eta$。这里使用其四项版本，不需要递推序列或特征根假设。

原始来源 [Evertse, Theorem 2，PDF 第 5 页／刊页 228](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5) 的正文已联网读取，明确固定 $K,S,n$ 及全部非空子和条件；其 PDF 公式的网页文本提取不完整，本轮以以上可直接读取的 Theorem 4.1 作为不等式的直接依据，不声称逐符号复核 Evertse 原式 (14)。

若使用 Evertse 的归一化绝对值，实位通常为 $|z|_v=|\sigma_vz|^{1/4}$；在位集合 $\mathcal S$ 上每个 $x_i$ 的绝对值乘积为 1，因为集合外绝对值为 1，且满足乘积公式。转回普通实绝对值时需同时换算指数；任意正 $\eta$ 的选择允许该固定次数换算。直接采用 Theorem 4.1 则已是本稿所需的普通模及 $Y$ 定义，无须混用 Weil 高度和最大共轭模。

对本稿，当前嵌入四项覆盖 $u$ 的全部共轭，各项权重模至少 1，因此

$$
X\ge M(u),\qquad Y=3M(u).
$$

第二个等号由 $3u$ 遍历四个嵌入达到。若无子和消失，遂有

$$
|\pi(u)|\ge \frac{C}{4}M(u)(3M(u))^{-\eta}
=c_{S,\eta}M(u)^{1-\eta},\qquad 0<\eta<1.
$$

原式 (3) 成立，常数可吸收固定的 $K$、项数及 $3^{-\eta}/4$，但不能吸收随序列改变的 $S$。这里没有获得可计算常数或有效高度阈值。

## 5. 三个退化分支的实际高度（L40）

令 $m'=m/g,a'=a/g,b'=b/g$，均为整数，$H=\max(|a'|,|b'|)\ge1$。

若 $b'=0$，则 $(m'+a'\sqrt2)(m'-a'\sqrt2)=m'^2-2a'^2$ 为非零整数；若 $a'=0$，相应范数为 $m'^2-3b'^2$，同样非零。对 $|e|<1$，另一因子的模分别不超过 $1+2\sqrt2H$ 和 $1+2\sqrt3H$，故两种情形均有

$$
|e|\ge (1+2\sqrt3H)^{-1}\ge (1+2\sqrt3)^{-1}H^{-1}.
$$

若 $m'=0$，则

$$
(a'\sqrt2+b'\sqrt3)(a'\sqrt2-b'\sqrt3)=2a'^2-3b'^2\in\mathbb Z\setminus\{0\}.
$$

非零性来自 $H\ge1$ 及 $\sqrt{3/2}\notin\mathbb Q$，另一个因子的模不超过 $(\sqrt2+\sqrt3)H$。$|e|\ge1$ 的情形也有统一 $c/H$ 下界。允许这些分支相交，不遗漏某个系数同时为零的情况。

于是全部退化情形满足 $H^2|e|\ge cH\to\infty$。任何 $H\to\infty$ 且临界乘积有界的序列最终均无退化，可合法使用第 4 节的下界。

## 6. 原始化、gcd 与两个极限（L42—L46）

设整条序列最终满足 $H^2|e|\le B<\infty$，$B>0$。由 $\pi(u)=ge$ 得

$$
g\ge c_{S,\eta}B^{-1}H^2M(u)^{1-\eta}.
$$

反解共轭的两个等式为

$$
4a\sqrt2=u-\sigma_2u+\sigma_3u-\sigma_2\sigma_3u,
\qquad
4b\sqrt3=u+\sigma_2u-\sigma_3u-\sigma_2\sigma_3u.
$$

三角不等式给 $|a|\sqrt2\le M(u)$、$|b|\sqrt3\le M(u)$，故 $gH\le M(u)$。这里控制的是投影后实际二维系数高度，未将 $d$ 或三元组最大系数偷偷计入 $H$。因此 $M(u)\to\infty$，并且

$$
H^3\le C_{S,\eta,B}M(u)^\eta,\qquad 1\le g\le M(u).
$$

对每个固定 $\eta>0$ 先沿序列取极限，常数除以 $\log M(u)$ 后消失：

$$
0\le\limsup\frac{\log H}{\log M(u)}\le\frac\eta3,
\qquad
1\ge\liminf\frac{\log g}{\log M(u)}\ge1-\eta.
$$

再令 $\eta\downarrow0$，得到原式 (1)。该顺序不要求常数关于 $\eta$ 一致。若 $g\le C M(u)^{1-\delta}$，上界给对数比的上极限至多 $1-\delta$，直接矛盾。

还需明确：原稿只要求正整数 $g\mid\gcd(m,a,b)$，并未要求 $g$ 等于 gcd。令

$$
G=\gcd(|m|,|a|,|b|),\quad t=G/g\in\mathbb Z_{\ge1},
\quad e_0=\pi(u)/G,\quad H_0=\max(|a|,|b|)/G.
$$

则 $H=tH_0$、$e=te_0$，故

$$
H^2|e|=t^3H_0^2|e_0|.
$$

这是完全原始化的三次缩放关系。$G$ 是三元组 gcd，与 $\gcd(a,b)$、代数整数主理想内容不混同。若 $H_0$ 不趋于无穷，取一条 $H_0$ 有界的无穷子列；在该子列上， $H_0^2|e_0|\le B$ 使 $m_0$ 也有界，非零原始化形式只剩有限多个，$H_0^2|e_0|$ 有正最小值，从而 $t$ 有界，与 $H\to\infty$ 矛盾。因此 $H_0\to\infty$，本命题也适用于 $g=G$。仍不能把 $G$ 大小的必要条件升级为固定支撑的完全原始化构造全部失败。

对近似序列，$e\to0$ 又给

$$
|m'|\le(\sqrt2+\sqrt3)H+o(1).
$$

所以常数项与二维高度可比，但实际端点的高度仍严格取 $\max(|a'|,|b'|)$。

## 7. 可引用范围、有限族与普通端点（L48—L52）

可直接引用的精确命题如下。

> 固定 $K=\mathbb Q(\sqrt2,\sqrt3)$ 与有限有理素数集合 $S$。对任意满足第 2 节整数性及范数支撑假设的 $u_j\ne0$，任取正整数 $g_j\mid\gcd(m_j,a_j,b_j)$。若 $H_j=\max(|a_j|,|b_j|)/g_j\to\infty$ 且 $\sup_j H_j^2|\pi(u_j)/g_j|<\infty$，则 $\log H_j/\log M(u_j)\to0$ 及 $\log g_j/\log M(u_j)\to1$。特别地，直接投影或任意固定 $\delta>0$ 下满足 $g_j=O(M(u_j)^{1-\delta})$ 的构造不能产生这种序列。

“任意有限支撑族”也有准确解释：若预先固定有限多个集合 $S_1,\ldots,S_r$，则可用有限并集 $S_*=\bigcup S_i$ 同时处理全部分支，允许逐项切换分支及任意变化支撑内的素数指数。直接投影及上述受限归一化全部被排除。若各分支使用不同的正 $\delta_i$，取有限最小值即可。

排除范围不包含：随高度使用不落在任何固定有限集合内的素数、满足允许对数极限的大公共因子归一化、未保持上述来源关系的整数常数项重选、不同数域或任意线性变换。改变常数项后，只有重新证明新来源满足同一假设才能调用命题。

直接取任何原始最近整数形式

$$
e=m+a\sqrt2+b\sqrt3,\quad H=\max(|a|,|b|)\to\infty,\quad H^2|e|\le B,
$$

它本身就是 $\mathcal O_K$ 的非零元素。设 $P^+(1)=1$。若 $P^+(|N(e)|)$ 不趋于无穷，则存在固定 $T$ 和无穷子列满足 $P^+(|N(e)|)\le T$；用所有不超过 $T$ 的有理素数作 $S$，取 $u=e,g=1$，与已证极限矛盾。故

$$
P^+(|N_{K/\mathbb Q}(e)|)\longrightarrow\infty.
$$

这里得到的是“趋于无穷”，强于仅仅“无界”。作为算术一致性检查，$d=0$ 时有精确范数公式

$$
N(e)=(m^2+2a^2-3b^2)^2-8m^2a^2\in\mathbb Z\setminus\{0\}.
$$

对于 $\alpha=(\sqrt2-1,2-\sqrt3)$，取 $h=(a,-b)$ 及最近整数 $n$，便有 $h\cdot\alpha-n=e$，其中 $m=-a-2b-n$，$H=\|h\|_\infty$。反过来，原稿序列的 $e\to0$ 保证最终选择的整数常数项就是相应最近整数。根式线性独立性排除零形式；半整数平局也会强迫根式系数为零，故在 $H\ge1$ 下不会出现。

普通端点为

$$
\lambda_d=\liminf_{\|h\|_\infty\to\infty}\|h\|_\infty^2
\|h_1\sqrt2+h_2\sqrt3\|_{\mathbb T}.
$$

上面的必要条件既适用于临界乘积趋零的候选，也适用于临界乘积保持正且有界的候选。因此它不能区分 $\lambda_d=0$ 与 $\lambda_d>0$。本回执接受算术构造障碍，不对物理谱或预测端点另作独立验收。

## 8. 第一缺口与最小文字补充

**本限定命题没有未闭合证明义务。** 建议在原稿的可引用版本中补入以下三处说明，均不改变已接受的结论；本回执没有改写旧件。

1. 在 L3—L8 明确 $m,a,b\in\mathbb Z$ 来自投影假设，$d$ 仅需有理；在 L33 写出 $\mathcal S_f$，明确常数依赖固定 $K,S$，直接指定 Theorem 4.1 的普通模版本。
2. 在 L10 附上 $G$、$t$ 的三次缩放关系，说明 $g$ 可以只是 gcd 的除数；实际高度由两个根式系数决定。
3. 在结尾明确有限多个固定支撑可取并集，同时保留 $\log g/\log M\to1$ 的构造空间及普通端点未决状态。

若继续解决普通端点，首个缺失步骤仍是以下二者之一：对全部整数二维系数给出统一临界正下界；或对同一固定根式对构造实际高度趋于无穷且临界乘积趋零的序列。固定支撑命题仅限制后一路线的来源：直接构造必须让最大范数素因子趋于无穷；若通过固定支撑投影及公共因子完成，则必须在实际原始化高度上验证趋零，并满足已证明的两个对数极限。此处没有建立这样的构造或下界。

## 9. 本轮验证与交付边界

已完成冻结正文和指定对抗目录两件文件的 SHA 实测、完整逐式推导、15 个非空子和与冻结日志的独立精确比较，以及直接使用的外部 S-单位定理条件核对。没有用有限枚举代替无穷结论。唯一新增交付为本回执；原稿、对抗审阅及历史日志保持原字节。本轮无额外复现实验或端点判定。

