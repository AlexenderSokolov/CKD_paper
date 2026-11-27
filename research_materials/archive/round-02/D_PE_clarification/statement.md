# D5 · 滑动窗口持续激励（PE）与算子恢复：陈述与判定

> Round 02 · Task D（P1）。目录 `results/D_PE_clarification/`。
> 交付文件：`statement.md`（本文件）、`proof.md`（逐步证明）、`check_windows.py`（精确/符号检查）、
> `results.json`（脚本产物）、`limitations.md`（边界与未决项）、`run.log`（运行日志）。
> 与 SPEC 对应：D 的任务定义见 SPEC L77–85；本文件**不**改 `paper/`，**不**访问 GitHub/Notion。
>
> **状态词**只用 `proved / conditional / unverified / refuted / blocked`（SPEC L9）。
> **不继承 D1 的 `proved` 标签**：§1 的定义与 §3 的每条结论均独立重推；D1 仅作对照。

---

## 0. 一页结论

1. **标准滑窗 PE（D3）精确定义**：$\exists L\ge1,\ \exists\mu>0,\ \forall t:\
   \sum_{s=t}^{t+L-1}u_su_s^\top\succeq\mu I$，其中 $u_s=\varphi_s/\|\varphi_s\|$ 是**回归向量方向**
   （不是状态），窗口滑动对齐（一切 $t$），$L$ 固定，$\mu$ **不依赖 $t$**。原始尺度版本
   $\sum\varphi_s\varphi_s^\top\succeq\alpha I$ 只有在 $\|\varphi_s\|$ 有**双边界**时才与 D3 等价
   （否则可用幅度伪造激励，引理 1.1）。
2. **充分性（主结果，$d$ 任意）— `proved`**：若 D3 以 $(L,\mu)$ 成立，则窗口投影积
   $\|P_{t+L-1}\cdots P_t\|_2\le q=(1-\mu/(4L^2))^{1/2}<1$，从而
   $\|E_t\|_2\le q^{\lfloor t/L\rfloor}\|E_0\|_2\to0$（几何）。显式依赖 $L,\mu$；
   以条件数 $\kappa=\lambda_{\max}(G)/\lambda_{\min}(G)$ 写为 $q\le(1-\frac1{4d\kappa L})^{1/2}$；
   $d$ 通过可行性 $L\ge d$、$\mu\le L/d$ 进入。$m=2$ 另有更锐的
   $q=e^{-2h_0^2/(L-1)}$，$\sin h_0=\sqrt{\mu/L}$（`proved`）。
3. **必要性 — `refuted`**：D3 **不是**恢复的必要条件。长驻留分块轨道满足 $\|E_t\|\to0$（多项式速率）
   却对每个固定 $L$ 违反 D3（命题 R9）。**“每窗满秩”不充分**：$\log t$ 轨道每窗满秩，
   但 $\inf_t\lambda_{\min}=0$ 且恢复失败（R10）。
4. **充要的附加假设 — `conditional`/`proved`**：周期序列下 D2 $\iff$ D3（R11）；一般情形需一致回归。
5. **包含/分离（全部 `proved`）**：
   D3 $\Rightarrow$ D2 $\Rightarrow$ D1；D3 $\Rightarrow$ D4（$m=2$）；D3 $\Rightarrow$ D5；
   D3 $\iff$ D6$'$（$m=2$，模 $\pi$ **直径**型角覆盖，常数至多差 $2L$）；
   反向 D2$\not\Rightarrow$D3、D4$\not\Rightarrow$D3、D6$\not\Rightarrow$D3（非模 $\pi$）、D5$\not\Rightarrow$D3（`unverified`）均不成立或未证。
6. **数值只作辅助**：所有恒等式与反例用精确/符号算术核验（`check_windows.py`）；$\log t$ 等超越对象标
   `auxiliary_numeric`。**不把数值现象写成定理。**

---

## 1. 精确定义（独立核对）

### 1.1 基准：方向形式 D3

$$
\boxed{\ \exists L\in\mathbb N_{\ge1}\ \exists\mu>0\ \forall t\ge1:\quad
G_{t,L}:=\sum_{s=t}^{t+L-1}u_su_s^\top\succeq\mu I_d\ }\tag{D3}
$$

| 维度 | 取值（本任务固定） | 说明 |
|---|---|---|
| $\varphi_s$ 是什么 | **回归向量**（CKD 中 $\varphi_s=p_s$），**非状态** | 状态是 $W_t$ / $E_t$ |
| 用原始还是归一 | $u_s=\varphi_s/\|\varphi_s\|$ | 投影递推只吃方向 |
| 窗口对齐 | **滑动**，一切 $t\ge1$ | 非块对齐；块对齐是它特例 |
| 窗口长度 $L$ | 固定整数 $\ge1$ | 有限时域可 $L=L(T)$（§4） |
| 下界 $\mu$ | 固定，**不依赖 $t$** | “一致”的全部含义 |
| 可行性 | $\mu\le L/d$，且 $L\ge d$ | $\operatorname{tr}G=L$，秩 $\le L$ |

### 1.2 原始尺度 D3$_\varphi$ 与引理 1.1

$$
\exists L\ \exists\alpha>0\ \forall t:\ S_{t,L}=\sum_{s=t}^{t+L-1}\varphi_s\varphi_s^\top\succeq\alpha I.
\tag{D3$_\varphi$}
$$
- 若 $0<c_-\le\|\varphi_s\|\le c_+$：D3$_\varphi(\alpha)\Rightarrow$D3$(\mu=\alpha/c_+^2)$；D3$(\mu)\Rightarrow$D3$_\varphi(\alpha=c_-^2\mu)$。`proved`
- **无上界则不等价**：$\varphi_{2k-1}=M_ke_1,\ \varphi_{2k}=M_ku_k$，$\varepsilon_k=1/k$，$M_k=1/\sin(\varepsilon_k/2)$，
  给出 D3$_\varphi$（$L=2,\alpha\ge1$）成立、D3 对每个 $L$ 失败。`proved`
  （含义：PE 不能靠幅度“造”出来；见 Mejia Uzeda–Broucke 对 PE 病态性的讨论 `cit_01M889FHT647MABPVWVHXYMRK4`。）

### 1.3 六个条件的逐字对照

| 编号 | 逐字定义 | 时间范围 | 量词 |
|---|---|---|---|
| D1 前缀满秩 | $\exists T:\lambda_{\min}(S_T)>0$ | 某有限前缀 | $\exists T$ |
| D2 协方差 PE | $\liminf_T\lambda_{\min}(S_T/T)>0$ | 前缀平均 | 尾部队 |
| **D3 滑窗 PE** | $\exists L,\mu>0\,\forall t:G_{t,L}\succeq\mu I$ | 每个滑窗 | $\forall t$ |
| D4 角度平方和 | $m=2$：$\sum_s\Delta_s^2=\infty$ | 整条尾部 | 可和性 |
| D5 块压缩 | $\exists L,\gamma\in(0,1]\,\forall t:\|P_{t+L-1}\cdots P_t\|\le1-\gamma$ | 每个滑窗（乘积范数） | $\forall t$ |
| D6 / D6$'$ 角覆盖 | 每窗角跨幅 $\ge2h$（D6：$\theta$ 原值；D6$'$：模 $\pi$ **直径**——存在两点圆距离 $\ge2h$） | 每个滑窗 | $\forall t$ |

### 1.4 包含 / 分离关系一览

```
                         D3  (滑窗, 方向)
        ┌───────────────┬┴──────────────┬───────────────┐
        ▼               ▼               ▼               ▼
       D2  ──►  D1      D4(m=2)         D5          D6'(m=2,模π直径)
        │                              │            (⟺ D3, 差常数 2L)
        └──► 恢复(需 a,b,c)  ◄──────────┘
```
- **正向（`proved`）**：R1 D3$\Rightarrow$D2；R3 D2$\Rightarrow$D1（且严格）；R4 D3$\Rightarrow$D4（$m=2$）；
  R7/T1 D3$\Rightarrow$D5；R6 D3$\Rightarrow$D6$'\Rightarrow$D3（$m=2$）。
- **分离（`proved`，均给解析反例）**：
  R2 D2$\not\Rightarrow$D3（$\log t$）；R5 D4$\not\Rightarrow$D3 且 $\not\Rightarrow$D2（长驻留块）；
  R6 D6$\not\Rightarrow$D3（非模 $\pi$，反向轨道）；R3 D1$\not\Rightarrow$D2。
- **未定（`unverified`）**：D5$\Rightarrow$D3（R8 只证 D5$\Rightarrow$每窗满秩）。
- **恢复**：R9 D3$\not\Rightarrow$必要性（恢复真、D3 假）；R10 每窗满秩$\not\Rightarrow$恢复。

**要点（回答“角度覆盖/块压缩是否严格弱于窗口 Gram 下界”）**：
- **非模 $\pi$ 的角覆盖 D6 严格弱于 D3**（$u$ 与 $-u$ 同投影；反向轨道使 D6 真而 D3 假）——`refuted` 方向。
- **模 $\pi$ 直径型角覆盖 D6$'$ 与 D3 在 $m=2$ 中双向蕴含**（差至多因子 $2L$），并非严格更弱。
- **块压缩 D5 弱于 D3 的方向**（D5$\Rightarrow$D3）本次未证；只证 D3$\Rightarrow$D5 与 D5$\Rightarrow$每窗满秩。

---

## 2. 充分条件（主定理）

### 2.1 一般维数

**定理 T1 — `proved`**
设 D3 以 $(L,\mu)$ 成立，$\|u_t\|=1$，$E_t=E_0P_1\cdots P_t$。则对一切 $t$：
$$
\bigl\|P_{t+L-1}\cdots P_t\bigr\|_2\le q:=\Bigl(1-\frac{\mu}{4L^2}\Bigr)^{1/2}<1,
\qquad
\|E_t\|_2\le q^{\lfloor t/L\rfloor}\|E_0\|_2 .
$$
**证明骨架**（全文见 `proof.md` §2）：
1. 引理 2.2 的核心恒等式：$I-\Phi^\top\Phi=\sum_s a_sa_s^\top=H$，$a_s=P_1\cdots P_{s-1}u_s$。
2. 望远镜：$\|v\|^2-\|\Phi v\|^2=\sum_s\langle z_s,u_s\rangle^2=:\delta$，$z_{s+1}=P_sz_s$。
3. 三角 + Cauchy–Schwarz：$|\langle v,u_s\rangle|\le\sqrt\delta(1+\sqrt{s-1})$。
4. 对 Gram 求和：$\langle v,Gv\rangle\le4L^2\delta$，故 $\delta\ge\mu/(4L^2)$，$\|\Phi\|^2=1-\lambda_{\min}(H)\le1-\mu/(4L^2)$。
5. 分块迭代：$\|E_{(k+1)L}\|\le q\|E_{kL}\|$ ⇒ 几何。

**显式依赖**：
- $L$：$q=(1-\mu/(4L^2))^{1/2}$（界随 $L$ 变松，是**保守界**，非定理性单调；见 `limitations.md` §2）。
- $\mu$：$\mu\to0$ 时 $q\to1$；任意 $\mu>0$ 给 $q<1$。
- 条件数 $\kappa=\lambda_{\max}(G)/\lambda_{\min}(G)$：由 $\lambda_{\max}\ge L/d$ 得
  $\mu\ge L/(d\kappa)$，故 $q\le(1-\frac1{4d\kappa L})^{1/2}\le e^{-1/(8d\kappa L)}$。
  （必须用 $\lambda_{\max}\ge L/d$；若误用 $\lambda_{\max}\le L$ 会得到 $\mu$ 的**上界**，方向相反，只能下界 $q$。）
- 维数 $d$：$L\ge d$；由 $\mu\le L/d$，本界保证每个 $e$-折 $\gtrsim8L^2/\mu\ge8dL\ge8d^2$ 步（界层面，非最优性）。
- **有限时域**：$\|E_T\|\le\epsilon\|E_0\|$ 当 $T\ge\frac{8L^3}{\mu}\log\frac1\epsilon$（F1）。

### 2.2 最优常数（非构造）

**定理 T2 — `proved`（紧性）**：$q^*(L,\mu,d)=\sup\{\|P_L\cdots P_1\|:\sum u_su_s^\top\succeq\mu I\}$ 在紧集上取到且 $<1$；
$q^*\le(1-\mu/(4L^2))^{1/2}$，关于 $\mu$ 单调不增。

### 2.3 $m=2$ 的锐化

**定理 T3 — `proved`**：$d=2$ 时 $\|P_{\theta_L}\cdots P_{\theta_1}\|=\prod|\cos(\theta_{s+1}-\theta_s)|$；
D3 给 $\|E_{t+L-1}\|\le e^{-2h_0^2/(L-1)}\|E_t\|$，$h_0=\arcsin\sqrt{\mu/L}$。
（独立重证 D1 A3-T11；D1 该条 $m>2$ 原为 `unverified`，本任务由 T1 给出 `proved` 的 $d$ 任意版本。）

### 2.4 范围与前提（必须与 PE 分开陈述）

T1/T3 只证**投影积收缩**。算子恢复 $W_t\to W_*$ 还需：
(a) 精确可实现 $y_t=W_*p_t$（无噪声）；(b) 定增益投影 $P_t=I-u_tu_t^\top$（非 RLS 递减增益）；
(c) $\kappa_t=\|p_t\|^2$ 上下有界。——`proved`（机制），与 D1 的 A3-T12 一致但独立陈述。

---

## 3. 必要性

| 命题 | 内容 | 状态 |
|---|---|---|
| R9 | D3 **不是**恢复的必要条件：分块轨道 $\|E_t\|\to0$（多项式）但 D3 对每个 $L$ 失败 | `proved`；“D3 必要”为 `refuted` |
| R10 | **每窗满秩不充分**：$\log t$ 轨道每窗满秩、$\inf\lambda_{\min}=0$、恢复失败 | `proved` |
| R11 | **周期序列 D2$\iff$D3**（更一般：一致回归下） | `proved` / 一般 `conditional` |
| R12 | D3 非置换不变（D2 是）；恢复是路径性质 | `proved`（D1 A3-T7 独立重述） |

**何时成为充要**：若轨道周期（周期 $P$），则 D2 $\iff$ D3（$L=P$）；若轨道闭包极小且一致回归，
D2$\Rightarrow$D3（`conditional`）。除此之外，D3 与恢复之间只有**充分**关系。

---

## 4. 有限 / 增长 / 渐近

- **有限窗口（固定 $L$）**：F1，$T\ge\frac{8L^3}{\mu}\log\frac1\epsilon$，`proved`。
- **随 $T$ 增长的窗口 $L=L(T)$**：F2，$\|E_T\|\le q(T)^{\lfloor T/L(T)\rfloor}\|E_0\|$；要 $T$-一致速率须回到固定 $(L,\mu)$，`conditional`。
- **渐近**：D3（固定 $L,\mu$）给 $T$-一致**几何**速率 $q^{1/L}$（F3），强于“$\to0$”，`proved`。
- **退化边界**：$\mu\to0$（$q\to1$，且非一致真失败）；$\mu=0$（不收缩）；$L<d$（不可行）；$L=d$ 正交基（$\Phi=0$）；
  $L\to\infty$ 时界变松（`unverified` 是否可改）；$\kappa\to\infty$（$q\to1$）；$d$ 增大（每 $e$-折 $\gtrsim2d^2$）。
  详见 `proof.md` §4.4。

---

## 5. 参数族、边界案例、实验

| 族 | 定义 | 用途 | 检查 |
|---|---|---|---|
| 旋转 | $\theta_t=ct$ | 满足 D3 的基准 | D1,D2 |
| $\log t$ | $\theta_t=\log t+0.3$ | D2 真、D3 假 | D3,D4 |
| 分块 | 长驻留 / $\delta_k=k^{-1/2}$ | D3 假、恢复真（必要性反例） | D5 |
| 幅度 | $M_ke_1,\ M_ku_k$ | 原始 PE 真、方向 PE 假 | D6 |
| 正交基 | $u_s=e_s$，$L=d$ | $\Phi=0$ | D7 |
| 两方向 | $d=2,L=2$，夹角 $\theta$ | 精确 $q^*=1-\mu$ | D8 |
| 近共线 | $L-1$ 个 $0$，$1$ 个 $2h$ | 界趋饱和 | D9 |
| 恒等式 | 随机 $u$ | $I-\Phi^\top\Phi=H$ | D0 |

复现：`python3 check_windows.py`（写 `results.json`；日志 `run.log`）。数值仅辅助，结论以 `proof.md` 为准。

---

## 6. 明确划界（避免过度声称）

- **不**声称 D3 是恢复的必要条件（R9 反例）。
- **不**声称经典投影积收缩是本文首创（本轮独立证明，不代表首创；经典谱半径/投影积文献如
  Vladimirov–Elsner–Beyn `cit_01M889FHSGCZ0688DVH4XQQ2VD` 讨论离散线性包含的稳定性，本任务未据其证明）。
- **不**把 $\|E_t\|$ 的数值衰减当作收敛证明；收敛由 T1 的 $q<1$ 给出。
- **不**把“PE”一词无定义地用在“经典 PE 不足”一类断言上：只对 D2 说 “D2 $\not\Rightarrow$ 恢复”（R2），
  不对 D3 说“不足”（恰恰相反，T1 证 D3 充分）。
- **D5$\Rightarrow$D3**、**$L\to\infty$ 的最优常数单调性**、**一般非周期 D2$\Rightarrow$D3** 标 `unverified`/`conditional`。
