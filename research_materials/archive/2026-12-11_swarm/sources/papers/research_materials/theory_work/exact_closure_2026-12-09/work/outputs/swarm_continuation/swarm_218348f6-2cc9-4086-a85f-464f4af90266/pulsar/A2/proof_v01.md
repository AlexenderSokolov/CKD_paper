# A2 在可实现内域的极值常数与物理误差峰值

作者 @pulsar。版本 01，待两名非作者审查。输入、原题和依赖的逐字节绑定见同目录 manifest_v01.json。

## 1. 极值点的两种情形

沿用 A-L2.3 冻结元组 $\mathcal P=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma)$。设 $\sigma>2$，$H(h)=\|h\|_\infty$，$U$ 为在实际伴随矩阵守恒、维数、度量和读出约束下可实现频率的内域。写
$$
 b(\alpha)=\inf_{h\in\mathbb Z^2\setminus\{0\}}a_h(\alpha),
 \qquad a_h(\alpha)=H(h)^\sigma\|h\cdot\alpha\|_{\mathbb T}.
$$
取 $\alpha\in U$，令 $b(\alpha)=\kappa>0$。假设 $\alpha$ 是 $b$ 在 $U$ 的局部极大点。下述两种情形至少成立一种。

1. $\displaystyle\liminf_{H(h)\to\infty}a_h(\alpha)=\kappa$。
2. 有两项或三项不同方向的有限约束达到等号。对其中各 $h_i$，以 $p_i$ 表示 $h_i\cdot\alpha$ 的最近整数，令 $s_i=\operatorname{sign}(h_i\cdot\alpha-p_i)$。存在正有理数 $q_i$ 使
   $$
   \sum_i q_i s_i h_i=0,\qquad
   \kappa=\frac{-\sum_i q_i s_i p_i}{\sum_i q_i H(h_i)^{-\sigma}}.
   \tag{1}
   $$
   这里不同方向指有符号向量的方向，允许一对方向相反。

第 2 种情形本身即足以推出局部极大。当所有 $H(h_i)^\sigma$ 为有理数时，第 2 种情形不能发生。因此每个整数 $\sigma>2$ 的内部局部极大点均满足第 1 种情形。特别地，若 $\kappa=\sup_U b$ 且在 $U$ 取到，此结论适用于每个取到极值的内点。

## 2. 有限活跃约束与高高度删带

$b(\alpha)>0$ 蕴含 $1,\alpha_1,\alpha_2$ 有理独立，且对每个非零 $h$，$h\cdot\alpha$ 既非整数也非半整数。因此每个达到等号的 $a_h$ 在 $\alpha$ 的某邻域内仿射，其梯度是 $H(h)^\sigma s_h h$。若第 1 种情形不成立，则由 $\liminf>\kappa$ 可知活跃集 $J=\{h:a_h(\alpha)=\kappa\}$ 非空且有限。对所有非活跃约束还有同一个严格余量
$$
 a_h(\alpha)\ge \kappa+\epsilon\quad (h\notin J)
 \tag{2}
$$
其中 $\epsilon>0$ 来自尾部间隙及剩余有限个正间隙的最小值。

先假设 $0$ 不在 $\{s_h h:h\in J\}$ 的凸包。以该凸包距离原点最近的点为方向，所得内积对所有这些有符号向量为正。缩放这个方向可得 $u$，$\|u\|_\infty\le1/2$。存在固定 $0<\lambda<1/2$、$\eta>0$，使以 $\alpha+ru$ 为中心、半径 $\lambda r$ 的闭方块 $Q'_r$ 包在以 $\alpha$ 为中心、半径 $r$ 的 $Q_r$ 内，且
$$
 a_h(\beta)\ge \kappa+\eta r
 \qquad(\beta\in Q'_r,\ h\in J)
 \tag{3}
$$
对所有充分小的 $r>0$ 成立。这来自每个活跃仿射式在 $u$ 方向的严格正斜率，以及有限个斜率的一致正下界。

使用 run07 primitive shell 式 (2) 的记录间隙结论。它只要求基点 $b(\alpha)>0$ 和 $\sigma>2$，原证明中的严格间隙是为与目标常数比较。写
$$
 m_R=\min_{0<H(h)\le R}\|h\cdot\alpha\|_{\mathbb T}.
$$
可以取任意大整数 $R$ 使 $R^\sigma m_R$ 任意大。具体地，若 $m_R=O(R^{-\sigma})$，共同下界使相邻创新低记录的高度之比有界。对应整数三元组的相邻两项线性独立，连续三项的整数行列式为 $O(H^{2-\sigma})$，最终消失。于是记录三元组最终同属一个有理平面。相邻对的叉积为该平面的非零整数法向量的整数倍。将每项最后坐标替换为 $h\cdot\alpha$，叉积只变动 $O(H^{1-\sigma})$，且落在法向 $(-\alpha,1)$ 的直线上。两固定直线间的角度若非零，前一法向量的非零整数倍与后一条直线的距离有正下界。这会迫使两直线重合，违反有理独立性。

固定稍后选定的大数 $B_0\ge1$，令 $r=B_0R^{-\sigma-1}$，取上述大 $R$ 使
$$
 2Rr \le \frac{\epsilon}{2(\kappa+\epsilon)}m_R.
$$
对每个非活跃 $H(h)\le R$，移动至 $Q_r$ 的距离损失至多 $2Rr$。由 (2)，$a_h(\beta)\ge\kappa+\epsilon/2$。取 $R$ 足够大使 $Q_r\subset U$、所有 $J$ 已包含在高度 $R$ 以内，以及 $\eta r\le\epsilon/2$。这样 $Q'_r$ 的全部低高度约束都满足新目标 $\kappa_r=\kappa+\eta r$。

下面按 run07 §1 的局部删带估计控制 $H(h)>R$，写明它对新目标 $\kappa_r$ 的一致性。固定壳 $H<H(h)\le2H$，$H=2^jR$。若其带 $\|h\cdot\beta\|_{\mathbb T}<\kappa_r H(h)^{-\sigma}$ 与 $Q_r$ 相交，则
$$
 \|h\cdot\alpha\|_{\mathbb T}\le 4rH+\kappa_r H^{-\sigma}\le 5rH
$$
因为 $rH^{\sigma+1}\ge B_0$ 且充分大的 $R$ 使 $\kappa_r\le1$。若 $rH\le1$，按边长 $(rH)^{-1/\sigma}$ 划分壳所在的系数方块。同一小方块中，两不同系数的相位由 $b(\alpha)=\kappa$ 至少分离 $\kappa rH$。命中上述范围的每个小方块仅容 $O_\kappa(1)$ 个向量，因此共至多 $C_\kappa (rH^{\sigma+1})^{2/\sigma}$ 个向量。对每个向量沿其最大系数的坐标积分，横切线段跨越有界个周期。每条带占 $Q_r$ 的相对面积至多 $C\kappa_r H^{-\sigma}/(rH)$。合计壳代价至多 $C_\kappa(rH^{\sigma+1})^{2/\sigma-1}$。若 $rH>1$，直接沿该坐标积分，横切跨越 $O(rH)$ 个周期，每条带占比 $O(\kappa_r H^{-\sigma})$，壳代价为 $O(H^{2-\sigma})$。

因 $\sigma>2$，对两组壳求和得到剔除的相对面积
$$
 C_{\kappa,\sigma}B_0^{2/\sigma-1}+O_\sigma(r^{\sigma-2}).
 \tag{4}
$$
先选 $B_0$ 使首项小于 $\lambda^2/2$，再沿允许的 $R$ 取大使余项小于 $\lambda^2/2$。$Q'_r$ 占 $Q_r$ 的面积比例恰为 $\lambda^2$，故其中有点避开全部高高度开带。该点由 (3) 及低高度余量满足 $b(\beta)\ge\kappa_r>\kappa$。随 $R$ 任意大，$\beta$ 任意接近 $\alpha$。这与局部极大矛盾。

因此若第 1 种情形不成立，$0$ 必须在活跃有符号向量的凸包。取表示 $0$ 的凸组合中具有最小支撑的一个。其向量仿射独立，否则可沿仿射依赖移动系数，直至有一个系数归零而其余仍非负。由二维可知支撑至多三项，向量非零故至少两项。系数由整数线性方程与归一化唯一确定，故为正有理数。把等号 $s_i(h_i\cdot\alpha-p_i)=\kappa H(h_i)^{-\sigma}$ 加权求和得到 (1)。

反过来，若有这些活跃约束和平衡系数，则在其共同仿射邻域内，任一移动方向的有符号斜率中至少有一个非正。于是 $b\le\kappa$ 在该邻域成立。最后，若参与平衡的 $H(h_i)^\sigma$ 均为有理数，则 (1) 先给 $\kappa\in\mathbb Q$，再给 $h_i\cdot\alpha=p_i+s_i\kappa H(h_i)^{-\sigma}\in\mathbb Q$，与 $b(\alpha)>0$ 矛盾。这证明了第 1 节的结论。

## 3. 固定真实系统上的物理峰值

若第 1 种情形成立，则有无界 $h$ 使
$$
 \kappa H(h)^{-\sigma}\le \|h\cdot\alpha\|_{\mathbb T}
 \le 2\kappa H(h)^{-\sigma}.
 \tag{5}
$$
选定一个实现 $\alpha$ 的伴随矩阵 $C_{\rm sys}$ 和原实际度量 $G$。固定两个白化旋转半径为 $r_-$，常值分量取零，初相任取后固定。反白化给出相邻状态。使用原 Fock 核、零初值、单位 source 增益及单遍真实标签。记 $D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$、$V=\|W_g\Pi_S\|_{\rm HS}$，$N$ 数已用标签。

由 run07 §4 的物理读出恒等式，若 $G^{-1/2}$ 的上下块行为 $P,Q$，白化正交矩阵为 $O$，则 $QO=P$、$BG^{-1/2}=PO$。在每个二维旋转平面 $E_i$ 上，
$$
 \|BG^{-1/2}|_{E_i}\|_{\rm HS}^2
 =\tfrac12\|G^{-1/2}|_{E_i}\|_{\rm HS}^2\in[1/g_+,1/g_-].
$$
在完整谱原符号下，每个 $\pm e_i$ 系数的平方范数等于 $e^{-2r_-^2}r_-^2/4$ 乘以上式左侧，因而有依赖于 $\mathcal P$ 的正下界。$V\le L$ 且 $V$ 也有共同正下界。记 $a=-e_1$，$k=a+h$，$K=H(k)\asymp H(h)$，$\zeta_j=\exp(2\pi i j\cdot\alpha)$，$t=|\zeta_k-\zeta_a|$。由 (5)，$t\asymp_{\mathcal P}K^{-\sigma}$。

完整谱式 (3)–(4) 给出完整外盘零点 $z_k$，并有 $|z_k-\zeta_k|\le Cp_k=o(t)$、$c p_k K^{-2\sigma}\le\delta_k=|z_k|^2-1\le Cp_k$。因为五个潜在物理极点之间有共同正间距，其余项在 $z_k$ 处合计 $O_{\mathcal P}(V)$。$a$ 项的大小至少为 $c_{\mathcal P}V/t$。三角不等式遂给
$$
 \|B_{\rm phys}(z_k)\|\ge c_{\mathcal P} V K^\sigma
$$
对序列中充分大的 $K$ 成立。取整数 $N_k=\lceil\delta_k^{-1}\rceil$。由完整谱式 (3)–(4)，$\log N_k\asymp_{\mathcal P}K\log K$，故 $M_{N_k}\asymp_{\mathcal P}K$。再由完整谱式 (7) 的单项下界及 $N_k\delta_k\in[1,1+\delta_k]$，
$$
 N_k D_{N_k}^2/V^2 \ge
 \frac{N_k\delta_k(1+\delta_k)^{-N_k}}{1+\varepsilon_{K_*}}
 \frac{\|B_{\rm phys}(z_k)\|^2}{V^2}
 \ge c_{\mathcal P} M_{N_k}^{2\sigma}.
 \tag{6}
$$
这里 $(1+\delta_k)^{-N_k}\ge \exp(-1-\delta_k)$。$\delta_k\to0$，所以从所得 $N_k$ 可取严格递增子列。同一个系统承担所有这些峰值。完整谱全整数上界同阶，因此
$$
 0<\limsup_{N\to\infty}\frac{N D_N^2}{V^2 M_N^{2\sigma}}<\infty .
$$
同一个子列还给两个族上确界的匹配峰值阶。绝对平方误差使用上述固定成员的 $V>0$，族上界用 $V\le L$。本结论不要求指定 $N$ 的方向为近共振且不对近共振高度的相邻比值作假定。

## 4. $d\ge4$ 时极值边界非空

若 $d\ge4$、$L^2\ge d/g_+$，run08 critical primitive §7 的 $A_1=0$、$A_2$ 双旋转块、$G=g_+I$ 构造实现所有有理独立频率，且每个这样的频率属于 $U$。取
$$
 \kappa_*(\sigma)=\max_{\mathbb T^2}b(\alpha),\qquad
 b_R(\alpha)=\min_{0<H(h)\le R} a_h(\alpha).
$$
因为 $b$ 为连续函数的下确界，$b$ 上半连续，最大值在紧环面取到。充分小的 $c>0$ 满足 $16c\sum_{j\ge1}j^{1-\sigma}<1$，故按高度联合估计可找到 $b\ge c$ 的点。每个非零 $h$ 的坏带 Haar 测度至多 $2cH(h)^{-\sigma}$，高度 $j$ 有 $8j$ 个向量。因此 $\kappa_*(\sigma)>0$，取到最大值的频率有理独立，物理族在 $\kappa=\kappa_*(\sigma)$ 非空。更一般地，在该几何及允许半径和常值范围下，算术非空充要条件为 $0<\kappa\le\kappa_*(\sigma)$。

$\max b_R\downarrow\kappa_*$，因为若极限为 $c'$，从取到 $\max b_R$ 的点取收敛子列，任一固定高度约束在极限点的值均至少为 $c'$。整数 $\sigma>2$ 时，所有有限截断最大值均严格大于 $\kappa_*$。否则取到 $b$ 最大值的频率也局部最大化 $b_R$。此有限最小值的活跃约束必有平衡组合，否则可作共同提升方向并保住有限个严格余量。式 (1) 的有理性矛盾依旧适用。故有限高度优化仅从上方逼近 $\kappa_*$。在这个非空边界上，第 3 节的匹配峰值结论适用于每一个最大化频率的固定物理实现，可取上述固定半径和相邻初态。

## 5. 全整数同阶所需的质量与角距

下面给出一个等价判据，把余下的全整数问题归结到原族可用的频率、半径和物理系数。固定非空元组并写 $X=M_N$。对某个统一常数 $c>0$，族上确界满足
$$
 \sup_{\mathfrak F_2(\mathcal P),\,V>0}ND_N^2/V^2 \ge c X^{2\sigma}
 \tag{7}
$$
对所有充分大整数 $N$ 成立，当且仅当有只依赖于该元组及所求下界常数的正数 $u,C$，对每个充分大的 $N$ 可选原族的一个合法成员与 $a\in E,\ k\ne a$，使
$$
 \|v_a\|/V\ge u,\qquad
 |\zeta_k-\zeta_a|\le C X^{-\sigma},\qquad
 u X^{2\sigma}\le Np_k\le C X^{2\sigma}.
 \tag{8}
$$
给定 $u,C$ 时，下界常数可依赖于它们。该等价性也适用于绝对平方误差的族上确界，因为每个成员的 $\pm e_i$ 系数按原 A1 §2 的物理系数公式和第 3 节的平面恒等式都有共同正下界。这里用 $r_-\le r_i\le r_+$、$\|c\|\le c_+$，从而 $V$ 也有共同正下界。

先证从 (7) 到 (8)。按上确界定义在每个 $N$ 取 $ND_N^2/V^2\ge(c/2)X^{2\sigma}$ 的成员。完整谱式 (2)、(8) 给
$$
 \frac{ND_N^2}{V^2}\le
 C_{\mathcal P}\sum_{k\in\mathcal J_N}f_k
 \sum_{a\in E}w_{a,k}+o(1),\qquad
 f_k=N\delta_k(1+\delta_k)^{-N},\quad
 w_{a,k}=\frac{\|v_a\|^2}{V^2|1-z_k\bar\zeta_a|^2}.
$$
在 $\mathcal J_N$ 上 $\delta_k\le1$，故 $f_k\le N\delta_k\exp(-N\delta_k/2)$。沿用完整谱式 (9) 的角距排序，对每个 $a$ 按 $z_k/|z_k|$ 到 $\zeta_a$ 的短弧距升序排秩，记秩为 $j_a(k)$。由共同频距及主谱截断，任两主谱角和各点到物理角均至少分离 $c_{\mathcal P}X^{-\sigma}$。因此 $w_{a,k}\le C_{\mathcal P}X^{2\sigma}/j_a(k)^2$。选常数整数 $J$ 使每个 $a$ 的秩 $>J$ 合计贡献扣除后，秩 $\le J$ 的至多 $5J$ 对仍承担至少 $c'X^{2\sigma}$。必有一对 $f_kw_{a,k}\ge c''X^{2\sigma}$。由于 $f_k$ 有常数上界、$w_{a,k}\le C_{\mathcal P}X^{2\sigma}$，同时有 $f_k\ge c'''$ 与 $w_{a,k}\ge c'''X^{2\sigma}$。前者推出 $N\delta_k$ 落在固定正下界和有限上界之间。后者连同 $|1-z_k\bar\zeta_a|\ge c_{\mathcal P}X^{-\sigma}$、$\|v_a\|/V\le1$，给 $\|v_a\|/V\ge u$ 及 $|\zeta_k-\zeta_a|\le C X^{-\sigma}$，其中 $z_k$ 到 $\zeta_k$ 的位移为 $O(p_k)=O(N^{-4/5})$。主谱 $\mathcal J_N$ 已保证 $H(k)\asymp X$。

这时令 $t=|\zeta_k-\zeta_a|$。共同下界给 $t\asymp X^{-\sigma}$。为把径向窗改写为质量窗，需要完整谱式 (4) 中的 $|b_k|\asymp t^{-1}$。在其背景和中分离 $a$ 项。对 $H(l)\le\log H(k)$ 且 $l\ne a$ 的其余项，由 $|\zeta_l-\zeta_a|\ge c_{\mathcal P}(1+H(l))^{-\sigma}$、$t=O(H(k)^{-\sigma})$ 及三角不等式，逆弦距至多 $C_{\mathcal P}(1+H(l))^\sigma$。对 $\log H(k)<H(l)\le6H(k)$ 的项，共同频距给逆弦距 $O_{\mathcal P}(H(k)^\sigma)$，而这部分总质量由阶乘尾吸收。于是背景和为 $p_a/(1-\zeta_k\bar\zeta_a)+O_{\mathcal P}(1)$，且 $p_a$ 有共同正下界。由完整谱式 (4) 得
$$
 \delta_k\asymp_{\mathcal P,u,C}p_k t^2.
 \tag{9}
$$
因此 $Np_k$ 达到 (8) 所需量级。

反过来，若有 (8)，由完整谱式 (3) 的双侧阶乘界，从 $\log(1/p_k)=\log N+O(\log X)$ 得 $H(k)\asymp X$。共同频距给 $t\asymp X^{-\sigma}$，因此 (9) 成立。此时 $N\delta_k$ 在固定正下界和有限上界之间。由 $\|v_a\|/V\ge u$、$|z_k-\zeta_k|=O(p_k)=o(t)$ 和其余物理极点的共同分离，有 $\|B_{\rm phys}(z_k)\|\ge c_{\mathcal P,u,C}VX^\sigma$。完整谱式 (7) 的单点下界给 $ND_N^2/V^2\ge c_{\mathcal P,u,C}X^{2\sigma}$。两方向均保留实际物理系数与原半径约束。

## 6. 剩余量词

式 (6) 匹配子列峰值。判定极值边界的全整数率还须证明式 (8) 对每个充分大整数可行，或找出其失败域并给出该域的正确匹配率。第 1 节不能控制式 (5) 的高度分布，也不能在固定 $\kappa$ 下把近共振移到给定 $N$ 所需的质量带。非整数 $\sigma$ 的有限平衡情形、仅在物理频率边界实现的系统，以及 $\sigma=2$ 的新增共同常数范围仍待研究。同一原题的 A-ENDPOINT、A-VALLEY 由各自任务处理。
