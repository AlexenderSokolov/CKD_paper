# T1REV · T1-A / T1-B / T1-C / T2 的独立第二审

**日期**：2026-11-25　**角色**：审查者（非作者）　**输入**：T1A/T1B/T1C 全量交付 + T2 全量交付 + 原始 handoff 包 + R03 审计
**产物**：`review_matrix.csv`（46 条逐项裁决）、`checks.py` / `checks.log`（28 项独立复算）、
`citation_spotcheck.md`（7 处文献原文摘录）、`P0_VERDICT.md`、`limitations.md`

---

## 0. 一句话结论

**T1-A 的核心数学成立且没有被削弱**（前向界真的可以改进到 $\sqrt{1-\mu/(2L^2)}$，$S_L\le2L^2$ 对所有
$L\le20000$ 成立；反向候选 $\gamma^2/(2^L-1)^2$ 的 $B_s$ 递推、常数、量词、$L$ 范围全部正确）。
**T1-B 有一个真错误**：引理 L-4 的证明把 $\ker(I-P_1)$ 认成了 $\mathrm{span}\{\nu_1\}$（实为
$\nu_1^\perp$），方向写反；**结论 $\rho<1$ 仍真**，修法正是 Haller–Szwarc 2005 p.124 的经典论证。
**T1-C 的数值与代数全部复现**（$\lambda$ 的 60 位逐位相同），但 T1C-6 的「两种失败可分离」依赖
读出对齐约定，应降为 `conditional`；命题 2.6 的举证句是同义反复，应换成 $r_t\to0$。
**T2 的归属基本成立**，但有一处**不实引文**（把 Sander–Peyré p.8 的一句概括当成逐字引文），
以及一处页码错误（Kwapień–Mycielski 的 $f_k(e_k)=1$ 在 p.75/p.77，不在 p.76）。

**P0：通过。`block_T3 = false`**（无定理级反例、无阻塞；但附 4 条必改项，见 §8 与 `P0_VERDICT.md`）。

---

## 1. 方法与独立性声明

- 我**没有**把任何 T1 的 `proof.md` 当作依据。§3–§5 的每条推导都是我按定义重写的；与原文一致之处
  在需要逐字对照（常数、量词、乘序）时才引用其行号，且一律标注"对照"。
- 基准定义：$u_t$ 单位、$P_t=I-u_tu_t^\top$、$G_{t,L}=\sum_{s=t}^{t+L-1}u_su_s^\top$、
  $\Phi(t,L)=P_{t+L-1}\cdots P_t$、$E_t=E_{t-1}P_t$（行向量右乘）、
  $K(p,q)=e^{p^\top G_\tau q}$、$\phi(p)=\bigoplus_m (Rp)^{\otimes m}/\sqrt{m!}$、
  $W_g=B_QR^{-1}\pi_1$、$V=\overline{\mathrm{span}}\{\phi(p_t)\}$。
- 我另写了 `checks.py`（28 项）：解析可判的用精确有理数/闭式，其余用固定种子随机压测 + 数值最优化。
  浮点只作**反例搜索与一致性检查**，不作全称证明；本报告里凡"已证"都指解析推导。
- 文献：W1/W2/W3/W4 的**公开 PDF** 我逐页读过（`citation_spotcheck.md` 记录原句与页码）；
  未访问 GitHub/Notion；未向公共检索发送任何未公开正文。

---

## 2. 结论总表（按交付分组）

| 组 | accepted | corrected | conditional | not_reviewed | 关键项 |
|---|---|---|---|---|---|
| T1-A（14 条） | 12 | 1 | 1 | 0 | 前向界/反向界/等价/分离全部成立；AR 条件漏 $p_t\ne0$ |
| T1-B（12 条） | 10 | 1 | 1 | 0 | L-4 证明步骤写反；结论真；CE-03/04 为真反例 |
| T1-C（8 条） | 6 | 1 | 1 | 0 | 60 位 $\lambda$ 复现；T1C-6 依赖对齐 |
| T2（12 条） | 8 | 2 | 1 | 1 | 4 项必查文献全部核到；1 处不实引文、1 处页码错 |

"corrected" = 主张的数学内容可接受但**必须改写**（常数、假设、引文或证明步骤）；"conditional" = 结论
在某条本包未钉死的前提下成立；"not_reviewed" = 本轮未核（仅 T2 的一项优先权问题）。

---

## 3. T1-A 复审

### 3.1 前向界（对照 T1-A §2，claim T1A-01）

**我的推导**（不引用其 proof）：固定窗口，令 $z_0=v$、$z_s=P_sz_{s-1}$、$d_s=z_{s-1}^\top u_s$。因
$P_s=I-u_su_s^\top$ 是正交投影，$\|z_s\|^2=\|z_{s-1}\|^2-d_s^2$，望远镜得

$$\delta:=1-\|\Phi v\|^2=\sum_{s=1}^L d_s^2 .$$

又 $v-z_{s-1}=\sum_{r<s}(z_{r-1}-z_r)=\sum_{r<s}d_ru_r$，故 $\|v-z_{s-1}\|\le\sqrt{s-1}\sqrt{\delta}$，于是

$$|v^\top u_s|=|d_s+(v-z_{s-1})^\top u_s|\le\sqrt\delta\,(1+\sqrt{s-1}).$$

因此 $\langle v,Gv\rangle=\sum_s(v^\top u_s)^2\le\delta S_L$，配上 $\langle v,Gv\rangle\ge\mu$ 得
$\delta\ge\mu/S_L$，即 $\|\Phi\|^2\le1-\mu/S_L$（对每个单位 $v$，故是算子范数界）。

**逐字核对**：$a_s:=P_1P_2\cdots P_{s-1}u_s$ 的展开
$u_s=a_s+\sum_{r<s}(u_r^\top u_s)a_r$ 正确（望远镜 $I-P_1\cdots P_{s-1}=\sum_{r<s}P_1\cdots P_{r-1}(I-P_r)$，
且 $I-P_r=u_ru_r^\top$）。乘序 $\Phi=P_{t+L-1}\cdots P_t$ 与 $E_{t+L-1}=E_{t-1}\Phi^\top$ 一致，
$B_k=P_{kL+1}\cdots P_{(k+1)L}$ 满足 $B_k^\top=\Phi(kL+1,L)$，故 $\|B_k\|=\|\Phi\|$。

**压测**：6000 组配置（含近共线与共面退化族），零违反，最大超出 $1.3\times10^{-15}$。

**裁决：accepted。**

### 3.2 改进到 $2L^2$（claim T1A-02）

$S_L=\sum_{k=0}^{L-1}(1+\sqrt k)^2=L+2\sum_{k=1}^{L-1}\sqrt k+\frac{L(L-1)}2
\le L+\frac43L^{3/2}+\frac{L(L-1)}2$，除以 $L$ 后需 $\frac43\sqrt L+\frac12\le\frac32L$；
$h(L)=\frac32L-\frac43\sqrt L-\frac12$ 满足 $h(2)>0$、$h'(L)>0$（$L\ge1$），$L=1$ 单独成立。
**$S_L\le2L^2$ 对 $L=1..20000$ 全部成立**（精确求和）。

改进是真的：$q\le\sqrt{1-\mu/S_L}\le\sqrt{1-\mu/(2L^2)}<\sqrt{1-\mu/(4L^2)}$。
同时 $S_L=\frac{L^2}2+\frac43L^{3/2}+O(L)$，故同一论证的常数下限约为 $1/2$——
"$4L^2$ 正确但非最优（差因子 2）"的表述**准确**。**裁决：accepted。**

### 3.3 反向候选（对照 T1-A §3，claim T1A-04）

**我的推导**：设 $\|\Phi\|_2\le1-\gamma$。对单位 $v$ 令 $\varepsilon=v^\top Gv=\sum_s(v^\top u_s)^2$、
$b_s:=v^\top a_s$。

1. $|v^\top u_s|\le\sqrt\varepsilon$。
2. $v-\Phi v=\sum_s d_su_s$ 且 $d_s=v^\top a_s=b_s$（因为 $z_{s-1}=P_{s-1}\cdots P_1v$，转置后
   $d_s=v^\top P_1\cdots P_{s-1}u_s$）。故 $\|v-\Phi v\|\le\sum_s|b_s|$。
3. 由 3.1 的展开式左乘 $v^\top$：$v^\top u_s=b_s+\sum_{r<s}(u_r^\top u_s)b_r$，故
   $|b_s|\le\sqrt\varepsilon+\sum_{r<s}|b_r|$。
4. 归纳：$B_s:=\sum_{r\le s}|b_r|\le2B_{s-1}+\sqrt\varepsilon$、$B_1\le\sqrt\varepsilon$
   $\Rightarrow B_L\le(2^L-1)\sqrt\varepsilon$。（$s=1,2,3$ 分别给 $1,3,7$ 倍，与 $2^s-1$ 相符。）
5. $1-\|\Phi v\|\le\|v-\Phi v\|\le B_L$，而 $1-\|\Phi v\|\ge1-\|\Phi\|_2\ge\gamma$。
   于是 $\varepsilon\ge\gamma^2/(2^L-1)^2$，对每个单位 $v$，故 $G\succeq\frac{\gamma^2}{(2^L-1)^2}I$。

**四个量逐项核对**：
- **常数**：$2^L-1$ 来自 $B_s\le2B_{s-1}+\sqrt\varepsilon$ 的解，无误；这里唯一的放大是
  $|u_r^\top u_s|\le1$，没有隐含假设。
- **量词**：对每个单位 $v$ 成立 $\Rightarrow$ 算子下界；同一个 $L$；$\mu$ 不依赖 $t$。
- **$L$ 范围**：$L=1$ 时 $\|\Phi\|=\|P_t\|=1$（$m\ge2$），假设不可满足，结论空真；
  $L\ge m$ 时 $\gamma^2/(2^L-1)^2\le1\le L/m=\mathrm{tr}G/m$，与 $\lambda_{\min}\le\mathrm{tr}G/m$ 相容。
- **是否可改进**：可以且是指数级（见 3.6），这不影响 T3 的真值。

**压测**：6000 组配置零违反；最小比值 $\mu/\text{所需}=9.01$，说明常数**极松**（这与 T1-A 自己的
"只能作定性等价"判断一致）。**裁决：accepted。**

### 3.4 PE-3 / PE-5 / PE-2 的充分必要关系（claims T1A-06…09）

- **PE-3 $\Leftrightarrow$ PE-5（同一 $L$）**：正向取 $\gamma=1-q>0$；反向由 3.3 得
  $\mu=\gamma^2/(2^L-1)^2$。两向都**不需要**额外紧性。无反例。
  注意结论必须写成"固定 $L$、存在正常数"的定性等价——常数不对称（$\gamma\gtrsim\mu/L^2$ vs
  $\mu\asymp\gamma^2/4^L$），T1-A 对此的表述正确。
- **PE-3 $\Rightarrow$ PE-2**：把前缀切成对齐块 $\{jL+1,\dots,(j+1)L\}$；PE-3 对**一切** $t$ 成立
  （含对齐起点），故每块 $\succeq\mu I$，余项 PSD，得 $\liminf\ge\mu/L$。正确。
- **PE-2 $\nRightarrow$ PE-3（X1）**：我复算了 $N_k=4^k$ 的慢转构造。整周期 Gram $=\frac N2I$
  （单位根 $\sum_j\omega^{2j}=0$）确认；任意固定 $L$ 存在落在弧宽 $2\pi(L-1)/N_k$ 内的窗口，
  取 $v=e^\perp$ 得 $v^\top Gv\le L\sin^2(\frac{\pi(L-1)}{N_k})\to0$。数值：$L=2,3,4$ 的
  $\min_t\lambda_{\min}(G_{t,L})$ 分别为 $1.2\times10^{-6},4.7\times10^{-6},1.2\times10^{-5}$。
  PE-2 端：$\min_T\lambda_{\min}(S_T/T)=0.5>0$（文中只主张 $\ge1/8$，是保守下界）。
- **PE-3/PE-5 非恢复之必要（X2）**：块内 $P^2=P$，块乘子 $P_{e_1}P_{u_k}$ 在 2D 是
  $|e_1^\top u_k|=(k-1)/k$ 倍的秩一，故 $\|E\|\le\|E_0\|\prod_{k\le K}\frac{k-1}k=\|E_0\|/K$。
  数值 $\prod_{k=2}^{60}\|M_k\|=0.0166667=1/60$ 精确。

**裁决：四条全部 accepted。** 需要强调的是：**三者均非恢复的必要条件**这一句是对的，但它与
"预测残差 $r_t\to0$"并不冲突——恢复的障碍是"$W_g$ 有一部分能量沿 $V^\perp$ 从未被激励"，
不是"残差不为零"。

### 3.5 P4 / P5（claims T1A-05, T1A-10）

- **P4**：$L<m$ 时 $\dim\bigcap_{s}u_s^\perp\ge m-L\ge1$，该子空间上 $\Phi=I$、$G=0$，
  故 $\|\Phi\|=1$、$\lambda_{\min}(G)=0$，两个 PE 条件都不可能。1600 组配置验证。
- **P5**：$U=AT$、$G=ATT^\top A^\top$、$I-\Phi^\top\Phi=AA^\top$ 都是同一展开式的矩阵写法；
  同余保序给出 $G\succeq\lambda_{\min}(TT^\top)H$，$H$ 的最小特征值 $=1-\|\Phi\|^2$。
  250 组配置最大偏差 $1.3\times10^{-15}$。

**裁决：accepted。**

### 3.6 P6（claim T1A-11，`conditional`）

引理 T（$\|T^{-1}\|_2\le2$）在本包中**未证**，标 `conditional` 是诚实的。我做了独立数值复核：

- 2D 的 $\sup\|T^{-1}\|_2$ 出现在**全平行**配置，值恰为 $2\cos\frac{\pi}{2L+1}$
  （$L=2..6$：$1.6180,1.8019,1.8794,1.9190,1.9419$），$L\to\infty$ 趋于 2；
- $m=3,4$ 的随机+局部优化极值不超过 2（且同样落在 2D 子空间的全平行配置）。

所以**我没有找到反例**，但也没有证明。附带观察：极值配置是全平行，而那里 $G$ 秩一
（$\lambda_{\min}(G)=0$），故 P6 若要成为定理，需要一个"非退化"版本才有实际意义。
**裁决：conditional（与其自评一致，可保留在签字清单之外）。**

### 3.7 二阶 AR 的附加条件（claims T1A-12, T1A-13）

(a) 无噪精确可实现、(c) 线性特征类、(d) 真实轨道满足 PE-3 —— 三条都必要且机制清楚；
三者加上 (b) 之后，$E_t=E_{t-1}P_t$ 与 T1 直接给出 $W_t\to W_*$，**充分性成立**。

**(b) 漏了一个假设**：$\kappa_t=\|p_t\|^2$ 作分母，必须 $p_t\ne0$。极限情形 $x_0=x_1=0$
（或任何使 $p_t=0$ 的轨道）会让更新式除零。这不是文字瑕疵：AR(2) 的零解轨道是真实轨道。
(b) 应写成"$\kappa_t=\|p_t\|^2>0$ 且步长 $=1$"。

X3 反例（$a=3/2,b=-1/2,x_0=x_1=1$）我完全复现：$x_t\equiv1$、$r_1=1$ 后 $W_1=(1/2,1/2)$、
$r_t=0\ (t\ge2)$、$E\equiv(-1,1)$、$\|E\|=\sqrt2$、$G$ 秩一。**这是"预测一致但算子不恢复"的
最干净的例子**（无读出对齐问题）。**裁决：条件充分性 accepted，但 (b) 需 corrected。**

---

## 4. T1-B 复审

### 4.1 核心问题：$\Delta=\|W_g(I-P_V)\|_{HS}^2$ 是否被写成无条件恒等式？

**没有。** 本包的写法是正确的条件形式：

- T1B-3 在假设 (P)（从头周期、$P$ 最小）下给 $\Delta=\|W_g(I-P_V)\|^2$，并显式标注"轨道从头周期"；
- T1B-4 把判据放在"$Q_N\to P_{V^\perp}$"下，并**自己**给出两个反例说明不能去掉；
- T1B-8 直接写"两者相等**当且仅当** $W_gQ_N\to W_gP_{V^\perp}$"。

我把这三个层次都复算了一遍：

1. **周期情形**：3-周期 Fock 轨道上，模拟得 $\Delta=0.5242760365$，
   而 $\|W_g(I-P_V)\|^2=0.5242760365$——一致到 $10^{-10}$（`checks.py` B4）。
2. **CE-03（本文核、非周期）**：$p_t=(1,2^{-t})$、$G=I$、$W_g=e_1$ 泛函。我用截断 Fock 基
   （度 $\le14$）独立算出 $\Delta=0.7071718039$，与文中 0.7071718 一致；而
   $\|W_g(I-P_V)\|^2=1-1/e=0.6321205588$。**恒等式确实失效，CE-03 是真反例。**
   （解析侧我复核了它的关键构造：$p_\infty=(1,0)$、$\nu_\infty=\phi(p_\infty)/\sqrt e\in V$、
   $w=e_1-\phi(p_\infty)/e\perp\phi(p_t)$、$\|w\|^2=1-1/e$。）
3. **CE-04（有限维）**：$\delta_t=2^{-(t+1)}$ 平方可和，乘积秩一，$\Delta=\prod\cos^2\delta_t=0.9193954$，
   而 $V=\mathbb R^2$ 使 $\|W_g(I-P_V)\|=0$。**针对"无条件判据"确是真反例。**
   需注意：它针对的是**抽象 Hilbert 空间**中的陈述（$H=\mathbb R^2$ 不是本文核）；本文核内的反例是 CE-03。
   这一点本包写对了（CE-04 标"有限维"）。

**$Q_N\to P_{V^\perp}$ 这个前提是否必须？** 是。命题 6.1 把它精确化为
"$\Delta=\|W_g(I-P_V)\|^2\iff Q_N^*w_k\to P_{V^\perp}w_k$（$k=1..d$，$M$ 的谱向量）"，
我用 CE-03 验证了反向（$Q_N^*$ 在 $w\in V^\perp$ 上不收敛）。这是本包相对旧稿的实质增量之一。

**但这条"当且仅当"的必要方向缺一步（claim T1B-12，`conditional`）**：命题只比较了两侧的**范数**和
$\sum_k\sigma_k\|Q_N^*w_k\|^2$ 与 $\sum_k\sigma_k\|P_{V^\perp}w_k\|^2$。而"各项范数收敛且极限范数相等"
并不能推出 $Q_N^*w_k$ 的**向量**收敛——还需要弱收敛 $Q_N^*w_k\rightharpoonup P_{V^\perp}w_k$；
有了它，"弱收敛 + 范数收敛 $\Rightarrow$ 强收敛"就能补齐。本包没有给这个弱收敛论证。
我没有构造出反例（2D 中 $V$ 的秩约束似乎阻止了符号翻转），因此判 `conditional` 而非 `refuted`：
**充分方向可直接使用，必要方向需补一行弱收敛论证**。

**裁决：accepted（条件形式正确，反例真实）。**

### 4.2 维数/秩与非单射（claim T1B-02）

$B_Q=[\tau(Q-I_d)\ \ Q]$，后 $d$ 列为 $Q\in O(d)$ 可逆，故 $\mathrm{rank}=d$、$\dim\ker=d$；
$W_g|_{H_1}: \mathbb R^{2d}\to\mathbb R^d$ 当且仅当 $d=0$ 才单射，故必有 $d$ 维核；
$\mathrm{ran}(W_g^*)=R^{-1}B_Q^\top\mathbb R^d\subseteq H_1$，维数 $d$。
"$B_Q$ 行满秩 $\Rightarrow\tilde B^\top\tilde B\succ0$"确实是错的（$2d\times2d$、秩 $d$）。
**裁决：accepted。** 附带：本包对 R02 `proof.md:502` 原句的指控我无法核验（原稿该处不在我可读范围内），
仅记录其**数学内容**正确。

### 4.3 ★ 真错误：引理 L-4 的证明步骤

T1-B 证明 L-4（一个周期是严格压缩）时写：

> "由 $\|z_1\|=\|P_1z_0\|=\|z_0\|$ 得 $z_0\in\ker(I-P_1)=\operatorname{span}\{\nu_1\}$。但 $v$ 是单位向量，
> 故 $v=\pm\nu_1$，于是 $z_1=P_1v=0$，与 $\|z_1\|=1$ 矛盾。"

**这一步有两处错**：

1. $\ker(I-P_1)=\ker(\nu_1\nu_1^*)=\nu_1^\perp$，**不是** $\mathrm{span}\{\nu_1\}$
   （后者是 $\ker P_1$）。
2. 等号情形 $\|P_1z_0\|=\|z_0\|$ 的**正确**含义是 $z_0\perp\nu_1$（等价于 $z_0\in\ker(I-P_1)$），
   不是 $z_0\parallel\nu_1$。取 $\nu_1=e_1,z_0=e_2$ 即是最小反例（`checks.py` B1：
   $\|P_1z_0\|=\|z_0\|=1$、$z_0\in\ker(I-P_1)$，但 $z_0\not\parallel\nu_1$）。

**结论仍然真，而且修法只有一个方向**：等号迫使 $z_0=z_1=\cdots$，从而 $z_0\perp\nu_k$ 对一切 $k$，
即 $z_0\in V^\perp$；又 $z_0\in V$，故 $z_0=0$，与 $\|z_0\|=1$ 矛盾。

这与 **Haller–Szwarc 2005 p.124** 的经典论证逐字同构："Then $\|P_0x\|\ge\|Ax\|=\|x\|$, hence
$P_0x=x$. Similarly … which implies that $x\perp e_0,e_1,\dots,e_{N-1}$."（见
`citation_spotcheck.md`: W3-p124）。所以修法不但可行，而且**应当直接引这条经典结果**。

**与此相关的一个正面观察**：T1-B 的**陈述**里写的是"等号会逼出 $0\ne v\perp V$"——这是对的；
错的是证明正文的那一步。也就是说结论与证明不一致，属于"证明需要修"而非"结论错"。

**裁决：corrected（结论真、证明有错、一行可修）。**

### 4.4 $V\cap H_1=\{0\}$ 的判据是否覆盖伴随族全部轨道（claims T1B-07, T1B-08）

- **有限相异点（T1B-6）**：核心是 L-5（有限指数和不能等于仿射函数）。证明正确：
  二阶导消掉仿射项、$\{e^{\lambda_is}\}$ 线性无关（Vandermonde）、零指数项的系数由常数项定出
  且不会被消掉。取 $a_i=Gp^{(i)}$、$b=Rv_1$、$d=0$ 即得 $V\cap H_1=\{0\}$。零点分支处理正确。
- **二次曲面判据（T1B-7）**：取 $f(p)=q(p)\langle b,p\rangle$（次数 $\le3$，故 $f\in\mathcal H$），
  $f$ 在轨道上为零 $\Rightarrow f\in V^\perp$；而 $\langle\ell_b,f\rangle=\nabla f(0)^\top b=q(0)\|b\|^2\ne0$，
  故 $\ell_b\notin V$。这一步对**任意** $\deg q\le2$、$q(0)\ne0$ 都成立，与轨道是否周期无关。
- **覆盖性**：需要 $p_t^\top Gp_t\equiv\text{const}$，即 $C^\top G_\tau C=G_\tau$。我按 $2\times2$ 分块
  独立算了一遍：块 $(2,2)=A_2^\top A_2=I$、块 $(1,2)=A_1^\top A_2+\tau A_2=\tau I$、
  块 $(1,1)=A_1^\top A_1+\tau(A_1+A_1^\top)+I=I$，正解得 $A_2\in O(d)$、$A_1=\tau(A_2-I_d)$，
  且反向代入亦成立。故 $q(p)=p^\top G_\tau p-c$ 合法，**全部伴随轨道（周期或稠密）都被覆盖**。
  $p_1=0$ 分支：$V=\mathrm{span}\{1\}$，$V\cap H_1=\{0\}$ 平凡成立。
- **边界**：$\Delta>0$ 还需要 $Q_N\to P_{V^\perp}$（周期成立；稠密仅有数值/论证草案），
  本包明确标了这一点。**裁决：accepted。**

### 4.5 T1B-5 的定量缺口

$\Delta=\mathrm{tr}(M(I-C_V))$、$0\preceq C_V\preceq I$、$c^2=\lambda_{\max}(C_V)=\|P_V|_{H_1}\|^2$，
故 $\Delta\ge(1-c^2)\mathrm{tr}M=(1-c^2)\|W_g\|^2$；$c<1\iff V\cap H_1=\{0\}$。
3-周期实例：$\Delta=0.524276\ge0.524233$（接近取等）。**裁决：accepted。**

### 4.6 T1B-9（预测一致 vs 算子恢复）

结构上正确：$r_t$ 只约束 $E_{t-1}$ 在一个方向上的分量。CE-03 是本文核内的例子。
**裁决：accepted**（其"经典对应"的三条文献本轮我**核到了**，见 §6；T1-B 自标"未核验"是过度保守，
可以在下一轮升级为已核验，但引文要按 §6.4 修）。

---

## 5. T1-C 复审

### 5.1 轨迹与 $\lambda$（claims T1C-01, T1C-02）

$x_t=\frac{47}{40}-\frac78 5^{-t}$ 满足 $x_0=3/10,x_1=1$ 与 $x_{t+1}=\frac65x_t-\frac15x_{t-1}$
（递推唯一确定解）。$\kappa_1=109/100$、$\kappa_t<2c^2=2209/800$、$\det[p_1p_2]=329/500$ 均验算。

**$\lambda$ 的夹逼是否严格且无循环？** 是。链条是：
$B_t$ 严格增（引理 3.3 给 $|A_t|\ge k_ts_tB_1$，逐项比较得
$B_t-B_1\ge s_ts_{t-1}B_1(k_1^2-\rho)>0$）$\Rightarrow B_t\uparrow\lambda'$；
$|A_t|\le s_t\|E_{t-1}\|\le\frac{7\sqrt{37}}{65}5^{-(t-1)}$ $\Rightarrow A_t\to0$；
$\|E_t\|=\sqrt{A_t^2+B_t^2}\to\lambda'$，故 $\lambda=\lambda'$ 且 $B_t\le\lambda\le\|E_t\|$。
误差界 $\|E_t\|-B_t=A_t^2/(\|E_t\|+B_t)\le A_t^2/(2B_1)\le11.4\cdot25^{-t}$。
**无循环**：乘积公式（命题 7.1）只用 $E_t=e_t\zeta_t^\top$ 与 2D 几何，不引用 $\lambda$；
引理 4.2 只在最后取极限时用它。我逐条读了依赖关系，没有发现"用 $\lambda$ 证 $\lambda$"。

**独立复算**：我用 `Fraction` 精确跑 $A_t,B_t$ 到 $t=80$，得

- $B_{60}=0.487148824464937867947365430250639933026564563348807452857404$
- $\|E_{60}\|=$ 同值（前 60 位相同），宽度 $7.18\times10^{-85}\le11.4\cdot25^{-60}=1.52\times10^{-83}$。

与文中 60 位**逐位相同**。$A_t<0$、$B_t$ 严格增、$\|E_t\|$ 严格减（$t\le80$）全部成立。
**裁决：accepted。**

### 5.2 $364/(545\sqrt2)$ 的两种锐性（claims T1C-03, T1C-04）

精确复算：$k_1^2=169/218$、$k_1s_1=91/218$、$s_1^2=49/218$，
$A_1=-\frac{196}{545\sqrt2}$、$B_1=\frac{364}{545\sqrt2}=0.472269483214501466$、
$\|E_1\|=\frac{28\sqrt{109}}{545}=0.536382719723844780$。

- 对 $|E_tw|$：$B_t$ 严格增且 $B_1$ 取到 $\Rightarrow$ **锐（可取到）下界**；
- 对 $\|E_t\|$：$\|E_t\|>B_t$（$A_t\ne0$）且 $\|E_t\|\downarrow\lambda$，
  $\lambda/c_0=1.03150604005>1$ $\Rightarrow$ **成立但不锐**，锐常数是 $\lambda$ 且 $\inf$ 不取到。

**两种归一化的区分是对的**：$B_t^{(w)}=\sqrt2B_t$，混用链条的第二步
（$B_1/\sqrt2=182/545=0.3339<0.4723$）确为假。**唯一可改进的是记号**：文中把"单位基"标为
$B^{(u)}$、把"未归一化"标为 $B^{(w)}$，而 $w$ 恰好是**单位**向量的名字——这个上下标与向量名的
对应是反的，正是当初产生双 $\sqrt2$ 的那类混淆源。建议改为 $B_t$ 与 $\tilde B_t$。
**裁决：accepted（记号建议见 §8）。**

### 5.3 维度与极限（claim T1C-05）

$E_t,W_t,W_*\in\mathbb R^{1\times2}$；$d_{\text{out}}=1$ 时谱范数 $=$ 行欧氏范数 $=$ Frobenius；
$E_\infty=\lambda w^\top=(\lambda/\sqrt2,-\lambda/\sqrt2)$，$\lambda/\sqrt2=0.3444662\ldots$。
$\lambda ww^\top$ 是 $2\times2$，作用也不同（$(\lambda ww^\top)w=\lambda w$ vs $\lambda w^\top w=\lambda$）——
**维度批评成立**。**裁决：accepted。**

### 5.4 固定深度组合公式（claim T1C-06）

$L$ 为全 1 下三角时 $v^\star=(0,a,\dots,a)$，$v^{(\ell)}-v^\star=(I-L)^\ell(-v^\star)=(-N)^\ell(-v^\star)$；
$(N^\ell)_{ij}=\binom{i-j-1}{\ell-1}$（曲棍球棒），代回得
$[v^{(\ell)}-v^\star]_t=(-1)^{\ell+1}a\binom{t-2}{\ell}$。

我用 `Fraction` 对 $T\le12$、$1\le\ell\le T+1$、$a\in\{1,3/7\}$ 精确验证，**最大误差为 0**。
量词要点全部正确：$\ell=T-1$ 时为零（该族提前一层终止）；$\forall\ell$ 取 $T=\ell+2$ 得 $|\text{偏差}|=a$；
只否定精确固定点终止。适用族（常值轨道+$\eta=1$+$v^0=0$+$L\equiv1$）与本包给出的族内反例一致。
**裁决：accepted。**

### 5.5 ★ T1C-6：两种失败是否可分离（claims T1C-07, T1C-08）

**(i) 代数部分成立**：$T=6,\ell=4$ 的偏差确实是 $(0,0,0,0,0,-a)$，故 (D1) 失败；(D2)（前 5 位一致）成立。

**(ii) 但"预测一致/预测失败"的解释依赖读出对齐**。若位置 $t$ 对应目标 $\hat y_{t-1}$（读法 B），
同一个 $-a$ 落在**已观测**目标上，分离消失。T1-C 自己在 `limitations.md` §1.6/§3 承认：
"命题 9.1 的分离**依赖对齐约定**……若采用位置 $t\leftrightarrow\hat y_{t-1}$，分离消失"。
**那么 T1C-6 的 `proved_independent`（区分）与它自己的 limitations 矛盾**，应降为 `conditional`。
常值轨道无法区分两种读法（所有 $\hat y=a$），所以要救这个 claim 必须给**非常值轨道**上的分离例，
本包没有。**裁决：conditional（并需 signoff）。**

**(iii) 命题 2.6 的举证句是同义反复**：源归一化 CKD 的更新本身保证 $W_tp_t=y_t$（由构造），
对**任何**轨道都真，因此它不能用来"证明预测一致"。可用的实质性陈述是**更新前**残差
$r_t=y_t-W_{t-1}p_t\to0$——这一条确实成立，我精确验证：
$\sum_{t\le80}r_t^2/\kappa_t=1.2426860228=\|E_0\|^2-\lambda^2$（$37/25-\lambda^2$，逐位相同），
且 $t\ge41$ 时 $\max|r_t|=1.1\times10^{-28}$。**裁决：corrected（改写为 $r_t\to0$）。**

---

## 6. T2 复审：C1/C2/C3/BND 归属与文献抽查

### 6.1 抽查结果总览

| 待查项 | 位置 | 结果 |
|---|---|---|
| Sander–Peyré 2025 Thm 1（末句 $n\ge t$） | p.5 | **准确** |
| Sander–Peyré 2025 Prop 5（一层两头） | p.9 | **准确** |
| Sander–Peyré 2025 Assumption 2 + 自核恒定 | p.4 | **准确** |
| Sander–Peyré 2025 Prop 2（$\eta^\star=1/k(x_1,x_1)$，$n\ge t$） | p.7 | **准确** |
| Sander–Peyré 2025 Prop 4 后的"没有保证"句 | p.8 | **T2 引文不实**（见 6.4） |
| Sander et al. 2024 Assumption 1（交换正交族） | p.4 | **准确**（Kit 存储副本逐字核对） |
| Haller–Szwarc 2005 式 (1)、能量恒等式、Thm 1 | p.123 / p.124 / p.126 | **准确** |
| Kwapień–Mycielski 2001 式 (1.0)、能量恒等式 | p.77 | **准确** |
| Kwapień–Mycielski 2001 $f_k(e_k)=1$ | 记为 p.76 | **页码错**（实为 p.75、p.77） |

### 6.2 C1 = `direct_corollary`：成立

P1 p.4 明写 "because $\|x_t\|=1$, one has $k(x_t,x_t)=k(x_1,x_1)$ for all $t$"，
而 Assumption 2 的两个实例是 $f(x)=Wx,\ W\in O(d)$ 与 $f(x)=\Omega x,\ \Omega\in O(d)$
——**自核恒定是该假设的推论**，P1 的框架确实不覆盖 $\kappa_t$ 变化。
P1 Prop 2（p.7）已给 $\eta^\star=1/k(x_1,x_1)$ 与 $\eta=1/k(x_1,x_1)$ 时 $n\ge t$ 的精确一步。
故"源归一化 = 恢复单位回归量假设"属定义层面的恢复，"$h_t=\kappa_tc_ty_t$"是原稿 `lem:target` 的一行代数。
**标签成立**（措辞上"自核恒定是假设"应改为"是 Assumption 2 的推论"，但这不影响 label）。

### 6.3 C2 = `direct_corollary`、C3 = `known`、BND = `direct_corollary`

- **C2**：实现层（一层两头、每层一步、$n\ge t$、显式权重）确属 P1 Thm 1 p.5 / Prop 5 p.9 / A.8；
  几何层 $C^\top G_\tau C=G_\tau\iff A_2\in O(d),A_1=\tau(A_2-I_d)$ 是 $2\times2$ 分块计算
  （我正反两向都做了）；"权重与 $Q$ 无关"是因为 $G_\tau$ 定义里没有 $Q$——同义反复，T2 自己也这么写。
  **标签成立。**
- **C3**：$E_t=E_{t-1}P_t$ 就是 H–S 式 (1) p.123 取 $x=W_g$；"有效 $\iff$ 线性稠密 + $U$ 部分等距"是
  Thm 1 p.126；预算恒等式是 K–M p.77 的能量恒等式。**标签成立**（`known` 而非 `direct_corollary`
  是保守的，合理）。
- **BND**：P1 Thm 1 末句给了正面形式；否定式是其逆否 + 严格下三角幂零。**标签成立。**

### 6.4 ★ 不实引文（claim T2-04）

T2 在 §2.3① 与 §3(d) 以引号引 P1 p.8 写道：
`'this does not necessarily imply the strong convergence of W_t−W ... to 0'`。

**这句在 W1（arXiv:2410.03011v2）全文中不存在。** p.8 的原句是：

> "Note that without further assumptions, there is no guarantee that $(W_t-W)\varphi(x)$ converges to $0$
> for arbitrary $x$."

它讲的是**对任意 $x$ 的逐点收敛无保证**，不是"预测收敛不蕴含算子强收敛"。可支持较弱归属的原文在 p.7：
"we will actually prove a **stronger** result, showing that … $W_t\to W$"——这**间接**支持定性分离
（把 $W_t\to W$ 说成比预测收敛更强），但不是 T2 引的那句。

**影响**：`C3 = known` 的标签**不受影响**（由 W3 Thm 1 支撑，我逐字核过）；受影响的是
**归属句本身**。必须删除引号、改写为"P1 p.8 只声明对任意 $x$ 无逐点收敛保证；p.7 把 $W_t\to W$ 称为
更强的结果"。

### 6.5 页码错误（claim T2-08）

Kwapień–Mycielski 的 $f_k(e_k)=1$ 出现在 **p.75**（引言）并在 **p.77**（§1 开头）重述；
p.76 讨论的是 Hilbert 情形 $e_k=f_k$ 与随机化动机，没有该式。式 (1.0) 与能量恒等式在 p.77 正确。
改 p.76 → p.75/p.77 即可。

### 6.6 "收紧为 1+1"是否越界（claim T2-06）

包装建议（四项无一为独立新定理、C1 与 C2 是同一机制两半、C3 应作边界）我认同。
但"**独立贡献 1 条**"与其自己的标签体系冲突：C1 被标 `direct_corollary`，其独立价值只在于
**问题**（P1 的假设删掉了 $\kappa$ 变化，而 lifting 恰好制造它），不构成定理。要成为贡献必须先有
§4 的一般失配定理。建议措辞："**当前独立贡献 0 条；1 条候选（§4 若成立）**"。
**裁决：conditional。**

### 6.7 T2 未回答的一项（claim T2-11）

"PE-5 $\Leftrightarrow$ PE-3 是否属一般投影积理论的直接结果"——T2 标 `unverified` 是谨慎且正确的。
本审的补充：**数学上等价为真**（§3.4），所以 T3/正文可以放心用它；**优先权问题仍未决**
（我没有系统检索投影积文献，检索预算用于任务指定的 4 项）。

---

## 7. 横切检查：常数、量词、维数、乘序、投影极限交换

| 检查面 | 结论 |
|---|---|
| **常数** | $S_L\le2L^2$ ✓；$2^L-1$ 递推 ✓；$\gamma\ge\mu/(8L^2)$ 与自己的 $S_L\le2L^2$ 不一致（应为 $4L^2$）✗（已列 corrected）；$\lambda$、$364/(545\sqrt2)$、$\|E_1\|$ 逐位正确 ✓ |
| **量词** | PE-3/PE-5 都是"$\exists L\exists\mu/\gamma\ \forall t$"，T1/T3 中对每个单位 $v$、同一 $L$、$\mu$ 不依赖 $t$ ✓；T1C-5 是"对固定 $T$、每个 $\ell$"✓；被明确指出不得读成"$\forall T$ 同时"✓ |
| **维数** | $E_t\in\mathbb R^{1\times2}$ ✓；$W_g:\mathcal H\to\mathbb R^d$ 与 $W_g|_{H_1}:\mathbb R^{2d}\to\mathbb R^d$ 的区分 ✓；$\lambda ww^\top$ 的维度批评 ✓；$B_Q^\top B_Q$ 必奇异 ✓ |
| **矩阵乘序** | $\Phi=P_{t+L-1}\cdots P_t$ 最左为最大下标 ✓；$E_{t+L-1}=E_{t-1}\Phi^\top$ ✓（写成 $E_{t-1}\Phi$ 作为恒等式为假，T1-A 已用精确反例指出）；$B_k^\top=\Phi(kL+1,L)$ ✓；$Q_N=R_0^kQ_r$ ✓ |
| **投影极限交换** | $\|W_N-W_gP_V\|_{HS}\le\|W_g\|_{HS}\|Q_N-P_{V^\perp}\|$ ✓（HS 是理想）；$\Delta=\lim\|W_g-W_N\|^2$ 存在性由单调有界 ✓；$\mathrm{tr}$ 循环在有限秩下合法 ✓；$W_gP_{V^\perp}=0\iff V^\perp\subseteq\ker W_g$ 用了 $\overline{\mathrm{ran}W_g^*}=(\ker W_g)^\perp$ ✓ |

---

## 8. 必须修正项（按严重度）

| 编号 | 位置 | 问题 | 修法 | 阻塞 T3？ |
|---|---|---|---|---|
| **C-01** | T1-B 证明 L-4 | $\ker(I-P_1)=\mathrm{span}\{\nu_1\}$ 写反（实为 $\nu_1^\perp$），据此推 $z_1=0$ 无效 | 改为"等号 $\Rightarrow z_0\perp\nu_k\ \forall k\Rightarrow z_0\in V^\perp\cap V=\{0\}$"，并引 H–S 2005 p.124 | 否（结论真，一行可修） |
| **C-02** | T2 §2.3①、§3(d)、CSV W1-C3 | 把 P1 p.8 的一句概括当作逐字引文（原文无此句） | 删除引号；改用 p.8 的实际句子 + p.7 "stronger result" | 否（标签由 W3 支撑） |
| **C-03** | T1-C T1C-6 | `proved_independent` 与其 limitations §1.6（依赖对齐）矛盾 | 降为 `conditional`，并把 signoff Q2 提为前置条件 | 否（另有对齐无关的 Prop 2.6 路线） |
| **C-04** | T1-C 命题 2.6 | 以"更新后 $W_tp_t=y_t$"举证，是同义反复 | 换成"更新前 $r_t\to0$，且 $\sum r_t^2/\kappa_t=\|E_0\|^2-\lambda^2$" | 否 |
| S-01 | T1-A 推论 2.1 | $\gamma\ge\mu/(8L^2)$ 应为 $\mu/(4L^2)$ | 统一常数 | 否 |
| S-02 | T1-A §7 (b) | 漏 $p_t\ne0$ | 补"$\kappa_t=\|p_t\|^2>0$" | 否 |
| S-03 | T2 W4 行 | $f_k(e_k)=1$ 页码 p.76 → p.75/p.77 | 改页码 | 否 |
| S-04 | T1-C §1/§3 | 上标 $B^{(u)}$/$B^{(w)}$ 与向量名 $u,w$ 反向对应 | 改 $B_t$ / $\tilde B_t$ | 否 |
| S-05 | T1-C §0 | 原稿确有 1 张图（我核过：唯一 `\begin{figure}`，label `fig:normalization`） | 保持现写法即可 | 否 |
| S-06 | T1-B 命题 6.1 | "当且仅当"的必要方向缺弱收敛论证（范数相等 ≠ 向量收敛） | 补 $Q_N^*w_k\rightharpoonup P_{V^\perp}w_k$，或把 $\iff$ 降为 $\impliedby$ | 否 |

---

## 9. 我主动寻找但**没有找到**的反例（记录负面结果）

1. **前向界**：6000 组随机/近共线/共面配置，无一组违反 $\|\Phi\|^2\le1-\mu/S_L$；
   也没有找到 $S_L>2L^2$ 的 $L\le20000$。
2. **反向界**：无一组违反 $\mu\ge\gamma^2/(2^L-1)^2$；常数余量巨大（最小比值 9.0），
   所以想用"构造近紧实例"来反驳这条路走不通——它只是**不锐**，不是**不真**。
3. **PE 等价**：没有找到 PE-3 成立而 PE-5 失败的配置，反之亦然。
4. **P6**：2D 与 $m=3,4$ 的数值极值都不超过 2，未找到 $\|T^{-1}\|>2$ 的配置。
5. **T1-B 周期恒等式**：3-周期 Fock 轨道上 $\Delta$ 与 $\|W_g(I-P_V)\|^2$ 一致到 $10^{-10}$，
   未找到"周期但恒等式失效"的例子——与 T1-B 的定理一致。
6. **T1-C 的 60 位**：无法通过独立路径推翻；我的精确复算与其逐位相同。

---

## 10. 结论

T1-A 与 T1-B 的**结论层**是可靠的：核心不等式、等价关系、分离反例都经得起独立重推，
且 T1-B 对本审特别关心的"$\Delta$ 是否被写成无条件恒等式"给出了**正确的否定**（条件化 + 两个真反例）。
T1-B 的**证明层**有一处方向性错误（C-01），T1-C 有**两处表述/标签**问题（C-03、C-04），
T2 有**一处不实引文**与**一处页码错误**（C-02、S-03）。这些都是可在一小时内修完的文本级修正，
不改变任何被 T3 依赖的定理。

**因此 P0 通过，`block_T3 = false`**；建议 T3 启动前先落地 C-01…C-04。
