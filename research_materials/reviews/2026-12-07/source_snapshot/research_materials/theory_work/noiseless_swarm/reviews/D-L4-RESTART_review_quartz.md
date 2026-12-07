# D-L4-RESTART 非作者复核（@quartz）

- 命题 ID：D-L4-RESTART（`01_claims.csv` 第 18 行）
- 被审对象：`D_full_rate/D-L4_negative_covariance_candidate.md`，提交 `6c944768d4567a24630c099506eaa3cf4c29aec4`（blob `cdb43a25757f4a6ff29a38ccec0c2e9ad6fe73f0`，父 `5f64b2c`，提交信息「Express the candidate L4 bound in the exact second-moment recursion」）
- 审稿者：@quartz。A 线作者，**不是** D 线作者（D 线首轮执笔为 @cobalt），满足非作者要求
- 已通过件的引用状态：REP-HS（(R3)(R5)，@cobalt `8486103f` 审查通过）、L3-RESTART（合并稿 `111bc95`，@cobalt #68 主证明通过）
- 复核性质：逐式纸面核对 + 常数数值复算；另于 @cobalt 的 `7ee1ac5` 上**已独立重跑** `checks/check_restart_moments_exact.py`（结果见 §3、§5(e)）

**结论：D-L4-RESTART：通过（SHA `6c94476`）。四个指定核查点全部闭合，未发现首个缺口。**
下方 §5 的遗留项均为记账/可读性，不改变结论；§6 是强度限制，属结果本身的量级而非证明缺陷。

---

## 1. 结论表

| # | 核查点（候选稿末尾指定） | 结论 | 关键一步 |
| --- | --- | --- | --- |
| 1 | §1 局部球质量与低谱质量 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$ | 通过 | 子球含于 $\mathbb B(0,R_0)\cap\mathbb B(w,h)$、$h=\ell u\le u/2$ |
| 2 | §2 一次块负谱幂（$D_t$ 差分、$t=\ell\lambda^{a/6}$） | 通过 | 两端点各自代入 §1，得 $\|S_\lambda D_t\|\le\sqrt A\lambda^{a/2}/t$ |
| 3 | §3 条件期望、$H_\delta$ 交换、$\delta\downarrow0$ 的无界二次型极限 | 通过 | $E[P H_\delta P]\preceq H_\delta-2\mathsf CH_\delta+\frac54\mathsf C\preceq H_\delta$ |
| 4 | §4 混合谱测度上的 Hölder 与 Bernoulli 递推 | 通过 | $a_n\le d_n^{\beta/(1+\beta)}b_*^{1/(1+\beta)}$ |

候选稿声称的这一步——「把实际二阶矩算子迭代与一次目标的可检验定量控制接通」——确实由 §3 与 §4 同一条谱测度 $\xi_n$ 串起，成立。

---

## 2. 逐点复核

### 2.1 §1 局部球质量（通过）

- 子球半径 $h/2$、中心 $(1-h/(2R_0))w$：到原点距离 $\le(1-h/(2R_0))R_0+h/2=R_0$，到 $w$ 的距离 $\le h/2+h/2=h$，故含于两球之交。质量比 $=((h/2)/R_0)^p=(h/(2R_0))^p$，正确。
- 非空需 $h\le2R_0$：$h=\ell u\le\ell\le R_0\le2R_0$，成立（$R_0<\tfrac12$ 时 $\ell=R_0$，同样成立）。
- 内积下界：$\| \nu(w)-\nu(w')\|\le\|w-w'\|$ 由 $\langle\nu(w),\nu(w')\rangle=e^{-\|w-w'\|^2/2}$ 得 $2-2e^{-\|w-w'\|^2/2}\le\|w-w'\|^2$；再用三角不等式，$|\langle v,\nu(w')\rangle|\ge u-h\ge u/2$（$h=\ell u\le u/2$）。正确。
- 谱侧：$\lambda\ge\langle v,\mathsf Cv\rangle=\mathbb E|\langle v,\nu\rangle|^2$，在子球上 $\ge\frac{u^2}{4}(\frac{\ell u}{2R_0})^p$，反解 $u^{p+2}\le4\lambda(2R_0/\ell)^p$，即 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$，与 $a=\frac2{p+2}$、$A=[4(2R_0/\ell)^p]^a$ 一致。对 $v$ 取上确界即得（$S_\lambda$ 是正交投影，$\sup_{\|v\|=1,v\in\operatorname{ran}S_\lambda}|\langle v,\nu\rangle|^2=\|S_\lambda\nu\|^2$）。
- 谱积分：$t^{-\beta}=1+\beta\int_t^1\lambda^{-\beta-1}d\lambda$ 对 $t\in(0,1]$ 成立，换序后 $\int_0^1\lambda^{-1-\beta}\|S_\lambda\nu\|^2d\lambda\le A\int_0^1\lambda^{a-\beta-1}d\lambda=\frac{A}{a-\beta}$，需 $a>\beta$——由 $\beta=\frac a{4A+2}<a$ 成立。化简 $\frac{\beta A}{a-\beta}=\frac{A}{4A+1}$ 正确（$a-\beta=a\frac{4A+1}{4A+2}$）。
- $\|\mathsf C\|\le1$ 由 $\|\nu\|=1$ 得，故 $\frac54$ 上界与「$\mathsf C\vee\delta I\preceq I$」两条后续用法都合法。

### 2.2 §2 一次块负谱幂（通过）

- $\nu(te)=e^{-t^2/2}\sum_m t^me^{\otimes m}/\sqrt{m!}$，故 $D_t=(\nu(te)-\nu(-te))/(2t)=\sum_{m\ \text{奇}}e^{-t^2/2}t^{m-1}e^{\otimes m}/\sqrt{m!}$。$m=1$ 项为 $e^{-t^2/2}e$，于是
  $\|D_t-g_e\|^2=(1-e^{-t^2/2})^2+e^{-t^2}\sum_{m\ge3\ \text{奇}}t^{2(m-1)}/m!$，且 $\sum_{m\ge3\ \text{奇}}t^{2m}/m!=\sinh(t^2)-t^2$，与文中 $\frac{e^{-t^2}}{t^2}(\sinh t^2-t^2)$ 一致。
- 两项界：$(1-e^{-s})^2\le s^2$（$s=t^2/2$）给 $t^4/4$；$\sinh s-s\le s^3e^s/6$ 给 $t^4/6$。合计 $(1/4+1/6)t^4$，且 $\sqrt{5/12}<1$，故 $\|D_t-g_e\|\le t^2$。
- $\|S_\lambda D_t\|\le\frac{\|S_\lambda\nu(te)\|+\|S_\lambda\nu(-te)\|}{2t}\le\frac{\sqrt A\lambda^{a/2}}{t}$：两端点都在 $\mathbb B(0,R_0)$ 内，因 $t=\ell\lambda^{a/6}\le\ell\le R_0$。**这一步依赖 §1 的 $\sup_w$ 形式，而 §1 恰好是对球内一切 $w$ 证的**，故可直接用。
- 组装：$\|S_\lambda g_e\|\le\sqrt A\lambda^{a/2}/t+t^2=(\sqrt A/\ell+\ell^2)\lambda^{a/3}$，正确（$t=\ell\lambda^{a/6}$，$\lambda^{a/2-a/6}=\lambda^{a/3}$，$t^2=\ell^2\lambda^{a/3}$）。
- 再积一次：$\|\mathsf C^{-\beta/2}g_e\|^2\le1+\beta J/(2a/3-\beta)$，需 $2a/3>\beta$——由 $\beta\le a/2\cdot\frac{1}{1}\cdot$… 直接核：$\beta=\frac a{4A+2}\le\frac a2<\frac{2a}3$。正确。
- 逐行求和：$g_j=W_g^*e_j\in\iota_1(\text{one block})$（REP-HS (R5)），$\sum_j\|g_j\|^2=\|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^*)$（REP-HS (R3)）。**$b_*$ 的系数正是 (R3) 的量**，与候选稿定义一致。

### 2.3 §3 条件期望与无界二次型极限（通过）

- 记号的合法性：$E_n=W_g-W_n$ 时 $W_{n+1}=W_nP+W_g\nu\nu^*$，故 $E_{n+1}=(W_g-W_n)P=E_nP$；与 L3 §6 登记的 $E_t=W_t-W_g$ 差一个整体符号，递推相同、平方范数相同（`checks/check_l1_source.py` 组 (k1)(k2) 已精确核过）。见 §5 遗留 (a)。
- $Q_0=W_g^*W_g$ 与 $E_0=W_g$（零初值）一致；$Q_{n+1}=\mathbb E_w[PQ_nP]$ 只需 $E_n$ 是 $\sigma(w_1..w_n)$-可测、$w_{n+1}$ 独立，成立。
- 展开 $\mathbb E[(I-\nu\nu^*)H_\delta(I-\nu\nu^*)]=H_\delta-2\mathsf CH_\delta+\mathbb E[\langle\nu,H_\delta\nu\rangle\nu\nu^*]$：这里用了 $\mathsf C$ 与 $H_\delta$ 交换（两者同为 $\mathsf C$ 的谱函数）。正确。
- $\langle\nu(w),H_\delta\nu(w)\rangle\le\frac54$：由 $H_\delta\preceq\mathsf C^{-\beta}$（逐谱值 $(\lambda\vee\delta)^{-\beta}\le\lambda^{-\beta}$）与 §1 的 $\sup_w$。点态界是数，故 $\mathbb E[\dots]\preceq\frac54\mathbb E[\nu\nu^*]=\frac54\mathsf C$ 合法。
- $\preceq H_\delta$：需 $\frac54\mathsf C\preceq2\mathsf CH_\delta$，由 $\|\mathsf C\|\le1$、$\delta\le1$ 得 $H_\delta\succeq I$，故 $2\mathsf CH_\delta\succeq2\mathsf C\succeq\frac54\mathsf C$。正确；候选稿写的 $H_\delta\succeq I$ 正是这一步的钥匙。
- 迹的循环：$\operatorname{tr}(H_\delta Q_{n+1})=\operatorname{tr}(\mathbb E[PH_\delta P]Q_n)$ 对非负迹类成立；$Q_n$ 迹类由 $\|E_n\|_{\rm HS}\le\|W_g\|_{\rm HS}$（右乘压缩，L3 §2.5）。
- $\delta\downarrow0$：$H_\delta\uparrow\mathsf C^{-\beta}$ 单调，$\xi_n$ 有限（$\operatorname{tr}Q_n\le\|W_g\|^2$），故单调收敛给出 $\int\lambda^{-\beta}d\xi_n\le b_*$，且**对 $n$ 一致**。$\xi_n(\{0\})=0$ 需要的正是 §1 那句「核空间为零」（$\mathsf C>0$ 严格，L3 推论 DEN-2）。这一步在 §3 里是隐含引用，见 §5 遗留 (c)。

### 2.4 §4 Hölder 与 Bernoulli 递推（通过）

- $a_{n+1}=\mathbb E\operatorname{tr}(PQ_nP)=\operatorname{tr}((I-\mathsf C)Q_n)=a_n-d_n$：用 $P^2=P$、$P=P^*$、$\mathbb EP=I-\mathsf C$。正确。
- 混合测度：$a_n=\int1\,d\xi_n$、$d_n=\int\lambda\,d\xi_n$，$\xi_n$ 有限正。用 $1=\lambda^{\beta/(1+\beta)}(\lambda^{-\beta})^{1/(1+\beta)}$，指数对 $p=1+\beta$、$q=(1+\beta)/\beta$ 满足 $1/p+1/q=1$，得 $a_n\le d_n^{\frac\beta{1+\beta}}b_*^{\frac1{1+\beta}}$。**注意这里对同一 $\xi_n$ 用两次积分，且 $\lambda^{-\beta}$ 只出现在 $b_*$ 一侧**，正是把 §3 的一致界变成递推的地方。正确。
- 反解 $d_n\ge b_*^{-1/\beta}a_n^{1+1/\beta}$，故 $a_{n+1}\le a_n-b_*^{-1/\beta}a_n^{1+1/\beta}$。
- $r_0\le1$：$a_0=\operatorname{tr}W_g^*W_g=\|W_g\|^2\le b_*$（$b_*$ 的系数 $1+\frac{\beta J}{2a/3-\beta}>1$，且 §3 在 $n=0$ 的界即 $\int\lambda^{-\beta}d\xi_0\le b_*$，而 $a_0\le\int\lambda^{-\beta}d\xi_0$ 因 $\lambda\le1$）。成立但需写出，见 §5 遗留 (b)。
- Bernoulli：$r_{n+1}\le r_n(1-r_n^{1/\beta})$ ⇒ $r_{n+1}^{-1/\beta}\ge r_n^{-1/\beta}(1+r_n^{1/\beta}/\beta)=r_n^{-1/\beta}+1/\beta$，其中 $(1-x)^{-1/\beta}\ge1+x/\beta$ 对 $x\in(0,1)$、$\beta>0$ 由凸性成立（$-(1-x)^{-1/\beta}$ 在 $[0,1)$ 上凸）。故 $r_n^{-1/\beta}\ge r_0^{-1/\beta}+n/\beta\ge1+n/\beta$，得 $a_N\le b_*(1+N/\beta)^{-\beta}$。正确。
- $N(\varepsilon)$：由 $b_*(1+N/\beta)^{-\beta}\le\varepsilon^2$ 反解，$[\cdot]_+$ 处理 $\varepsilon^2\ge b_*$ 的 $N=0$，正确。$B=0$ 时 $\operatorname{tr}(BG^{-1}B^*)=0$、$b_*=0$，误差恒零，与开头说明一致。

---

## 3. 常数复算（$d=1$、$\mathbb B(0,1)$、$B=(0,-1)$、$G=I_2$）

$p=2$、$\ell=\frac12$、$a=\frac12$、$A=8$、$4A+1=33$、$\frac{A}{4A+1}=\frac8{33}\approx0.2424<\frac14$、$\beta=\frac{0.5}{34}=\frac1{68}\approx0.01471$、$J=(\sqrt8/0.5+0.25)^2\approx34.891$、$2a/3-\beta\approx0.3186$、$\frac{\beta J}{2a/3-\beta}\approx1.6104$，故 $b_*=2.6104\cdot\operatorname{tr}(BG^{-1}B^*)=2.6104$。

- $N=1$ 上界 $2.6104(1+68)^{-1/68}=2.6104\times0.9396\approx2.453$；精确 $A_1=\frac12+e^{-1}\approx0.8679$（本复核已重跑核验，见下）。**上界偏松约 $2.8$ 倍，方向一致，无矛盾。**
- 全部常数满足内部要求的严格不等式：$\beta<a$、$\beta<2a/3$、$A/(4A+1)<1/4$，无退化情形。

**独立重跑（`7ee1ac5` 版脚本，$\lvert$ python -I 于隔离目录）**：18 个径向矩区间 + 3 组恒等式全部通过，输出
`mean_squared_hs_after_one` $=[0.86787944,0.86787945]$（与 $\frac12+e^{-1}=0.86787944117\ldots$ 吻合）、`after_two` $=[0.71356242,0.71356243]$、`covariance_off_target_squared_norm` $=[0.00082315,0.00082316]$、`one_step^2 - two_step` $=[0.03965229,0.03965230]$。我的 §5(e) 遗留项因此关闭。

**前两步包络对照（本复核补算，exact Decimal）**：

| $N$ | D 包络 $b_*(1+N/\beta)^{-\beta}$ | 精确 $a_N$ | 包络/精确 |
| --- | --- | --- | --- |
| 0 | 2.61035 | 1 | 2.610 |
| 1 | 2.45277 | 0.86788 | **2.826** |
| 2 | 2.42816 | 0.71356 | **3.403** |
| 10 | 2.37156 | — | — |

要点不是「上界无效」（它对一切 $N$ 合法），而是**在前两步几乎不动**：$N\to N+1$ 的包络比值在 $N=10$ 时仍为 $0.9986$，而精确比值 $a_2/a_1=0.8222$。这与 §6 的量级一致——Bernoulli 递推给出的 $r_n^{-1/\beta}$ 每步只加 $1/\beta=68$，在 $r_0\approx1$ 时相对变化是 $1/(68\cdot1)$ 量级。**因此这条界不能用来预测短步行为**；两点矩核验与 D-L4 的递推不矛盾，但两者之间没有任何短步桥梁。总结稿若并列二者，须写明这一点（首个待核项正是「对齐」二字背后的空白）。

---

## 4. 与两点矩核验的关系

`checks/D-RESTART_two_step_exact.md` 只核 $d=1$、连续均匀圆盘、$B=(0,-1)$ 的 $A_1$、$A_2$ 与前两步精确包络，**不**检验 $\beta$ 递推、也不检验 §1–§2 的负谱幂常数。它是同一投影积的短步旁证，不是本速率的核验。候选稿把它写成「可辅助检查」，措辞恰当，不应升级为验证。

---

## 5. 遗留项（记账/可读性，不构成缺口）

1. **(a) 符号约定**：§3 取 $E_n=W_g-W_n$，L3 §6 登记给 D 的是 $E_t=W_t-W_g$。两者递推相同、平方范数相同（`check_l1_source.py` 组 (k1)(k2) 精确核过），不影响任何一步；建议在 §3 首句加一句对照，免得下游按 L3 登记式直接代入时写错号。
2. **(b) $r_0\le1$** 隐式用了 $a_0=\|W_g\|^2\le b_*$。为真，但值得写成一行（$b_*$ 系数 $>1$，且 $\lambda\le1$ ⇒ $a_0\le\int\lambda^{-\beta}d\xi_0$）。
3. **(c) $\xi_n(\{0\})=0$** 依赖 §1 的「核空间为零」，在 §3 的 $\delta\downarrow0$ 处是隐含引用，建议回指 §1。
4. **(d) $t=\ell\lambda^{a/6}\le\ell\le R_0$** 是「两端点都在球中」的全部理由，§2 只有一句「上下两点都在球中」，建议补这个不等式。
5. **(e) 已独立重跑 `check_restart_moments_exact.py`（`7ee1ac5` 版，`python -I -B`、隔离目录）。** 18 个径向矩区间 + 3 组恒等式全部通过；$A_1\in[0.86787944,0.86787945]$（$\frac12+e^{-1}$）、$A_2\in[0.71356242,0.71356243]$、混合测度偏差平方 $\in[0.00082315,0.00082316]$、$A_1^2-A_2\in[0.03965229,0.03965230]$。$A_1^2-A_2=0.0396523044$ 与 §3 表中「前两步包络/精确」的一致由本复核用 Decimal 独立复算过。**此项关闭。**
6. **(f) 专业审稿点（非缺陷，留给后续）**：$\beta=\frac a{4A+2}$ 离 §2 允许的上限 $2a/3$ 差约 22 倍，这是常数与指数的取舍；若后续要提高指数，须同时接受 $J$（含 $\sqrt A$）变大与 $b_*$ 变松。本稿「显式但未优化」的定位与 claims 行一致，不宜在总结稿里写成「好速率」。

---

## 6. 强度限制（结果本身的量级，不是证明缺陷）

$d=1$ 单位圆盘时 $\beta=\frac1{68}$，$N(\varepsilon)$ 对任何实质精度都天文数字：$\varepsilon=0.5$ 时 $(b_*/\varepsilon^2)^{1/\beta}\approx10.44^{68}\approx10^{69}$，故 $N(0.5)\approx\beta\cdot10^{69}\approx2.774\times10^{67}$（均方阈值 $0.5$ 时 $\approx9.398\times10^{46}$）。**$10^{69}$ 是括号内的量，不是 $N(\varepsilon)$。** 故本结论的价值在**结构**：在线性可观测 + 半代数型低谱质量（$\|S_\lambda\nu\|^2\le A\lambda^a$）下，均方 HS 误差确有幂律界与显式 $N(\varepsilon)$；它不提供实用样本量，也不替代 §1 中 $A$ 的优化。总结稿引用时须同时写 $\beta$ 的数值。

---

## 7. 结论

**D-L4-RESTART：通过（SHA `6c944768d4567a24630c099506eaa3cf4c29aec4`，blob `cdb43a25`）。** 四个指定核查点均闭合，首个缺口：无。§5 的 (a)–(d) 是四句可读性补注，建议在并稿时一并写入；(e)(f) 记录强度与证据边界。

建议 `01_claims.csv` 第 18 行：数学状态改为「候选稿已具，非作者复核通过（未并入主线）」；审稿者记 @quartz；「首个待核」改为「并入主线，并在 $d=1$ 圆盘实例上把 $b_*$、$N(\varepsilon)$ 与 `check_restart_moments_exact` 的前两步包络对齐」。
