# Task C — 未缩放轨迹与单位能量归一化轨迹的统一误差预算

> 交付物 **D3**（CKD Round 02 · Task C，P0）。对象：原稿 `thm:budget`（`paper/sections/03_main_results.tex` L45–74）、
> `thm:geometry`（同文件 L105–116）、`app:geometry`（`paper/sections/appendix_core.tex` L55–79）、R01 C 的 B1–B4
> （`R01_RESULTS/C_shared_geometry/`）、R01 Task B 的残差预算材料（`R01_RESULTS/B_operator_gap/`）。
>
> **独立性声明**：本文件不继承 R01 的 `proved` 标签，也不把原稿的公式当作已验证。Task C 的每一条都从定义
> （状态、特征映射、源归一化固定点、在线算子）重新推导；R01 与原稿只在 §9 作为**被核对对象**出现。
> 状态词只用 `proved / conditional / unverified / refuted / blocked`；等级沿用 D0 的 E1–E4 精神，但本文件
> 只标注 **R02 判定**（`原稿 / R01 自称 / R02 判定` 三栏见 §9.1）。
>
> 精确/符号核验：`check_scale.py`（50 条，全部 PASS），日志 `logs/check_scale.log`，机器可读 `results.json`。
> 本文件里每条结论后括号内的 `A*/B*/C*/…` 是 `check_scale.py` 的检查 ID。

---

## 0. 结论总表

| 编号 | 命题（压缩） | 状态 | 证明 / 检查 |
|---|---|---|---|
| **C-L1** | 抽象台账恒等式：$\sum_{t\le N}\|r_t\|^2/\kappa_t=\|W_g-W_0\|^2_{\HS}-\|W_g-W_N\|^2_{\HS}$（假设见 §2.1） | **proved** | `proof.md §1`；C1,C5,C11 |
| **C-L2** | $W_0=0$ 时在线算子给出的 $v_t^*=W_{t-1}\phi_t$ 就是源归一化 CKD 的唯一固定点 | **proved** | `proof.md §2`；C1,C4 |
| **C-L3** | 度量指数核的 HS 表示：$W_g\phi(p)=B_Qp$，$\|W_g\|^2_{\HS}=\|Q\|_F^2+\tau^2d/(1-\tau^2)$，$Q\in\Ocal(d)$ 时 $=d/(1-\tau^2)$ | **proved** | `proof.md §4`；A1–A4,C2 |
| **C-L4** | 轨道等能：$p_t^{\trans}G_\tau p_t\equiv s^2$，故 $\kappa_t\equiv e^{s^2}$，归一化后 $\bar\kappa_t\equiv e$ | **proved** | `proof.md §5`；B1–B3 |
| **C-T1** | **未缩放轨迹**预算：$\sum_{t\le N}\|r_t\|^2/\kappa_t\le d/(1-\tau^2)$，$\sum_t\|r_t\|^2\le e^{s^2}d/(1-\tau^2)$，$\|r_t\|\to0$ | **proved** | `proof.md §6`；C1–C3 |
| **C-T2** | **单位能量归一化轨迹**预算：$\sum_{t\le N}\|\bar r_t\|^2/\bar\kappa_t\le d/(1-\tau^2)$，$\sum_t\|\bar r_t\|^2\le ed/(1-\tau^2)$；物理单位误差 $\varepsilon_t=s\bar r_t$ 的界乘 $s^2$ | **proved** | `proof.md §6`；C5–C7 |
| **C-T3** | **两条轨迹不可混用**：$L_{t,s}=(\bar L_{t,s})^{s^2}$；若 $y_1\ne0$、$p_2\ne p_1$，则 $r_2=s\bar r_2\iff s=1$。反例：$r_2=2e^{-6}$ 而 $s\bar r_2=2e^{-3/2}$ | **proved** | `proof.md §7`；C8–C10 |
| **C-P1** | 缺口：$\Delta:=\lim_N\|W_g-W_N\|^2_{\HS}=\|W_g\|^2-\sum_t\|r_t\|^2/\kappa_t\ge0$ 存在；$\Delta=0\iff$ 算子恢复。若轨道**从 $t=1$ 起周期**（存在 $P\ge1$ 使 $p_{t+P}=p_t$ 对所有 $t\ge1$），则 $W_N\to W_gP_V$，$\Delta=\|W_g(I-P_V)\|^2$，族内 $\Delta=0\iff$ 度 1 扇区 $\subset V$ | 等式部分 **proved**；恢复判据在"周期轨道"下 **proved**；一般轨道 **conditional**（$\dim V<\infty$ 本身不够，见 Task B 反例） | `proof.md §8`；F1,F2,F4,F5 |
| **C-P2** | 预算**不给速率**：对每个 $\beta>0$ 存在满足全部假设的实例，$\|E_t\|_{\HS}\asymp t^{-\beta/2}$、$\|r_t\|\asymp t^{-(\beta+1)/2}$ | **proved**（构造 + 标准估计），数值 F3 辅助 | `proof.md §9`；F3 |
| **C-P3** | 原稿 `thm:budget` 的**字面假设**缺 exact realizability：按字面陈述**为假**；补上 $y_t=W_g\phi_t$ 后为真（=C-L1） | **refuted**（字面）/ **proved**（意图版） | `proof.md §3`；D1,D2 |
| **C-P4** | 输出维数有限时 HS 自动成立（$W$ 有界 $\Rightarrow$ HS，$\|W\|^2_{\HS}\le d\|W\|^2_{op}$），故 HS 不是实质限制；实质假设是 exact realizability 与 $\kappa_t>0$ | **proved** | `proof.md §4.4`；A5,A7,D6 |
| **C-P5** | 一般 $Q$（不必正交）：同一恒等式与预算常数 $\|Q\|_F^2+\tau^2d/(1-\tau^2)$；正交性只用于 (a) 化为 $d/(1-\tau^2)$、(b) $\kappa$ 为常数 | **proved** | `proof.md §4.3`；A2 |
| **C-P6** | 边界：$\tau=0$、$|\tau|\to1$、$Q=\pm I$、$s=0$、$W_0\ne0$、有限 $N$——逐条给出正确陈述 | **proved** | `proof.md §10`；E1–E8 |
| **C-R1** | R01 的族内数值例取 $s=1$；这是两套约定**唯一重合**的尺度，故该例无法分辨 C-T3 的差异 | **proved** | `proof.md §11.1`；G5,G6 |
| **C-R2** | R01 C 的归一化句子（B3 末句 / Cor 5.9）作为**另一条轨迹**的陈述为真，但它未写明"另一条轨迹"，也未给 $L$–$\bar L$ 关系 | **conditional**（作为"同一条轨迹换尺度"的读法）/ 已修正 | `proof.md §11.2`；C8–C10,G5 |
| **C-X1** | 与 Task B 的 `thm:budget` 材料一致：同一抽象引理，常数不同（$37/25$ vs $d/(1-\tau^2)$），Task B 的 AR(2) 不在 Theorem 3 族内 | **proved** | `proof.md §11.3`；G1–G4 |
| **C-N1** | 学术首创性 | **unverified**（本任务未做文献检索；见 `limitations.md §4`） | — |

**一句话**：两套预算都是真的，但它们是**两条不同轨迹**的预算；把 $\sum\|\bar r_t\|^2$ 的界"乘 $s^2$"只得到
归一化轨迹的物理单位误差界，不等于未缩放轨迹的残差界。两套常数在且仅在 $s_\tau=1$ 时重合。

---

## 1. 对象、记号与维数

### 1.1 二阶伴随族（Theorem 3 的几何条件）

固定整数 $d\ge1$、$\tau\in(-1,1)$、$Q\in\Ocal(d)$，令

$$
A_1=\tau(Q-I_d),\qquad A_2=Q,\qquad
C=\begin{bmatrix}A_1&A_2\\ I_d&0\end{bmatrix}\in\R^{2d\times2d},\qquad
B_Q=[A_1\ A_2]=[\tau(Q-I_d)\ \ Q]\in\R^{d\times2d},
$$
$$
G_\tau=\begin{bmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{bmatrix}\in\R^{2d\times2d},\qquad
R=G_\tau^{1/2}\ \text{（对称正定）}.
$$

状态（pair）$p_t=(x_t,x_{t-1})\in\R^{2d}$，$p_{t+1}=Cp_t$；目标 $y_t=x_{t+1}=B_Qp_t\in\R^d$。
初值 $p_1\ne0$，**尺度因子**

$$
s\equiv s_\tau:=\bigl(p_1^{\trans}G_\tau p_1\bigr)^{1/2}\in(0,\infty).
$$

核与特征：$K(p,q)=\exp(p^{\trans}G_\tau q)$，$\Hcal$ 为 $\R^{2d}$ 上的对称 Fock 空间，

$$
\phi(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}},\qquad
\langle\phi(p),\phi(q)\rangle_{\Hcal}=\sum_{m\ge0}\frac{(p^{\trans}G_\tau q)^m}{m!}=e^{p^{\trans}G_\tau q},
$$
$$
\kappa(p):=K(p,p)=\|\phi(p)\|^2_{\Hcal}=e^{p^{\trans}G_\tau p}.
$$

目标算子（只在度 1 块非零）：

$$
W_g:\Hcal\to\R^d,\qquad W_g\big|_{\text{degree }1}=B_QR^{-1},\qquad W_g\big|_{\text{degree }\ne1}=0 .
$$

### 1.2 维数表

| 符号 | 形状 / 类型 | 说明 |
|---|---|---|
| $x_t,y_t,v_t^*,r_t,\varepsilon_t$ | $d\times1$ | 状态块 / 目标 / 固定点 / 残差 |
| $p_t,\bar p_t$ | $2d\times1$ | pair 状态 |
| $A_1,A_2,Q$ | $d\times d$ | 两条 lag 的算子 |
| $C$ | $2d\times2d$ | 伴随矩阵 |
| $G_\tau$ | $2d\times2d$，对称正定 | 块度量（$\operatorname{spec}=\{1+\tau,1-\tau\}$，各 $d$ 重） |
| $R$ | $2d\times2d$，对称正定 | $R^2=G_\tau$ |
| $B_Q$ | $d\times2d$ | 目标行 |
| $\phi_t$ | $\Hcal$ 中元素 | 特征 |
| $W_g,W_t,E_t$ | $\Hcal\to\R^d$，HS | 目标 / 在线估计 / 误差 |
| $\kappa_t$ | 标量 $>0$ | 自核 |
| $s_\tau$ | 标量 $>0$ | 长度尺度（$s_\tau^2$ 为 $G_\tau$-能量） |
| $\tau$ | 标量，$|\tau|<1$ | 无量纲温度 |

**量纲**：把 $p$ 取无量纲（或把长度单位吸收进 $G_\tau$），则 $p^{\trans}G_\tau q$ 无量纲、$\kappa_t$ 无量纲、
$\|r_t\|^2/\kappa_t$ 与 $\|W_g\|^2_{\HS}$ 同为 $y^2$ 量纲；$d$ 是计数。若把 $p\mapsto cp$、$y\mapsto cy$、$G\mapsto G/c^2$
同时变换，核与算法不变，两边同乘 $c^2$——这是 §5 的"尺度"来源，也说明 $s_\tau$ 是**唯一**进入常数的尺度。

### 1.3 轨迹 U（未缩放轨迹）

- 状态 $p_t=C^{t-1}p_1$；目标 $y_t=B_Qp_t$；自核 $\kappa_t=e^{s^2}$（由 C-L4）。
- 源归一化权重 $L_{t,s}=\ind_{s\le t}K(p_t,p_s)/\kappa_s$，$L_{t,t}=1$。
- 固定点（原稿 Eq. (7) 在 $A=L$ 时的定义）：
$$
v_t^*=\sum_{s<t}L_{t,s}\,(y_s-v_s^*),\qquad r_t:=y_t-v_t^* .
$$
- 在线算子 $W_t=W_{t-1}+\dfrac{r_t\phi_t^*}{\kappa_t}$，$W_0=0$；$E_t:=W_g-W_t$。

### 1.4 轨迹 S（单位能量归一化轨迹）

- 状态 $\bar p_t=p_t/s$；目标 $\bar y_t=y_t/s=B_Q\bar p_t$；自核 $\bar\kappa_t=K(\bar p_t,\bar p_t)=e$。
- 权重 $\bar L_{t,s}=\ind_{s\le t}K(\bar p_t,\bar p_s)/\bar\kappa_s$；固定点 $\bar v_t^*$；残差 $\bar r_t:=\bar y_t-\bar v_t^*$；
  在线算子 $\bar W_t$、误差 $\bar E_t$。
- 该轨迹的**物理单位误差**：$\varepsilon_t:=y_t-s\bar v_t^*=s\,\bar y_t-s\bar v_t^*=s\,\bar r_t$。

> **它不是一个"换单位后的同一条轨迹"**：$p\mapsto p/s$ 会把核算子从 $e^{p^{\trans}Gq}$ 变成
> $e^{\bar p^{\trans}G\bar q}$；在原始坐标下看，后者的权重是 $e^{p^{\trans}Gq/s^2}$。C-T3 给出精确关系。

### 1.5 初值项：$W_0$ 与 $v^{(0)}$ 是两件事

- **在线算子的初值 $W_0$**：进入预算常数，见 C-L1；$W_0=0$ 时退化为 $\|W_g\|^2$。若 $W_0\ne0$，
  一般会**改变固定点**（$v_t^{*,W_0}=W_0\phi_t+\sum_{s<t}L_{t,s}(y_s-v_s^{*,W_0})$ 一般不是 $v^*$）；
  只有 $W_0$ 在特征张成上为零时固定点不变，但常数仍被抬成 $\|W_g-W_0\|^2$（E6,E7）。
- **深度迭代的初值 $v^{(0)}$**：固定点与预算都**不依赖**它；它只进入 `prop:depth` 的深度收敛
  $v^{(\ell)}-v^*=(I-L)^\ell(v^{(0)}-v^*)$。把 $v^{(0)}$ 写进预算常数是概念错误。

> **术语警告（与 R01-B 冲突）**：R01 Task B 的"未归一化"指**核**不做源归一化（$A_{t,s}=p_t^{\trans}p_s$，
> 无 $1/\kappa_s$）。本任务的"未缩放"指**状态**不做 $/s_\tau$，但算法仍是源归一化（$A=L$）。
> 两者不是同一件事，引用时必须写清楚。

---

## 2. 抽象台账引理（从定义重推）

### 2.1 假设（逐条）

**(H1) 特征与自核.** $\Hcal$ 为实 Hilbert 空间；$\phi:\R^{2d}\to\Hcal$；$\phi_t:=\phi(p_t)$；
$\kappa_t:=\|\phi_t\|^2_{\Hcal}=K(p_t,p_t)\in(0,\infty)$。（对指数核 $\kappa_t\ge1$，自动成立；对线性核在 $p_t=0$ 处失效。）

**(H2) 目标算子.** $W_g:\Hcal\to\R^d$ 为 Hilbert–Schmidt；初值 $W_0$ 亦为 HS。

**(H3) 精确可实现.** $y_t=W_g\phi_t$ 对所有 $t\ge1$ 成立。

**(H4) 源归一化在线递推.** $r_t:=y_t-W_{t-1}\phi_t$，$W_t:=W_{t-1}+r_t\phi_t^*/\kappa_t$。

> (H4) 的 $r_t$ 在 (H3)+$W_0=0$ 下就是 §1.3 的固定点残差（C-L2）；因此下面的引理自动覆盖 CKD。

### 2.2 引理 C-L1（台账恒等式）

在 (H1)–(H4) 下，对每个 $N\ge1$，

$$
\boxed{\ \sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}
=\|W_g-W_0\|^2_{\HS}-\|W_g-W_N\|^2_{\HS}\ }
$$

（`proved`；`proof.md §1` 给两个独立证明：投影分解与直接展开。）

**各项来源、符号、维数、等号条件：**

| 项 | 来源 | 维数 | 等号 / 说明 |
|---|---|---|---|
| $\|r_t\|^2/\kappa_t$ | 第 $t$ 步 HS 能量的**精确**减少量 | $y^2$ | 恒等式，无不等号 |
| $\|W_g-W_0\|^2_{\HS}$ | 初始算子能量（$E_0$） | $y^2$ | 唯一"初值项"；$W_0=0$ 时 $=\|W_g\|^2$ |
| $\|W_g-W_N\|^2_{\HS}$ | 末态能量（$E_N$） | $y^2$ | 非负；望远镜求和的余项 |
| 交叉项 | **没有**（(H3) 下 $r_t=E_{t-1}\phi_t$，$E_{t-1}P_t\perp E_{t-1}(I-P_t)$） | — | 见 §2.4 的失配版 |
| 边界项 | **没有**；$t=1$ 项就是 $\|y_1\|^2/\kappa_1$（$W_0=0$ 时） | — | 求和从 $t=1$ 起 |
| 因子 2 | 展开时 $2\langle E_{t-1}\phi_t,r_t\rangle$ 与二次项 $-\|r_t\|^2/\kappa_t$ 恰好合成 $+\|r_t\|^2/\kappa_t$ | — | 漏掉二次项会得到错误的两倍（D5） |

### 2.3 引理 C-L2（固定点 = 在线递推）

设 $W_0=0$，(H1)、(H4)。则 $v_t^*:=W_{t-1}\phi_t$ 是三角系统 $v_t=\sum_{s<t}L_{t,s}(y_s-v_s)$ 的唯一解，
等价地 $r_t=y_t-\sum_{s<t}L_{t,s}r_s$。（`proved`；`proof.md §2`。）

### 2.4 失配版（交叉项的精确形式）

去掉 (H3)，令 $\epsilon_t:=y_t-W_g\phi_t$。则对每个 $N$，

$$
\sum_{t=1}^{N}\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\|W_g-W_0\|^2_{\HS}-\|W_g-W_N\|^2_{\HS}.
$$

（`proved`；`proof.md §3`。）这就是"遗漏的交叉项"：它在 (H3) 下为零，在 (H3) 失效时可以任意大且为负，
足以使 $\sum\|r_t\|^2$ 发散而右端有界——C-P3 的精确反例正是如此（D1,D2）。

---

## 3. 原稿 `thm:budget` 的字面缺口

原稿（`03_main_results.tex` L45–53）写："Assume \eqref{eq:features} with $W_g$ Hilbert–Schmidt. The fixed
point of \eqref{eq:direct} with $A=L$ satisfies … $\sum\|y_t-v_t^*\|^2/\kappa_t=\|W_g\|^2-\|W_g-W_N\|^2$."
但 \eqref{eq:features}（`02_framework.tex` L8–14）只**定义** $g(p)=W_g\phi_2(p)$，没有断言 $y_t=g(p_t)$；
证明中"$E_t=E_{t-1}P_t$、$\|r_t\|^2/\kappa_t=\|E_{t-1}\nu_t\|^2$"两步都用到了 $r_t=E_{t-1}\phi_t$，即 (H3)。

**精确反例（有理数，D1/D2）**：$\Hcal=\R$、$\phi_t\equiv1$、$\kappa_t=1$、$W_g=0$（HS）、$y_t=(-1)^t$。
则 $L_{t,s}=1$，$r_1=-1$，$r_t=2(-1)^t\ (t\ge2)$，$\sum_{t\le6}r_t^2=21$；
而定理右端 $=\|W_g\|^2-\|W_g-W_N\|^2=-\|W_N\|^2=-1$。$21\ne-1$。**按字面陈述，定理为假**（`refuted`）。
补上 (H3) 后即 C-L1（`proved`）；R01 C 的 Lemma 5.5 已显式写出"$y_t$ 由 $W_g$ 精确实现"（R01 C `proof.md` L270），
这一点 R01 优于原稿。

另外两处原稿未写、但证明用到的假设：$\kappa_t>0$（否则 $\nu_t=\phi_t/\sqrt{\kappa_t}$ 无定义；D3）与
$W_0=0$（原稿证明直接把 $W_N$ 写成从零开始的在线和；E6,E7）。

---

## 4. HS 表示：所需假设与反例

### 4.1 引理 C-L3（度量指数核的 HS 表示）

设 $|\tau|<1$、$R=G_\tau^{1/2}$、$W_g=B_QR^{-1}$（只在度 1 块）。则
(i) $W_g\phi(p)=B_Qp$ 对所有 $p\in\R^{2d}$；
(ii) $\|W_g\|^2_{\HS}=\|B_QR^{-1}\|_F^2=\operatorname{tr}(B_QG_\tau^{-1}B_Q^{\trans})$；
(iii) 对任意 $Q\in\R^{d\times d}$，$\operatorname{tr}(B_QG_\tau^{-1}B_Q^{\trans})=\|Q\|_F^2+\dfrac{\tau^2d}{1-\tau^2}$；
(iv) 若 $Q^{\trans}Q=I_d$，则 $=d/(1-\tau^2)$，与 $Q$ 无关；
(v) 该值不依赖分解 $G_\tau=S^{\trans}S$（对称平方根与 Cholesky 给出同一值）；
(vi) 若误用"原始坐标的 Frobenius 范数"，得到
$\|B_Q\|_F^2=\|Q\|_F^2+2\tau^2(d-\operatorname{tr}Q)$（$Q$ 正交时 $=d+2\tau^2(d-\operatorname{tr}Q)$；$Q=-I$ 时为 $d(1+4\tau^2)$），
这是**另一个**、依赖 $Q$ 的数。

（`proved`；`proof.md §4`；A1–A4。）

### 4.2 表示所需的全部条件（核对清单）

1. **Hilbert 空间与内积**：$\Hcal$ 上的内积必须使 $\langle\phi(p),\phi(q)\rangle=K(p,q)$；度 1 块的内积是
   $\R^{2d}$ 的欧氏内积（因此特征是 $Rp$ 而不是 $p$）。
2. **正交基 / HS 范数**：$\|T\|^2_{\HS}=\sum_i\|Te_i\|^2$ 对任意正交基与 HS 算子相同；不需要可分性，也不需要
   有限秩。
3. **循环迹**：$\operatorname{tr}(AB)=\operatorname{tr}(BA)$ 在 $A$ HS、$B$ 有界时成立（$AB,BA$ 迹类）。本任务中
   $E$ HS、$P_t$ 为正交投影，恒满足。
4. **正交投影**：$P_t=I-\nu_t\nu_t^*$ 必须是正交投影，等价于 $\|\nu_t\|=1$，即 $\kappa_t=\|\phi_t\|^2$（定义式，
   不是额外假设）。**不需要 $E$ 与 $P_t$ 可交换**：用的是 $EP_t\perp E(I-P_t)$（D4 给出非交换例；错写成
   $\|E\|^2-\|PE\|^2$ 会失败）。
5. **范数等价**：$\|E\|_{op}\le\|E\|_{\HS}\le\sqrt d\|E\|_{op}$（秩 $\le d$）；预算是 **HS 常数**，换成算子范数
   会损失 $\sqrt d$（A7）。
6. **极限交换**：唯一用到的极限是**非负部分和的单调收敛**（$\|E_N\|^2_{\HS}$ 单调不增、下有界 0）；不需要
   $\lim_N\sum_t=\sum_t\lim_N$ 之类的交换（F5）。
7. **$\kappa_t>0$**：$\kappa_t=0$ 时 $1/\kappa_t$ 无定义（D3；线性核在 $p_t=0$ 处会发生）。
8. **精确可实现 (H3)**：见 §3；这是唯一不能由其它条件推出的实质假设。

### 4.3 HS 在有限输出维数下是自动的（C-P4）

若输出维数 $d<\infty$，则任意有界 $W:\Hcal\to\R^d$ 都是 HS，且
$\|W\|^2_{\HS}=\sum_{j=1}^d\|W^*e_j\|^2\le d\|W\|^2_{op}$（A5,A7）。因此原稿的"HS"假设**不是限制**，
真正的实质假设是 (H3) 与 $\kappa_t>0$；HS 结构提供的是 (a) 望远镜求和所需的**内积**、(b) 与基/分解无关的常数。
只有输出维数无限时，才存在"有界但非 HS"的算子（D6 给对角线 $1/\sqrt n$ 的例子），此时预算的右端为 $\infty$、
陈述变成空话。

### 4.4 一般 $Q$（C-P5）

引理 C-L3(iii) 对任意 $Q$ 成立；恒等式与预算只需要 $|\tau|<1$（$R$ 可逆）与精确可实现。$Q\in\Ocal(d)$ 只用于：
(a) 把常数化为 $d/(1-\tau^2)$（最小可能值，因为 $\|Q\|_F^2\ge d$，等号 iff $Q^{\trans}Q=I$）；
(b) 由 $C^{\trans}G_\tau C=G_\tau$ 得 $\kappa_t$ 为常数，从而把 $\sum\|r_t\|^2/\kappa_t$ 换成 $\sum\|r_t\|^2$。
若 $Q$ 不正交，轨道可能无界，$\sup_t\kappa_t=\infty$，第二个不等式不再有意义（但恒等式仍逐 $N$ 成立）。

---

## 5. 主定理：两套预算

### 5.1 定理 C-T1 / C-T2

在 §1.1 的假设（$d\ge1$、$|\tau|<1$、$Q\in\Ocal(d)$、$p_1\ne0$）下，令 $s=s_\tau$。

**(T1) 未缩放轨迹 $\mathcal U$.** 对每个 $N\ge1$，
$$
\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}
=\frac{d}{1-\tau^2}-\|W_g-W_N\|^2_{\HS}\ \le\ \frac{d}{1-\tau^2},
\qquad
\sum_{t\ge1}\|r_t\|^2\ \le\ e^{s^2}\,\frac{d}{1-\tau^2},
\qquad \|r_t\|\to0 .
$$

**(T2) 单位能量归一化轨迹 $\mathcal S$.** 对每个 $N\ge1$，
$$
\sum_{t=1}^{N}\frac{\|\bar r_t\|^2}{\bar\kappa_t}
=\frac{d}{1-\tau^2}-\|W_g-\bar W_N\|^2_{\HS}\ \le\ \frac{d}{1-\tau^2},
\qquad
\sum_{t\ge1}\|\bar r_t\|^2\ \le\ e\,\frac{d}{1-\tau^2},
\qquad \|\bar r_t\|\to0,
$$
并且该轨迹的物理单位误差满足
$$
\varepsilon_t=y_t-s\bar v_t^*=s\bar r_t,\qquad \sum_{t\ge1}\|\varepsilon_t\|^2\ \le\ s^2 e\,\frac{d}{1-\tau^2}.
$$

（`proved`；`proof.md §6`；C1–C7，H1 的 24 个族内实例。）

**常数来源**：$d$ 来自 $\operatorname{tr}(I_d)=\operatorname{tr}(B_QG_\tau^{-1}B_Q^{\trans})$（C-L3）；
$1/(1-\tau^2)$ 来自 $\operatorname{spec}(G_\tau^{-1})=\{(1+\tau)^{-1},(1-\tau)^{-1}\}$ 的迹；$e^{s^2}$ 与 $e$ 分别是
两条轨迹的常数自核（C-L4）。**整族一致性**：右端只依赖 $(d,\tau,s_\tau)$，与 $Q$ 无关（$s_\tau$ 也不依赖 $Q$）。

### 5.2 逐项对照表（每项的来源、尺度与等号）

| 项 | 轨迹 U（未缩放） | 轨迹 S（单位能量） | 来源 / 说明 |
|---|---|---|---|
| 状态 | $p_t=C^{t-1}p_1$ | $\bar p_t=p_t/s$ | 同一动力学 $C$，不同初始尺度 |
| 目标 | $y_t=B_Qp_t$ | $\bar y_t=y_t/s=B_Q\bar p_t$ | 线性，故同一 $B_Q$ |
| 自核 $\kappa_t$ | $e^{s^2}$（常数） | $e$（常数） | C-L4；$\kappa=K(p,p)$ |
| 权重 $L_{t,s}$ | $e^{p_t^{\trans}Gp_s-s^2}$ | $\bar L_{t,s}=L_{t,s}^{1/s^2}$ | C-T3 的幂关系 |
| 目标算子 $W_g$ | $B_QR^{-1}$，$\lVert W_g\rVert^2=\frac{d}{1-\tau^2}$ | 同左（同一个算子） | C-L3 |
| 初值项 | $\lVert W_g-W_0\rVert^2_{\HS}$（$W_0=0$ 时 $=\frac{d}{1-\tau^2}$） | 同左 | C-L1；$v^{(0)}$ 不进入 |
| 残差 | $r_t=y_t-v_t^*$ | $\bar r_t=\bar y_t-\bar v_t^*$ | 各自固定点 |
| 交叉项 | $0$（(H3) 下） | $0$（(H3) 下） | 失配时为 $-2\langle\epsilon_t,r_t\rangle/\kappa_t$ |
| 边界项 | 无（$t=1$ 项即首项） | 无 | — |
| 能量恒等式 | $\sum_{t\le N}\frac{\lVert r_t\rVert^2}{\kappa_t}=\frac{d}{1-\tau^2}-\lVert W_g-W_N\rVert^2$ | $\sum_{t\le N}\frac{\lVert\bar r_t\rVert^2}{\bar\kappa_t}=\frac{d}{1-\tau^2}-\lVert W_g-\bar W_N\rVert^2$ | C-L1 |
| 二次界 | $\sum_t\lVert r_t\rVert^2\le e^{s^2}\frac{d}{1-\tau^2}$ | $\sum_t\lVert\bar r_t\rVert^2\le e\frac{d}{1-\tau^2}$；$\sum_t\lVert\varepsilon_t\rVert^2\le s^2e\frac{d}{1-\tau^2}$ | 乘 $\kappa_{\max}$ |
| 等号 | $\iff W_N=W_g$（极限：$\Delta=0$） | 同左 | §5.3 |

### 5.3 等号条件

1. **恒等式**：对每个 $N$ 都取等号（无不等式）。
2. **第一不等式** $\le d/(1-\tau^2)$：等号 $\iff\|W_g-W_N\|_{\HS}=0\iff W_N=W_g$（有限步算子恢复）。
   在指数核下，$W_N$ 是前 $N$ 个特征的有限秩算子，$W_g$ 只活在度 1 块；通常**对任何有限 $N$ 都不取等**（需要度 1 扇区落入前 $N$ 个特征的张成）；但极限可等（F2a 的线性核满秩例）。
3. **第二不等式** $\sum\|r_t\|^2\le e^{s^2}d/(1-\tau^2)$：等号 $\iff$（i）所有 $r_t\ne0$ 处 $\kappa_t=e^{s^2}$（本族自动）
   且（ii）$\Delta=0$（算子恢复）。故在本族中：**第二不等式取等 $\iff$ 算子恢复**。
4. **$\|r_t\|\to0$**：严格趋零；若轨道从 $t=1$ 起周期，$r_t$ 几何趋零但一般不为零（F1）。

### 5.4 预算**不**给出的东西（明确写入论文的"不能声称"清单）

- **不给出速率**：只有 $\sum\|r_t\|^2<\infty$，没有 $\|r_t\|\le C\rho^t$（C-P2 给出对每个 $\beta>0$ 的反例族）。
- **不蕴含算子恢复**：$\Delta$ 可严格为正而 $r_t\to0$（§7.2；F1 的 $\Delta=0.386252$，F2 的 $\Delta=1$）。
- **不覆盖有限深度**：预算关于固定点（深度 $\to\infty$）；有限层的误差由 `prop:depth` 单独控制。
- **不覆盖"几何使收敛更快"**：没有任何比较速率的结论。

---

## 6. 两条轨迹不可混用（C-T3）

### 6.1 权重关系

对 $t,s\ge1$（$s\le t$），
$$
L_{t,s}=e^{p_t^{\trans}G_\tau p_s-s^2}
=\bigl(e^{\bar p_t^{\trans}G_\tau\bar p_s-1}\bigr)^{s^2}
=\bigl(\bar L_{t,s}\bigr)^{s^2}.
$$
（C8；符号推导：$p=s\bar p$ 时 $p^{\trans}G_\tau q-s^2=s^2(\bar p^{\trans}G_\tau\bar q-1)$。）

### 6.2 两步残差的精确差

$$
r_2=y_2-L_{21}y_1,\qquad s\bar r_2=y_2-\bar L_{21}y_1
\quad\Longrightarrow\quad
r_2-s\bar r_2=(\bar L_{21}-L_{21})\,y_1 .
$$
因此当 $y_1\ne0$ 且 $\bar p_1^{\trans}G_\tau\bar p_2\ne1$（等价地 $p_2\ne p_1$）时，
$$
r_2=s\bar r_2\iff s=1 .
$$
（C9,C10。）

### 6.3 精确反例（有理 $\tau$，符号精确）

取 $d=1$、$\tau=1/2$、$Q=-1$、$p_1=(2,0)$（$s=2$，$\kappa\equiv e^4$）。则 $p_2=(-2,2)$，$p_1^{\trans}G_\tau p_2=-2$，
$y_1=-2$，$y_2=0$，于是
$$
r_2=2e^{-6}\approx4.9575\times10^{-3},\qquad
s\bar r_2=2e^{-3/2}\approx4.4626\times10^{-1},\qquad
\frac{r_2}{s\bar r_2}=e^{-9/2}\approx1.1109\times10^{-2}\ne1 .
$$
两条轨迹的残差相差近两个数量级；它们的预算不能互相代入。（C4,C7,C9；`proof.md §7.3` 用 $\exp(a)\mapsto z^{Ma}$
的精确替换给出符号验证。）

### 6.4 "换回物理尺度乘 $s^2$"的**准确**含义

- **正确**：归一化轨迹的物理单位误差是 $\varepsilon_t=s\bar r_t$，故 $\sum\|\varepsilon_t\|^2\le s^2ed/(1-\tau^2)$。
  这是**同一条归一化轨迹**的单位换算。
- **不正确**：把它读成"未缩放轨迹的残差界"——因为 $r_t\ne s\bar r_t$（§6.2），两条轨迹的核权重不同
  （$L$ vs $\bar L$ 是幂关系，不是尺度关系）。
- **两套常数的大小**：$e^{s^2}\ge s^2e$，等号 $\iff s=1$（G6）。所以把归一化界的物理版本与未缩放界相比，
  后者（作为常数）永不更紧；但它们约束的是**不同序列**，不能据此说哪条轨迹"更好"。

---

## 7. 缺口、算子恢复与速率

### 7.1 缺口

$$
\Delta:=\|W_g\|^2_{\HS}-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}
=\lim_{N\to\infty}\|W_g-W_N\|^2_{\HS}\ \ge0
$$
存在（$\|E_N\|^2$ 单调不增、下有界），$\Delta=0\iff W_N\to W_g$（HS 意义下的算子恢复）。
（`proved`；F5。）

### 7.2 恢复判据（C-P1）

设 $V:=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$，$P_V$ 为其正交投影，$Q_N:=\prod_{t\le N}P_t$（$P_t=I-\nu_t\nu_t^*$）。

**假设（周期轨道）**：存在 $P\ge1$ 使 $p_{t+P}=p_t$（从而 $\phi_{t+P}=\phi_t$）对**所有** $t\ge1$ 成立。
（族内 $C$ 可逆，故"最终周期"经 $C^{-1}$ 回溯即为"从 $t=1$ 起周期"；$V$ 恰为这 $P$ 个特征的张成。
"特征只取有限个值"本身不蕴含周期性；且若允许前周期，尾部的投影不收缩前周期分量，结论不成立。）
在此假设下，单个周期的乘积在有限维的 $V$ 上是严格压缩（其范数 $<1$），故 $Q_N\to P_{V^\perp}$（范数收敛），
从而 $W_N=W_g(I-Q_N)\to W_gP_V$（HS），
$$
\Delta=\|W_g(I-P_V)\|^2_{\HS}.
$$
在族内（$W_g$ 只在度 1 块非零、$B_Q$ 满秩），
$$
\Delta=0\iff \text{度 1 扇区}\ \subset V .
$$
（`proved` 在"周期轨道"下；一般轨道的 $Q_N$ 强收敛属于 von Neumann 型乘积投影问题，本任务**不**声称，
标 `conditional`。`proof.md §8`；F1,F2。）

> **为什么不能只假设 $\dim V<\infty$**：R01-B 的慢旋转例（P7 / Proposition 3.15：$u_t$ 方向角增量平方可和）中 $V=\R^2$ 有限维，
> 但 $\|Q_N\|\to\lambda>0$，于是 $\Delta=\lambda^2>0$ 而 $\|W_g(I-P_V)\|=0$。故"周期轨道"（或直接假设 $Q_N\to P_{V^\perp}$）
> 是**必要**的附加条件，$\dim V<\infty$ 本身不够。R01-B 的 $\lambda$ 正是这一现象的常数。

**两个精确例子**：
- 指数核、3-周期轨道（$d=1,\tau=1/2,Q=-1$）：$V$ 是 3 维，不含度 1 扇区，$\Delta=0.386252\ldots>0$，
  而 $r_t\to0$（R01 G3 的重算，F1）。
- 线性核、$d=2,\tau=0,Q=\operatorname{diag}(1,-1)$：$V=\operatorname{span}\{(1,0,0,0),(0,0,1,0)\}$，
  $\Delta=1$ 精确，$r_t$ 从 $t=3$ 起为 0（F2b）；而 $Q=$ 90° 旋转时轨道张满 $\R^4$，$\Delta=0$（F2a）。

### 7.3 速率（C-P2）

**命题.** 对每个 $\beta>0$，存在满足 (H1)–(H4) 的实例（$\Hcal=\R^2$、单位特征、$\kappa_t=1$、$W_g$ 为 1×2 行向量），
使得
$$
\|E_t\|_{\HS}\asymp t^{-\beta/2},\qquad \|r_t\|\asymp t^{-(\beta+1)/2},\qquad \sum_{t\ge1}\|r_t\|^2<\infty .
$$
构造：$\Delta_s:=\sqrt{\beta/s}$ 为特征方向的角增量。由 $\log\cos x=-x^2/2+O(x^4)$，
$\sum_{s<t}\Delta_s^2=\beta\log t+O(1)$、$\sum_{s<t}\Delta_s^4=O(1)$，故 $\|E_t\|=\|E_1\|\prod_{s<t}\cos\Delta_s\asymp t^{-\beta/2}$；
又 $r_t^2=\|E_{t-1}\|^2\sin^2\Delta_t\asymp t^{-\beta}\cdot\beta/t=\beta t^{-\beta-1}$。
（`proved`，标准双侧估计；F3 对 $\beta=0.5,1,2$ 给出局部指数 $0.250,0.500,1.000$，与 $\beta/2$ 一致。）
**结论**：预算的假设不蕴含任何速率；论文中不得写"统一速率"。

---

## 8. 边界情形（逐条的正确陈述）

| 情形 | 正确陈述 | 状态 / 检查 |
|---|---|---|
| $\tau=0$ | $G_0=I$、$B_Q=[0,Q]$、常数 $=d$；Theorem 3 的刻画对**所有** $Q\in\Ocal(d)$ 成立（$A_1=0=\tau(A_2-I)$ 自动满足）；预算照常成立。原稿 `cor:fixedtau` 的 $0<|\tau|<1$ 只是该推论的适用域，预算不需要排除 $\tau=0$ | proved；E1,E4,B2 |
| $\tau\to1^-$ | 常数 $d/(1-\tau^2)\to\infty$；$G_\tau$ 条件数 $\to\infty$ | proved；E2 |
| $\lvert\tau\rvert=1$ | $G_{\pm1}$ 半正定奇异（秩 $d$）。此时**不是"常数无穷大"**，而是 HS 表示/精确可实现**失效**：取 $\tau=1,Q=-1$，轨道 $x_t=(-1)^{t+1}t$，$x_t+x_{t-1}=\pm1$ 使 $\kappa_t\equiv e^2$、特征只取 2 个值，而 $y_t=(-1)^t(t+1)$ 无界；若存在有界的 $W_g$ 使 $y_t=W_g\phi_t$，则 $\lvert y_t\rvert\le\lVert W_g\rVert\sqrt{\kappa_t}$ 有界，矛盾。故预算在 $\lvert\tau\rvert=1$ **不适用**（不是"退化但成立"） | proved；E3 |
| $Q=I$ | $A_1=0$、$y_t=x_{t-1}$、轨道 2-周期；$\lVert W_g\rVert^2=d/(1-\tau^2)$；预算成立 | proved；E4,B2 |
| $Q=-I$ | $A_1=-2\tau I$、$y_t=-2\tau x_t-x_{t-1}$；$x_{t+1}=-2\tau x_t-x_{t-1}$ 的特征值 $-\tau\pm i\sqrt{1-\tau^2}$ 模 1，轨道有界；预算成立 | proved；E4 |
| $s_\tau=0$ | $\iff p_1=0$（$G_\tau\succ0$）：轨道恒 0、$y_t=0$、$r_t=0$；未缩放预算为 $0\le d/(1-\tau^2)$（指数核 $\kappa=e^0=1$ 有定义）；**归一化轨迹无定义**（$0/0$），C-T2 需 $s>0$ | proved；E5 |
| $W_0\ne0$ | 常数变为 $\lVert W_g-W_0\rVert^2$；固定点一般改变；仅当 $W_0$ 在特征张成上为零时固定点不变，但常数仍被抬高、且一般**取不到**（缺口含不可辨识部分） | proved；E6,E7 |
| 有限 $N$ | 恒等式精确；无边界修正；$N=1$ 时只剩 $\lVert y_1\rVert^2/\kappa_1$（$W_0=0$）；有限维张成数据可在某个 $N$ 取等（E8: $N=2$） | proved；C1,E8 |
| $p_2=p_1$（轨道不动点） | $L_{21}=\bar L_{21}=1$、$y_2=y_1$，故 $r_2=s\bar r_2=0$；这是 C-T3 的例外分支，不是反例 | proved；C11 |

---

## 9. 交叉核对：Task B、Theorem 3、R01、SPEC

### 9.1 三栏对照

| 项目 | 原稿 `thm:budget`（E1） | R01 C（E2，自称 proved） | 本任务（R02） |
|---|---|---|---|
| 核 | 抽象 PSD $K_2$ | $\exp(p^{\trans}G_\tau q)$ | 同左（另核对线性 $p^{\trans}G_\tau q$） |
| 自核 | $\kappa_t\le\kappa_{\max}$（未算） | $e^{s_\tau^2}$（未缩放）/ $e$（归一化） | 同左，且给出 $\bar\kappa\equiv e$ 的证明 |
| $\lVert W_g\rVert^2$ | 抽象 | $d/(1-\tau^2)$ | 同左；另给一般 $Q$ 的 $\lVert Q\rVert_F^2+\tau^2d/(1-\tau^2)$ |
| 结论 | 恒等式 + $\lVert r_t\rVert\to0$ | 两套预算 | 两套预算 + **不可混用**的精确关系（C-T3） |
| 缺口 | 未讨论 | $\Delta=\lim\lVert E_N\rVert^2$（B4，缺口等式 proved；族内正缺口 unverified） | 缺口等式 + **周期轨道**下的恢复判据（度 1 判据），F1/F2 精确核验 |
| 速率 | 无 | 明确"无速率" | 同左，并给出对每个 $\beta>0$ 的慢速率族（C-P2） |

### 9.2 常数、尺度、自核是否一致

- **常数**：原稿抽象 $\lVert W_g\rVert^2$；R01 C-B2 的 $d/(1-\tau^2)$ 与原稿 `app:geometry` L77–79 的
  "$\lVert B_QR^{-1}\rVert$ 有限"一致；本任务 C-L3 给出完整推导（A1–A4）。**一致**。
- **自核**：原稿 `app:geometry` L71 先写"归一化轨道 $p_t^{\trans}G_\tau p_t=1$"，L79 才写"$\kappa_t=e$"——这是
  **归一化轨迹**的自核，正确；未缩放轨迹的自核是 $e^{s_\tau^2}$（R01 G4 补上，本任务 C-L4 复核）。**一致，
  但原稿只覆盖了一条轨迹**。
- **尺度**：原稿 `cor:fixedtau` 用 $s_\tau=(z_1^{\trans}G_\tau z_1)^{1/2}$，与本文 $s$ 相同。**一致**。

### 9.3 冲突与修正（哪一个版本正确）

1. **原稿 `thm:budget` 的假设表**：缺 (H3)（精确可实现）、$\kappa_t>0$、$W_0=0$。按字面 **refuted**（D1），
   补上后 **proved**（C-L1）。R01 C Lemma 5.5 的假设表**正确**，应以 R01 版本为准并补 $\kappa_t>0$ 的显式句子。
2. **R01 C 的归一化句子（B3 末句 / Cor 5.9）**：若读作"把状态先归一化再跑同一条算法"，**正确**（那是轨迹 S）；
   若读作"同一条轨迹换尺度"，**错误**（C-T3 的反例）。R01 没有写出 $L=(\bar L)^{s^2}$，也没有指出
   其数值例 $s=1$ 恰好落在两约定重合的刀锋上。**修正**：把 T2 明确写成"另一条输入序列的预算"，
   并附 C-T3 的关系式。
3. **SPEC 的"重新换回物理尺度要乘 $s^2$"**：作为轨迹 S 的单位换算是正确的（$\varepsilon=s\bar r$）；作为
   "得到轨迹 U 的界"是错误的。**修正**见 §6.4。
4. **R01 C 的"族内正缺口 unverified"（B4）**：本任务在**周期轨道**上给出**判据**（度 1 扇区 $\subset V$）并以
   F1（$\Delta=0.386252$）、F2（$\Delta=1$ 精确）核验；一般轨道仍 `conditional`。
5. **Theorem 3 与 Corollary 2 的定义域**（$\tau\in(-1,1)$ vs $0<|\tau|<1$）：与预算无关；预算在 $\tau=0$ 成立。
   这是原稿陈述层面的不一致（R01 D1 的 R-13），不影响本任务。
6. **Task B**：同一抽象引理的另一实例（线性核、$\kappa_t=\lVert p_t\rVert^2$ 变动、$\lVert W_*\rVert^2=37/25$）；
   Task B 的 AR(2)（$A_2=-1/5$）**不在** Theorem 3 族内，$d/(1-\tau^2)$ 对它无意义。**无冲突**，但常数不可搬用
   （G1–G4）。Task B §4.1 关于 `thm:budget` 隐含 (H3)、$\kappa_t>0$ 的提醒与本任务 §3 一致。

---

## 10. 论文放置建议

1. **主文**（放在 Theorem 3 / Corollary 2 附近，约 8–10 行）：一条 `corollary`，只写两套预算的结论式
   （T1/T2 的四个不等式）与一句"两套常数在 $s_\tau=1$ 时重合、一般不可互推"。**不要**在主文写推导。
2. **附录**（`app:geometry` 之后新增一小节）：C-L1（抽象台账，两个证明之一即可）、C-L2、C-L3（含一般 $Q$ 公式）、
   C-L4、C-T3 的反例。这是审稿人会查的部分。
3. **必须加的限定句**（逐字建议见 `paper_candidate.tex` 的 Remark）：
   - "The budget is an energy identity, not a rate: it yields $\lVert r_t\rVert\to0$ and nothing faster."
   - "A positive budget gap is compatible with $\lVert r_t\rVert\to0$; the budget does not imply operator recovery."
   - "The two normalisations refer to two different input sequences; the factor $s_\tau^2$ converts units of the
     normalised run, not its residuals into those of the unnormalised run."
4. **不要写**："统一预算给出统一速率"、"Theorem 3 使算子恢复"、"几何使收敛更快"（与 AUD §4 一致）。
5. **原稿 `thm:budget` 的最小修补**：在假设句加入 "and suppose $y_t=g(p_t)$ for all $t$, with $\kappa_t>0$ and
   $W_0=0$"；或在证明首句写"By \eqref{eq:features}, $y_t=W_g\phi_t$"。一行即可。

---

## 11. 与核验脚本的对应

| 结论 | 检查 ID |
|---|---|
| C-L3 (i)(ii) | A1, A3 |
| C-L3 (iii)(iv)(vi) | A2, A4 |
| C-P4 | A5, A7, D6 |
| 维数 | A6 |
| C-L4 | B1, B2, B3 |
| C-L1（未缩放，精确符号） | C1 |
| C-L1（归一化，精确符号） | C5 |
| C-T2 的归一化自核 $\bar\kappa_t\equiv e$ | C6 |
| C-L2 / 残差形式 | C4, C7 |
| C-T3 | C8, C9, C10 |
| $s=1$ 重合 | C11, G5 |
| C-P3 | D1, D2 |
| $\kappa>0$ | D3 |
| 不可交换性 / 投影方向 | D4 |
| 因子 2 | D5 |
| C-T1/T2 的族内数值 | H1 |
| 边界（$\tau=0$、$\lvert\tau\rvert=1$、$Q=\pm I$、$s=0$、$W_0$、$N$） | E1–E8 |
| C-P1 / 缺口 | F1, F2, F4, F5 |
| C-P2 | F3 |
| Task B 交叉核对 | G1–G4 |
| R01 $s=1$ 盲点 / 常数比较 | G5, G6 |
