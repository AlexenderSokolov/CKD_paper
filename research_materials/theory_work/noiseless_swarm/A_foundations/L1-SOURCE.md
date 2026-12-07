# L1-SOURCE｜source 加权预算与有界自核下的绝对预测一致性

- 命题 ID：L1-SOURCE（`01_claims.csv` 第 3 行）
- 研究线：A
- 作者：@quartz
- 依赖：REP-HS（(R1)–(R5)，审查通过 `8486103f`）；REC-07
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`（快照 §3.1–3.4、§3.9）
- 数值核验：`checks/check_l1_source.py`（精确有理数，44 项，`ALL PASS`）
- 数学状态：**推导源出快照已复核；本稿把 §3.1–3.9 的分散陈述收拢为单一命题，并把「末步 / 平均 / 相对误差」三者的条件分开写清**。仍待非作者复核（Director 指派）。

本稿是**整理与边界澄清**，不是新定理：核心恒等式全部来自快照 §3.2 与 REP-HS。新增的内容有三处——(i) 把「加权预算」与「无权重预测误差」的区别用三个精确反例钉死；(ii) 明确 $\Delta$ 的空间读法在非正交特征下不成立；(iii) 给出三档结论各自的充分条件表（§7）。

---

## 1. 命题陈述与假设

设 $\mathcal H$ 为实可分 Hilbert 空间，$\phi:\mathcal Z\to\mathcal H$ 为特征映射（指数 Fock 核或仿射核均可），$\phi_t=\phi(z_t)$，自核

$$
\kappa_t=\langle\phi_t,\phi_t\rangle\in(0,\infty).
$$

**A1（无噪、精确可实现）.** 存在有界线性 $W_g:\mathcal H\to\mathbb R^d$（$d<\infty$）使

$$
y_t=W_g\phi_t\qquad\text{对一切 }t\ge1 .
$$

**A2（source 与单位增益）.** 零初值 $W_0=0$，在线

$$
v_t^*=W_{t-1}\phi_t,\qquad r_t=y_t-v_t^*,\qquad W_t=W_{t-1}+\frac{r_t\phi_t^*}{\kappa_t}.
$$

$v_t^*$ 在见到 $y_t$ 之前算出，故 $r_t$ 计分一次真实预测；更新后 $W_t\phi_t=y_t$。

**A3（自核有界）.** $\kappa_t\le\kappa_{\max}<\infty$（指数核下由状态有界给出，见 §4）。

**命题 L1-SOURCE.** 在 A1–A3 下：

1. （加权预算，精确恒等式）令 $E_t=W_g-W_t$，

$$
\boxed{\ \sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|_{\mathrm{HS}}^2-\|W_g-W_N\|_{\mathrm{HS}}^2\le\|W_g\|_{\mathrm{HS}}^2\ }
$$

2. （绝对一致性）$C_{\rm pred}:=\kappa_{\max}\|W_g\|_{\mathrm{HS}}^2$ 时

$$
\sum_{t\ge1}\|r_t\|^2\le C_{\rm pred},\qquad \|r_t\|\to0,\qquad \frac1N\sum_{t\le N}\|r_t\|^2\le\frac{C_{\rm pred}}{N}.
$$

3. （能做与不能做）**平方可和本身不给末步的一致速率**，也不给相对误差；两者的充分条件见 §7。

**这不是 L2、L3 或 L4。** 命题不含任何恢复率、算子收敛或重启结构；它只说明在线残差在加权意义下可和，以及在自核有界时可和组织成绝对可和。

---

## 2. 记号、source 与预算恒等式（PRED-01）

### 2.1 定长算子与严格因果

快照 §3.1 的 source 权重为

$$
(\mathsf A_{\rm src})_{t,s}=\mathbf1_{\{s\le t\}}\frac{K(z_t,z_s)}{\kappa_s},\qquad K(z_t,z_s)=\langle\phi_t,\phi_s\rangle .
$$

注意对角 $(\mathsf A_{\rm src})_{t,t}=K(z_t,z_t)/\kappa_t=1$，**但零初值在线递推不经过对角**：$v_t^*$ 只用到 $s<t$。若误按 $s\le t$ 读取（把对角 1 计入），$t=1$ 时得 $v_1=y_1-v_1$，即 $v_1=y_1/2\ne0$，是另一个预测器。故「严格过去」不是可选项，是定义的一部分；`checks/check_l1_source.py` 组 (a1)–(a3) 精确核过这一点。

### 2.2 五步

1. **等价性.** $(\mathsf A_{\rm src})_{t,t}=1$ 且 $W_{t-1}=\sum_{s<t}r_s\phi_s^*/\kappa_s$，代入 $v_t^*=W_{t-1}\phi_t$ 得 $v_t^*=\sum_{s<t}(\mathsf A_{\rm src})_{t,s}(y_s-v_s^*)$。两个写法逐前缀一致。
2. **HS 合法性.** $\|u\phi^*\|_{\mathrm{HS}}^2=\|u\|^2\|\phi\|^2$，有限和保持 HS，故 $W_t$ 在 A1–A3 下恒为 HS 算子。
3. **投影递推.** 记 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$。由 $r_t=E_{t-1}\phi_t$ 与 $\phi_t^*/\kappa_t=\nu_t^*/\sqrt{\kappa_t}$ 得
   $$
   E_t=E_{t-1}P_t .
   $$
4. **单步下降.** 取任意正交基把 $\nu_t$ 补成单位正交系，$\|E_{t-1}\nu_t\|^2$ 是沿 $\nu_t$ 的分量，与其正交补分量拆分（Pythagoras）：
   $$
   \|E_{t-1}\|_{\mathrm{HS}}^2-\|E_t\|_{\mathrm{HS}}^2=\|E_{t-1}\nu_t\|^2=\frac{\|r_t\|^2}{\kappa_t}.
   $$
5. **望远镜.** $E_0=W_g$，对 $t=1..N$ 求和即得命题 1。

### 2.3 仿射约束读法

source 更新等于把 $W_{t-1}$ 正交投影到 $\{W:W\phi_t=y_t\}$：修正量 $r_t\phi_t^*/\kappa_t$ 与一切可行方向 $U\phi_t=0$ 在 HS 内积下正交。raw 更新（不除 $\kappa_t$）对应约束 $W\phi_t=\kappa_t y_t$，见 L3 §4.5 的放大反例。

---

## 3. 有界自核下的绝对一致性（PRED-02）与三个边界例

### 3.1 由 A3 得到的绝对界

$\kappa_t\le\kappa_{\max}$ 把命题 1 的加权和向下控制：

$$
\sum_{t\le N}\|r_t\|^2\le\kappa_{\max}\sum_{t\le N}\frac{\|r_t\|^2}{\kappa_t}\le\kappa_{\max}\|W_g\|_{\mathrm{HS}}^2=C_{\rm pred}.
$$

部分和单调有界 $\Rightarrow$ $\|r_t\|\to0$；前 $N$ 项平均 $\le C_{\rm pred}/N$。**不需要**特征方向的周期性或回归。

### 3.2 三个边界例（三档结论分别在哪里失效）

**(B1) 加权和可和、无权重误差不降。** 取 $\ell^2$ 的标准正交基 $e_t$，$\phi_t=te_t$，$W_ge_t=1/t$。则 $W_g$ 是 HS 的（$\|W_g\|_{\mathrm{HS}}^2=\sum_t1/t^2<\infty$），但 $\phi_t$ 与全部过去正交，故 $v_t^*=0$、$r_t=y_t=1$ 对一切 $t$。加权和 $\sum\|r_t\|^2/\kappa_t=\sum1/t^2$ 精确饱和 $\|W_g\|^2$，而**无权重预测误差恒为 1**。⇒ 命题 1 的加权形式是本质的，去掉 $1/\kappa_t$ 不成立。

**(B2) 末步可以等于全部预算。** 取 $\kappa_t\equiv1$，$\phi_t=e_1$（$t<N$）、$\phi_N=e_2$，$W_ge_1=0$、$W_ge_2=1$。前 $N-1$ 步残差为 0，第 $N$ 步恰为 1，$C_{\rm pred}=1$，且 $1\gg C_{\rm pred}/N$。⇒ 平均界 $C_{\rm pred}/N$ **不能**逐点化：没有对「最后一位」的 $C_{\rm pred}/N$ 型界。

**(B3) 绝对误差趋零、相对误差不降。** 取互相正交的单位特征，$y_t=2^{-t}$。则 $r_t\to0$，但 $\|r_t\|/\|y_t\|\equiv1$。⇒ 相对预测误差**不能**由绝对界的 $r_t\to0$ 推得；需要零标签位置单列，并且需要渐近系数与非消去条件（快照 §3.9）。

**(B4) 前缀最小二乘读法是空的。** 在 A1 精确可实现下，任意前缀上的最小二乘最小残差为 0（$W_g$ 本身就是解），而在线和严格为正。⇒ 命题 1 的左端必须读作**在线平均**，不能读作「前缀最小二乘残差」；`check_l1_source.py` 组 (e1)(e2) 核过。

---

## 4. 仿射核 AR(p) 的常数（PRED-03）

设 $y_t=x_{t+1}=\sum_{j=1}^pA_jx_{t-j+1}$，$\zeta_t=(x_t,\dots,x_{t-p+1})\in\mathbb R^{pd}$，$B=[A_1\cdots A_p]$，$\sup_t\|\zeta_t\|\le R_0$，仿射核

$$
K(z,q)=1+z^\top q,\qquad \phi(\zeta)=(1,\zeta)\in\mathbb R^{1+pd},\qquad W_g=[\,0\ \ B\,].
$$

则精确可实现，且

$$
\|W_g\|_F^2=\sum_{j=1}^p\|A_j\|_F^2,\qquad 1\le\kappa_t=1+\|\zeta_t\|^2\le1+R_0^2,
$$

故

$$
\sum_{t\ge1}\|y_t-v_t^*\|^2\le(1+R_0^2)\sum_{j=1}^p\|A_j\|_F^2 .
$$

$1\le\kappa_t$ 来自常数特征（$\langle(1,\zeta),(1,\zeta)\rangle=1+\|\zeta\|^2\ge1$），常数项在零状态处使自核严格正。**这是本单元的主要设定**：不考虑「自核趋于 0」的病态（齐次线性核 $\phi(\zeta)=\zeta$ 在 $\zeta_t=0$ 时 $\kappa_t=0$，需另立跳过规则，见 §7 的限制）。

指数 Fock 核下 $\kappa_t=e^{\|w_t\|^2}\ge1$，同样避开该病态；具体常数由 $B$、$G$ 与状态界给出（见 L3 §2.1 的等价形式）。

---

## 5. 极限量 $\Delta$ 与空间读法的条件（PRED-04）

由命题 1，$\|W_g-W_N\|_{\mathrm{HS}}^2$ 随 $N$ 单调不增，故

$$
\Delta_N:=\|W_g-W_N\|_{\mathrm{HS}}^2\downarrow\Delta,\qquad
\Delta=\|W_g\|_{\mathrm{HS}}^2-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}\ge0,
$$

且 $\Delta=0\iff W_N\to W_g$ 于 HS。

- **预测一致与恢复在一般情形下不等价。** 取同一方向重复的特征，$\phi_t=e_1$、$W_ge_1=0$、$W_ge_2=1$：从第 1 步起 $r_t=0$（预测完全一致），而 $W_N$ 永不移动、$\Delta=1$。⇒ 若多个算子给相同标签，恢复目标必须先点名（`check_l1_source.py` 组 (l1)(l2)）。
- **空间读法是有条件的。** 令 $S=\overline{\rm span}\{\phi_t\}$。一般只有 $\Delta=\|E_N\|^2$；**并非**恒有 $\Delta=\|W_g\Pi_{S^\perp}\|^2$。后者需要投影积 $P_1\cdots P_N$ 本身是到 $S^\perp$ 的正交投影（例如特征两两正交）。反例：$\phi_1=(1,0)$、$\phi_2=(1,1)$（非正交），$S=\mathbb R^2$、$\|W_g\Pi_{S^\perp}\|^2=0$，而 $\Delta=1/2$（组 (m1)–(m3)）。快照 §3.5 的 $\Delta=\|W_g(I-\Pi_S)\|^2$ 只在「有限周期重复 + 投影积收缩」下成立，**一般轨迹须先验证该收缩**，仅凭张成不能清掉 $S$ 内部误差。

---

## 6. 先验、深度初始化与失配（PRED-05、PRED-06）

**先验 $W_0\ne0$.** 同一望远镜给出

$$
\sum_{t\le N}\frac{\|r_t\|^2}{\kappa_t}=\|W_g-W_0\|_{\mathrm{HS}}^2-\|W_g-W_N\|_{\mathrm{HS}}^2,
$$

且在线递推的显式解为 $v_t^{*,W_0}=W_0\phi_t+\sum_{s<t}(\mathsf A_{\rm src})_{t,s}(y_s-v_s^{*,W_0})$。故预算只把 $\|W_g\|^2$ 换成 $\|W_g-W_0\|^2$；用 $C_{\rm pred}$ 时同样替换。

**深度初始化.** 若把 $V^0$ 用作有限层的初值而保留 $V^*$，则 source-only 的有限层误差为 $(I-\eta\mathsf A_{\rm src})^\ell(V^0-V^*)$，与预算正交。

**失配（$W_{\rm ref}\ne W_g$）.** 对任意 HS 的 $W_{\rm ref}$，令 $F_t=W_{\rm ref}-W_t$、$\epsilon_t=y_t-W_{\rm ref}\phi_t$，则 $r_t=F_{t-1}\phi_t+\epsilon_t$，且

$$
\sum_{t\le N}\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\|W_{\rm ref}-W_0\|_{\mathrm{HS}}^2-\|W_{\rm ref}-W_N\|_{\mathrm{HS}}^2 .
$$

交叉项 $\langle\epsilon_t,r_t\rangle$ 的符号可变，故**不能**把失配直接读成「预算被 $\epsilon$ 抬高」，只能说差额由交叉项吸收。raw 缩放下约束残差为 $\kappa_t r_t$、能量项为 $\kappa_t\|r_t\|^2$。

---

## 7. 末步、平均、相对误差：条件表（快照 §3.9，本行首个待核项）

| 结论 | 需要的条件 | 反例（若无该条件） |
| --- | --- | --- |
| 加权和 $\sum\|r_t\|^2/\kappa_t\le\|W_g\|^2$ | 仅 A1（精确可实现、单位增益、零初值） | —（恒等式，无假设泄漏） |
| 无权重 $\sum\|r_t\|^2$ 收敛、$\|r_t\|\to0$ | A3：$\sup_t\kappa_t<\infty$ | (B1)：$\kappa_t=t^2$，误差恒 1 |
| 平均 $\frac1N\sum_{t\le N}\|r_t\|^2\le C_{\rm pred}/N$ | A3 | —（平均界在 A3 下恒成立） |
| 末步 $\|r_N\|^2\le C/N$ | **额外**需要特征方向的一致非退化或周期结构 | (B2)：末步恰为全部预算 |
| 相对 $\|r_t\|/\|y_t\|\to0$ | **额外**需要 $y_t\ne0$ 剔除、渐近系数与非消去 | (B3)：比值恒 1 |

补充三条从快照 §3.9 提炼的可用工具：

- 守恒轨道下 $\|r_t\|\le\sqrt{\kappa_t}\,\|E_{t-1}\Pi_S\|_{\mathrm{HS}}$（组 (j1)(j2) 核过）；这把残差接到 $S$ 内部误差，但不给速率。
- 衰减轨道相对误差需要 $y_t\ne0$，零标签位置单列。
- C1 的正残差不能单独给相对平台，需渐近系数 + 非消去。

**结论：命题 1 的加权预算是唯一无须 A3 的版本；其余三档都各有独立条件，不可互换。** 这正是本行「区分末步、平均、相对误差所需条件」要回答的问题。

---

## 8. 数值核验（只核代数骨架与边界反例）

`checks/check_l1_source.py`，精确有理数（`fractions.Fraction`），无浮点、无容差，**44 项全部通过（`ALL PASS`）**：

| 组 | 内容 | 项数 |
| --- | --- | --- |
| (a) | 在线 $v_t$ = 严格因果不动点；$A_{tt}=1$；非因果读法给 $y_1/2$ | 1+1+1 |
| (b) | $E_t=E_{t-1}P_t$ 与 Pythagoras $\Delta E^2=\|r_t\|^2/\kappa_t$ | 5+5 |
| (c) | 望远镜与一阶预算 | 1+1 |
| (d) | $C_{\rm pred}$ 界与前缀平均 | 1+1 |
| (e) | 最小二乘读法为空（0 vs 严格正） | 1+1 |
| (f) | (B1)：$\phi_t=te_t$ 饱和、$\|r_t\|\equiv1$ | 4 |
| (g) | (B2)：末位残差 $[0,0,0,1]$、$C_{\rm pred}=1$ | 3 |
| (h) | (B3)：相对误差恒 1、$r_t\to0$ | 3 |
| (i) | 仿射核 $1\le\kappa\le1+R_0^2$、AR(p) 预算 | 4 |
| (j) | $\|r_t\|^2\le\kappa_t\|E\Pi_S\|_{\mathrm{HS}}^2$ | 2 |
| (k) | 两种符号约定给出相同平方范数与预算 | 2 |
| (l) | 预测一致但算子不恢复 | 2 |
| (m) | $\Delta$ 的几何读法在非正交特征下失效 | 3 |
| (n) | 先验 $W_0$ 平移预算 | 2 |

运行：`python -B research_materials/theory_work/noiseless_swarm/checks/check_l1_source.py`。

> **声明。** 这是**有限维实例**上的代数核验，**不证明**命题 1 的任何一般陈述，也不覆盖指数核的无限维情形；它只排除符号错误并精确复现 §3 的三个边界反例。一般性来自 §2 的五步推导，而这些步骤依赖 REP-HS 的 HS 合法性。

---

## 9. 给下游的登记

| 项 | 内容 | 使用者 |
| --- | --- | --- |
| 预算 | $\sum_{t\le N}\|r_t\|^2/\kappa_t=\|E_0\|^2-\|E_N\|^2$，$E_t=W_g-W_t$ | L2、L3、B、C、D |
| 绝对界 | $C_{\rm pred}=\kappa_{\max}\|W_g\|_{\mathrm{HS}}^2$；$r_t\to0$；平均 $C_{\rm pred}/N$ | B、C |
| 不可用 | 末步一致速率、相对误差、$\Delta=\|W_g\Pi_{S^\perp}\|^2$（非正交时） | 全部（勿误引用） |
| 仿射核常数 | $1\le\kappa\le1+R_0^2$，$\|W_g\|_F^2=\sum_j\|A_j\|_F^2$ | B、C |
| 符号 | 本稿取 $E_t=W_g-W_t$（快照约定）；L3-RESTART 取 $W_t-W_g$，递推相同、平方范数相同 | L3、D |

---

## 10. 审查清单（请非作者逐项给通过或首个缺口）

1. **§2.1 严格因果**：$(\mathsf A_{\rm src})_{t,t}=1$ 是否确不进入零初值在线递推；非因果读法给 $y_1/2$ 的推导。
2. **§2.2 五步**：$E_t=E_{t-1}P_t$ 的符号（$E_t=W_g-W_t$）、单步下降 $\|E_{t-1}\nu_t\|^2=\|r_t\|^2/\kappa_t$、望远镜的边界项。
3. **§3.2 三个反例**：$\phi_t=te_t$ 的 HS 合法性与「$r_t\equiv1$」；末位例是否真的突破 $C_{\rm pred}/N$；相对误差例的零标签处理。
4. **§5 空间读法**：非正交反例 $\phi_1=(1,0)$、$\phi_2=(1,1)$ 的 $\Delta=1/2$ 与 $\|W_g\Pi_{S^\perp}\|^2=0$ 是否都对。
5. **§6 失配恒等式**：交叉项 $-2\langle\epsilon_t,r_t\rangle$ 的推导与符号。
6. **§7 条件表**：三档结论的充分条件是否既充分也（在所列反例意义下）必要。

结论格式请写「L1-SOURCE：通过 / 首个缺口在第 X 节第 Y 步」并附 SHA。
