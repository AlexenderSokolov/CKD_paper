# Task C 摘要：Theorem 3 独立审查、$G_\tau$ 几何与统一预算

> 交付物 **D4**（`results/C_shared_geometry/`）。审查对象：`paper/sections/03_main_results.tex` 的 `thm:geometry`（Theorem 3）、
> `cor:fixedtau`（Corollary 2）、`app:geometry`、`01_introduction.tex` L37–61、`02_framework.tex`。
> **独立性**：原稿证明与 Task A/B 的结论均未当作已知；每步代数重新计算。原稿未改（9 个源文件 SHA-256 全部匹配 `input_manifest`，
> `verify_inputs.py` 18/18 PASS）。
> 状态标签：`proved` / `conditional` / `unverified` / `refuted` / `blocked`。证据等级：L1 原稿已证，L2 原稿要点式，
> L3 本审查独立证明（新增），L4 候选/解释性。

---

## 1. 总裁决

**Theorem 3 成立**（`proved`）。原稿 `app:geometry` 的证明**只差一行**：代换
$A_2=Q,\ A_1=\tau(Q-I)$ 后没有核对 $(1,1)$ 块。本审查给出闭式 defect

$$C^{\mathsf T}G_\tau C-G_\tau
=\begin{bmatrix}\tau I_d\\ I_d\end{bmatrix}\big(A_2^{\mathsf T}A_2-I_d\big)\begin{bmatrix}\tau I_d&I_d\end{bmatrix}
=\begin{bmatrix}\tau^2D&\tau D\\ \tau D&D\end{bmatrix},\qquad D=A_2^{\mathsf T}A_2-I_d,$$

它在 $A_1=\tau(A_2-I)$ 时恒成立；于是 $(1,1)$ 块 $=\tau^2\cdot(2,2)$ 块，自动为零。整个定理变成两行：
$(2,2)$ 块逼出 $A_2^{\mathsf T}A_2=I$；再令 $A_1=\tau(A_2-I)+E$，$(1,2)$ 块恰为 $E^{\mathsf T}A_2$，正交可逆迫使 $E=0$。
（符号验证 `check_blocks.py` A1,A2,B1–B3；正向精确有理数验证 48 例 C-*；反向 D1–D4。）

**真正的薄弱处**不是 Theorem 3，而是 **Corollary 2**（构造未给，`conditional`）与**原稿对 $G_\tau$ 的几何定位**
（形式相似不等于几何等价）。

---

## 2. 欧氏正交条件对两条 lag 的限制（Q-C1）

- **对象/空间**：两条 lag 算子 $A_1,A_2:\mathbb R^d\to\mathbb R^d$（各自标准欧氏），联合 $C=\begin{bmatrix}A_1&A_2\\I&0\end{bmatrix}$
  在 $(\mathbb R^{2d},\langle\cdot,\cdot\rangle)$ 上。"两条 lag"也可读作状态块 $x_t,x_{t-1}$（$G_\tau$ 诱导的内积）；Theorem 3 是**算子**命题。
- **代数方程**（$G_0=I$）：$A_1^{\mathsf T}A_1=0$，$A_1^{\mathsf T}A_2=0$，$A_2^{\mathsf T}A_2=I_d$。
- **充要条件**：$C^{\mathsf T}C=I_{2d}\iff A_1=0\ \wedge\ A_2\in O(d)$（实数域上 $A_1^{\mathsf T}A_1=0\Rightarrow\|A_1\|_F^2=0$）。
  对两条 lag **不对称**：lag-1 被杀成 $0$（$0$ 维），lag-2 落在 $O(d)$（$d(d-1)/2$ 维）。
- **满足例**：$d=1$：$x_{t+1}=x_{t-1}$（周期 2）、$x_{t+1}=-x_{t-1}$（周期 4）；$d=2$：$A_1=0,\ A_2=J$（周期 8）。
- **不满足例**：$A_1=A_2=-1$（$C^{\mathsf T}C=\begin{bmatrix}2&1\\1&1\end{bmatrix}$，即原稿反例，它属于 $G_{1/2}$ 族）；
  $A_1=6/5,A_2=-1/5$（Task B）；零系统（$C$ 幂零）；$A_2=0.9$。
- **退化**：$A_2=I$（重根 $\pm1$）仍成立；非对称 $A_2$（旋转）、复特征值仍成立；**非正规不可能在族内**
  （$A_1$ 是正交 $A_2$ 的多项式）；复数域按原表述**不成立**（需共轭转置/ $U(d)$）；$|\tau|=1$ 代数成立但度量退化。
- **困难来源**：等距要求把可行动力学压到低维流形，而非 state lifting；$d=1$ 的欧氏族只剩两个纯振子。

---

## 3. $G_\tau$ 的几何意义（Q-C3）

**它是状态(pair)空间 $\mathbb R^{2d}$ 上的固定对称正定度量**，不是参数空间度量、不是 Fisher/pullback 型、不是数据协方差。

- 对称；$\operatorname{spec}G_\tau=\{1+\tau,1-\tau\}$（各 $d$ 重）；$\succ0\iff|\tau|<1$；$\det G_\tau=(1-\tau^2)^d$。
- 关于 $\tau$ **仿射**（$G_\tau=I+\tau J$，$J$ 特征值 $\pm1$）但**无 Loewner 单调性**；条件数 $\frac{1+|\tau|}{1-|\tau|}\to\infty$。
- $\tau\to\pm1$：半正定、秩 $d$、核 $\{(u,\mp u)\}$；**$\tau$ 无 $\infty$**（$|\tau|>1$ 时 $G_\tau$ 不定，不再是度量）。
- 变换律：$p\mapsto Sp$ ⇒ $C\mapsto SCS^{-1}$、$G_\tau\mapsto S^{-\mathsf T}G_\tau S^{-1}$（$(0,2)$ 张量；写成 $S^{\mathsf T}GS$ 是错的）。
- 和差分解：$p^{\mathsf T}G_\tau p=\frac{1+\tau}{2}\|x+y\|^2+\frac{1-\tau}{2}\|x-y\|^2$；
  $R=G_\tau^{1/2}=\begin{bmatrix}aI&bI\\bI&aI\end{bmatrix}$，$a,b=\frac{\sqrt{1+\tau}\pm\sqrt{1-\tau}}{2}$；$RCR^{-1}\in O(2d)$。
- 轨道能量 $p_t^{\mathsf T}G_\tau p_t\equiv s_\tau^2$；指数核自核 $\kappa_t\equiv e^{s_\tau^2}=e^\beta$（$\beta:=s_\tau^2$），
  归一化后 $\beta=1,\ \kappa=e$（原稿的 $e$）。
- **几何解释（可证）**：水平集为椭球（沿 $(u,u)$ 的半轴 $s/\sqrt{1+\tau}$，沿 $(u,-u)$ 的为 $s/\sqrt{1-\tau}$）；体积元 $(1-\tau^2)^{d/2}dp$；
  测地线为直线（曲率 0）；等距群 $\cong O(2d)$；轨道边际稳定（$|\lambda|=1$）不收敛。
- **唯一性（新）**：单个成员的不变型空间可 $>1$ 维（$d=2,Q=I$ 为 6，一般点 3）；但**整族** $\{C_Q\}_{Q\in O(d)}$ 的公共对称不变型恰为
  $\mathbb R G_\tau$（一维）。故"$G_\tau$ 是共享几何"只能按整族陈述。

**判定**：形式相关块 $[[I,\tau I],[\tau I,I]]$ 与相关系数矩阵同形，但对象空间不同；**不构成与参数几何或数据几何的等价**。

---

## 4. 统一残差预算（Q-C4，新增候选）

**恒等式（成立）**：$B_QG_\tau^{-1}B_Q^{\mathsf T}=\dfrac{1}{1-\tau^2}I_d$，故
$\|B_QR^{-1}\|_F^2=\|W_g\|_{\mathrm{HS}}^2=\dfrac{d}{1-\tau^2}$，**与 $Q$ 无关**（精确有理数多点验证 E-*）。

**定理（条件命题，原稿未陈述）**：设 $|\tau|<1$、$Q\in O(d)$、$s_\tau^2=p_1^{\mathsf T}G_\tau p_1$、核 $K=\exp(p^{\mathsf T}G_\tau q)$、
目标精确线性、source-normalized CKD 的固定点残差 $r_t$。则对每个 $N$
$$\sum_{t\le N}\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|^2-\|W_g-W_N\|^2\le\frac{d}{1-\tau^2},
\qquad \sum_{t\ge1}\|r_t\|^2\le e^{s_\tau^2}\frac{d}{1-\tau^2},\quad \|r_t\|\to0 .$$
归一化（$s=1$）后右端为 $e\,d/(1-\tau^2)$。**成立条件**：度量**指数**核（非线性）、目标无噪、**固定点**（无限深度）、$|\tau|<1$。
**等号/缺口**：等号 $\iff W_N=W_g$；一般缺口 $\Delta=\lim_N\|W_g-W_N\|^2_{\mathrm{HS}}\ge0$。
**不推出**：速率、算子恢复、有限深度结论；$\tau\to\pm1$ 时常数发散。
**一致性**：就是 `thm:budget` 在度量指数核 + 等距族上的实例；Task B 的 AR(2)（$|A_2|=1/5$）**不在**族内（defect≈3.05），
其预算结构相同、常数不同（$\|W_*\|^2=37/25$）。

---

## 5. 反例与边界（均附检查）

| 现象 | 结论 | ID |
|---|---|---|
| $|\tau|=1,Q=-I$：$x_{t+1}=-2x_t-x_{t-1}$ | $C$ 不可对角化（$\operatorname{rank}(C+I)=1$），轨道 $\sim t$ 无界 | H3 |
| $|\tau|<1$ | 恒可对角化、谱在单位圆、保体积 | H4 |
| 族内 $A_1\propto A_2$ | 仅 $Q=\pm I$ | H5 |
| 零系统 / 零 lag | 不在族内，$C$ 幂零 | H6 |
| 族内正预算缺口 | $d=1,\tau=0.5,Q=-1,p_1=(2,1)/\sqrt7$：$r_t\to0$ 而 $\Delta\approx0.386$ | G3 |
| 原稿 Table 1 | 按文本重建（$d=4$, seed 20260919）：iso $\sim4.2/5.8/5.6\times10^{-16}$，energy $\sim6.3/4.5/4.4\times10^{-14}$，与论文同量级（非逐位复现） | K1 |

**可强化**：闭式 defect；动力学推论（P4/P5）；公共不变型唯一（G7）；预算常数显式化；共线性刻画。
**必须收紧**：$|\tau|<1$ 显式用于有界/归一化；$\tau=0$ 不必排除；"核校正必要"改为"充分"；$G_\tau$ 限定为状态空间度量；
Corollary 2 降级 `conditional`。

---

## 6. 状态与证据等级

| 结论 | 状态 | 等级 |
|---|---|---|
| Theorem 3（原陈述，补一行） | `proved` | L1+L3 |
| 欧氏正交 $\iff A_1=0,A_2\in O(d)$ | `proved` | L3 |
| 闭式 defect | `proved` | L3（新） |
| 解集 $\cong O(d)$；可对角化/谱/保体积 | `proved` | L3 |
| $|\tau|=1$ 反例；共线性 $\iff Q\in\{\pm I\}$ | `proved` | L3（新） |
| $G_\tau$ 性质/和差/白化/轨道能量/$e^\beta$ | `proved` | L3 |
| 三类度量之辨；公共不变型唯一 | `proved`（否定性 / 新） | L3 |
| $B_QG^{-1}B_Q^{\mathsf T}=I/(1-\tau^2)$；$\|W_g\|^2=d/(1-\tau^2)$ | `proved` | L3 |
| 统一预算（新增候选） | `proved`（条件命题） | L3 |
| 缺口 $=\lim\|E_N\|^2$ | `proved` | L3 |
| 族内正缺口的一般判据 | `unverified` | — |
| Corollary 2 的构造 | `conditional` | L2 |
| "核校正必要"读法 | `refuted` | L3 |
| 速率 / 算子恢复 / "更优" | `unverified` | — |

**novelty**：未做文献核查，不声明首创；P2/P4/P5/G7 为初等线性代数，B3 为 `thm:budget` 的直接实例化。

---

## 7. 复现命令与文件

```bash
# 1. 输入未变
cd extract && python -I verify_inputs.py          # PASS: 18 fixed input files verified

# 2. 全部断言（123 项）
cd results/C_shared_geometry
python -I check_blocks.py --json check_blocks_output.json --log check_blocks.log
#  ==> 123/123 PASS, exit 0

# 3. 重建 results.json（重新计算 paper 哈希）
python -I build_results.py
```

| 文件 | 内容 |
|---|---|
| `statement.md` | 逐字重述、条件审计、Q-C1…C4 全部陈述与状态 |
| `proof.md` | 逐步证明，含维度与转置方向（Lemma 1 … Prop 6.1） |
| `check_blocks.py` | 独立运行，123 条符号/数值断言，输出可解析 JSON |
| `results.json` | 命令、版本、断言、通过/失败、findings |
| `check_blocks.log` / `check_blocks_output.json` | 运行日志（同一 JSON） |
| `limitations.md` | 未证点、失败尝试、数值局限 |
| `paper_candidate.md` | 候选段落（candidate only，约 420 词） |
| `build_results.py` | 生成 results.json 的脚本 |
