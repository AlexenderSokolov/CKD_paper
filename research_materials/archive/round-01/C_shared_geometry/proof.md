# Task C 证明：Theorem 3、$G_\tau$ 几何与统一预算的逐步推导

> 配套 `statement.md`。本文件对每条公式给出**完整维度**与**转置方向**。数值算例（`check_blocks.py`）只作 sanity check，不替代全称证明。
> 记号见 `statement.md` §1；此处只补充维度表。

## 0. 约定与维度表

| 符号 | 形状 | 说明 |
|---|---|---|
| $x_t$ | $d\times1$ | 状态列向量 |
| $p_t=(x_t,x_{t-1})^{\mathsf T}$ | $2d\times1$ | 提升状态（列） |
| $A_1,A_2$ | $d\times d$ | 两条 lag 算子 |
| $C=\begin{bmatrix}A_1&A_2\\ I_d&0\end{bmatrix}$ | $2d\times2d$ | 伴随矩阵 |
| $G_\tau=\begin{bmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{bmatrix}$ | $2d\times2d$，对称 | 块度量 |
| $B_Q=[A_1\ A_2]$ | $d\times2d$ | 目标矩阵（**行**方向为输出维） |
| $R=G_\tau^{1/2}$ | $2d\times2d$，对称正定 | 白化 |
| $y_t$ | $d\times1$ | 目标 |
| $\phi_t$ | $\mathcal H$ 中元素 | 特征 |
| $W_g:\mathcal H\to\mathbb R^d$ | HS 算子 | 目标算子 |
| $r_t=y_t-v_t^*$ | $d\times1$ | 固定点残差 |

全篇 $\tau\in(-1,1)$，$d\ge1$，$A_1,A_2\in\mathbb R^{d\times d}$（实数域）。所有转置 $\mathsf T$ 为普通转置（非共轭）。

---

## 1. 分块计算（Lemma 1）

**Lemma 1.** 对任意 $A_1,A_2\in\mathbb R^{d\times d}$，
$$C^{\mathsf T}G_\tau C=\begin{bmatrix}
A_1^{\mathsf T}A_1+\tau(A_1^{\mathsf T}+A_1)+I_d & (A_1^{\mathsf T}+\tau I_d)A_2\\[3pt]
A_2^{\mathsf T}(A_1+\tau I_d) & A_2^{\mathsf T}A_2
\end{bmatrix}. \tag{1.1}$$

**证明（逐步，含维度）.**
第一步，$G_\tau C$：
$$G_\tau C=\begin{bmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{bmatrix}_{2d\times2d}\begin{bmatrix}A_1&A_2\\ I_d&0\end{bmatrix}_{2d\times2d}
=\begin{bmatrix}A_1+\tau I_d&A_2\\ \tau A_1+I_d&\tau A_2\end{bmatrix}_{2d\times2d}.$$
逐块：$(1,1)=I_dA_1+\tau I_d\cdot I_d=A_1+\tau I_d$；$(1,2)=I_dA_2+\tau I_d\cdot0=A_2$；$(2,1)=\tau I_dA_1+I_dI_d=\tau A_1+I_d$；$(2,2)=\tau I_dA_2+I_d\cdot0=\tau A_2$。
第二步，$C^{\mathsf T}=\begin{bmatrix}A_1^{\mathsf T}&I_d\\ A_2^{\mathsf T}&0\end{bmatrix}_{2d\times2d}$ 左乘：
- $(1,1)$：$A_1^{\mathsf T}(A_1+\tau I_d)+I_d(\tau A_1+I_d)=A_1^{\mathsf T}A_1+\tau A_1^{\mathsf T}+\tau A_1+I_d$。
- $(1,2)$：$A_1^{\mathsf T}A_2+I_d(\tau A_2)=(A_1^{\mathsf T}+\tau I_d)A_2$。
- $(2,1)$：$A_2^{\mathsf T}(A_1+\tau I_d)+0=A_2^{\mathsf T}(A_1+\tau I_d)$。
- $(2,2)$：$A_2^{\mathsf T}A_2+0=A_2^{\mathsf T}A_2$。
合并即 (1.1)。∎
（符号验证：`check_blocks.py` A1（$d=1$）、A2（$d=2$）。）

**推论 1.2.** $C^{\mathsf T}G_\tau C=G_\tau$ 等价于四个矩阵方程
$$\mathrm{(I,I)}:\ A_1^{\mathsf T}A_1+\tau(A_1^{\mathsf T}+A_1)=0,\quad
\mathrm{(I,II)}:\ (A_1^{\mathsf T}+\tau I)A_2=\tau I,$$
$$\mathrm{(II,I)}:\ A_2^{\mathsf T}(A_1+\tau I)=\tau I,\quad
\mathrm{(II,II)}:\ A_2^{\mathsf T}A_2=I. \tag{1.2}$$
$(I,II)$ 与 $(II,I)$ 互为转置（取转置：$A_2^{\mathsf T}(A_1+\tau I)=\tau I$ ✓），故独立方程 3 个。

---

## 2. 欧氏情形（$\tau=0$）：P1

**Theorem 2.** $C^{\mathsf T}C=I_{2d}\iff A_1=0\ \wedge\ A_2\in O(d)$。

**证明.** $\tau=0$ 时 $G_0=I$，(1.1) 给出
$$C^{\mathsf T}C=\begin{bmatrix}A_1^{\mathsf T}A_1+I&A_1^{\mathsf T}A_2\\ A_2^{\mathsf T}A_1&A_2^{\mathsf T}A_2\end{bmatrix}.$$
$(\Rightarrow)$ 等于 $I$ ⇒ $(1,1)$：$A_1^{\mathsf T}A_1=0$。取迹：$\operatorname{tr}(A_1^{\mathsf T}A_1)=\sum_{ij}(A_1)_{ij}^2=\|A_1\|_F^2=0$，实数域上 ⇒ $A_1=0$。$(2,2)$：$A_2^{\mathsf T}A_2=I$ ⇒ $A_2\in O(d)$。
$(\Leftarrow)$ $A_1=0$ ⇒ $(1,1)=I$、$(1,2)=(2,1)=0$；$A_2^{\mathsf T}A_2=I$ ⇒ $(2,2)=I$。∎

**注 2.1（实数域必要）.** 复矩阵下 $A_1^{\mathsf T}A_1=0$ 有非零解（如 $A_1=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ 用 $\mathsf T$）。若用共轭转置则需 $A_2\in U(d)$。原稿未声明域，须补。

**注 2.2（自由度）.** 解集 $\{0\}\times O(d)$，$\dim O(d)=d(d-1)/2$。$d=1$：$O(1)=\{\pm1\}$，两个点。

---

## 3. Theorem 3：闭式 defect 与充要刻画

### 3.1 闭式 defect（P2）

**Lemma 3.1.** 设 $A_1=\tau(A_2-I_d)$。记 $D:=A_2^{\mathsf T}A_2-I_d\in\mathbb R^{d\times d}$（对称）。则
$$C^{\mathsf T}G_\tau C-G_\tau=\begin{bmatrix}\tau I_d\\ I_d\end{bmatrix}_{2d\times d}D\begin{bmatrix}\tau I_d&I_d\end{bmatrix}_{d\times2d}
=\begin{bmatrix}\tau^2D&\tau D\\ \tau D&D\end{bmatrix}_{2d\times2d}. \tag{3.1}$$

**证明.** 由 (1.1) 减去 $G_\tau$，逐块代入 $A_1=\tau(A_2-I)$：
- $(2,2)$：$A_2^{\mathsf T}A_2-I=D$。
- $(1,2)$：$(A_1^{\mathsf T}+\tau I)A_2-\tau I=\big(\tau(A_2^{\mathsf T}-I)+\tau I\big)A_2-\tau I=\tau A_2^{\mathsf T}A_2-\tau I=\tau D$。
- $(2,1)$：$(1,2)$ 的转置 $=\tau D^{\mathsf T}=\tau D$（$D$ 对称）。
- $(1,1)$：$A_1^{\mathsf T}A_1+\tau(A_1^{\mathsf T}+A_1)=\tau^2(A_2^{\mathsf T}-I)(A_2-I)+\tau^2\big((A_2^{\mathsf T}-I)+(A_2-I)\big)$
  $=\tau^2\big[A_2^{\mathsf T}A_2-A_2^{\mathsf T}-A_2+I+A_2^{\mathsf T}-I+A_2-I\big]=\tau^2(A_2^{\mathsf T}A_2-I)=\tau^2D$。
右端 $\begin{bmatrix}\tau I\\ I\end{bmatrix}D[\tau I\ \ I]$ 逐块即 $\tau^2D,\tau D,\tau D,D$。∎

（符号验证 B1–B3：$d=1,2,3$，`sympy.simplify` 差为零矩阵。）

### 3.2 Theorem 3（T3）

**Theorem 3.** $C^{\mathsf T}G_\tau C=G_\tau\iff A_2^{\mathsf T}A_2=I_d\ \wedge\ A_1=\tau(A_2-I_d)$。

**证明（$\Leftarrow$）.** 若 $A_2^{\mathsf T}A_2=I$ 则 $D=0$，由 Lemma 3.1 defect $=0$。

**证明（$\Rightarrow$）.** 设 defect $=0$。由 (1.2) 的 $(II,II)$ 块：$A_2^{\mathsf T}A_2=I$。于是 $A_2$ 可逆且 $A_2^{-1}=A_2^{\mathsf T}$。
写 $A_1=\tau(A_2-I)+E$，$E\in\mathbb R^{d\times d}$。由 (1.1) 的 $(I,II)$ 块：
$$(A_1^{\mathsf T}+\tau I)A_2-\tau I=\big(\tau(A_2^{\mathsf T}-I)+E^{\mathsf T}+\tau I\big)A_2-\tau I=\tau A_2^{\mathsf T}A_2+E^{\mathsf T}A_2-\tau I=E^{\mathsf T}A_2 .$$
defect $=0$ ⇒ $E^{\mathsf T}A_2=0$ ⇒ $E^{\mathsf T}=0$（右乘 $A_2^{-1}$）⇒ $E=0$ ⇒ $A_1=\tau(A_2-I)$。∎

**注 3.2.** 此证明用到 $(II,II)$ 与 $(I,II)$ 两块；$(I,I)$ 块由 Lemma 3.1 自动满足（$\tau^2D=0$）。原稿缺口 G1 由此填平。

### 3.3 解集（P3）

**Corollary 3.3.** 映射 $\Phi:O(d)\to\{C:C^{\mathsf T}G_\tau C=G_\tau\}$，$\Phi(Q)=\begin{bmatrix}\tau(Q-I)&Q\\ I&0\end{bmatrix}$ 是双射；解集微分同胚于 $O(d)$，$\dim=d(d-1)/2$。
**证明.** 单射：$C$ 的右上块即 $A_2=Q$。满射：Thm 3。光滑性显然。∎

**Corollary 3.4.** 若 $\tau\neq0$ 且 $Q\neq I$，则 $A_1=\tau(Q-I)\neq0$（两条 lag 均非零）。若 $\tau=0$，$A_1\equiv0$。

### 3.4 与正交矩阵相似（P4）

**Proposition 3.5.** 设 $C^{\mathsf T}G_\tau C=G_\tau$，$|\tau|<1$，$R=G_\tau^{1/2}$（对称正定）。则
(i) $O:=RCR^{-1}$ 满足 $O^{\mathsf T}O=I_{2d}$；
(ii) $C=R^{-1}OR$ 可对角化（$\mathbb C$ 上），谱 $\{\lambda\}$ 满足 $|\lambda|=1$；
(iii) $\det C=\pm1$；
(iv) 对任意 $p_1$，$p_t^{\mathsf T}G_\tau p_t=p_1^{\mathsf T}G_\tau p_1$，$\|p_t\|_{G_\tau}$ 恒定。

**证明.** (i) $O^{\mathsf T}O=R^{-\mathsf T}C^{\mathsf T}R^{\mathsf T}RCR^{-1}$。$R^{\mathsf T}=R$，$R^2=G_\tau$，故 $R^{\mathsf T}R=G_\tau$，于是
$O^{\mathsf T}O=R^{-1}C^{\mathsf T}G_\tau CR^{-1}=R^{-1}G_\tau R^{-1}=R^{-1}R^2R^{-1}=I$。
(ii) $O$ 实正交 ⇒ 正规 ⇒ 酉可对角化，特征值模 1；$C$ 与 $O$ 相似，谱相同。
(iii) $\det(C)^2\det G_\tau=\det G_\tau$，$\det G_\tau=(1-\tau^2)^d\neq0$ ⇒ $\det C=\pm1$（也可由 $C=(\det R^{-1})(\det O)(\det R)$）。
(iv) $p_t=C^{t-1}p_1$；$p_t^{\mathsf T}G_\tau p_t=p_1^{\mathsf T}(C^{t-1})^{\mathsf T}G_\tau C^{t-1}p_1=p_1^{\mathsf T}G_\tau p_1$（归纳用 $C^{\mathsf T}G_\tau C=G_\tau$）。∎

**Corollary 3.6.** $\det C=(-1)^d\det A_2=\pm1$ 与 (iii) 一致（$A_2\in O(d)$）。

### 3.5 边界 $|\tau|=1$（P5）

**Proposition 3.7.** $|\tau|<1$ 时族内 $C$ 恒可对角化；$|\tau|=1$ 时等价式仍代数成立，但可有 Jordan 块且轨道无界。
**证明.**
（a）$|\tau|<1$：Prop 3.5(ii)。
（b）$|\tau|=1$：等价式的代数证明（§3.2）不依赖 $|\tau|<1$，故仍成立。取 $d=1$、$\tau=1$、$Q=-1$，则 $A_2=-1$、$A_1=\tau(A_2-I)=1\cdot(-2)=-2$，
$C=\begin{bmatrix}-2&-1\\1&0\end{bmatrix}$，特征多项式 $\lambda^2+2\lambda+1=(\lambda+1)^2$。
$C+I=\begin{bmatrix}-1&-1\\1&1\end{bmatrix}$，$\operatorname{rank}=1<2$ ⇒ 几何重数 $1<$ 代数重数 $2$ ⇒ **不可对角化**。
（c）无界性：同一 $C$，取 $(x_0,x_{-1})=(1,0)$。递推 $x_{t+1}=-2x_t-x_{t-1}$ 的通解 $x_t=(a+bt)(-1)^t$；初值给 $a=1$、$a+b=0\Rightarrow b=-1$，故 $x_t=(1-t)(-1)^t$，$|x_t|=t-1\to\infty$。∎
（数值 H3：$\operatorname{rank}(C+I)=1$；$|x|$ 线性增长。）

**注 3.8.** 这也说明 $G_\tau$ 在 $|\tau|=1$ 半正定（秩 $d$，核 $\{(u,\mp u)\}$），"$G_\tau$-能量守恒"只给半范数，不控制 $\|p_t\|$。

### 3.6 共线性（P6）

**Proposition 3.9.** 在族内，$\exists c\in\mathbb R:\ A_1=cA_2\iff Q\in\{I,-I\}$。
**证明.** $A_1=\tau(Q-I)$、$A_2=Q$。
- $Q=I$：$A_1=0=cA_2$（$c=0$）。
- $Q=-I$：$A_1=-2\tau I=2\tau A_2$（$c=2\tau$）。
- 一般：$\tau(Q-I)=cQ\Rightarrow(\tau-c)Q=\tau I$。若 $c=\tau$ 则 $0=\tau I$ 矛盾（$\tau\neq0$）或 $Q$ 无解；故 $Q=\frac{\tau}{\tau-c}I$。$Q$ 正交 ⇒ $\big|\frac{\tau}{\tau-c}\big|=1$ ⇒ $\tau=\pm(\tau-c)$ ⇒ $c=0$（$Q=I$）或 $c=2\tau$（$Q=-I$）。∎
（$d=1$ 时 $O(1)=\{\pm1\}$，结论退化为平凡；$d\ge2$ 时非平凡。数值 H5：$d\in\{2,3\}$ 各 100 个随机正交 $Q$、2 个 $\tau$，共 400 个族成员无一满足 $A_1=cA_2$。）

---

## 4. $G_\tau$ 的度量结构

### 4.1 谱、逆、行列式、条件数（G1）

**Proposition 4.1.** 记 $J=\begin{bmatrix}0&I_d\\ I_d&0\end{bmatrix}$，$G_\tau=I_{2d}+\tau J$。
(i) $J^2=I_{2d}$，$\operatorname{spec}(J)=\{+1\ (\text{重数 }d),\ -1\ (\text{重数 }d)\}$，特征向量 $(u,u)$ 与 $(u,-u)$。
(ii) $\operatorname{spec}(G_\tau)=\{1+\tau,\ 1-\tau\}$，各重数 $d$。故 $G_\tau\succ0\iff|\tau|<1$。
(iii) $G_\tau^{-1}=\frac{1}{1-\tau^2}\begin{bmatrix}I&-\tau I\\-\tau I&I\end{bmatrix}$，$\det G_\tau=(1-\tau^2)^d$。
(iv) $\kappa_2(G_\tau)=\frac{1+|\tau|}{1-|\tau|}$。
(v) $G_\tau=I+\tau J$ 关于 $\tau$ 仿射；$G_\tau-G_{\tau'}=(\tau-\tau')J$ 不定（$J$ 有 $\pm1$）⇒ **无 Loewner 单调性**。
(vi) $\tau\to\pm1$：$G_{\pm1}$ 半正定、秩 $d$、$\ker=\{(u,\mp u)\}$，$\det\to0$。

**证明.** (i) $J^2=I$；$J(u,u)^{\mathsf T}=(u,u)^{\mathsf T}$、$J(u,-u)^{\mathsf T}=-(u,-u)^{\mathsf T}$。(ii) $G_\tau$ 与 $J$ 同时块对角化（$J$ 的特征基下 $G_\tau=\operatorname{diag}(1+\tau,1-\tau)$ 各 $d$ 重）。(iii) 直接乘：$\begin{bmatrix}I&\tau I\\\tau I&I\end{bmatrix}\begin{bmatrix}I&-\tau I\\-\tau I&I\end{bmatrix}=\begin{bmatrix}I-\tau^2&0\\0&I-\tau^2\end{bmatrix}=(1-\tau^2)I$。(iv) 由 (ii)。(v) $J$ 的特征值 $\pm1$ ⇒ $(\tau-\tau')J$ 的特征值 $\pm(\tau-\tau')$ 异号。(vi) 代入 $\tau=\pm1$。∎
（数值 I1, I2, I6。）

### 4.2 和差分解、平方根、白化（G2/G3）

**Proposition 4.2.** 对 $p=(x,y)\in\mathbb R^d\oplus\mathbb R^d$：
(i) $p^{\mathsf T}G_\tau p=\|x\|^2+2\tau x\cdot y+\|y\|^2=\frac{1+\tau}{2}\|x+y\|^2+\frac{1-\tau}{2}\|x-y\|^2$。
(ii) $R=G_\tau^{1/2}=\begin{bmatrix}aI&bI\\bI&aI\end{bmatrix}$，$a=\frac{\sqrt{1+\tau}+\sqrt{1-\tau}}{2}$，$b=\frac{\sqrt{1+\tau}-\sqrt{1-\tau}}{2}$，满足 $R^2=G_\tau$、$a^2+b^2=1$、$2ab=\tau$。
(iii) 令 $q=Rp$，则 $\|q\|^2=p^{\mathsf T}G_\tau p$。
(iv) 对族内 $C$，$O=RCR^{-1}\in O(2d)$（Prop 3.5(i)）。

**证明.** (i) 展开：$\frac{1+\tau}{2}(\|x\|^2+2x\cdot y+\|y\|^2)+\frac{1-\tau}{2}(\|x\|^2-2x\cdot y+\|y\|^2)=\|x\|^2+\|y\|^2+[(1+\tau)-(1-\tau)]x\cdot y$ ✓。
(ii) $R^2=\begin{bmatrix}(a^2+b^2)I&2abI\\2abI&(a^2+b^2)I\end{bmatrix}$，故只需 $a^2+b^2=1$、$2ab=\tau$。直接计算：
$$a^2=\frac{(1+\tau)+(1-\tau)+2\sqrt{(1+\tau)(1-\tau)}}{4}=\frac{1+\sqrt{1-\tau^2}}{2},\qquad
b^2=\frac{1-\sqrt{1-\tau^2}}{2},$$
故 $a^2+b^2=1$；又 $2ab=\frac{1}{2}\big[(1+\tau)-(1-\tau)\big]=\tau$。于是 $R^2=\begin{bmatrix}I&\tau I\\\tau I&I\end{bmatrix}=G_\tau$。
(iii) $q^{\mathsf T}q=p^{\mathsf T}R^{\mathsf T}Rp=p^{\mathsf T}R^2p=p^{\mathsf T}G_\tau p$。
(iv) Prop 3.5(i)。∎

（数值 I3, I4, I5。）

**注 4.3（共享白化的含义）.** $R$ 只依赖 $\tau$，对整个 $Q$-族**同一个** $R$；在 $q=Rp$ 坐标下族变成欧氏正交，度量变成 $I$。所以"共享几何"在数学上就是"存在一个与 $Q$ 无关的线性坐标变换，使整族同时变成欧氏等距"。

### 4.3 轨道能量与自核常数（G4）

**Proposition 4.4.** 设 $C^{\mathsf T}G_\tau C=G_\tau$，$p_t=C^{t-1}p_1$，$s_\tau^2:=p_1^{\mathsf T}G_\tau p_1$。
(i) $p_t^{\mathsf T}G_\tau p_t\equiv s_\tau^2$（$\forall t\ge1$）。
(ii) 对 $K_{2,G}(p,q)=\exp(p^{\mathsf T}G_\tau q)$，$\kappa_t=K_{2,G}(p_t,p_t)=e^{s_\tau^2}\equiv e^\beta$，$\beta:=s_\tau^2$。
(iii) 若 $p_1\neq0$ 且 $|\tau|<1$，则 $s_\tau>0$；归一化 $\bar p=p/s_\tau$ 后 $\bar p^{\mathsf T}G_\tau\bar p=1$、$\beta=1$、$\kappa\equiv e$。
(iv) 对**线性**度量核 $K(p,q)=p^{\mathsf T}G_\tau q$，同样 $\kappa_t\equiv s_\tau^2$（但数值 $\neq e^{s_\tau^2}$）。

**证明.** (i) Prop 3.5(iv)。(ii) 代入 (i)。(iii) $G_\tau\succ0$ 且 $p_1\neq0$ ⇒ $s_\tau^2>0$。(iv) 直接代入。∎

**注 4.5.** 原稿 `app:geometry` 的"自核 $=e$"是 (iii) 的 $\beta=1$ 特例；spec 的 $e^\beta$ 中 $\beta=p_t^{\mathsf T}G_\tau p_t$（常数）。原稿未定义 $\beta$（D1 R-16）；本审查取 $\beta=s_\tau^2$。

### 4.4 重参数化律（G5）

**Proposition 4.6.** 设 $S\in\mathbb R^{2d\times2d}$ 可逆，坐标变换 $p\mapsto q=Sp$（即 $p=S^{-1}q$）。则
(i) 动力学 $C\mapsto C_q=SCS^{-1}$；
(ii) 度量 $G_\tau\mapsto G_q=S^{-\mathsf T}G_\tau S^{-1}$（$(0,2)$ 型张量）；
(iii) $C_q^{\mathsf T}G_qC_q=G_q\iff C^{\mathsf T}G_\tau C=G_\tau$；
(iv) 逆度量 $G^{-1}\mapsto SG^{-1}S^{\mathsf T}$。

**证明.** (i) $q_{t+1}=Sp_{t+1}=SCp_t=SCS^{-1}q_t$。(ii) $q^{\mathsf T}G_qq=p^{\mathsf T}G_\tau p$ 对所有 $p$ ⇔ $S^{\mathsf T}G_qS=G_\tau$ ⇔ $G_q=S^{-\mathsf T}G_\tau S^{-1}$。(iii) 代入：$C_q^{\mathsf T}G_qC_q=S^{-\mathsf T}C^{\mathsf T}S^{\mathsf T}S^{-\mathsf T}G_\tau S^{-1}SCS^{-1}=S^{-\mathsf T}C^{\mathsf T}G_\tau CS^{-1}$，等于 $G_q=S^{-\mathsf T}G_\tau S^{-1}$ ⇔ $C^{\mathsf T}G_\tau C=G_\tau$。(iv) 取逆。∎

**注 4.7（易错点）.** 常见错误是把 $G$ 当作协变张量写成 $S^{\mathsf T}G_\tau S$——那对应的是**对偶**坐标（$q=S^{-\mathsf T}p$）。本审查在 `check_blocks.py` I5/数值原型中确认：只有 $S^{-\mathsf T}G_\tau S^{-1}$ 才使等距性保持。引用时必须写清方向。

### 4.5 三类度量之辨（G6）

**Proposition 4.8.** $G_\tau$ 是状态空间 $\mathbb R^{2d}$ 上的对称正定双线性型；它不是
(a) 参数空间 $\Theta$ 上的度量（不存在 $\Theta$ 与 $\dim\Theta=\dim G_\tau$ 的对应；$\tau$ 是族标号）；
(b) Fisher 型（Fisher 是 $\mathbb E[\partial_i\log p\,\partial_j\log p]$，定义在参数上，且随分布变）；
(c) 数据协方差（$G_\tau$ 不含 $\{p_t\}$，是先验固定的）。
**证明.** (a)(b)(c) 均为对象空间/依赖关系的否定性陈述：$G_\tau$ 的自变量是 $p\in\mathbb R^{2d}$，参数化只通过标量 $\tau$；其定义不含数据。故不是上述三类之一（除 $\tau=0$ 时退化为坐标欧氏）。∎

**注 4.9.** 形式上 $G_\tau$ 与 $2\times2$ 相关系数矩阵同构，但那是**状态块**之间的耦合系数，不是参数相关。故"形式相似"不构成"几何等价"。

### 4.6 公共不变型唯一（G7）

**Theorem 4.10.** 设 $G\in\mathbb R^{2d\times2d}$ 对称，且对**所有** $Q\in O(d)$ 有 $C_Q^{\mathsf T}GC_Q=G$（$C_Q=\begin{bmatrix}\tau(Q-I)&Q\\ I&0\end{bmatrix}$）。则 $G=\rho G_\tau$，$\rho\in\mathbb R$；若 $G\succ0$ 则 $\rho>0$。

**证明.** 分三步。
**Step 1（$Q=I$）.** $C_I=\begin{bmatrix}0&I\\I&0\end{bmatrix}$。写 $G=\begin{bmatrix}P&R\\ R^{\mathsf T}&S\end{bmatrix}$（$P,S$ 对称）。$C_I^{\mathsf T}GC_I=\begin{bmatrix}S&R^{\mathsf T}\\ R&P\end{bmatrix}$。等于 $G$ ⇒ $S=P$、$R=R^{\mathsf T}$，故 $G=\begin{bmatrix}P&R\\R&P\end{bmatrix}$，$P,R$ 对称。
**Step 2（$(2,2)$ 块）.** 对一般 $Q$，$C_Q$ 的 $(2,2)$ 块为 $Q^{\mathsf T}PQ$，须等于 $P$：$Q^{\mathsf T}PQ=P\ \forall Q\in O(d)$。取符号对角阵 $Q=\operatorname{diag}(s_1,\dots,s_d)$：$(Q^{\mathsf T}PQ)_{ij}=s_is_jP_{ij}=P_{ij}$ ⇒ 对 $i\neq j$ 取 $s_i=-s_j$ 得 $P_{ij}=0$；再取置换阵得对角元相等。故 $P=pI_d$。
**Step 3（$(1,2)$ 块）.** 取一般 $Q$（$Q-I$ 可逆，例如非平凡旋转）。由 $C_Q^{\mathsf T}GC_Q$ 的 $(1,2)$ 块为 $A_1^{\mathsf T}PA_2+RA_2$，代入 $A_1=\tau(Q-I)$、$A_2=Q$、$P=pI$，令其等于 $G$ 的 $(1,2)$ 块 $R$：
$$p\tau(Q^{\mathsf T}-I)Q+RQ=R .$$
用 $Q^{\mathsf T}Q=I$ 得 $(Q^{\mathsf T}-I)Q=I-Q$，故 $p\tau(I-Q)+R(Q-I)=0$，即
$$(R-p\tau I_d)(Q-I_d)=0\quad\text{对一切 }Q\text{ 成立}\ \Rightarrow\ R=p\tau I_d$$
（因 $Q-I$ 可取可逆）。
**合并**：$G=\begin{bmatrix}pI&p\tau I\\p\tau I&pI\end{bmatrix}=pG_\tau$。∎
（数值 J1/J2：整族公共不变型维数 1；单成员 $d=2,Q=I$ 维数 6、一般点 3。）

**Corollary 4.11.** 对**单个**成员，不变型空间维数可以 $>1$；例如 $d=1,Q=I$（$C$ 为交换阵）时为 2 维（$G=\begin{bmatrix}a&b\\b&a\end{bmatrix}$）。故"$G_\tau$ 唯一"只能对整族陈述。

---

## 5. 统一预算

### 5.1 $B_Q$ 恒等式（B1）

**Theorem 5.1.** 设 $A_2=Q\in O(d)$、$A_1=\tau(Q-I)$、$B_Q=[A_1\ A_2]\in\mathbb R^{d\times2d}$。则
$$B_QG_\tau^{-1}B_Q^{\mathsf T}=\frac{1}{1-\tau^2}I_d . \tag{5.1}$$

**证明（含转置方向）.** 由 Prop 4.1(iii)，
$$B_QG_\tau^{-1}=\frac{1}{1-\tau^2}\big[\tau(Q-I),\,Q\big]\begin{bmatrix}I&-\tau I\\-\tau I&I\end{bmatrix}
=\frac{1}{1-\tau^2}\big[\tau(Q-I)-\tau Q,\ -\tau^2(Q-I)+Q\big].$$
第一分量：$\tau Q-\tau I-\tau Q=-\tau I$。第二分量：$-\tau^2Q+\tau^2I+Q=(1-\tau^2)Q+\tau^2I$。故
$$B_QG_\tau^{-1}=\frac{1}{1-\tau^2}\big[-\tau I_d,\ (1-\tau^2)Q+\tau^2I_d\big].$$
右乘 $B_Q^{\mathsf T}=\begin{bmatrix}\tau(Q^{\mathsf T}-I)\\ Q^{\mathsf T}\end{bmatrix}\in\mathbb R^{2d\times d}$（注意：$B_Q$ 是 $d\times2d$，$B_Q^{\mathsf T}$ 是 $2d\times d$；上下两块各 $d\times d$）：
$$(-\tau I)\cdot\tau(Q^{\mathsf T}-I)+\big((1-\tau^2)Q+\tau^2I\big)Q^{\mathsf T}
=-\tau^2Q^{\mathsf T}+\tau^2I+(1-\tau^2)QQ^{\mathsf T}+\tau^2Q^{\mathsf T}.$$
用 $QQ^{\mathsf T}=I$（$Q$ 正交）：$=-\tau^2Q^{\mathsf T}+\tau^2I+(1-\tau^2)I+\tau^2Q^{\mathsf T}=I$。再除 $1-\tau^2$。∎

**注 5.2.** $(1-\tau^2)Q+\tau^2I$ 中的 $\tau^2I$ 是**关键项**，漏掉将得到错误结论（D1 R-14）。$d$ 维时右端是 $I_d$，取迹得 $d$。

### 5.2 表示与 HS 范数（B2）

**Theorem 5.3.** 设 $K(p,q)=\exp(p^{\mathsf T}G_\tau q)$，$\phi_G(p)=\bigoplus_{m\ge0}(Rp)^{\otimes m}/\sqrt{m!}$，$R=G_\tau^{1/2}$。定义 $W_g$ 在一次块上为 $B_QR^{-1}\in\mathbb R^{d\times2d}$、其余为 0。则
(i) $W_g\phi_G(p)=B_Qp$ 对所有 $p$；
(ii) $\|W_g\|_{\mathrm{HS}}^2=\|B_QR^{-1}\|_F^2=\dfrac{d}{1-\tau^2}$，与 $Q$ 无关。

**证明.** (i) 一次块为 $Rp$；$W_g(Rp)=B_QR^{-1}Rp=B_Qp$；更高次块 $W_g=0$。
(ii) $\|W_g\|^2_{\mathrm{HS}}=\sum_m\|W_g|_{m}\|_F^2=\|B_QR^{-1}\|_F^2$（其余块 0）。
$\|B_QR^{-1}\|_F^2=\operatorname{tr}((B_QR^{-1})(B_QR^{-1})^{\mathsf T})=\operatorname{tr}(B_QR^{-1}R^{-\mathsf T}B_Q^{\mathsf T})$。$R$ 对称 ⇒ $R^{-\mathsf T}=R^{-1}$ ⇒ $=\operatorname{tr}(B_QR^{-2}B_Q^{\mathsf T})=\operatorname{tr}(B_QG_\tau^{-1}B_Q^{\mathsf T})=\operatorname{tr}\big(\frac{1}{1-\tau^2}I_d\big)=\frac{d}{1-\tau^2}$。∎

**注 5.4.** 核 $\exp(p^{\mathsf T}G_\tau q)$ 的 PSD 性：$G_\tau\succ0$，$\exp$ 为 Gaussian 核的核函数（可写为 $\langle\phi_G(p),\phi_G(q)\rangle$，内积收敛因 $\sum\|p\|^{2m}/m!$ 有限）。故 $\kappa_t=e^{s_\tau^2}<\infty$。

### 5.3 `thm:budget` 的独立重推

**Lemma 5.5.** 设 $\{y_t\}$ 由 HS 算子 $W_g$ 精确实现（$y_t=W_g\phi_t$），$\kappa_t=\langle\phi_t,\phi_t\rangle>0$，source-normalized CKD（$c_t=1/\kappa_t$，$A=L$）的在线参数 $W_t=\sum_{s\le t}(r_s/\kappa_s)\phi_s^*$，$W_0=0$，$r_t=y_t-W_{t-1}\phi_t$。则对每个 $N$
$$\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|^2-\|W_g-W_N\|^2\le\|W_g\|^2. \tag{5.2}$$

**证明.** 见 `statement.md` §5.4 的五步；此处补维度/结构核对：
- $\phi_t\in\mathcal H$，$W_t:\mathcal H\to\mathbb R^d$ 是有限秩 HS（$\le t$ 个秩一算子之和），$E_t=W_g-W_t$ HS。
- $P_t=I-\nu_t\nu_t^*$，$\nu_t=\phi_t/\sqrt{\kappa_t}$，$\|\nu_t\|^2=\kappa_t/\kappa_t=1$ ⇒ $P_t^2=P_t=P_t^*$。
- $r_t=E_{t-1}\phi_t$（因 $W_g\phi_t=y_t$）；$W_t-W_{t-1}=r_t\phi_t^*/\kappa_t=E_{t-1}\phi_t\phi_t^*/\kappa_t$ ⇒ $E_t=E_{t-1}(I-\phi_t\phi_t^*/\kappa_t)=E_{t-1}P_t$。
- $\|E_{t-1}\|^2-\|E_t\|^2=\|E_{t-1}\|^2-\|E_{t-1}P_t\|^2=\|E_{t-1}(I-P_t)\|^2=\|E_{t-1}\nu_t\nu_t^*\|^2=\|E_{t-1}\nu_t\|^2=\|r_t\|^2/\kappa_t$（用 $I-P_t=\nu_t\nu_t^*$ 与 $\|\nu_t\|=1$）。
- 望远镜求和。∎

**注 5.6.** 不需要 $W_g$ 有限秩；只需 $\|W_g\|_{\mathrm{HS}}<\infty$。$\|E_N\|^2$ 单调不增 ⇒ $\Delta=\lim_N\|E_N\|^2$ 存在且 $\ge0$。

### 5.4 统一预算（B3）

**Theorem 5.7.** 在 Theorem 5.3 的设定下（$|\tau|<1$、$p_1\neq0$、$s_\tau^2=p_1^{\mathsf T}G_\tau p_1$、$K=\exp(p^{\mathsf T}G_\tau q)$、$A=L$），对每个 $N$：
$$\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|^2-\|W_g-W_N\|^2\le\frac{d}{1-\tau^2}, \tag{5.3}$$
$$\sum_{t\ge1}\|r_t\|^2\le e^{s_\tau^2}\frac{d}{1-\tau^2},\qquad\|r_t\|\to0. \tag{5.4}$$
**证明.** 逐条满足 Lemma 5.5 的假设：
(1) $y_t=B_Qp_t=W_g\phi_G(p_t)$（Thm 5.3(i)）；
(2) $\kappa_t=K(p_t,p_t)=e^{p_t^{\mathsf T}G_\tau p_t}=e^{s_\tau^2}$（Prop 4.4）；
(3) $\|W_g\|_{\mathrm{HS}}^2=d/(1-\tau^2)<\infty$（Thm 5.3(ii)）。
代入 (5.2) 得 (5.3)；乘以 $\kappa_{\max}=e^{s_\tau^2}$ 并用 $\sum\|r_t\|^2/\kappa_t\ge\frac{1}{\kappa_{\max}}\sum\|r_t\|^2$ 得 (5.4) 的第一式；部分和单调有界 ⇒ 级数收敛 ⇒ $\|r_t\|\to0$。∎

**Corollary 5.8（对 $Q$ 一致）.** (5.3)(5.4) 的右端只依赖 $(d,\tau,s_\tau)$，与 $Q$ 无关；固定 $p_1$ 时对整族 $\{C_Q\}$ 同界。

**Corollary 5.9（归一化形式）.** 令 $\bar p=p/s_\tau$（$s_\tau>0$）。则 $\bar p_t^{\mathsf T}G_\tau\bar p_t=1$、$\kappa\equiv e$，且 $\sum_{t\ge1}\|\bar r_t\|^2\le\dfrac{e\,d}{1-\tau^2}$。

**Corollary 5.10（前置常数与输出缩放）.** 若核为 $e^{\beta_0}\exp(p^{\mathsf T}G_\tau q)$，则 $\kappa$ 与 $\|W_g\|^2$ 同时乘/除 $e^{\beta_0}$，(5.4) 不变；若 $y\mapsto cy$，则右端乘 $c^2$。

### 5.5 缺口与等号

**Proposition 5.11.** 在 Lemma 5.5 的设定下，$\Delta:=\|W_g\|^2-\sum_{t\ge1}\|r_t\|^2/\kappa_t=\lim_{N\to\infty}\|W_g-W_N\|^2\ \ge0$。等号 $\Delta=0$ 当且仅当 $W_N\to W_g$（算子恢复）。
**证明.** 由 (5.2)，$\|W_g-W_N\|^2=\|W_g\|^2-\sum_{t\le N}\|r_t\|^2/\kappa_t$；右端单调递减（每项 $\ge0$）有下界，故极限存在并等于 $\Delta$。等号条件显然。∎

**注 5.12.** $\Delta$ 可严格为正而 $\|r_t\|\to0$：在族内 $d=1,\tau=0.5,Q=-1$、$p_1=(2,1)/\sqrt7$（此时 $s_\tau^2=1$、$\kappa\equiv e$）的数值例中，$r_t$ 在 $t\approx100$ 达到机器零（$T=400$ 时 $\|r_{400}\|=0$），而 $\Delta\approx0.3863>0$（`check_blocks.py` G3）。这说明**常数自核只消除目标缩放障碍，不保证算子恢复**；与 Task B 的分离现象一致。

---

## 6. `cor:fixedtau` 的极限（C2）

**Proposition 6.1（对角极限合法）.** 固定前缀 $T$，$A=L$（$L_{t,s}=\mathbf 1_{s\le t}K(p_t,p_s)/\kappa_s$，$L_{tt}=1$），$\eta=1$。则深度迭代 $v^{(\ell)}$ 满足 $v^{(T)}=v^*$（固定点），且
$$\|v_T^{(T)}-\bar y_T\|=\|r_T\|.$$
**证明.** 深度误差 $v^{(\ell)}-v^*=(I-L)^\ell(v^{(0)}-v^*)$（`prop:depth` 的线性化；本审查独立：$v^{\ell+1}=v^\ell-L(v^\ell-\hat y)$，固定点 $Lv^*=L\hat y$，相减）。$L$ 单位下三角 ⇒ $I-L$ 严格下三角 ⇒ $(I-L)^T=0$。故 $\ell\ge T$ 时 $v^{(\ell)}=v^*$。又 $v_T^*=W_{T-1}\phi_T=\bar y_T-r_T$。∎

**Corollary 6.2.** 若 Thm 5.7 的假设成立，则 $\lim_{T\to\infty}\|v_T^{(T)}-\bar y_T\|=\lim_T\|r_T\|=0$。
**证明.** Prop 6.1 + Thm 5.7 的 $\|r_t\|\to0$。∎

**注 6.3（仍为 conditional）.** 以上只证明"若注意力实现 $A=L$ 的深度迭代，则极限成立"；原稿未给出该构造的显式 q/k/value 与误差界（`app:geometry` L71–79 只到 $B_QR^{-1}$ 有限范数），也未验证字面 Transformer 的 looped 语义。故 C2 整体 `conditional`。

**注 6.4（不需要算子恢复）.** Cor 6.2 只需 $\|r_T\|\to0$，不需要 $W_T\to W_g$；因此 B 的"残差趋零但算子不恢复"与 `cor:fixedtau` 不矛盾。

---

## 7. 退化清单（逐条结论）

| 情形 | 断言 | 依据 |
|---|---|---|
| $\tau=0$ | $G_0=I$；族 $=\{A_1=0,A_2\in O(d)\}$ | Thm 2 / 3 |
| $\tau=0,d=1$ | 仅 $x_{t+1}=\pm x_{t-1}$ | $O(1)=\{\pm1\}$ |
| $p_1=0$ | $s_\tau=0$，归一化无定义；轨道恒 0 | Prop 4.4(iii) |
| $A_2=I$ | $A_1=0$；$C$ 交换块，$\lambda=\pm1$ 各 $d$ 重，可对角化 | Prop 3.5 |
| $A_2=-I$ | $A_1=-2\tau I$；$\lambda=-\tau\pm i\sqrt{1-\tau^2}$，$|\lambda|=1$ | $d=1$ 直接算；一般由 Prop 3.5 |
| $|\tau|\to1$ | $G_\tau$ 秩 $d$；$\operatorname{cond}\to\infty$；预算常数 $\to\infty$ | Prop 4.1 |
| $\tau=1,Q=-I$ | $C$ 不可对角化，轨道 $\sim t$ | Prop 3.7 |
| 零 lag | $C$ 幂零，不在族内 | 直接算 |
| 非正规 $A_1$ | 必不在族内（$A_1$ 是正交 $A_2$ 的多项式 ⇒ 正规） | Thm 3 |
| 复矩阵 | 原命题形式不成立，须共轭转置 | 注 2.1 |

---

## 8. 与数值检查的对应

| 证明 | 检查 ID |
|---|---|
| Lemma 1 / 推论 1.2 | A1, A2 |
| Lemma 3.1 | B1, B2, B3 |
| Thm 3 正向 | C-*（$3\times4\times5$ 例，精确有理） |
| Thm 3 反向 | D1, D2, D3, D4 |
| Thm 2 | H1, H2 |
| Prop 3.5 | H4 |
| Prop 3.7 | H3 |
| Prop 3.9 | H5 |
| Prop 4.1 | I1, I2, I6 |
| Prop 4.2 | I3, I4, I5 |
| Prop 4.4 | F-* |
| Prop 4.6 | I5（$S=R$ 特例）+ 原型 |
| Thm 4.10 | J1, J2 |
| Thm 5.1 | E-* |
| Thm 5.3 | E-*, G-* |
| Thm 5.7 | G-* |
| Prop 5.11 | G2（单调性）、G3（族内正缺口单例） |
| Table 1 重建（sanity） | K1 |
