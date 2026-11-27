# Task C 证明：两条轨迹的统一误差预算（从定义重推）

> 配套 `statement.md`。本文件对每一步给出**完整假设、维度、符号与转置方向**；数值只作辅助，
> 决定性检查见 `check_scale.py`（ID 在括号中）。约定：$\R$ 上普通转置 $\trans$（非共轭）；
> $|\tau|<1$、$d\ge1$；$G_\tau\succ0$。

---

## 0. 约定、对象与维度

| 符号 | 形状 / 类型 | 定义 |
|---|---|---|
| $x_t,y_t,v_t^*,r_t,\varepsilon_t$ | $d\times1$ | 状态块 / 目标 / 固定点 / 残差 |
| $p_t,\bar p_t$ | $2d\times1$ | pair 状态，$\bar p_t=p_t/s$ |
| $A_1,A_2,Q$ | $d\times d$ | $A_1=\tau(Q-I_d)$，$A_2=Q$，$Q\in\Ocal(d)$ |
| $C$ | $2d\times2d$ | $C=\begin{bmatrix}A_1&A_2\\I_d&0\end{bmatrix}$ |
| $G_\tau$ | $2d\times2d$，对称正定 | $\begin{bmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{bmatrix}$，$\operatorname{spec}=\{1+\tau,1-\tau\}$（各 $d$ 重） |
| $R$ | $2d\times2d$，对称正定 | $R^2=G_\tau$ |
| $B_Q$ | $d\times2d$ | $[\tau(Q-I_d)\ \ Q]$ |
| $\phi_t$ | $\Hcal$ | $\phi(p_t)$ |
| $W_g,W_t,E_t$ | $\Hcal\to\R^d$，HS | 目标 / 在线估计 / 误差 |
| $\kappa_t$ | 标量 $>0$ | $\|\phi_t\|^2_{\Hcal}=K(p_t,p_t)$ |
| $s=s_\tau$ | 标量 $>0$ | $(p_1^{\trans}G_\tau p_1)^{1/2}$ |

**量纲**：$p$ 无量纲（单位吸收进 $G_\tau$），$p^{\trans}G_\tau q$ 无量纲，$\kappa_t$ 无量纲；
$\|r_t\|^2/\kappa_t$ 与 $\|W_g\|^2_{\HS}$ 同为 $y^2$。$d$ 是计数。$s_\tau$ 是唯一进入常数的尺度。

**两条轨迹**（源归一化算法相同，输入不同）：

$$
\text{(U)}\quad p_t,\ y_t,\ \kappa_t=e^{s^2};\qquad
\text{(S)}\quad \bar p_t=p_t/s,\ \bar y_t=y_t/s,\ \bar\kappa_t=e .
$$

两轨迹都满足

$$
L_{t,s}=\ind_{s\le t}\frac{K(p_t,p_s)}{\kappa_s},\quad L_{t,t}=1;\qquad
v_t^*=\sum_{s<t}L_{t,s}(y_s-v_s^*),\quad r_t=y_t-v_t^* .
$$

---

## 1. 引理 C-L1（抽象台账恒等式）

**假设.**

(H1) $\Hcal$ 实 Hilbert；$\phi_t\in\Hcal$；$\kappa_t=\|\phi_t\|^2\in(0,\infty)$。

(H2) $W_g:\Hcal\to\R^d$ Hilbert–Schmidt；$W_0$ HS。

(H3) $y_t=W_g\phi_t$ 对一切 $t\ge1$。

(H4) $r_t=y_t-W_{t-1}\phi_t$，$W_t=W_{t-1}+\kappa_t^{-1}r_t\phi_t^*$。

**结论.** 对每个 $N\ge1$，
$$
\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}
=\|W_g-W_0\|^2_{\HS}-\|W_g-W_N\|^2_{\HS}. \tag{1.1}
$$

`proved`（C1, C5, C11）。

### 1.1 证明 A：正交投影分解（用 HS 内积与循环迹）

记 $\nu_t:=\phi_t/\sqrt{\kappa_t}\in\Hcal$，$\|\nu_t\|^2=\kappa_t/\kappa_t=1$，
$$
P_t:=I-\nu_t\nu_t^*,\qquad P_t^*=P_t,\quad P_t^2=P_t
$$
（$P_t$ 是到 $\nu_t^\perp$ 的正交投影，无需求任何可交换性）。

**Step 1（$E_t=E_{t-1}P_t$）.** $E_{t-1}=W_g-W_{t-1}$。由 (H3) 与 (H4)，
$$
r_t=y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=E_{t-1}\phi_t . \tag{1.2}
$$
于是
$$
W_t=W_{t-1}+\frac{1}{\kappa_t}E_{t-1}\phi_t\phi_t^*
\ \Longrightarrow\
E_t=E_{t-1}-E_{t-1}\frac{\phi_t\phi_t^*}{\kappa_t}
=E_{t-1}\Bigl(I-\frac{\phi_t\phi_t^*}{\kappa_t}\Bigr)=E_{t-1}P_t . \tag{1.3}
$$

**Step 2（勾股分解）.** $P_t$ 是正交投影，故 $I=P_t+(I-P_t)$ 且 $P_t(I-P_t)=0$。对 HS 内积
$\langle A,B\rangle_{\HS}=\operatorname{tr}(A^*B)$：
$$
\bigl\langle E_{t-1}P_t,\ E_{t-1}(I-P_t)\bigr\rangle_{\HS}
=\operatorname{tr}\!\bigl(P_tE_{t-1}^*E_{t-1}(I-P_t)\bigr)
=\operatorname{tr}\!\bigl((I-P_t)P_tE_{t-1}^*E_{t-1}\bigr)=0 .
$$
（第二步用循环迹；$E_{t-1}$ HS ⇒ $E_{t-1}^*E_{t-1}$ 迹类，乘有界 $P_t$ 仍迹类。详见 §4.6。）
因此
$$
\|E_{t-1}\|^2_{\HS}=\|E_{t-1}P_t\|^2_{\HS}+\|E_{t-1}(I-P_t)\|^2_{\HS}. \tag{1.4}
$$

**Step 3（第二项 $=\|r_t\|^2/\kappa_t$）.** $I-P_t=\nu_t\nu_t^*$，且对单位向量 $\nu$ 与 HS 的 $A$，
$$
\|A\nu\nu^*\|^2_{\HS}
=\operatorname{tr}\bigl(\nu\nu^*A^*A\nu\nu^*\bigr)
=\|\nu\|^2\,\nu^*A^*A\nu=\|A\nu\|^2 .
$$
取 $A=E_{t-1}$，$\nu=\nu_t$：$\|E_{t-1}\nu_t\|^2=\|E_{t-1}\phi_t\|^2/\kappa_t=\|r_t\|^2/\kappa_t$（用 (1.2)）。
结合 (1.3)(1.4)：
$$
\|E_{t-1}\|^2_{\HS}-\|E_t\|^2_{\HS}=\frac{\|r_t\|^2}{\kappa_t}. \tag{1.5}
$$

**Step 4（望远镜求和）.** 对 $t=1,\dots,N$ 求和，$E_0=W_g-W_0$：
$\sum_{t\le N}\|r_t\|^2/\kappa_t=\|E_0\|^2-\|E_N\|^2$，即 (1.1)。$\square$

### 1.2 证明 B：直接展开（因子 2 的来源）

由 (1.3) 的第一个等号，
$$
E_t=E_{t-1}-\frac{1}{\kappa_t}r_t\phi_t^* .
$$
展开 HS 范数：
$$
\|E_t\|^2=\|E_{t-1}\|^2-\frac{2}{\kappa_t}\operatorname{Re}\langle E_{t-1},r_t\phi_t^*\rangle_{\HS}
+\frac{1}{\kappa_t^2}\|r_t\phi_t^*\|^2_{\HS}. \tag{1.6}
$$
两项分别算：
$$
\langle E_{t-1},r_t\phi_t^*\rangle_{\HS}
=\operatorname{tr}\bigl(E_{t-1}^*r_t\phi_t^*\bigr)
=\langle\phi_t,E_{t-1}^*r_t\rangle
=\langle E_{t-1}\phi_t,r_t\rangle=\|r_t\|^2, \tag{1.7}
$$
$$
\|r_t\phi_t^*\|^2_{\HS}=\|r_t\|^2\|\phi_t\|^2=\kappa_t\|r_t\|^2 . \tag{1.8}
$$
代入 (1.6)：
$$
\|E_{t-1}\|^2-\|E_t\|^2
=\frac{2\|r_t\|^2}{\kappa_t}-\frac{\kappa_t\|r_t\|^2}{\kappa_t^2}
=\frac{\|r_t\|^2}{\kappa_t}. \tag{1.9}
$$
与 (1.5) 一致；**因子 2 被二次项精确抵消**。若漏掉 (1.8) 的负项，会得到两倍的错误减少量（D5：在 $t=1$ 即失败）。

### 1.3 等号、边界项与交叉项

- (1.1) 对每个 $N$ 是**恒等式**，不存在不等式或等号条件。
- 右端减到 $\ge0$：因为 $\|E_N\|^2_{\HS}\ge0$。等号 $\sum_{t\le N}\|r_t\|^2/\kappa_t=\|W_g-W_0\|^2$ 当且仅当 $W_N=W_g$。
- **无边界项**：$W_t$ 从 $t=1$ 开始更新，$E_0$ 是初始项；$t=1$ 的贡献是 $\|r_1\|^2/\kappa_1$，$W_0=0$ 时为 $\|y_1\|^2/\kappa_1$。
- **无交叉项**：由 (1.2) 与正交性，$E_{t-1}P_t\perp E_{t-1}(I-P_t)$；这不是"$E$ 与 $P_t$ 可交换"，而是投影的勾股性（D4：非交换的显式例子仍成立，而错写成 $\|E\|^2-\|PE\|^2$ 会失败）。
- **归一化因子**：每步恰为 $1/\kappa_t$；$\kappa_t=\|\phi_t\|^2$ 是定义式，不是额外假设。

### 1.4 极限（若取 $N\to\infty$）

$\|E_N\|^2$ 单调不增且 $\ge0$，故 $\Delta:=\lim_N\|E_N\|^2$ 存在；由 (1.1)，
$$
\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}=\|W_g-W_0\|^2-\Delta\le\|W_g-W_0\|^2. \tag{1.10}
$$
这一步只用**非负项级数的单调收敛**，没有交换任何极限（F5：$\|E_N\|^2$ 单调性的数值核验）。
若 $\kappa_t\le\kappa_{\max}<\infty$，则
$$
\sum_{t\ge1}\|r_t\|^2\le\kappa_{\max}\Bigl(\|W_g-W_0\|^2-\Delta\Bigr)\le\kappa_{\max}\|W_g-W_0\|^2,
\qquad \|r_t\|\to0. \tag{1.11}
$$
最后一步：收敛级数的通项趋于 0。

---

## 2. 引理 C-L2（固定点 = 在线递推）

**假设.** (H1)、(H4)、$W_0=0$。

**结论.** $v_t^*:=W_{t-1}\phi_t$ 是系统
$$
v_t=\sum_{s<t}L_{t,s}(y_s-v_s)\qquad(t\ge1) \tag{2.1}
$$
的唯一解；等价地 $r_t=y_t-\sum_{s<t}L_{t,s}r_s$。

`proved`（C1, C4, C7）。

**证明.** 对 $t$ 归纳。$t=1$：$W_0=0$，$v_1^*=0$，空和为 0。设 $s<t$ 时成立。则
$$
W_{t-1}\phi_t=\sum_{s=1}^{t-1}\frac{r_s}{\kappa_s}\langle\phi_s,\phi_t\rangle
=\sum_{s<t}\frac{K(p_t,p_s)}{\kappa_s}r_s=\sum_{s<t}L_{t,s}(y_s-v_s^*),
$$
（第一个等号用 $W_{t-1}=\sum_{s\le t-1}\kappa_s^{-1}r_s\phi_s^*$），故 $v_t^*=W_{t-1}\phi_t$ 满足 (2.1)。
唯一性：给定 $v_1,\dots,v_{t-1}$，式 (2.1) 的右端完全确定 $v_t$；且 $L_{tt}=1$ 使原 CKD 固定点方程
$0=\sum_{s\le t}L_{t,s}(v_s-\ind_{s<t}y_s)$ 可解为 $v_t=\sum_{s<t}L_{t,s}(y_s-v_s)$。$\square$

> 注意 (2.1) 与 $y$ 无关地确定 $v^*$ 的**结构**，但 $v^*$ 依赖 $y$；它对**任意**目标序列都定义了一个源 CKD 固定点。

---

## 3. 失配恒等式（被遗漏的交叉项）

去掉 (H3)。令 $\epsilon_t:=y_t-W_g\phi_t$（模型失配），$r_t,W_t$ 仍按 (H4)。

**结论.** 对每个 $N$，
$$
\sum_{t=1}^{N}\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\|W_g-W_0\|^2_{\HS}-\|W_g-W_N\|^2_{\HS}. \tag{3.1}
$$
`proved`（D1, D2）。

**证明.** 由 (H4)，
$$
E_{t-1}\phi_t=W_g\phi_t-W_{t-1}\phi_t=(y_t-\epsilon_t)-(y_t-r_t)=r_t-\epsilon_t .
$$
把 (1.6)–(1.8) 的推导重做：
$$
\|E_{t-1}\|^2-\|E_t\|^2
=\frac{2}{\kappa_t}\langle r_t-\epsilon_t,r_t\rangle-\frac{\|r_t\|^2}{\kappa_t}
=\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}.
$$
望远镜求和即 (3.1)。$\square$

**反例（D1/D2，有理数）.** $\Hcal=\R$、$\phi_t\equiv1$、$\kappa_t=1$、$W_g=0$（HS）、$y_t=(-1)^t$、$W_0=0$。
此时 $\epsilon_t=y_t$，$L_{t,s}=1$，$r_1=-1$，$r_t=2(-1)^t\ (t\ge2)$，$\sum_{t\le6}r_t^2=21$；
而 (1.1) 的右端 $\|W_g\|^2-\|W_g-W_6\|^2=-\|W_6\|^2=-1$。$21\ne-1$，故**原稿 `thm:budget` 的字面陈述为假**
（`refuted` as stated，C-P3）；补上 (H3) 后 (1.1) 成立（`proved`）。用 (3.1) 复核：
$\sum(r_t^2-2y_tr_t)=21-2\cdot 11=-1$（$\sum_{t\le6}y_tr_t=(-1)(-1)+5\cdot2=11$），与 $-1$ 一致。

---

## 4. 引理 C-L3（Hilbert–Schmidt 表示）

### 4.1 特征映射

对 $p,q\in\R^{2d}$，
$$
\langle\phi(p),\phi(q)\rangle_{\Hcal}
=\sum_{m\ge0}\frac{1}{m!}\bigl\langle (Rp)^{\otimes m},(Rq)^{\otimes m}\bigr\rangle
=\sum_{m\ge0}\frac{(p^{\trans}R^{\trans}Rq)^m}{m!}
=\sum_{m\ge0}\frac{(p^{\trans}G_\tau q)^m}{m!}
=e^{p^{\trans}G_\tau q}.
$$
级数绝对收敛，因为 $|p^{\trans}G_\tau q|\le\|Rp\|\,\|Rq\|<\infty$。故 $\kappa(p)=\|\phi(p)\|^2=e^{p^{\trans}G_\tau p}$。
（A0：$\tau=0$ 时逐阶核对到 $m=3$。）

### 4.2 目标算子及其 HS 范数

定义 $W_g$ 在度 1 块为 $B_QR^{-1}$、其余块为 0。则
$$
W_g\phi(p)=B_QR^{-1}(Rp)=B_Qp=:y(p). \tag{4.1}
$$
（A1：$d=1,2$ 符号验证；注意 $R$ 可逆等价于 $|\tau|<1$。）

**范数.** 各阶块正交，故
$$
\|W_g\|^2_{\HS}=\sum_{m\ge0}\|W_g|_m\|_F^2=\|B_QR^{-1}\|_F^2
=\operatorname{tr}\!\bigl(B_QR^{-1}R^{-\trans}B_Q^{\trans}\bigr)
=\operatorname{tr}\!\bigl(B_QR^{-2}B_Q^{\trans}\bigr)
=\operatorname{tr}\!\bigl(B_QG_\tau^{-1}B_Q^{\trans}\bigr). \tag{4.2}
$$
（$R$ 对称 ⇒ $R^{-\trans}=R^{-1}$；$R^{-2}=G_\tau^{-1}$。）

**一般 $Q$.** 用 $G_\tau^{-1}=\frac{1}{1-\tau^2}\begin{bmatrix}I&-\tau I\\-\tau I&I\end{bmatrix}$：
$$
B_QG_\tau^{-1}=\frac{1}{1-\tau^2}\bigl[-\tau I_d,\ (1-\tau^2)Q+\tau^2I_d\bigr],
$$
右乘 $B_Q^{\trans}=\begin{bmatrix}\tau(Q^{\trans}-I)\\Q^{\trans}\end{bmatrix}$：
$$
B_QG_\tau^{-1}B_Q^{\trans}
=\frac{1}{1-\tau^2}\Bigl[-\tau^2Q^{\trans}+\tau^2I+(1-\tau^2)QQ^{\trans}+\tau^2Q^{\trans}\Bigr]
=\frac{\tau^2I+(1-\tau^2)QQ^{\trans}}{1-\tau^2}. \tag{4.3}
$$
取迹：
$$
\|W_g\|^2_{\HS}=\frac{\tau^2d}{1-\tau^2}+\|Q\|_F^2 . \tag{4.4}
$$
$\|Q\|_F^2\ge d$，等号 $\iff Q^{\trans}Q=I_d$；故 $Q\in\Ocal(d)$ 时
$$
\boxed{\ \|W_g\|^2_{\HS}=\frac{d}{1-\tau^2}\ } \tag{4.5}
$$
（A2：$d=1,2,3$，一般 $Q$、旋转 $Q$、$Q=\pm I$ 全部符号验证；C2 是 $\tau=1/2$ 的精确值 $4/3$。）

### 4.3 分解无关性（正交基/内积的唯一性）

设 $S$ 满足 $S^{\trans}S=G_\tau$（例如对称平方根 $R$ 或 Cholesky 因子 $L$）。以 $Sp$ 为度 1 特征，
则 $W_g=BS^{-1}$，且
$$
\|BS^{-1}\|_F^2=\operatorname{tr}\bigl(BS^{-1}S^{-\trans}B^{\trans}\bigr)
=\operatorname{tr}\bigl(BG_\tau^{-1}B^{\trans}\bigr),
$$
与 $S$ 无关（A3：$R$ 与 $L$ 给出同一值）。这是"HS 范数与正交基/分解无关"的具体体现。

**陷阱（A4）.** 若把原始坐标 $p$ 当作欧氏正交特征（即把 $B_Q$ 当作算子矩阵），会得到
$$
\|B_Q\|_F^2=\operatorname{tr}\bigl(\tau^2(Q-I)(Q-I)^{\trans}+QQ^{\trans}\bigr)
=\|Q\|_F^2+2\tau^2\bigl(d-\operatorname{tr}Q\bigr)
$$
（用到 $\|Q-I\|_F^2=2d-2\operatorname{tr}Q$；$Q$ 正交时 $\|Q\|_F^2=d$）。它在 $Q=-I$ 时为 $d(1+4\tau^2)$，
与 (4.5) 不同且依赖 $Q$。**错误的根源**不是"范数不等价"，而是特征内积选错：
核 $e^{p^{\trans}Gq}$ 的度 1 特征是 $Rp$，不是 $p$。

### 4.4 HS 在有限输出维数下自动成立（C-P4）

设 $d<\infty$。对任意有界 $W:\Hcal\to\R^d$，
$$
\|W\|^2_{\HS}=\sum_{i}\|We_i\|^2=\sum_{j=1}^{d}\|W^*e_j\|^2\le d\,\|W\|^2_{op}
$$
（第一式对任意正交基 $\{e_i\}$；第二式用核函数的 Tonelli 交换，两项均非负）。故
**有界 $\iff$ HS**（作为算子类）；HS 假设不排除任何有界的线性目标。
（A5, A7；D6 说明只有输出维数无限时才存在有界非 HS 算子，如对角线 $1/\sqrt n$：$\|W\|_{op}=1$、$\|W\|^2_{\HS}=\sum1/n=\infty$。）

因此原稿的 HS 假设**不是**实质限制；实质假设是 (H3)（精确可实现）与 $\kappa_t>0$。HS 结构的作用是
(a) 提供望远镜求和所需的内积；(b) 给出与基/分解无关的常数。

### 4.5 逐条核对 HS 推导所需的全部条件

1. **矩阵维度**：$B_Q$ 为 $d\times2d$，$R$ 为 $2d\times2d$，$B_QR^{-1}$ 为 $d\times2d$；$\|W_g\|^2_{\HS}=\operatorname{tr}((d\times2d)(2d\times2d)(2d\times d))$，取迹得标量。
2. **内积**：$\Hcal$ 的度 $m$ 块是 $(\R^{2d})^{\otimes m}$ 的对称子空间，带由 $\langle u,v\rangle=p^{\trans}Gq$ 诱导的欧氏内积；度 1 块等同 $\R^{2d}$ 的欧氏内积。
3. **正交基**：HS 范数 $\sum_i\|Te_i\|^2$ 与正交基无关（HS 算子的标准性质）；$\Hcal$ 可分（Fock 空间），但可分性不是必需。
4. **循环迹**：见 §4.6。
5. **范数等价**：$\|E\|_{op}\le\|E\|_{\HS}\le\sqrt d\|E\|_{op}$；预算是 HS 常数，换成算子范数会损失 $\sqrt d$（A7）。
6. **极限交换**：只用非负级数的单调收敛（§1.4）；不做 $\lim\sum=\sum\lim$。
7. **$\kappa_t>0$**：$\nu_t$ 与 $1/\kappa_t$ 的定义前提（D3）。
8. **精确可实现 (H3)**：唯一不能由其它条件推出的假设（§3）。

### 4.6 循环迹与投影的合法性（细节）

- $E_{t-1}$ HS ⇒ $E_{t-1}^*E_{t-1}$ 迹类；$P_t$ 有界 ⇒ $P_tE^*E(I-P_t)$ 迹类；故
  $\operatorname{tr}(P_tE^*E(I-P_t))$ 有定义，且循环移位合法（两个因子之积都迹类）。
- $E_{t-1}P_t$、$E_{t-1}(I-P_t)$ 均为 HS（HS 右乘有界）。
- $\|A\nu\nu^*\|_{\HS}=\|A\nu\|$ 用 $\nu^*\nu=1$；$\nu_t$ 的单位性来自 $\kappa_t=\|\phi_t\|^2$。
- **不需要** $E_{t-1}$ 与 $P_t$ 可交换；若强行假设可交换并对角化，会得到错误的"$\|E\|^2-\|EP\|^2=\|E\|^2(1-\|P\|^2)$"式论证（D4 给出非交换反例）。

---

## 5. 引理 C-L4（轨道等能）

**假设.** $Q\in\Ocal(d)$、$A_1=\tau(Q-I_d)$、$|\tau|<1$、$p_{t+1}=Cp_t$。

**结论.** $p_t^{\trans}G_\tau p_t\equiv s^2:=p_1^{\trans}G_\tau p_1$，故
$$
\kappa_t=e^{p_t^{\trans}G_\tau p_t}=e^{s^2}\quad(\text{U}),\qquad
\bar\kappa_t=e^{\bar p_t^{\trans}G_\tau\bar p_t}=e\quad(\text{S});\qquad s>0\iff p_1\ne0.
$$
`proved`（B1, B2, B3）。

**证明.** 由 Theorem 3（`thm:geometry`，$Q\in\Ocal(d)$、$A_1=\tau(Q-I)$）有 $C^{\trans}G_\tau C=G_\tau$（B1 符号验证）。
归纳：
$$
p_t^{\trans}G_\tau p_t=p_{t-1}^{\trans}C^{\trans}G_\tau Cp_{t-1}=p_{t-1}^{\trans}G_\tau p_{t-1}=\cdots=s^2 .
$$
$G_\tau\succ0$ 且 $p_1\ne0$ ⇒ $s^2>0$。$\bar p_t=p_t/s$ ⇒ $\bar p_t^{\trans}G_\tau\bar p_t=s^2/s^2=1$。$\square$

---

## 6. 主定理 C-T1 / C-T2

### 6.1 定理

在 §1.1 的假设下（$d\ge1$、$|\tau|<1$、$Q\in\Ocal(d)$、$p_1\ne0$）：

**(T1) 轨迹 U.**
$$
\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}
=\frac{d}{1-\tau^2}-\|W_g-W_N\|^2_{\HS}\le\frac{d}{1-\tau^2},
\qquad
\sum_{t\ge1}\|r_t\|^2\le e^{s^2}\frac{d}{1-\tau^2},
\qquad\|r_t\|\to0 .
$$

**(T2) 轨迹 S.**
$$
\sum_{t=1}^{N}\frac{\|\bar r_t\|^2}{\bar\kappa_t}
=\frac{d}{1-\tau^2}-\|W_g-\bar W_N\|^2_{\HS}\le\frac{d}{1-\tau^2},
\qquad
\sum_{t\ge1}\|\bar r_t\|^2\le e\,\frac{d}{1-\tau^2},
$$
$$
\|\bar r_t\|\to0,\qquad
\varepsilon_t:=y_t-s\bar v_t^*=s\bar r_t,\qquad
\sum_{t\ge1}\|\varepsilon_t\|^2\le s^2e\,\frac{d}{1-\tau^2}.
$$

`proved`（C1–C7；H1 的 24 个族内实例最大恒等式误差 $2.5\times10^{-14}$）。

### 6.2 证明（逐项代入 C-L1）

轨迹 U：
1. $\Hcal$ 与 $\phi_t=\phi(p_t)$ 满足 (H1)；$\kappa_t=e^{s^2}\in(1,\infty)$（C-L4）。
2. $W_g=B_QR^{-1}$ 为 HS；(H3)：$W_g\phi_t=B_Qp_t=y_t$（C-L3(i)）。
3. $W_0=0$；C-L2 把 (H4) 的 $r_t$ 识别为源 CKD 固定点残差。
4. $\|W_g\|^2_{\HS}=d/(1-\tau^2)$（C-L3(iv)）。
代入 (1.1) 得第一个恒等式；由 $\|E_N\|^2\ge0$ 得不等式；由 (1.11)（$\kappa_t\equiv e^{s^2}$）得 $\sum\|r_t\|^2\le e^{s^2}d/(1-\tau^2)$ 与 $\|r_t\|\to0$。

轨迹 S：同一论证用于输入 $(\bar p_t,\bar y_t)$。此时 $\bar\kappa_t=e$（C-L4），而目标算子仍是
$W_g=B_QR^{-1}$，因为 $\bar y_t=B_Q\bar p_t=W_g\phi(\bar p_t)$；故 $\|W_g\|^2_{\HS}=d/(1-\tau^2)$ 不变。
代入得 T2 前两式；$\varepsilon_t=s\bar r_t$ 给出最后一式。$\square$

### 6.3 常数来源与族一致性

- $d$：$\operatorname{tr}(I_d)$，来自 $B_QG_\tau^{-1}B_Q^{\trans}=I_d/(1-\tau^2)$（§4.2）。
- $(1-\tau^2)^{-1}$：$\operatorname{tr}(G_\tau^{-1})=(1+\tau)^{-1}d+(1-\tau)^{-1}d=2d/(1-\tau^2)$ 的一半，即每块 $d/(1-\tau^2)$。
- $e^{s^2}$ / $e$：两条轨迹的常数自核（C-L4）。
- 右端只依赖 $(d,\tau,s)$，$s$ 只依赖 $p_1$，均与 $Q$ 无关 ⇒ 对整族 $\{C_Q\}_{Q\in\Ocal(d)}$ 一致。

### 6.4 等号条件

1. 第一不等式取等 $\iff W_N=W_g$（有限 $N$）或 $\Delta=0$（极限）。
2. 第二不等式取等 $\iff$（i）$r_t\ne0$ 处 $\kappa_t=\kappa_{\max}$（本族自动）且（ii）$\Delta=0$。
   故本族内：**第二不等式取等 $\iff$ 算子恢复**。
3. $\|r_t\|\to0$ 严格（除非最终恒零）。
4. **有限 $N$ 的精确取等**：有限维特征下，若前 $N$ 个特征张满且系统一致，$W_N=W_g$（E8 的 $N=2$ 例；F2a 的 4 步例）。

---

## 7. 两条轨迹不可混用（C-T3）

### 7.1 权重幂关系

对 $s\le t$，$p_t=s\bar p_t$、$p_s=s\bar p_s$：
$$
L_{t,s}=e^{p_t^{\trans}G_\tau p_s-s^2}
=e^{s^2(\bar p_t^{\trans}G_\tau\bar p_s-1)}
=\bigl(e^{\bar p_t^{\trans}G_\tau\bar p_s-1}\bigr)^{s^2}
=\bigl(\bar L_{t,s}\bigr)^{s^2}. \tag{7.1}
$$
（C8：对一般 $\tau$ 符号验证 $p^{\trans}Gq-s^2=s^2(\bar p^{\trans}G\bar q-1)$。）
幂关系不是尺度关系：除非 $s=1$ 或 $\bar L\in\{0,1\}$，$L\ne\bar L$。

### 7.2 两步残差

$v_1^*=0$ ⇒ $r_1=y_1$，$\bar r_1=\bar y_1$。于是
$$
r_2=y_2-L_{21}r_1=y_2-L_{21}y_1,\qquad
s\bar r_2=s\bar y_2-s\bar L_{21}\bar y_1=y_2-\bar L_{21}y_1,
$$
$$
\boxed{\ r_2-s\bar r_2=(\bar L_{21}-L_{21})\,y_1\ } \tag{7.2}
$$
（C10）。若 $y_1\ne0$，则 $r_2=s\bar r_2\iff L_{21}=\bar L_{21}\iff (s^2-1)(\bar p_1^{\trans}G_\tau\bar p_2-1)=0$。
由 $G_\tau$-内积的 Cauchy–Schwarz，$|\bar p_1^{\trans}G_\tau\bar p_2|\le1$，且因 $\|\bar p_1\|_{G}=\|\bar p_2\|_{G}=1$，
$\bar p_1^{\trans}G_\tau\bar p_2=1\iff\bar p_1=\bar p_2\iff p_2=p_1$。
故当 $p_2\ne p_1$（等价地 $\bar L_{21}\ne1$）时：
$$
r_2=s\bar r_2\iff s=1. \tag{7.3}
$$

### 7.3 精确反例与符号验证

$d=1$、$\tau=1/2$、$Q=-1$、$p_1=(2,0)$。则 $A_1=-1$，$C=\begin{bmatrix}-1&-1\\1&0\end{bmatrix}$，$p_2=(-2,2)$，
$B_Q=[-1\ -1]$，$y_1=-2$，$y_2=0$，$p_1^{\trans}G_\tau p_2=-2$，$s=2$，$\kappa\equiv e^4$，$\bar\kappa\equiv e$。
$$
L_{21}=e^{-6},\quad \bar L_{21}=e^{-3/2},\quad
r_2=2e^{-6},\quad \bar r_2=e^{-3/2},\quad s\bar r_2=2e^{-3/2},\quad
\frac{r_2}{s\bar r_2}=e^{-9/2}.
$$
（C4, C7, C9。）

**符号验证的合法性.** 直接对 $e^{-6},e^{-3/2}$ 做符号计算会被 sympy 当作独立超越数而无法约简。
本任务改用替换 $\exp(a)\mapsto z^{M a}$（$a\in\mathbb Q$、$Ma\in\mathbb Z$、$z$ 为正形式符号）。
由于 $z\mapsto e^{1/M}$ 在 $\mathbb Q(z)$ 上单射（$X^M-e$ 在 $\mathbb Q(e)\cong\mathbb Q(t)$ 上不可约，Eisenstein at $t$），
恒等式在 $\mathbb Q(z)$ 中成立 $\iff$ 在真实核上成立。C1、C5、C11 即在此意义下**精确**成立（残差 $=0$）。

### 7.4 "乘 $s^2$"的正确解读

- 归一化轨迹的物理单位误差 $\varepsilon_t=s\bar r_t$：$\sum\|\varepsilon_t\|^2=s^2\sum\|\bar r_t\|^2\le s^2ed/(1-\tau^2)$。**正确**。
- 未缩放轨迹的残差 $r_t$：**不能**由 $s\bar r_t$ 得到（7.2）；$r_t$ 的界是 $e^{s^2}d/(1-\tau^2)$（T1），是**另一条轨迹**的界。
- 常数比较：$e^{s^2}-s^2e=e(e^{s^2-1}-s^2)\ge0$，等号 $\iff s=1$（凸性 $e^u\ge1+u$，$u=s^2-1$；G6）。

---

## 8. 缺口与算子恢复（C-P1）

### 8.1 缺口的存在

由 §1.4，$\Delta:=\lim_N\|E_N\|^2_{\HS}=\|W_g\|^2_{\HS}-\sum_{t\ge1}\|r_t\|^2/\kappa_t\ge0$ 存在，
$\Delta=0\iff\|E_N\|_{\HS}\to0\iff W_N\to W_g$（HS）。`proved`（F5）。

### 8.2 周期轨道下的极限算子

**假设（周期轨道）.** 存在 $P\ge1$ 使 $p_{t+P}=p_t$（从而 $\phi_{t+P}=\phi_t$）对**所有** $t\ge1$ 成立。
（族内 $C$ 可逆：$C^{\trans}G_\tau C=G_\tau$ 且 $\det G_\tau\ne0$ ⇒ $\det C\ne0$，故"最终周期"经 $C^{-1}$
回溯即为"从 $t=1$ 起周期"；于是 $V$ 恰是这 $P$ 个特征的张成。若允许前周期，尾部的投影会固定住与尾部张成
正交的前周期分量，$Q_N$ 的极限不再是 $P_{V^\perp}$——这正是必须从 $t=1$ 起周期的原因。）

记 $V=\overline{\operatorname{span}}\{\phi_t\}$，$P_V$ 为到 $V$ 的正交投影，$P_t=I-\nu_t\nu_t^*$，
$Q_N=\prod_{t=1}^{N}P_t$（约定从左到右作用于行向量：$E_N=E_0Q_N$）。

**Claim 1.** $Q_N\to P_{V^\perp}$ 于算子范数。

*证明.* $V$ 恰由 $\phi_1,\dots,\phi_P$ 张成，故有限维。每个 $P_t$ 是压缩，且在 $V^\perp$ 上恒等（$\nu_t\in V$）。
令 $R_0=\prod_{t=1}^{P}P_t$（按 $t$ 递增的顺序），限制到 $V$。若 $\|R_0|_V\|=1$，取单位 $x\in V$ 使
$\|R_0x\|=\|x\|$；每个因子是压缩，故 $\|P_tx\|=\|x\|$ 对所有 $t=1,\dots,P$，即 $x\perp\nu_t$（所有 $t$），
故 $x\in V\cap(\operatorname{span}\{\nu_t\})^\perp=V\cap V^\perp=\{0\}$，矛盾。故 $\|R_0|_V\|=1-\gamma<1$。
把 $Q_N=(P_1\cdots P_P)^k P_1\cdots P_r$（$N=kP+r$）限制到 $V$，得 $\|Q_N|_V\|\le(1-\gamma)^{k}\to0$；
在 $V^\perp$ 上 $Q_N=I$。故 $Q_N\to P_{V^\perp}$。$\square$

**Claim 2.** $W_N\to W_gP_V$（HS）。

*证明.* $W_N=W_g-W_gQ_N$。$Q_N\to P_{V^\perp}$ 于范数，$W_g$ HS ⇒ $W_gQ_N\to W_gP_{V^\perp}$（HS）；
故 $W_N\to W_g(I-P_{V^\perp})=W_gP_V$。$\square$

于是 $\Delta=\lim\|W_g-W_N\|^2_{\HS}=\|W_g(I-P_V)\|^2_{\HS}$。`proved`（在"周期轨道"下；F1, F2）。

### 8.3 度 1 判据

$W_g=\tilde BP_{\deg1}$，$\tilde B=B_QR^{-1}:\R^{2d}\to\R^d$。设 $M:=P_{\deg1}(I-P_V)P_{\deg1}$（度 1 块上的算子）。
由循环迹（$W_g$ 有限秩），
$$
\Delta=\|W_g(I-P_V)\|^2_{\HS}=\operatorname{tr}\bigl(M\,\tilde B^{\trans}\tilde B\bigr).
$$
$M\succeq0$；$B_Q$ 满秩（$Q$ 可逆）⇒ $\tilde B^{\trans}\tilde B\succ0$。故
$$
\Delta=0\iff M=0\iff P_{\deg1}P_VP_{\deg1}=P_{\deg1}\iff \deg1\subset V. \tag{8.1}
$$
`proved`（F1：$\Delta=0.386252053$ 与跨度公式一致；F2b：$\Delta=1$ 精确，$\deg1=\R^4\not\subset V$）。

### 8.4 为什么不能把假设弱化为 $\dim V<\infty$

R01-B 的慢旋转例（`B_operator_gap` P7 / Proposition 3.15）：$u_t=(\cos(\log t+0.3),\sin(\log t+0.3))$、$\|u_t\|=1$、$\kappa_t=1$、
$W_*=(1,0)$。这里 $V=\R^2$（$u_1,u_2$ 线性无关），故 $P_V=I$、$\|W_*(I-P_V)\|=0$；但
$$
\|E_t\|=\|E_1\|\prod_{s<t}|\cos\Delta_s|\longrightarrow\lambda\approx0.176734>0
$$
（F6 复现 $0.176734$，与 R01-B 的 $0.176738$ 一致到 $10^{-5}$）。故 $\Delta=\lambda^2>0\ne\|W_g(I-P_V)\|^2$。
小结：$\dim V<\infty$ 只保证 $V$ 有限维，不保证 $Q_N\to P_{V^\perp}$；"周期轨道"（或直接假设 $Q_N\to P_{V^\perp}$）
是**必要**的附加条件。一般轨道的 $Q_N$ 强收敛属于 von Neumann 型乘积投影问题，本任务标 `conditional` 且不声称。

---

## 9. 无速率（C-P2）

**命题.** 对每个 $\beta>0$，存在满足 (H1)–(H4) 的实例，$\kappa_t=1$、$W_g$ 为 $1\times2$ 行向量，使得
$$
\|E_t\|_{\HS}=\Theta(t^{-\beta/2}),\qquad \|r_t\|=\Theta(t^{-(\beta+1)/2}),\qquad \sum_{t\ge1}\|r_t\|^2<\infty .
$$
`proved`（标准双侧估计；F3 数值核验局部指数）。

**构造.** $\Hcal=\R^2$，$\phi_t=u_t=(\cos\theta_t,\sin\theta_t)$ 单位，$\theta_{t+1}-\theta_t=\Delta_t:=\sqrt{\beta/t}$，
$y_t=W_gu_t$。则 $\kappa_t=1$，$r_t=E_{t-1}u_t$，$E_t=E_{t-1}(I-u_tu_t^*)$，
$\|E_t\|^2=\|E_1\|^2\prod_{s<t}\cos^2\Delta_s$，$r_t^2=\|E_{t-1}\|^2\sin^2\Delta_{t-1}$。

**估计.** 对 $0\le x\le\pi/3$：$\tfrac12x^2\le-\log\cos x\le\tfrac12x^2+x^4$。$\Delta_t\le\pi/3$ 对 $t\ge t_0$。
$$
\sum_{s<t}\Delta_s^2=\beta H_{t-1}=\beta\log t+O(1),\qquad
\sum_{s<t}\Delta_s^4=\beta^2\sum_{s<t}s^{-2}=O(1).
$$
故 $\log\|E_t\|=-\tfrac12\beta\log t+O(1)$，即 $\|E_t\|=\Theta(t^{-\beta/2})$。
又 $\sin^2\Delta_{t-1}=\Theta(\Delta_{t-1}^2)=\Theta(1/t)$，故 $r_t^2=\Theta(t^{-\beta}\cdot t^{-1})$。
$\sum r_t^2<\infty$ 对每个 $\beta>0$。$\square$

**含义.** 预算的全部假设（含 (H3)、有界 $\kappa$、HS）不蕴含任何速率；$\beta$ 任意小使 $\|E_t\|$ 任意慢地趋于 0。
因此"统一预算给出统一速率"是**未证明且为假**的强陈述（与 AUD §4 一致）。

---

## 10. 边界情形（逐条）

### 10.1 $\tau=0$

$G_0=I_{2d}$、$B_Q=[0,Q]$、$C=\begin{bmatrix}0&Q\\I&0\end{bmatrix}$。
Theorem 3 的刻画 $A_2^{\trans}A_2=I$、$A_1=\tau(A_2-I)=0$ 对**所有** $Q\in\Ocal(d)$ 成立；
预算常数 $d/(1-0)=d$。C-T1/T2 的全部推导只用到 $|\tau|<1$ 与 $Q\in\Ocal(d)$，故成立。
（E1：$d=2$、$\tau=0$、90° 旋转，线性核，精确有理，$\sum r^2/\kappa=\|W_g\|^2=2$ 取等；E4：$Q=\pm I$；
B2 的 $\tau=0$ 轨道等能。原稿 `cor:fixedtau` 的 $0<|\tau|<1$ 是该推论的适用域，不是预算的必要条件。）

### 10.2 $\tau\to1^-$

$1-\tau^2\downarrow0$，常数 $d/(1-\tau^2)\uparrow\infty$；$G_\tau$ 条件数 $(1+|\tau|)/(1-|\tau|)\to\infty$。
（E2。）

### 10.3 $|\tau|=1$

$G_1=\begin{bmatrix}I&I\\I&I\end{bmatrix}$ 半正定、秩 $d$、$\ker=\{(u,-u)\}$。这不是"常数无穷大"的极限情形，
而是**表示失效**：取 $d=1$、$Q=-1$、$x_0=0,x_1=1$，则 $C=\begin{bmatrix}-2&-1\\1&0\end{bmatrix}$，$x_t=(-1)^{t+1}t$，
$$
x_t+x_{t-1}=(-1)^{t+1},\qquad p_t^{\trans}G_1p_t=2(x_t+x_{t-1})^2=2,\qquad \kappa_t=e^2 .
$$
特征 $\phi_{G_1}(p_t)$ 只通过 $R_0p_t\propto(x_t+x_{t-1})$ 依赖 $t$，故只取两个值；而
$y_t=B_Qp_t=-2x_t-x_{t-1}=(-1)^t(t+1)$ 无界。若存在有界 $W_g$ 使 $y_t=W_g\phi_t$，则
$|y_t|\le\|W_g\|\,\|\phi_t\|=\|W_g\|e$，与 $t\to\infty$ 矛盾。故 (H3) 失效，**预算不适用**。
（E3：$\operatorname{eig}(G_1)=\{0,2\}$，$|x_t+x_{t-1}|=1$，$\max|y|=11$。）

### 10.4 $Q=I$ 与 $Q=-I$

- $Q=I$：$A_1=0$、$A_2=I$、$y_t=x_{t-1}$、$x_{t+1}=x_{t-1}$，轨道 2-周期。
  $\|W_g\|^2=d/(1-\tau^2)$，$\kappa_t\equiv e^{s^2}$（指数核；线性核时为 $s^2$），预算成立（E4Q=I；B2）。
- $Q=-I$：$A_1=-2\tau I$、$y_t=-2\tau x_t-x_{t-1}$；特征多项式 $\lambda^2+2\tau\lambda+1$，根 $-\tau\pm i\sqrt{1-\tau^2}$，模 1，轨道有界；
  预算成立（E4Q=-I）。

### 10.5 $s_\tau=0$

$s^2=p_1^{\trans}G_\tau p_1$，$G_\tau\succ0$ ⇒ $s=0\iff p_1=0$。此时 $p_t\equiv0$、$y_t\equiv0$、$r_t\equiv0$；
指数核 $\kappa=e^0=1$ 有定义，T1 给 $0\le d/(1-\tau^2)$（真但空）。T2 需要除以 $s$，**无定义**；故 C-T2 的
假设必须写 $s>0$（即 $p_1\ne0$）。（E5。）

### 10.6 初值 $W_0\ne0$

由 §1（(1.1) 的推导未用 $W_0=0$），常数变为 $\|W_g-W_0\|^2$。固定点：设 $W_0\ne0$，则
$$
v_t^{*,W_0}=W_{t-1}\phi_t=W_0\phi_t+\sum_{s<t}L_{t,s}(y_s-v_s^{*,W_0}),
$$
一般**不等于** §2 的 $v^*$（后者满足无 $W_0$ 项的方程）。若 $W_0\phi_t=0$ 对所有 $t$（即在特征张成上为零），
则 $v^{*,W_0}=v^*$，但常数 $\|W_g-W_0\|^2=\|W_g\|^2+\|W_0\|^2-2\langle W_g,W_0\rangle$ 一般**不等于** $\|W_g\|^2$（可大可小），且一般**取不到**
（缺口包含不可辨识的 $W_0$ 分量）。（E6：$\sum=2=\|W_g-W_0\|^2$；E7：$W_0p_t=0$，$\sum=1$，常数 $2$，缺口 $1$。）

> **与 $v^{(0)}$ 的区别**：深度迭代初值 $v^{(0)}$ 不影响固定点与 (1.1)；它只出现在
> $v^{(\ell)}-v^*=(I-L)^\ell(v^{(0)}-v^*)$（原稿 `prop:depth`）。

### 10.7 有限 $N$

(1.1) 对每个 $N$ 精确；(1.11) 的 $N\to\infty$ 才用到单调收敛。$N=1$：$\|r_1\|^2/\kappa_1=\|y_1\|^2/\kappa_1\le\|W_g\|^2$ 等价于
$\|W_g\nu_1\|^2\le\|W_g\|^2$（$\|\nu_1\|=1$）。有限维张成数据可在某个 $N$ 取等（E8；F2a）。

### 10.8 $p_2=p_1$（轨道不动点）

此时 $\bar L_{21}=1$，$y_2=y_1$，由 (7.2) 得 $r_2=s\bar r_2=0$；这是 C-T3 的"$\iff s=1$"的唯一例外分支，
不是反例。C-T3 的严格表述需附加条件 $p_2\ne p_1$。
（C11：$s=1$ 时两轨迹逐项相同。）

---

## 11. 交叉核对的具体计算

### 11.1 R01 G3 的重算

$d=1$、$\tau=1/2$、$Q=-1$、$p_1=(2,1)/\sqrt7$：$s^2=\frac17(4+2\cdot\frac12\cdot2\cdot1+1)=1$，
$\|W_g\|^2=4/3$，$\kappa\equiv e$。数值（$T=600$）：$\sum_{t\le T}\|r_t\|^2/\kappa_t=0.94708128$，
$\Delta=4/3-0.94708128=0.38625205$，$r_T=0$（机器零）。
用 §8.3 的跨度公式（$V$ 为 3 个特征的张成）独立计算得 $\Delta=0.386252053$，与望远镜极限一致（F1）。
**结论**：R01 的 $\Delta>0$ 现象成立；其 $s=1$ 使两套约定重合（G5），故该例无法检验 C-T3。

### 11.2 R01 C 的归一化句子

R01 C `statement.md` B3 末句与 `proof.md` Cor 5.9 写：归一化后 $\kappa\equiv e$、$\sum\|\bar r_t\|^2\le ed/(1-\tau^2)$。
作为**轨迹 S**（输入 $\bar p$、$\bar y$）的陈述，它正确（本文 T2）。R01 未写的是：(i) 这是另一条输入序列；
(ii) $L=(\bar L)^{s^2}$；(iii) 其数值例 $s=1$。故若把它读作"同一条轨迹换尺度"，则**错误**（C-T3）。
本任务的修正：把 T2 写成独立实例，并附 §7 的关系式。

### 11.3 Task B

Task B（`B_operator_gap`）的对象：$x_{t+1}=\frac65x_t-\frac15x_{t-1}$，$W_*=(6/5,-1/5)$，线性核 $\kappa_t=\|p_t\|^2$，
源归一化。精确有理复算（$T=60$）：
$$
\sum_{t\le T}\frac{r_t^2}{\kappa_t}+\|W_*-W_T\|^2=\frac{37}{25},\qquad
\|W_*-W_T\|=0.4871488244649379\ (\text{与 R01-B 一致}),
$$
$\kappa_{\max}=2209/800$，原稿的 $\sum r_t^2\le\kappa_{\max}\|W_*\|^2=4.08665$ 成立但松（实际 $\sum r_t^2=1.415738$）。
$A_2=-1/5\notin\Ocal(1)$，故 Task B 的系统**不在** Theorem 3 族内，$d/(1-\tau^2)$ 对它无意义；它与本文是同一抽象
引理的两个实例，常数不同、不可互换（G1–G4）。

### 11.4 线性度量核（第三实例）

$K(p,q)=p^{\trans}G_\tau q$：特征是 $Rp$（非 $e^{p^{\trans}Gq}$），$\kappa_t=p_t^{\trans}G_\tau p_t=s^2$（非常数 $e^{s^2}$），
$\|W_g\|^2_{\HS}=d/(1-\tau^2)$ 不变，故预算为 $\sum\|r_t\|^2/s^2\le d/(1-\tau^2)$（G4；$d=2,\tau=0.4$ 时取等）。
这说明"自核"的取法随核而变，引用时必须绑定核。

---

## 12. 本证明**不**声称的部分

1. **一般轨道的 $W_N$ 收敛**（von Neumann 型乘积投影）：只对"周期轨道"证明（§8.2）。
2. **速率**：§9 证明预算不蕴含任何速率。
3. **算子恢复**：$\Delta>0$ 与 $r_t\to0$ 相容（§8.4）。
4. **有限深度**：预算关于固定点；$v^{(\ell)}_T$ 的误差由 `prop:depth` 单独控制。
5. **学术首创性**：未做文献检索，`unverified`。
6. **原稿 `thm:budget` 的"意图版"之外的解释**：本文只判定"字面版为假、补 (H3) 后为真"。
