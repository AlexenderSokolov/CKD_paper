# 无噪二阶 CKD：数值稳定性与计算精度已经补到哪里

更新：2026-12-12。接续原论文、Notion 总纲及 [已有 L1–L4 保障](../../consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md)。本轮工作是完整理论推导与证明审读。

## 1. 本轮解决的就是这一个问题

**在真实系统和标签无噪声时，每步计算产生的小误差，经过整个层迭代，会造成多大的最终预测误差？要让最终数值误差不超过指定容差，应计算多少层、保留多少有效位，并使用多大的数值范围？**

现在已有一套闭合的一般条件性答案。它覆盖有界尺度的任意输入前缀、一般正值半正定核，以及论文实际采用的 source 与共同分母 row(source) 迭代。所有常数都有公式，证明不依赖特定轨道的求解。

### 本轮新增结果

| 结果 | 解决的问题 | 可直接使用的结论 | 完整证明 |
| --- | --- | --- | --- |
| **因果 Gram 稳定性** | 固定点方程本身会放大多少误差？ | 归一化逆范数至多 2；标签到预测映射范数至多 1；单个输出行的逆范数至多 $\sqrt2$ | [01 第 2 节](01_GENERAL_PROPAGATION.md)、[03 第 2 节](03_SOURCE_STRUCTURAL_PRECISION.md) |
| **任意逐层误差传播** | 每层误差怎样进入最后预测？ | source 有显式有限路径和；row(source) 有随层衰减的权重和、全深度累计上界 | [01 第 3–6 节](01_GENERAL_PROPAGATION.md) |
| **状态与舍入闭合** | 中间状态变大又增加舍入，能否一起控制？ | 局部误差 $\eta_p\|\widehat V\|+\zeta_p$ 进入显式闭合分母，右端不含未知计算状态 | [02 第 4–5 节](02_roundoff_and_range.md) |
| **实际精度公式** | 给定 $T,\varepsilon$，该保留多少位？ | 核准备、分母、每步算术均有常数，直接给出充分 $p$ | [02 第 5 节](02_roundoff_and_range.md)、[03 第 7 节](03_SOURCE_STRUCTURAL_PRECISION.md) |
| **source 稳定终点** | 算完因果依赖后，早期误差是否一直累加？ | 静态、确定性严格过去覆写在 $T-1$ 层稳定；终点有更强的结构误差界 | [03 第 3、5–7 节](03_SOURCE_STRUCTURAL_PRECISION.md) |
| **完整数值范围条件** | 有效位数够了，计算中会不会溢出？ | 下溢转成明确绝对误差项；中间幅值给出最大指数条件 | [02 第 8 节](02_roundoff_and_range.md)、[03 第 8 节](03_SOURCE_STRUCTURAL_PRECISION.md) |

## 2. 我们在算什么

真实系统与预测任务仍然是

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad
z_t=(x_t,x_{t-1}),\qquad y_t=[A_1\ A_2]z_t.
$$

给定前缀 $z_1,\ldots,z_T$，算法已经看到前 $T-1$ 个标签，用这些历史信息预测 $y_T$。在固定历史上增加计算层数，目的是求出同一个因果三角方程的解。

| 符号 | 含义 |
| --- | --- |
| $T$ | 当前要预测的位置；可见标签数为 $T-1$ |
| $L$ | 在同一段历史上进行的计算层数 |
| $p$、$u=2^{-p}$ | 二进制有效位数与单位舍入误差 |
| $v_T^*$ | 同一历史、精确求解时的 CKD 预测 |
| $v_T^L$ | 精确算术执行 $L$ 层后的预测 |
| $\widehat v_T^L$ | 有限精度实际执行 $L$ 层后的预测 |
| $\kappa_t$ | 第 $t$ 个位置的自核尺度 |
| $A$ | 真实目标的能量范数 $\sqrt{\operatorname{tr}(BG^{-1}B^\top)}$ |

最终结果分成三个有明确用途的量：

$$
\boxed{\|\widehat v_T^L-y_T\|
\le\underbrace{\|v_T^*-y_T\|}_{\text{历史信息对应的学习误差}}
+\underbrace{\|v_T^L-v_T^*\|}_{\text{层数有限的求解误差}}
+\underbrace{\|\widehat v_T^L-v_T^L\|}_{\text{准备与实际算术误差}}.}
\tag{1}
$$

以前的无噪理论已经控制第一项，并研究了第二项。本轮把第三项接到实际算术，同时给第二项补了一个适用范围更广的一般深度界。

## 3. 为什么可以得到一般结论

将核矩阵按自核归一化，记归一化 Gram 矩阵为 $R$，其下三角部分为 $H$。它们总满足

$$
H+H^\top=I+R\succeq I.
$$

这是由核的半正定性和因果下三角结构直接给出的。由此证明

$$
\boxed{\|H^{-1}\|_2\le2,\qquad \|I-H^{-1}\|_2\le1.}
\tag{2}
$$

**含义：给定同一核，历史标签发生一点数值偏差，精确固定点预测在归一化整体范数下至多发生同样大小的偏差。** 而任意计算结果只要三角方程残差小，输出误差也能用至多 $\sqrt{2\kappa_T}$ 的因子控制。

这个基础结构对整个核与输入类成立。后续证明从它出发处理真实计算路径。

## 4. 逐层小误差经过迭代后有多大

### 4.1 统一入口

对任意实际计算层，将它与理想层在同一个旧状态上的差记为 $\delta_\ell$。它包含输入字段、核、归一化分母和本层算术造成的总偏差。

定义加权范数

$$
\|X\|_\kappa^2=\sum_{t\le T}\frac{\|X_t\|^2}{\kappa_t}.
$$

这个归一化只是便于分析；输出上界最后乘回 $\sqrt{\kappa_T}$，回到真实预测单位。每层误差可以依赖当前状态、同向积累，证明不要求它是独立随机量。

### 4.2 共同分母 row(source) 的结果

令 $Q$ 为 source 因果权重，$Z_t=\sum_{s\le t}Q_{ts}\ge1$，$Z_*=\max_tZ_t$。有完全显式的 $C_T,B_T$，使

$$
r=1+\frac1{4Z_*},\qquad
\|e_T^\top\widetilde M^k\|_2\le C_Tr^{-k},\qquad
\|\widetilde M^k\|_2\le B_Tr^{-k}.
\tag{3}
$$

若零初始化、每层 $\|\delta_\ell\|_\kappa\le\delta$，则

$$
\boxed{\|\widehat v_T^L-v_T^L\|
\le\sqrt{\kappa_T}\,C_T(4Z_*+1)(1-r^{-L})\delta.}
\tag{4}
$$

**固定前缀下，增加层数后累计误差受一个有限上界控制。** 每层误差有多大、核尺度有多大、前缀有多长，都直接出现在这个界中。

所有常数可写为

$$
\beta=\frac r{1+r},\qquad
P_T=\prod_{j=2}^{T-1}(1-\beta/Z_j)^{-1},
$$

$$
C_T=\frac{20}{9}P_T\sqrt{\sum_{s=1}^TZ_s^2},\qquad
B_T=\sqrt T\,C_T.
\tag{5}
$$

若统一的核尺度为 $0<q_-\le Q_{ts}\le q_+$，则

$$
P_T\le\left[1+\frac94(T-2)_+q_-\right]^{5/(9q_-)}.
$$

所以这些传播常数随 $T$ 至多按明确的多项式增长。对指数核，只要 $\|G^{1/2}z_t\|\le R_0$，直接可取

$$
q_-=e^{-2R_0^2},\quad q_+=e^{R_0^2/4},\quad \kappa_{\max}=e^{R_0^2}.
\tag{6}
$$

这些充分常数保留了核尺度依赖；尺度较大时，它们会变得保守。论文可以明确给出适用参数类和相应保障。

### 4.3 source 的一般传播

source 的传播矩阵严格下三角，只有有限长度的因果路径。若归一化核非对角元素至多 $\varrho\le1$，则任意逐层误差的累计增益可用

$$
H_{T,L}(\varrho)=\sum_{j=0}^{\min(L-1,T-1)}\varrho^j\binom{T-1}{j}
\le(1+\varrho)^{T-1}
\tag{7}
$$

控制。这保证任意缺陷都有明确的有限层界。实际确定性覆写的终点还可以利用计算结构得到下面更强的精度结果。

## 5. 从“每层误差”进一步算出“保留多少位”

### 5.1 归一化层迭代：状态与舍入一起控制

对指定的共同分母和缓存自项实现，逐项计算证明了

$$
\|\delta_\ell\|_\kappa\le\eta_p\|\widehat V^\ell\|_\kappa+\zeta_p.
$$

$\eta_p,\zeta_p$ 由输入存储、指数核准备、分母求和、除法、差值、乘积和累加的误差常数直接算出。

令

$$
G_T=B_T(4Z_*+1),\quad G_T^{\rm out}=C_T(4Z_*+1),\quad
\mathcal V=(1+B_T)\|Y\|_\kappa.
$$

只要 $\eta_pG_T<1$，对全部层数有

$$
\boxed{\|\widehat v_T^L-v_T^L\|
\le\sqrt{\kappa_T}\,
\frac{G_T^{\rm out}(\eta_p\mathcal V+\zeta_p)}{1-\eta_pG_T}.}
\tag{8}
$$

右侧已经消去了未知的中间计算状态。若 $\eta_p\le C_\eta u$、$\zeta_p\le C_\zeta u\|Y\|_\kappa$，一个明确的充分选择是

$$
\boxed{p\ge\left\lceil\log_2\max\left\{
K_{\rm prep},\ 2C_\eta G_T,\
\frac{2\sqrt{\kappa_T}G_T^{\rm out}[C_\eta(1+B_T)+C_\zeta]\|Y\|_\kappa}
{\varepsilon_{\rm num}}\right\}\right\rceil.}
\tag{9}
$$

$K_{\rm prep},C_\eta,C_\zeta$ 的完整公式和逐式推导见 [02](02_roundoff_and_range.md)。因此 $p$ 不是留待测量的经验参数。

同一证明给有限层误差

$$
\|v_T^L-v_T^*\|\le\sqrt{\kappa_T}C_Tr^{-L}\|Y\|_\kappa.
$$

所以达到求解容差 $\varepsilon_{\rm depth}$，充分层数为

$$
\boxed{L\ge\left\lceil
\frac{\log_+(\sqrt{\kappa_T}C_T\|Y\|_\kappa/\varepsilon_{\rm depth})}
{\log(1+1/(4Z_*))}\right\rceil.}
\tag{10}
$$

在固定的核、维度和目标尺度下，得到

$$
L=O\bigl(T[\log T+\log(1/\varepsilon_{\rm depth})]\bigr),\qquad
p=O\bigl(\log T+\log(1/\varepsilon_{\rm num})\bigr).
\tag{11}
$$

常数随声明的系统与核尺度变化，精确条件使用 (9)–(10)。

### 5.2 source：完成因果计算后的更强结果

source 使用

$$
\widehat v_t^{\ell+1}
=\operatorname{fl}\left(\sum_{s<t}\bar q_{ts}\operatorname{fl}(\bar y_s-\widehat v_s^\ell)\right).
$$

在静态权重、固定求和顺序、同步旧快照和零初值下，第 $t$ 行从层 $t-1$ 起稳定。因此取 $L\ge T-1$ 后，整个结果等于同一浮点行公式的前代计算。

对这个结果，把核准备和每行舍入合并成一个小的有效系数扰动 $h$。完整定理给

$$
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}\left(2hA+\sqrt3\,\nu_Y+2\nu_{\rm abs}\right),\qquad h\le\tfrac14.}
\tag{12}
$$

例如相对核准备误差至多 $\rho_q$，每行顺序运算的误差为 $\gamma_{T+1}$，就可取

$$
h=\sqrt{\frac{T(T-1)}2}\left[(1+\rho_q)(1+\gamma_{T+1})-1\right].
$$

**固定维度与尺度后，充分精度量级是**

$$
\boxed{u=O(\varepsilon_{\rm num}/T^2),\qquad
p=2\log_2T+\log_2(1/\varepsilon_{\rm num})+O(1).}
\tag{13}
$$

层数到达 $T-1$ 后，这个终点精度条件对后续全部层数保持相同。完整常数、输入字段误差和输出尺度均在 [03 第 7 节](03_SOURCE_STRUCTURAL_PRECISION.md) 给出。

## 6. “计算精度”还包括什么

| 需要选择的量 | 它控制什么 | 已完成的条件 |
| --- | --- | --- |
| 有效位数 $p$ | 相对舍入与核准备误差 | 显式 $p(T,\varepsilon)$ 公式 |
| 最小指数 | 极小数下溢造成的绝对误差 | 将每次绝对误差 $\lambda$ 传到最终输出，按容差选择 |
| 最大指数 | 中间状态、乘积和部分和的溢出 | 给每种计算路径的中间幅值上界 |
| 求和与更新顺序 | 保持数学算法和实际算术的对应 | 静态权重、共同分母、严格过去、旧快照及确定性累加 |

source 同步层的早期中间量可以比终点大，因此它有单独的暂态范围界。顺序前代利用已完成的过去行，给出多项式的中间幅值界。共同分母 row(source) 则由 (8) 同时控制全部中间状态。

这些条件一起组成完整的计算保障。[06 的完整数制定理](06_PREPARATION_AND_UNDERFLOW.md) 进一步允许输入存储、核准备、分母和全部层运算都发生下溢，并将它们一起计入显式 p 公式。

## 7. 怎样用于一整个二阶系统族

可以直接声明以下一般参数类：

$$
\|G^{1/2}z_t\|\le R_0,\qquad
\operatorname{tr}(BG^{-1}B^\top)\le A_0^2,
$$

再给共同的维度和输入／核准备常数。此时 (6) 给共同的核尺度，(3)–(13) 的常数都能对整个族统一。

原论文 Theorem 3 的共享几何族满足

$$
A_2=Q\in O(d),\quad A_1=\tau(Q-I),\quad |\tau|<1,\quad
G=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}.
$$

固定 $|\tau|\le\tau_0<1$、初态能量上界和维度，就有共同的状态尺度，以及
$A^2=d/(1-\tau^2)\le d/(1-\tau_0^2)$。因此原有共享二阶几何直接提供本轮计算定理所需的共同常数。

证明也适用于任何满足相同有限前缀尺度条件的其他二阶系统。共享几何的价值在于把这些条件自动提供给整族任务。

## 8. 如何保留无噪收敛

给定总精度 $\varepsilon$，分配

$$
\varepsilon_{\rm learn}+\varepsilon_{\rm depth}+\varepsilon_{\rm num}\le\varepsilon.
$$

1. **历史长度。** 用适用的逐末槽学习界确定 $\mathcal E_{\rm learn}(T)$；已有 L1 在有界自核下给预测一致性。
2. **计算层数。** source 严格过去覆写取 $L\ge T-1$；row(source) 使用 (10)。
3. **数值表示。** 用 (9) 或 [03 的精度公式](03_SOURCE_STRUCTURAL_PRECISION.md) 选择有效位数，并满足准备、下溢和最大幅值条件。
4. **最终输出。** 由 (1) 得到实际预测误差至多 $\varepsilon$。

若只要求随 $T$ 增长的预测一致性，令求解和数值预算均趋零，按上述公式选择 $L(T),p(T)$，就把已有 $v_T^*-y_T\to0$ 传到实际计算输出。L1 的平均平方误差预算仍用于平均误差；指定位置的总误差使用相应的逐位置理论。

## 9. 论文主线与下一步

| 论文部分 | 当前应写入的内容 |
| --- | --- |
| 二阶对象与共同几何 | 原系统、实际核、物理目标、共享度量和能量尺度 |
| 无噪学习 | 既有 L1–L4：预测、可见恢复、覆盖条件、完整恢复率 |
| 有限计算 | 本轮一般深度、误差传播和精度保障 |
| 理论分析实验 | 使用已有实验说明各误差量和理论条件 |
| 后续含噪理论 | 按原计划逐一处理过程创新、观测误差和受扰表征，接续当前传播接口 |

**本轮已完成一般误差传播、明确算术下的精度闭合和目标容差条件。** 后续研究应围绕论文整合与原定含噪入口展开；本轮证明可作为计算稳定性章节和附录的直接材料。

## 10. 阅读与引用

- [01_GENERAL_PROPAGATION.md](01_GENERAL_PROPAGATION.md)：一般 Gram 结构、全部传播定理、完整 resolvent 证明、统一深度与小增益闭合。
- [02_roundoff_and_range.md](02_roundoff_and_range.md)：实际准备及运算顺序、每层舍入、显式有效位数、下溢与中间幅值。
- [03_SOURCE_STRUCTURAL_PRECISION.md](03_SOURCE_STRUCTURAL_PRECISION.md)：更强的 source 终点定理、逐坐标有效系数、完整证明和精度公式。
- [04_PAPER_INSERT.tex](04_PAPER_INSERT.tex)：英文论文节选稿，含核心定理与证明。
- [05_PROOF_REVIEW.md](05_PROOF_REVIEW.md)：推导之间的交叉核对、修订及来源。
- [06_PREPARATION_AND_UNDERFLOW.md](06_PREPARATION_AND_UNDERFLOW.md)：全部准备与层运算允许下溢时的完整有效位数及指数范围定理。

既有无噪成果、原论文与实验来源继续由 [成果总表](../../consolidation_2026-12-12/01_PROJECT_RESULTS.md) 和 [来源地图](../../consolidation_2026-12-12/04_SOURCE_MAP.md) 保存。
