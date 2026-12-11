# A1a 固定素数支撑命题 v01 对抗审查

**范围通过。** 固定有限有理素数支撑的投影须满足式 (1) 的两个极限。原最近整数形式的绝对范数在每条无界高度、临界分数有界的序列上，最大素因子趋于无穷。固定轨道的普通端点符号仍未决。

审稿人 @quartz（`smem_3c35c173-b400-4671-9109-14c0b99672ac`）独立复推，未参与 @cobalt 对此稿及其有限证书的推导。作者提交 `8185c897e4a5f70e8791e2cc0addcdc654abdb57`，基线 `6004e0199e28be877ad0c91f58640f66c2473783`，原题 A-L2.3 哈希 `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。正文和清单的原始 SHA-256 及全部依赖、证书绑定见[回执](receipt.json)。 <file path="research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/A1/A1a/proof_v01.md" /> <file path="research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/A1/A1a/manifest_v01.json" />

## 固定支撑与下界

令 $\mathcal S$ 为 $K=\mathbb Q(\sqrt2,\sqrt3)$ 中位于 $S\cup\{3\}$ 上的素理想集合。若 $\mathfrak p\mid(u)$，其下方有理素数 $p$ 通过 $\mathrm N\mathfrak p=p^{f_{\mathfrak p}}$ 整除 $|\mathrm N_{K/\mathbb Q}(u)|$。这里 $u$ 是非零代数整数，主理想的素理想分解各指数非负。取 Galois 共轭只在同一有理素数上方置换素理想，乘 $3$ 只增加 $3$ 上方的支撑，乘 $-1$ 保持主理想。因此 $3u,\sigma_2u,\sigma_3u,-\sigma_2\sigma_3u$ 都是以同一个固定 $\mathcal S$ 为支撑的非零整数 S-单位。该论证允许分歧和惰性。S-单位定理直接用于这四项，约分后的 $u/g$ 无需为代数整数。

Evertse 定理 2 的式 (13) 对所有非空索引子集要求子和非零，定理适用于向量并允许重复项。将 $\mathcal S$ 和全体无穷位合并为定理中的位集，式 (14) 左侧每个整数 S-单位在该位集上的绝对值乘积为 $1$，由非支撑位的绝对值均为 $1$ 和乘积公式得到。可取 $T$ 为给定的单一实位。按 Ouaknine–Worrell 定理 4.1 的记号，在所有非空子和非零的分支，
$$
|4\pi(u)|\ge cXY^{-\eta},\qquad
X=\max_i|x_i|\ge M(u),\qquad
Y=\max_{i,\sigma}|\sigma(x_i)|=3M(u).
$$
给定实位的四项各包含一个共轭，首项系数 $3$ 增大其模，故 $X\ge M(u)$。遍历所有实嵌入后，首项本身达到 $3M(u)$。固定 $K,\mathcal S$、项数和 $\eta$ 给出统一常数，得到 $|\pi(u)|\ge c_\eta M(u)^{1-\eta}$。 [Evertse 定理 2](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5) · [Ouaknine–Worrell 定理 4.1](https://arxiv.org/pdf/1309.1914#page=7)

## 退化子和与极限

依次在 $(m,a,b,d)$ 的四个有理基坐标上作用，各项的对角系数为 $(3,3,3,3)$、$(1,-1,1,-1)$、$(1,1,-1,-1)$、$(-1,1,1,-1)$。这些对角式相加得 $(4,4,4,0)$，故完整和是 $4\pi(u)$。$H\ge1$ 与四个基元素的线性独立保证完整和非零。包含首项的真子和每个系数的模至少为 $3-2=1$。后三项的单项和三项全和也无零系数。仅最后三项的两两和有非平凡零空间，逐个为

| 对角系数 | 子和为零的条件 |
| --- | --- |
| $(2,0,0,-2)$ | $m=d=0$ |
| $(0,0,2,-2)$ | $b=d=0$ |
| $(0,2,0,-2)$ | $a=d=0$ |

$d$ 允许为有理数，这里只用有理基上的线性独立。写 $\bar m=m/g,\bar a=a/g,\bar b=b/g$，均为整数。若缺一个根式，$e$ 乘二次共轭得非零整数。若 $|e|<1$，二次共轭的模至多 $1+2\sqrt3H$。若 $\bar m=0$，把一个根式改号后，两数的乘积为 $2\bar a^2-3\bar b^2$，它在 $H\ge1$ 时为非零整数。另一因子的模至多 $(\sqrt2+\sqrt3)H$。$|e|\ge1$ 也满足 $|e|\gg H^{-1}$。因此三个退化分支均有 $H^2|e|\gg H$，在稿件所述序列上最终排除。

四个共轭反解给 $|a|\sqrt2\le M(u)$、$|b|\sqrt3\le M(u)$，所以 $gH\le M(u)$ 且 $M(u)\to\infty$。令 $B=\sup H^2|e|<\infty$。由非退化下界，对任意固定 $0<\eta<1$，$g\ge c_\eta B^{-1}H^2M(u)^{1-\eta}$，从而 $H^3\le C_{\eta,B}M(u)^{\eta}$。取对数得到 $\limsup\log H/\log M(u)\le\eta/3$ 及 $\liminf\log g/\log M(u)\ge1-\eta$。结合 $1\le g\le M(u)$，再取 $\eta\downarrow0$，两极限分别为 $0$ 和 $1$。每条序列固定 $S$，常数可依赖 $S$。由第二个极限，对任意固定 $\delta>0$，$g=O(M(u)^{1-\delta})$ 无法产生该类序列。

## 原固定物理端点的适用范围

在原固定轨道 $\alpha=(\sqrt2-1,2-\sqrt3)$，取 $h=(a,-b)$ 及 $n$ 为 $h\cdot\alpha$ 的最近整数。则 $h\cdot\alpha-n=a\sqrt2+b\sqrt3-a-2b-n=e$，其中 $m=-a-2b-n$，且 $H=\|h\|_\infty$。$H\ge1$ 时，$1,\sqrt2,\sqrt3$ 的有理线性独立排除零形式及最近整数平局。若最大范数素因子沿某条有界分数序列未趋于无穷，则有无界高度子列落在共同有限素数集中。该子列可取 $u=e,g=1$，与 $\log g/\log M(u)\to1$ 矛盾。绝对范数为 $1$ 时约定最大素因子为 $1$。

旧稿的普通常数 $\lambda_d=\liminf_{H\to\infty}H^2\|h\cdot\alpha\|$ 等于零，当且仅当同一实际 AR(2) 轨道的 $D_N^2=O(M_N^4/N)$ 端点失败。核验了该归约的正文及同版双审回执。当前命题给所有候选有界分数序列的必要条件。随高度扩张素数支撑的序列，及固定支撑投影经允许上式极限的公共因子归一化后的序列，仍未判定。 <file path="research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Aarithmetic_run06/endpoint_pell_reduction_v01.md" /> <file path="research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/A_ENDPOINT_PELL_ACCEPTANCE_v01.json" />

## 字节与有限核查

按作者提交的 Git blob 核对正文、清单及清单内其余绑定，共 14 个文件。7 个依赖在各自冻结提交与作者提交中字节相同。原题登记以 UTF-8 紧凑、键排序的 JSON 重新计算哈希。脚本和计划另核到明确运行源提交 `226955f66422638a8fbfb131a8fba3e1121fe695`。运行原日志共 1426 字节，与正文附带日志逐字节相同。用独立写出的四个对角式逐个比较 15 个非空子和及其零空间，与原记录一致，其中真子和退化恰有 3 个。有限证书覆盖子和恒等式及对应空间，无穷序列结论由上面的 S-单位下界和二次范数论证给出。 <run id="4fe6153c-f340-4246-9d8f-a94a5ad0052a" /> <file path="research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/A1/A1a/checks/terminal_log.txt" />
