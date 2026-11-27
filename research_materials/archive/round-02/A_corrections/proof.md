# R02 · Task A — proof

> 配套 `statement.md`。每条编号一致。所有证明从定义出发、逐步可检查；
> `check_corrections.py` 的 `[C-…]` 只作代数见证，不替代证明。
> 记号同 `statement.md` §0：$A$ 因果（下三角），$D_A=\operatorname{diag}(A)$，$B_A=A-D_A$，
> $\hat y_s=y_s\ (s\le T-1)$，(H) 为 $A_{tt}>0$，Eq. (7′) 为 $v^{\ell+1}=v^\ell-\eta(Av^\ell-B_A\hat y)$。

---

## 1. A1 — 固定点与标量目标

### 1.1 A1-P1（固定点 = 线性系统的解）

**命题.** 设 $A\in\mathbb R^{T\times T}$ 可逆，$b\in\mathbb R^T$，$\eta\ne0$。映射
$F_\eta(v)=v-\eta(Av-b)$ 的固定点集合为 $\{A^{-1}b\}$。

**证明.**
$F_\eta(v)=v\iff \eta(Av-b)=0\iff Av=b$（$\eta\ne0$）$\iff v=A^{-1}b$。$\square$

对 (7′) 取 $b=B_A\hat y$；由 (H)，$A$ 下三角且对角非零，故可逆，$A^{-1}$ 下三角。
与 $v^0$、$\eta$ 的无关性由上式直接读出。

**闭式.** 设 $A=DKC$，$D=\operatorname{diag}(d)$，$C=\operatorname{diag}(c)$，$d_t,c_t>0$，
$K$ 下三角且 $K_{tt}=\kappa_t$。则 $D_A=D\operatorname{diag}(\kappa)C$（因 $(DKC)_{tt}=d_t\kappa_tc_t$），于是
$$
v^*=A^{-1}(A-D_A)\hat y
=C^{-1}K^{-1}D^{-1}\bigl(DKC-D\operatorname{diag}(\kappa)C\bigr)\hat y
=C^{-1}K^{-1}\bigl(K-\operatorname{diag}(\kappa)\bigr)C\hat y
=\hat y-C^{-1}K^{-1}\operatorname{diag}(\kappa)C\hat y .
$$
最后一步用 $K^{-1}K=I$。$\square$（`[C-A1.15]` 用 3×3 有理实例核对。）

### 1.2 A1-P2（强凸可行性泛函）

**命题.** 设 $A\in\mathbb R^{T\times T}$ 实可逆，$b\in\mathbb R^T$，
$\Phi(v)=\tfrac12\|Av-b\|_2^2$。则

(i) $\nabla\Phi(v)=A^\top(Av-b)$，$\nabla^2\Phi\equiv A^\top A$；

(ii) $A^\top A\succ0$，且 $\lambda_{\min}(A^\top A)=\sigma_{\min}(A)^2>0$；

(iii) $\Phi$ 的唯一整体极小点为 $v^*=A^{-1}b$，$\Phi(v^*)=0$；

(iv) 对任意 $P\succ0$，$\Phi_P(v)=\tfrac12(Av-b)^\top P(Av-b)$ 有同一唯一极小点 $v^*$。

**证明.**
(i) 展开 $\Phi(v)=\tfrac12v^\top A^\top Av-b^\top Av+\tfrac12b^\top b$；求梯度得 $A^\top Av-A^\top b=A^\top(Av-b)$，再求导得 $A^\top A$。

(ii) 对 $x\ne0$：$x^\top A^\top Ax=\|Ax\|^2>0$（$A$ 可逆），故正定；其最小特征值为 $\sigma_{\min}(A)^2$。

(iii) $\nabla\Phi(v)=0\iff A^\top(Av-b)=0$。因 $A$ 可逆，$A^\top$ 单射，故 $\iff Av=b\iff v=v^*$。
由 (ii) $\Phi$ 强凸，故 $v^*$ 是唯一整体极小点。$\Phi(v^*)=\tfrac12\|Av^*-b\|^2=0$。

(iv) $\nabla\Phi_P=A^\top P(Av-b)$，Hessian $A^\top PA\succ0$，同样由 $A^\top P$ 单射得唯一驻点 $v^*$。$\square$

**注（不可省的两点）.** $\Phi(v^*)=0$，所以它是**可行性**泛函，其最优值不携带关于预测质量的信息；
`thm:budget` 的 $\sum_t\|y_t-v_t^*\|^2/\kappa_t$ 是另一对象。另，$\{v^*\}=\arg\min\tfrac12(v-v^*)^\top M(v-v^*)$
对任意 $M\succ0$ 成立，故"存在标量目标"是平凡事实；(S2)/(S3) 与 (S4) 必须分开。

### 1.3 A1-P3（欧氏梯度流的充要条件）

**命题.** $g(v)=Av-b$。TFAE：(i) $\exists\Phi\in C^1(\mathbb R^T),\nabla\Phi=g$；(ii) $A=A^\top$；(iii) $\oint_\gamma g\cdot\mathrm dl=0$ 对一切闭 $C^1$ 曲线。

**证明.**
(ii)$\Rightarrow$(i)：取 $\Phi(v)=\tfrac12v^\top Av-b^\top v$，则 $\nabla\Phi=Av-b$（用 $A=A^\top$）。
(i)$\Rightarrow$(ii)：$\nabla\Phi=g$ 且 $g\in C^\infty$，故 $\Phi\in C^2$；Schwarz 定理给
$\partial_i\partial_j\Phi=\partial_j\partial_i\Phi$，即 $Dg=A$ 对称。
(i)$\Leftrightarrow$(iii)：$\mathbb R^T$ 星形（从而单连通），Poincaré 引理给出"闭 1-形式 $\iff$ 恰当"；
闭性即 $\partial_ig_j=\partial_jg_i\iff A_{ji}=A_{ij}$。$\square$

**环路见证.** $T=2$，$A=\begin{pmatrix}1&0\\ \ell&1\end{pmatrix}$，沿单位正方形逆时针：
$$
\oint g\cdot\mathrm dl=\int_0^1g_1(x,0)\mathrm dx+\int_0^1g_2(1,y)\mathrm dy-\int_0^1g_1(x,1)\mathrm dx-\int_0^1g_2(0,y)\mathrm dy=A_{21}-A_{12}=\ell .
$$
$\ell\ne0$ 时非零，故不存在势（`[C-A1.8]`）。对 $A=L$：$L_{tt}=1$ 而存在非零次对角元，故 $L\ne L^\top$。

### 1.4 A1-P4（任意固定内积下的梯度流）

**命题.** 设 $M\succ0$，$\langle u,w\rangle_M=u^\top Mw$。则下列三条等价：
(a) $\exists\Phi$ 使 $g=M^{-1}\nabla\Phi$；(b) $MA$ 对称；(c) $A$ 关于 $\langle\cdot,\cdot\rangle_M$ 自伴。
此外，(d)「存在某个 $M\succ0$ 使 $MA$ 对称」$\iff$「$A$ 在 $\mathbb R$ 上可对角化」。

**证明.**
(a)$\Leftrightarrow$(b)：$M^{-1}\nabla\Phi=g\iff\nabla\Phi=Mg$，其 Jacobian 为 $MA$，须对称。
(b)$\Leftrightarrow$(c)：$\langle Au,w\rangle_M=u^\top A^\top Mw$，$\langle u,Aw\rangle_M=u^\top MAw$；二者对一切 $u,w$ 相等 $\iff A^\top M=MA$。
(c)$\Rightarrow$(d)：实内积空间上的自伴算子有实谱且可正交对角化（谱定理）。
(d) 的反向：设 $A=P\Lambda P^{-1}$，$\Lambda$ 实对角。取 $M:=P^{-\top}P^{-1}\succ0$，则
$MA=P^{-\top}\Lambda P^{-1}$ 对称。$\square$

**推论（$L$ 的情形）.** $L$ 单位下三角（$L_{tt}=1$），故 $\operatorname{spec}(L)=\{1\}$（$T$ 重）。
若 $L$ 可对角化，则 $L=P\,I\,P^{-1}=I$。因此
$$
L\ne I_T\ \Longrightarrow\ L\ \text{不可对角化}\ \Longrightarrow\ \nexists M\succ0\ \text{使}\ ML\ \text{对称}.
$$

**最小反例.** $T=2$，$L=\begin{pmatrix}1&0\\ \ell&1\end{pmatrix}$，$\ell\ne0$。$M=\begin{pmatrix}m_{11}&m_{12}\\m_{12}&m_{22}\end{pmatrix}$，
$$
ML=\begin{pmatrix}m_{11}+m_{12}\ell&m_{12}\\ m_{12}+m_{22}\ell&m_{22}\end{pmatrix},
$$
对称要求 $m_{12}=m_{12}+m_{22}\ell$，即 $m_{22}\ell=0$，故 $m_{22}=0$，与 $M\succ0$ 矛盾。$\square$
（`[C-A1.9]` 符号化确认；`[C-A1.10]` 确认可对角化时 $M=P^{-\top}P^{-1}$ 有效。）

### 1.5 A1-P5（"自然二次型"不是势）

**命题.** $\Psi(v)=\tfrac12(v-\hat y)^\top A(v-\hat y)$。则 $\nabla\Psi=\tfrac12(A+A^\top)(v-\hat y)$，
驻点集 $Z_\Psi=\{v:(A+A^\top)(v-\hat y)=0\}$。若 $A+A^\top$ 可逆，$Z_\Psi=\{\hat y\}$，而
$$
v^*=\hat y\iff B_A\hat y=0\iff D_A\hat y=0 .
$$
**证明.** 直接求导；$v^*=\hat y\iff A^{-1}B_A\hat y=\hat y\iff B_A\hat y=A\hat y\iff D_A\hat y=0$。$\square$

**实例.** $A=\begin{pmatrix}1&0\\1&1\end{pmatrix}$，$\hat y=(1,0)$：$A+A^\top=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 可逆，
$Z_\Psi=\{(1,0)\}$；而 $v^*=(0,1)$（`[C-A1.11] [C-A1.12]`）。
**注意**：这否定的是**这一个** $\Psi$，不是"任何标量目标"（A1-P2 给出另一个有效的）。

### 1.6 A1-P6（无单调欧氏能量）

**命题.** $e^\ell=v^\ell-v^*$，$V(e)=\|e\|_2^2$。则 $V(e^{\ell+1})=\|(I-\eta A)e^\ell\|^2$，且
$$
\bigl[\forall e\ne0:\ V((I-\eta A)e)<V(e)\bigr]\iff\|I-\eta A\|_2<1 .
$$
**证明.** $e^{\ell+1}=e^\ell-\eta(Ae^\ell)=(I-\eta A)e^\ell$（用 $Av^*=B_A\hat y$）。
$V(e^{\ell+1})=e^{\ell\top}(I-\eta A)^\top(I-\eta A)e^\ell\le\|I-\eta A\|_2^2V(e)$，等号可达于最大奇异向量；
故对一切 $e\ne0$ 严格下降 $\iff$ 最大奇异值 $<1$。$\square$

**与谱半径的关系.** $\rho(I-\eta A)\le\|I-\eta A\|_2$，可严格不等。$A$ 三角时
$\operatorname{spec}(I-\eta A)=\{1-\eta A_{tt}\}$，故收敛 $\iff\max_t|1-\eta A_{tt}|<1$。
实例 $A=\begin{pmatrix}1&0\\2&1\end{pmatrix}$，$\eta=1$：$I-A=\begin{pmatrix}0&0\\-2&0\end{pmatrix}$，$\rho=0$，$\|I-A\|_2=2$；
$e^0=(1,0)\mapsto(0,-2)$，$\|e^1\|=2\|e^0\|$（`[C-A1.13] [C-A1.14]`）。

**注（Lyapunov 对照）.** $\rho<1$ 时离散 Lyapunov 方程
$M-(I-\eta A)^\top M(I-\eta A)=I$ 有唯一解 $M\succ0$，$V_M(e)=e^\top Me$ 沿迭代下降。
故"存在下降的二次型"总成立；有内容的是"该二次型的梯度就是更新方向"（A1-P3/P4）。

### 1.7 A1-R5（$W_t$ 的两种读法）

**定义性恒等式.** $W_t=\sum_{s\le t}c_sr_s\phi_s^*$，故
$$
W_t-W_{t-1}=c_tr_t\phi_t^* .
$$
与 `lem:target` 的递推一致：$h_t-W_{t-1}\phi_t=\kappa_tc_ty_t-\kappa_tc_tv_t^*=\kappa_tc_tr_t$，除以 $\kappa_t$ 得 $c_tr_t$。

- **读法 (a)**："$W_t$ 不是常数序列"$\iff\exists t:r_t\ne0$。由上式，平凡真。
- **读法 (b)**："$W_t$ 无极限"。`thm:budget` 的证明给 $\|W_g-W_t\|_{\mathrm{HS}}$ 单调、有下界、故收敛；
  但**范数**收敛不等于 $W_t$ 作为算子收敛（$E_t=E_{t-1}P_t$，投影乘积的强收敛需要额外论证）。
  本文不构造反例也不证明收敛，故这两条都记 `unverified`。
- 无论哪种读法，都不能推出 (S2) 为假；A1-P2 已给出显式标量目标。

---

## 2. A2 — $\tau=0$ 的边界

### 2.0 分块恒等式

**引理 2.0.** 对 $C=\begin{pmatrix}A_1&A_2\\ I_d&0\end{pmatrix}$，$G_\tau=\begin{pmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{pmatrix}$，
$$
C^\top G_\tau C=
\begin{pmatrix}
A_1^\top A_1+\tau(A_1^\top+A_1)+I_d & (A_1^\top+\tau I_d)A_2\\[2pt]
A_2^\top(A_1+\tau I_d) & A_2^\top A_2
\end{pmatrix}.
\tag{2.1}
$$
**证明.** 分块相乘：$C^\top G_\tau=\begin{pmatrix}A_1^\top+\tau I&A_2^\top\\ \tau A_1^\top&A_2^\top\end{pmatrix}$（按 $G_\tau$ 的行分块），
再右乘 $C$。逐块展开即得。$\square$（`[C-A2.1]` 符号化验证。）

### 2.1 A2-P1（Theorem 3 的完整等价式）

**命题.** 对任意 $\tau\in\mathbb R$、$d\ge1$、实方阵 $A_1,A_2\in\mathbb R^{d\times d}$，
$$
C^\top G_\tau C=G_\tau\iff A_2^\top A_2=I_d\ \text{且}\ A_1=\tau(A_2-I_d).
$$

**证明.**
($\Leftarrow$) 设 $A_2=Q\in O(d)$，$A_1=\tau(Q-I)$。代入 (2.1)：

- $(2,2)$：$Q^\top Q=I$。
- $(2,1)$：$Q^\top(\tau(Q-I)+\tau I)=\tau Q^\top Q=\tau I$。
- $(1,2)$：$(\tau(Q-I)^\top+\tau I)Q=\tau(Q^\top-I)Q+\tau Q=\tau Q^\top Q=\tau I$。
- $(1,1)$：$\tau^2(Q-I)^\top(Q-I)+\tau^2\bigl((Q-I)^\top+(Q-I)\bigr)+I
  =\tau^2(2I-Q-Q^\top)+\tau^2(Q^\top+Q-2I)+I=I$。

四块与 $G_\tau$ 相符。

($\Rightarrow$) 由 (2.1) 的 $(2,2)$ 块得 $A_2^\top A_2=I_d$，故 $A_2$ 可逆。由 $(2,1)$ 块：
$A_2^\top(A_1+\tau I)=\tau I$，左乘 $(A_2^\top)^{-1}=A_2$ 得 $A_1+\tau I=\tau A_2$，即 $A_1=\tau(A_2-I)$。
（此时 $(1,2)$ 与 $(1,1)$ 自动成立，见上。）$\square$

**推论（$\tau=0$）.** $G_0=I_{2d}$，命题化为
$C^\top C=I_{2d}\iff A_1^\top A_1=0$ 且 $A_2^\top A_2=I$。实数域上
$\operatorname{tr}(A_1^\top A_1)=\|A_1\|_F^2=\sum_{ij}(A_1)_{ij}^2$，故 $A_1^\top A_1=0\Rightarrow A_1=0$。
于是 $C^\top C=I\iff A_1=0,\ A_2\in O(d)$，**无例外**（`[C-A2.2] [C-A2.3] [C-A2.4]`）。
$\tau\in(-1,1)$ 只用于 $G_\tau\succ0$，与等价式无关。

### 2.2 A2-P2（P6 在 $\tau=0$ 为假）

取 $d=2$，$\tau=0$，$Q=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$。则 $Q^\top Q=I_2$，
$Q\ne I_2$，$Q\ne-I_2$；而 $A_1=\tau(Q-I_2)=0$，$A_2=Q$，由 A2-P1 得 $C^\top G_0C=G_0$。
并且 $A_1=0=0\cdot A_2$，即"零倍数共线"成立。
故谓词 "$A_1\propto A_2$"（零倍数允许）在 $\tau=0$ 时对**所有** $Q\in O(d)$ 为真，
与 $\{I,-I\}$ 不符。$\square$（`[C-A2.4]–[C-A2.6]`。）

### 2.3 A2-P3（修正 P6）

**命题.** 设 $\tau\ne0$，$Q\in O(d)$，$A_2=Q$，$A_1=\tau(Q-I_d)$。则
$$
\exists c\in\mathbb R:\ A_1=cA_2\iff Q\in\{I_d,-I_d\},
$$
且 $Q=I_d\Rightarrow c=0$（且这是唯一倍数），$Q=-I_d\Rightarrow c=2\tau$。

**证明.**
$A_1=cA_2\iff\tau(Q-I)=cQ\iff(\tau-c)Q=\tau I$。

- 若 $c=\tau$：得 $0=\tau I$，与 $\tau\ne0$ 矛盾。
- 故 $c\ne\tau$，$Q=\frac{\tau}{\tau-c}I$ 是纯量阵。$Q$ 正交 $\Rightarrow\bigl|\frac{\tau}{\tau-c}\bigr|=1
  \Rightarrow\tau=\pm(\tau-c)\Rightarrow c=0$ 或 $c=2\tau$。
  - $c=0$：$Q=\frac{\tau}{\tau}I=I$。
  - $c=2\tau$：$Q=\frac{\tau}{-\tau}I=-I$。

反向：$Q=I$ 时 $A_1=0=0\cdot A_2$；$Q=-I$ 时 $A_1=-2\tau I=2\tau\,(-I)=2\tau A_2$。$\square$
（`[C-A2.7] [C-A2.8]`。$d=1$ 时 $O(1)=\{\pm1\}$，命题平凡真。）

**$\tau\ne0$ 的必要性.** 若 $\tau=0$，则 $c=\tau=0$ 不再矛盾，$(\tau-c)Q=\tau I$ 化为 $0=0$：
方程对一切 $Q$ 成立——正是 A2-P2。

### 2.4 A2-P4（$\tau=0$ 的两种读法）

$\tau=0$ 时 $A_1=0$。方程 $0=cQ$：
- $Q$ 可逆（$Q\in O(d)$），故 $c=0$ 是唯一解，且对每个 $Q$ 都成立。读法 (Z)：解集 $=O(d)$。
- 若要求 $c\ne0$，则 $0=cQ$ 无解（$cQ$ 必可逆、非零）。读法 (N)：解集 $=\varnothing$。

两种读法都不给出 $\{I,-I\}$。故 P6 必须写成"A2-P3 + $\tau\ne0$"，不能靠补特例。$\square$

### 2.5 A2-P5（$\tau\to0$ 的连续与跳变）

**(1) 等距方程连续.** $\tau\mapsto C^\top G_\tau C-G_\tau$ 的每个元素是 $\tau$ 的一次多项式。
对固定 $Q$：$A_1(\tau)=\tau(Q-I)$，$\|A_1\|_F=|\tau|\|Q-I\|_F\le2\sqrt d|\tau|$，故
$\sup_{Q\in O(d)}\mathrm{dist}\bigl((A_1(\tau),Q),\mathcal S(0)\bigr)\le2\sqrt d|\tau|\to0$。
又 $O(d)$ 紧，$\mathcal S(\tau)=\{(\tau(Q-I),Q):Q\in O(d)\}$ 与 $\mathcal S(0)=\{(0,Q)\}$ 都同胚于 $O(d)$，
维数同为 $d(d-1)/2$；故 Hausdorff 距离 $\to0$。

**(2) 共线谓词跳变.** $Q\notin\{I,-I\}$：$\tau\ne0$ 时 A2-P3 给"假"；$\tau=0$ 时读法 (Z) 给"真"。
$Q=-I$：倍数 $c(\tau)=2\tau\to0=c(0)$，但 $c$ 在 $\tau=0$ 处对 $Q\ne-I$ 也有定义（$c=0$），
故 $c$ 作为 $Q$ 的函数在 $\tau=0$ 处不能再区分 $Q$。

**(3) 奇偶解耦.** $\tau=0$ 时 $A_1=0$，递推为 $x_{t+1}=A_2x_{t-1}=Qx_{t-1}$。于是
$$
p_{t+1}=(x_{t+1},x_t)=(Qx_{t-1},x_t),\qquad
p_{t+2}=(x_{t+2},x_{t+1})=(Qx_t,Qx_{t-1})=(Q\oplus Q)p_t .
$$
即轨道分裂为奇、偶两条互不耦合的等距序列。$\tau\ne0$ 时 $A_1\ne0$，上式不成立。$\square$
（`[C-A2.10]–[C-A2.13]`。）

**(4) Cor 2 原料.** $G_\tau\succ0$（$|\tau|<1$）故 $R=G_\tau^{1/2}$ 存在且连续；
$R\to I_{2d}$（$\tau\to0$）。$s_\tau^2=p_1^\top G_\tau p_1\to\|p_1\|^2>0$。$\kappa\equiv e$ 与 $\tau$ 无关。
预算常数 $d/(1-\tau^2)\to d$。故 $\tau=0$ 在代数上无任何障碍。

### 2.6 A2-P7（旧 H5 的覆盖缺口）

`check_blocks.py` H5：`for d in (2,3): for _ in range(100): Q=qr(...); for tau in (0.3,-0.6): ...`
——$\tau$ 取自固定二元组，显式 $Q=\pm I$ 用例取 `tau=0.3`。数学上，该检查对每个样本计算
$c=\langle A_1,A_2\rangle_F/\|A_2\|_F^2$ 并判 $\|A_1-cA_2\|_F<10^{-9}$。
$\tau=0$ 时 $A_1=0\Rightarrow c=0\Rightarrow$ 残差恒 $0$，故每个样本都判"共线"，
`ok=(found==0)` 必然失败。`[C-A2.9]` 精确重算：5 个代表性 $Q$ 全部被误判。$\square$

---

## 3. A3 — PE 的定义与关系

### 3.0 两个引理

**引理 3.0（弧内 Gram 上界）.** 设 $u_s=(\cos\theta_s,\sin\theta_s)$，$\theta_s\in[\phi-h,\phi+h]$，$s=1..L$。
令 $w^\perp=(-\sin\phi,\cos\phi)$。则
$$
w^{\perp\top}\Bigl(\sum_s u_su_s^\top\Bigr)w^\perp=\sum_s\sin^2(\theta_s-\phi)\le L\sin^2h,
$$
故 $\lambda_{\min}\bigl(\sum_su_su_s^\top\bigr)\le L\sin^2h$。

**证明.** $u_s\cdot w^\perp=\cos\theta_s(-\sin\phi)+\sin\theta_s\cos\phi=\sin(\theta_s-\phi)$；
$|\theta_s-\phi|\le h$。又 $\lambda_{\min}(S)\le w^{\perp\top}Sw^\perp/\|w^\perp\|^2$。$\square$
（`[C-A3.9]`。）

**引理 3.1（二维余弦乘积公式）.** 设 $m=2$、$\|u_t\|=1$、$E_t=E_0P_1\cdots P_t$，$P_t=I-u_tu_t^\top$，
且 $E_0\ne0$（$E_0$ 为 $d\times2$ 实矩阵）。若 $u_t=(\cos\theta_t,\sin\theta_t)$、$\Delta_s=\theta_{s+1}-\theta_s$，则
$$
\|E_t\|_2=\|E_1\|_2\prod_{s=1}^{t-1}|\cos\Delta_s|,\qquad t\ge1 .
$$

**证明.** 对任意 $d\times2$ 矩阵 $E$，$EP_t$ 的每一行是 $E$ 相应行在 $u_t^\perp$ 上的正交投影。
因 $E_1=E_0P_1$ 的每一行都平行于 $u_1^\perp$，故 $\operatorname{rank}E_1\le1$，设 $E_1=\lambda\, z\, u_1^{\perp\top}$
（$z$ 单位，$\lambda=\|E_1\|_2$）。用归纳：若 $E_{t-1}=\lambda_{t-1}z\,u_{t-1}^{\perp\top}$，则
$$
E_t=E_{t-1}P_t=\lambda_{t-1}z\,\bigl(u_{t-1}^{\perp}-(u_{t-1}^\perp\cdot u_t)u_t\bigr)^\top ,
$$
括号内是 $u_{t-1}^\perp$ 在 $u_t^\perp$ 上的投影，范数 $=|u_{t-1}^\perp\cdot u_t^\perp|=|\cos\Delta_{t-1}|$。
故 $\lambda_t=\lambda_{t-1}|\cos\Delta_{t-1}|$。$E_t\ne0$ 时其行仍平行于 $u_t^\perp$，归纳继续；若某步为零则两边同为 $0$。$\square$
（`[C-A3.3] [C-A3.8]` 与 B 任务一致；本文独立证明，不代表首创。）

**引理 3.2（和–积分不等式）.** 设 $f:[1,T]\to\mathbb C$ 有界变差，$T$ 为整数。则
$$
\Bigl|\sum_{t=1}^{T}f(t)-\int_1^Tf(x)\mathrm dx\Bigr|\le|f(1)|+\bigvee_{1}^{T}f .
$$
**证明.** $\sum_{t=2}^{T}f(t)-\int_1^Tf=\sum_{t=2}^{T}\int_{t-1}^{t}\bigl(f(t)-f(x)\bigr)\mathrm dx$，
逐项 $\le\bigvee_{[t-1,t]}f$，求和 $\le\bigvee_{[1,T]}f$；再加 $f(1)$ 项。$\square$

### 3.1 A3-T1（D3 $\Rightarrow$ D2）

设 D3 以 $(L,\mu)$ 成立。对 $k=0,1,\dots,\lfloor T/L\rfloor-1$，窗口 $[kL+1,(k+1)L]$ 的 Gram $\succeq\mu I$，
故 $S_T\succeq\mu\lfloor T/L\rfloor I$，$\lambda_{\min}(S_T/T)\ge\frac{\mu}{L}\cdot\frac{L\lfloor T/L\rfloor}{T}\to\frac{\mu}{L}>0$。$\square$

### 3.2 A3-T2（D2 $\not\Rightarrow$ D3，$\log t$ 轨道）

$u_t=(\cos\varphi_t,\sin\varphi_t)$，$\varphi_t=\log t+0.3$。记 $z_T=\sum_{t\le T}e^{2i\varphi_t}=e^{0.6i}\sum_{t\le T}t^{2i}$。
由 $u_tu_t^\top=\tfrac12 I+\tfrac12\begin{pmatrix}\cos2\varphi_t&\sin2\varphi_t\\ \sin2\varphi_t&-\cos2\varphi_t\end{pmatrix}$，
$$
S_T=\tfrac T2I+\tfrac12\begin{pmatrix}\Re z_T&\Im z_T\\ \Im z_T&-\Re z_T\end{pmatrix},
$$
后者的特征值为 $\pm\frac12|z_T|$，故 $\lambda_{\min}(S_T/T)=\frac12-\frac{|z_T|}{2T}$。

**上界.** 取 $f(t)=t^{2i}$，$|f|=1$，$\bigvee_1^Tf=\int_1^T|f'|=\int_1^T\frac2t\mathrm dt=2\log T$。
引理 3.2 给
$$
\Bigl|\sum_{t\le T}t^{2i}\Bigr|\le\Bigl|\int_1^Tt^{2i}\mathrm dt\Bigr|+1+2\log T
=\frac{|T^{1+2i}-1|}{\sqrt5}+1+2\log T\le\frac{T+1}{\sqrt5}+1+2\log T .
$$
故 $\lambda_{\min}(S_T/T)\ge\frac12-\frac{1}{2\sqrt5}-\frac{1}{2T}\bigl(\frac1{\sqrt5}+1+2\log T\bigr)\to\frac12-\frac1{2\sqrt5}=0.27639\ldots>0$。
D2 成立（`[C-A3.3] [C-A3.4]`）。

**D3 失败.** 窗口 $[t,t+L-1]$ 内 $\varphi_s\in[\varphi_t,\varphi_{t+L-1}]$，跨幅
$w_t=\log\frac{t+L-1}{t}\le\frac{L-1}{t}$。取 $\phi$ 为区间中点、$h=w_t/2$，引理 3.0 给
$$
\lambda_{\min}\bigl(S_{t,L}\bigr)\le L\sin^2\frac{w_t}{2}\le\frac{L(L-1)^2}{4t^2}\xrightarrow[t\to\infty]{}0 .
$$
故对**每个**固定 $L$，$\inf_t\lambda_{\min}(S_{t,L})=0$，即不存在一致 $\mu>0$。D3 失败（`[C-A3.5]`）。$\square$

### 3.3 A3-T3（D3 $\Rightarrow$ D4）

设 D3 以 $(L,\mu)$ 成立，$h_0=\arcsin\sqrt{\mu/L}\in(0,\pi/2]$。
若某窗口的 $L$ 个角度全落在半宽 $h<h_0$ 的弧内，引理 3.0 给 $\lambda_{\min}\le L\sin^2h<\mu$，与 D3 矛盾。
故每个窗口的角度跨幅 $\ge2h_0$。跨幅不超过窗口内的逐段变差：
$$
2h_0\le\sum_{s=t}^{t+L-2}|\Delta_s| ,\qquad \forall t\ge1 .
$$
对 $t=1,L+1,2L+1,\dots$ 的 $\lfloor T/L\rfloor$ 个不相交窗口求和（相邻窗口共享端点，增量集合两两不交）：
$$
\sum_{s\le T}|\Delta_s|\ge2h_0\Bigl\lfloor\frac TL\Bigr\rfloor .
$$
Cauchy–Schwarz：$\sum_{s\le T}\Delta_s^2\ge\frac1T\bigl(\sum_{s\le T}|\Delta_s|\bigr)^2\ge\frac{4h_0^2}{T}\lfloor T/L\rfloor^2\to\infty$。$\square$
（不需要 $\sup|\Delta_s|\le\pi/2-\delta$。`[C-A3.9] [C-A3.10]`。）

### 3.4 A3-T4（D4 $\not\Rightarrow$ D2）

对 $k\ge1$ 令块 $I_k$ 长 $1+k$（角 $0$）、块 $J_k$ 长 $1+k$（角 $\delta_k=k^{-1/2}$），依次拼接。
令 $T_K=\sum_{k\le K}2(1+k)=K(K+3)$。

**(i) D4.** 角差只在块边界非零：每块两个跳变，各 $\pm\delta_k$。故
$\sum_{s\le T_K}\Delta_s^2=2\sum_{k\le K}\delta_k^2=2H_K\to\infty$。

**(ii) D2 失败.** $S_{T_K}=\sum_k(1+k)\bigl(u_0u_0^\top+u_{\delta_k}u_{\delta_k}^\top\bigr)$。写
$u_\delta u_\delta^\top=u_0u_0^\top+R(\delta)$，其中（单位向量）
$\|R(\delta)\|_2=\|u_\delta u_\delta^\top-u_0u_0^\top\|_2\le2\|u_\delta-u_0\|\le2\delta$。于是
$$
\frac{S_{T_K}}{T_K}=u_0u_0^\top+\frac{\sum_k(1+k)R(\delta_k)}{K(K+3)},\qquad
\Bigl\|\textstyle\sum_k(1+k)R(\delta_k)\Bigr\|\le2\sum_k(1+k)k^{-1/2}\le C K^{3/2},
$$
故修正项 $\le CK^{3/2}/K^2=CK^{-1/2}\to0$。因此 $S_{T_K}/T_K\to u_0u_0^\top$（秩一），
$\lambda_{\min}\to0$：D2 失败。同理任何长驻留窗口的 Gram 秩一，D3 亦失败（`[C-A3.8]`）。

**(iii) 恢复却成立.** 由引理 3.1，$\|E_t\|=\|E_1\|\prod|\cos\Delta_s|$，而
$\sum_s\log\cos\Delta_s\le-\frac12\sum_s\Delta_s^2\cdot c$（$|\Delta_s|\le1$ 时 $-\log\cos x\ge cx^2$），
发散到 $-\infty$，故 $\|E_t\|\to0$。$\square$

### 3.5 A3-T5、T6、T7、T8

- **T5**：$\log t$ 轨道上 $\Delta_s=\log(1+1/s)\le1/s$，$\sum\Delta_s^2\le\pi^2/6<\infty$。与 T2 合起来即 D2 成立而 D4 失败。$\square$
- **T6**：$u_1=e_1,u_2=e_2,u_t=e_1\ (t\ge3)$。$S_2=I$ 满秩（D1）；$S_T/T\to e_1e_1^\top$（秩一，D2 失败）；
  窗口 $t\ge3$ 的 Gram $=Le_1e_1^\top$（D3 失败）。$\square$
- **T7**：$S_T=\sum_tu_tu_t^\top$ 只依赖多重集，故 D1/D2 置换不变；D3 依赖窗口、D4 依赖相邻差，均非置换不变。
  成对反例（$N$ 个 $0$、$N$ 个 $\varepsilon$）：
  $$
  \text{次序 A}=(0,\dots,0,\varepsilon,\dots,\varepsilon):\ \textstyle\sum\Delta^2=\varepsilon^2;\qquad
  \text{次序 B}=(0,\varepsilon,0,\varepsilon,\dots):\ \textstyle\sum\Delta^2=(2N-1)\varepsilon^2 .
  $$
  两者 $S_{2N}=\sum$ 相同；但由引理 3.1，次序 B 的 $\|E\|\to0$，次序 A 的 $\|E\|\ge\|E_1\|\cos\varepsilon>0$。
  故恢复是**路径性质**，任何置换不变条件都不能单独推出它。$\square$
- **T8**：由 T4（D4 成立、D2 失败）与 T1（D3$\Rightarrow$D2）的逆否命题得 D4 $\not\Rightarrow$ D3。$\square$

### 3.6 A3-T10（"D2 $\Rightarrow$ 恢复" 为假）

取 $\log t$ 轨道、$E_0=I_2$（则 $E_1=P_1\ne0$）。由 T2，D2 成立；由引理 3.1 与 T5，
$$
\|E_t\|=\|E_1\|\prod_{s<t}|\cos\Delta_s|\ge\|E_1\|\,e^{-\sum_s\Delta_s^2}\ge\|E_1\|e^{-\pi^2/6}>0 .
$$
（用 $-\log\cos x\le x^2$ 对 $|x|\le1$。）故 D2 成立而 $\|E_t\|\not\to0$。$\square$

### 3.7 A3-T11（D3 $\Rightarrow$ 恢复，$m=2$；直接压缩证明）

设 D3 以 $(L,\mu)$ 成立，$\|u_s\|=1$，$\sin h_0=\sqrt{\mu/L}$。
把方向看作射影直线 $\mathbb{RP}^1$ 上的点：$\tilde\theta_s=\theta_s\bmod\pi\in[0,\pi)$。

**断言 1（跨幅）.** 若窗口 $\{t,\dots,t+L-1\}$ 的 $\tilde\theta_s$ 全落在半宽 $h<h_0$ 的弧内，
则引理 3.0 给 $\lambda_{\min}(S_{t,L})\le L\sin^2h<\mu$，矛盾。故跨幅 $\ge2h_0$
（注意 $h_0\le\pi/4$：因 $\operatorname{tr}S_{t,L}=L$ 故 $\mu\le L/2$，于是 $2h_0\le\pi/2<\pi$，弧与跨幅均有定义）。记模 $\pi$ 的逐段角差为 $\tilde\Delta_s\in[-\pi/2,\pi/2]$，
则 $\sum_{s=t}^{t+L-2}|\tilde\Delta_s|\ge2h_0$（变差不小于跨幅；窗口的 $L$ 个点含 $L-1$ 个增量）。

**断言 2（窗口压缩）.** 由 Cauchy–Schwarz，$\sum_{s=t}^{t+L-2}\tilde\Delta_s^2\ge\frac1{L-1}(2h_0)^2$。
引理 3.1 的乘性形式给 $\|E_{t+L-1}\|=\|E_t\|\prod_{s=t}^{t+L-2}|\cos\Delta_s|$，而
$|\cos\Delta_s|=\cos\tilde\Delta_s$ 且 $-\log\cos x\ge\tfrac12x^2$ 在 $|x|<\pi/2$ 上成立，故
$$
\frac{\|E_{t+L-1}\|}{\|E_t\|}\le\exp\Bigl(-\tfrac12\sum_{s=t}^{t+L-2}\tilde\Delta_s^2\Bigr)\le e^{-2h_0^2/(L-1)}=:q<1 .
$$

**断言 3（几何衰减）.** 迭代断言 2：$\|E_{1+k(L-1)}\|\le q^k\|E_1\|$；单调性（引理 3.1 的 $|\cos|\le1$）
给所有 $t$ 的界。故 $\|E_t\|\to0$，几何速率 $\le q^{1/(L-1)}$。

**注.** 此路不经过 D4，也不需要 $\sup_s|\Delta_s|\le\pi/2-\delta$。$m>2$ 的对应命题
（窗口 Gram $\Rightarrow$ 投影积统一压缩）属 Task D，本文不主张。`[C-A3.11]` 在周期轨道上核对
$q=e^{-2(\pi/4)^2/7}=0.839$，实际窗口乘积 $\cos^7(\pi/4)=0.0884$。$\square$

### 3.8 A3-T12（PE 与恢复定理的假设必须分开）

D1–D6 只涉及 $(u_t)$。以一个一行反例说明 (a) 不可省：$T=1$、$u_1=e_1$（D1/D3 以 $L=1$ 成立），
$y_1=W_*e_1+e_1$，则 $v_1^*=0$（$s<t$ 无项），$r_1=e_1\ne0$；任何"恢复"都不可能。
(b) 的反例是 A3-T10 本身（定步长 vs 递减增益）。(c) 见 `thm:budget` 的 $\kappa_t\le\kappa_{\max}$ 条件。$\square$

---

## 4. A4 — 对角排除

### 4.1 A4-P1（Eq. (7) 的矩阵形式）

对每个 $t$：$\sum_{s\le t}A_{ts}(v_s-\mathbf 1_{s<t}y_s)=(Av)_t-\sum_{s<t}A_{ts}y_s=(Av)_t-(B_A\hat y)_t$，
最后一步用 $B_A$ 严格下三角、$\hat y_s=y_s\ (s\le T-1)$。拼接即 (7′)。$\square$

### 4.2 A4-P2/P3（C 的映射是另一个映射）

$v-\eta(Av-B_A\hat y)$ 与 $v-L(v-\hat y)$（$\eta=1$，$A=L$）相等（对一切 $v,\hat y$）
$\iff -Av+B_A\hat y=-Av+\hat y\iff B_A\hat y=\hat y$（对一切 $\hat y$）$\iff B_A=I\iff D_A=0$。
对 $A=L$：$D_L=I$，故不等。$\square$

**固定点.** (7)：$Av^*=B_A\hat y\Rightarrow v^*=A^{-1}B_A\hat y$；$A=L=I+B$ 时
$v^*=(I+B)^{-1}B\hat y$。C 的映射：$L(v^{**}-\hat y)=0\Rightarrow v^{**}=\hat y$（$L$ 可逆）。
$v^*=v^{**}\iff B\hat y=0$。$\square$

**2×2 见证.** $L=\begin{pmatrix}1&0\\1&1\end{pmatrix}$，$B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$，$\hat y=(1,0)$，$v^0=0$：
- (7)：$v^{(1)}=0-(0-B\hat y)=B\hat y=(0,1)$；
- C：$v^{(1)}=0-L(0-\hat y)=L\hat y=(1,1)$。

固定点：$v^*=(I+B)^{-1}B\hat y=(0,1)$；$v^{**}=(1,0)$。$\square$

### 4.3 A4-P4（误差递推与深度终止）

$e^{\ell+1}=v^{\ell+1}-v^*=v^\ell-\eta(Av^\ell-B_A\hat y)-v^*=(I-\eta A)(v^\ell-v^*)=(I-\eta A)e^\ell$。
归纳得 $e^\ell=(I-\eta A)^\ell e^0$。

$A$ 三角 $\Rightarrow$ $I-\eta A$ 三角、对角 $1-\eta A_{tt}$，故 $\operatorname{spec}=\{1-\eta A_{tt}\}$。
三角矩阵收敛 $\iff$ 谱半径 $<1$（$\rho^m\le\|M^m\|\le C\rho^m$ 的等价刻画），即 $\max_t|1-\eta A_{tt}|<1$。

**幂零判据.** $I-\eta A$ 严格下三角 $\iff\eta A_{tt}=1\ \forall t$（严格下三角矩阵的 $T$ 次幂为零；
反之若某个对角元 $\ne0$，则 $(I-\eta A)^m$ 的相应对角元为 $(1-\eta A_{tt})^m\ne0$）。故
$(I-\eta A)$ 幂零 $\iff\eta A_{tt}=1\ \forall t$，此时 $(I-\eta A)^T=0$。

**$A=L,\eta=1$.** $I-L=-B$ 严格下三角，$(I-L)^T=0$，故 $v^{(\ell)}=v^*$ 对 $\ell\ge T$、任意 $v^0$。
若 $v^0=0$：$v^*_1=0$（$B$ 的第一行为零且 $(I+B)^{-1}$ 下三角），故 $e^0=-v^*$ 的第一个分量为 $0$；
$-B$ 每作用一次把支撑下移一格，故 $(-B)^{T-1}e^0=0$，即 $\ell\ge T-1$。$\square$
（`[C-A4.5] [C-A4.6] [C-A4.8]`，$T=2..5$ 有理实例。）

### 4.4 修正后的 Prop 6.1′（替换 R01-C 的 Prop 6.1）

**命题 6.1′.** 固定前缀 $T$，$A=L$（$L_{ts}=\mathbf 1_{s\le t}K(p_t,p_s)/\kappa_s$，$L_{tt}=1$），$\eta=1$，
$v^{(0)}\in\mathbb R^T$ 任意。则
$$
v^{(\ell)}=v^*+(I-L)^\ell\bigl(v^{(0)}-v^*\bigr),\qquad (I-L)^T=0,\qquad v^{(T)}=v^*,
$$
并且
$$
\bigl\|v_T^{(T)}-\bar y_T\bigr\|=\bigl\|v_T^*-\bar y_T\bigr\|=\|r_T\| .
$$
**证明.** 第一式由 4.3；$(I-L)^T=0$ 同 4.3；故 $v^{(T)}=v^*$。$v_T^*=W_{T-1}\phi_T$ 与
$r_T=y_T-v_T^*$ 的定义给第二个等号。$\square$

**与 R01-C 的差别.** R01-C 写 $v^{\ell+1}=v^\ell-L(v^\ell-\hat y)$，其误差矩阵也是 $I-L$，
故它也"在 $T$ 层终止"——但终止在 $\hat y$，于是 $\|v_T^{(T)}-\bar y_T\|=0$ 恒成立，
命题变成"$0=\|r_T\|$"。这是**错误的证明对象**，不是笔误级问题（见 A4-P5）。

### 4.5 A4-P5（遗漏项的影响）

两个映射的误差矩阵都是 $I-\eta A$（中心分别为 $v^*$ 与 $\hat y$）。因此：
- 收敛判据 $\max_t|1-\eta A_{tt}|<1$ 相同；
- 收敛速率（谱半径）相同；
- $T$ 层精确终止（$A=L,\eta=1$）相同；
- **但极限不同**（$v^*$ vs $\hat y$），从而所有"极限值"型结论（含 $\|r_T\|\to0$）必须用正确映射。$\square$

### 4.6 A4-P6（C 的形式何时正确）

$v-L(v-\hat y)$ 正确 $\iff D_L=0$（4.2）。source 归一化下 $L_{tt}=1\ne0$，故不适用。
另一条使其自洽的读法：把"目标"重新定义为 $y$、"残差"重新定义为 $y_T-v_T^{(T)}$；
此时它证明的是"复制输入 $y$"，与 `cor:fixedtau` 要证的 $\lim_T\|v_T^{(T)}-\bar x_{T+1}\|=0$ 不同一命题。$\square$

---

## 5. 证明依赖图

```
引理2.0 (分块恒等式)
   └─ A2-P1 (Thm 3) ──┬─ A2-P2 (tau=0 反例)
                      ├─ A2-P3 (修正 P6) ── A2-P4 (二义性)
                      └─ A2-P5 (极限/跳变)

A1-P1 (固定点) ── A1-P2 (LS 势) ── A1-P3 (欧氏梯度) ── A1-P4 (度规梯度)
        │                              └─ A1-P5 (错误势) ── A1-P6 (无单调能量)
        └─ A1-R5 (W_t 两读法)

D1..D6 ── A3-T1 (D3=>D2) ── A3-T8
      └─ A3-T2 (D2≠>D3, 引理3.2)
      └─ A3-T3 (D3=>D4, 引理3.0) ── A3-T11 (引理3.1)
      └─ A3-T4 (D4≠>D2)
      └─ A3-T5, T6, T7, T10, T12

A4-P1 (Eq.7 正确) ── A4-P2/P3 (C 错) ── A4-P4 (误差) ── 命题6.1′ ── A4-P5
                                                              └─ A4-P6
```
