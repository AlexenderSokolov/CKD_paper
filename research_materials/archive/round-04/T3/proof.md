# T3 — 完整证明

**对应**：`statement.md` 的定理 1、2、3、3′、4、5 与推论 1.1–1.3。
**约定**：记号同 `statement.md` §1；$P\ge1$ 为周期（不要求最小），
$\kappa_t>0$，$\nu_t=\varphi_t/\sqrt{\kappa_t}$，$P_t=I-\nu_t\nu_t^*$，
$V=V_P=\operatorname{span}\{\varphi_1,\dots,\varphi_P\}$，$\Phi_P$ 为 $P\times n$ 特征矩阵，
$G=\Phi_P\Phi_P^\top$，$N_P=\ker\Phi_P^\top=\{z:\sum_tz_t\varphi_t=0\}$（左零空间）。
所有"$\square$"前的推导均为解析证明；数值只出现在引用的检查编号处。

**与 T1REV 修正的接口.**
(i) 引理 2.1 的等式情形采用 T1REV **C-01** 的更正：$\|P_tz\|=\|z\|\iff z\perp\nu_t$，
即 $\ker(I-P_t)=\nu_t^\perp$（T1-B L-4 原文写成 $\operatorname{span}\{\nu_1\}$ 是错的，但结论不变）。
(ii) 全程使用**更新前**残差 $r_t=y_t-W_{t-1}\varphi_t/\kappa_t$（**C-04**）；
不使用 $W_t\varphi_t=\kappa_ty_t$ 作为"预测一致"的证据（它对一切轨道恒真，见 CK-11）。
(iii) 不使用 T1C-6 的 (D1)/(D2) 分离（**C-03** 已把它降为 `conditional`）。

---

## 0. 一个反复使用的线性代数事实

把 $W:\mathcal H\to\mathbb R^d$ 在 $V$ 的坐标下写成 $n\times d$ 矩阵（$n=\dim V$ 或 $\mathcal H$ 的坐标数），
$h=(h_1,\dots,h_P)$ 写成 $P\times d$ 矩阵（第 $t$ 行 $h_t^\top$）。则
$$
\mathrm{Ev}_P(W)=\Phi_P W^\top .
\tag{0.1}
$$
故
$$
\operatorname{ran}\mathrm{Ev}_P=\{\Phi_P M:M\in\mathbb R^{n\times d}\}
=(\operatorname{col}\Phi_P)\otimes\mathbb R^d=(\operatorname{col}\Phi_P)^d .
\tag{0.2}
$$
而 $\operatorname{col}\Phi_P=(\ker\Phi_P^\top)^\perp=N_P^\perp$（有限维线性代数），
$$
\operatorname{ran}\mathrm{Ev}_P=(N_P^\perp)^d .
\tag{0.3}
$$
这里 $N_P\subseteq\mathbb R^P$ 是系数空间；$N_P^\perp$ 是它在 $\mathbb R^P$ 中的正交补。

---

## 1. 定理 1（可实现性判据）

**定理 1.** 在 (S1)–(S5) 下，(1)–(5) 等价；且 $h\in\operatorname{ran}\mathrm{Ev}_P\iff Q_\kappa B^\top=0$。

*证明.*
**(1)$\Leftrightarrow$(2).** 由 (0.3)，$h\in\operatorname{ran}\mathrm{Ev}_P$ 当且仅当 $h$ 的每一列属于 $N_P^\perp$，
当且仅当 $Z^\top h=0$（$Z$ 的列构成 $N_P$ 的基：$Z^\top h=0\iff$ 每列与每个基向量正交）。
**(2)$\Leftrightarrow$(3).** $z\in N_P$ 是"$\sum_tz_t\varphi_t=0$"的系数向量；$Z$ 的列张成 $N_P$，
故只需对基检验。
**(3)$\Leftrightarrow$(4).** 由 (S3)，$h_t=\kappa_ty_t$，代入即可。
**(4)$\Leftrightarrow$(5).** 由 (S2)，$y_t=W_g\varphi_t$，故对 $z\in N_P$，
$\sum_tz_ty_t=W_g\sum_tz_t\varphi_t=0$。于是
$\sum_tz_t\kappa_ty_t=\sum_tz_t(\kappa_t-\bar\kappa)y_t$ 对任意常数 $\bar\kappa$ 成立。
**$Q_\kappa$ 形式.** 对 $z=Z_{\cdot,b}$（$Z^\top h$ 的第 $b$ 行第 $t$ 列）：
$$
(Z^\top h)_{bt}=\sum_i Z_{i,b}\kappa_i y_{i,t}
=\sum_i Z_{i,b}\kappa_i\sum_jB_{t,j}\varphi_{i,j}
=\sum_j\Bigl(\sum_iZ_{i,b}\kappa_i\varphi_{i,j}\Bigr)B_{t,j}
=(Q_\kappa B^\top)_{bt},
$$
其中 $y_{i,t}=\sum_jB_{t,j}\varphi_{i,j}$ 是 $y_t=B\varphi_t$ 的坐标写法。
故 $Z^\top h=Q_\kappa B^\top$，（2）$\Leftrightarrow Q_\kappa B^\top=0$。$\square$

**推论 1.1.** $\kappa_t\equiv\kappa\Rightarrow D_\kappa=\kappa I\Rightarrow Q_\kappa=\kappa Z^\top\Phi_P=0$
（因 $Z^\top\Phi_P=(\Phi_P^\top Z)^\top=0$），故 $h\in\operatorname{ran}\mathrm{Ev}_P$。$\square$

**推论 1.2.** 若 $G\succ0$：设 $\sum_tc_t\varphi_t=0$，则对每个 $s$，
$0=\langle\varphi_s,\sum_tc_t\varphi_t\rangle=(Gc)_s$，故 $c=0$；即 $\varphi_t$ 线性无关、$N_P=\{0\}$、
$\operatorname{col}\Phi_P=\mathbb R^P$，$\mathrm{Ev}_P$ 满射。$\square$

**推论 1.3.** $\operatorname{ran}\mathrm{Ev}_P\ne\mathbb R^{P\times d}\iff N_P\ne\{0\}\iff r_P<P$。$\square$

---

## 2. 定理 2（周期稳态与精确残差）

### 2.0 一步映射

由 (3.1)，
$$
W_t=W_{t-1}+r_t\varphi_t^*
=W_{t-1}-\frac{(W_{t-1}\varphi_t-h_t)\varphi_t^*}{\kappa_t}
=W_{t-1}P_t+y_t\varphi_t^* .
\tag{2.1}
$$
（第三个等号：$W_{t-1}\varphi_t\varphi_t^*/\kappa_t=W_{t-1}\nu_t\nu_t^*$，
且 $h_t/\kappa_t=y_t$。）注意 $y_t\varphi_t^*$ 是 $d\times n$ 的秩一矩阵。

### 2.1 周期映射

迭代 (2.1) 一个周期：
$$
W_P=W_0\,P_1P_2\cdots P_P+\sum_{t=1}^P y_t\varphi_t^*\,P_{t+1}\cdots P_P
=:W_0A+C .
\tag{2.2}
$$
（空乘积约定为 $I$；归纳验证：$W_1=W_0P_1+y_1\varphi_1^*$，逐次右乘 $P_{t}$ 并加 $y_t\varphi_t^*$。）

### 引理 2.1（一个周期是严格压缩；C-01 修正版）

$A=P_1\cdots P_P$ 满足 $A=I$ 于 $V^\perp$、$A(V)\subseteq V$，且 $\rho:=\|A|_V\|<1$。

*证明.* 每个 $P_t=I-\nu_t\nu_t^*$ 在 $V^\perp$ 上是 $I$、在 $V$ 上不变（$\nu_t\in V$），故 $A$ 亦然。
设 $v\in V$，$\|v\|=1$，$\|Av\|=1$。令 $z_0=v$，$z_k=P_kz_{k-1}$。每个 $P_k$ 是压缩：
$$
\|P_kz\|^2=\|z\|^2-|\langle z,\nu_k\rangle|^2\le\|z\|^2 ,
$$
且**等号当且仅当 $z\perp\nu_k$**。于是
$1=\|z_P\|\le\cdots\le\|z_0\|=1$，全部取等。由 $z_0=v\perp\nu_1$ 得 $z_1=P_1v=v$；
归纳得 $z_k=v$ 且 $v\perp\nu_k$ 对一切 $k$。因 $v\in V=\operatorname{span}\{\nu_1,\dots,\nu_P\}$，故 $v=0$，
与 $\|v\|=1$ 矛盾。有限维单位球紧，故 $\|A|_V\|$ 在单位球上取到，$\rho<1$。$\square$

### 2.2 存在唯一与收敛

**引理 2.3.** $T(W)=WA+C$ 在"行属于 $V$"的算子空间 $\mathcal L_V$ 上是不动点唯一的严格压缩；
一般 $W_0$ 满足 $W_{kP}\to W_*+W_0|_{V^\perp}$。

*证明.* 先看 $C$ 的行。由 (2.2)，$C=\sum_ty_t\varphi_t^*P_{t+1}\cdots P_P$。每一项的行是
$\varphi_t^*P_{t+1}\cdots P_P=(P_P\cdots P_{t+1}\varphi_t)^*\in V^*$（因 $P_sV\subseteq V$），
故 $C$ 的行属于 $V$。若 $W$ 的行属于 $V$，则 $WA$ 的行属于 $V$（$A(V)\subseteq V$），
故 $T$ 保持 $\mathcal L_V$。在 $\mathcal L_V$ 上
$\|T(W)-T(W')\|=\|(W-W')A\|\le\rho\|W-W'\|$，Banach 不动点给出唯一 $W_*\in\mathcal L_V$。
对一般 $W_0=W_0^V+W_0^\perp$，因 $W_0^\perp A=W_0^\perp$ 且 $C$ 与 $W$ 无关，
$T(W_0)=T(W_0^V)+W_0^\perp$，故 $W_{kP}=T^k(W_0^V)+W_0^\perp\to W_*+W_0^\perp$，
速率 $\rho^k$。$\square$

### 2.3 稳态方程

**命题 2.4.** 设 $W_0$ 为周期映射的不动点（即 $W_*+$ 任意 $V^\perp$ 分量），$r_t$ 为对应残差。则
$$
r\in N_P^d,\qquad (D+L)r=h-u,\quad u_t=W_0\varphi_t\in\operatorname{ran}\mathrm{Ev}_P,
\tag{2.3}
$$
其中 $D=\operatorname{diag}(\kappa_t)$，$L_{ts}=G_{st}$（$s<t$），$L_{ts}=0$（$s\ge t$）。

*证明.* 由 (2.1)，$W_t-W_{t-1}=r_t\varphi_t^*$。对 $t=1,\dots,P$ 求和并用 $W_P=W_0$：
$$
0=W_P-W_0=\sum_{t=1}^Pr_t\varphi_t^* ,
$$
即对每个输出坐标 $j$ 有 $\sum_tr_t^{(j)}\varphi_t=0$，故 $r^{(j)}\in N_P$。又
$W_{t-1}=W_0+\sum_{s<t}r_s\varphi_s^*$，故
$W_{t-1}\varphi_t=W_0\varphi_t+\sum_{s<t}G_{st}r_s$。由 $\kappa_tr_t=\kappa_ty_t-W_{t-1}\varphi_t=h_t-W_{t-1}\varphi_t$
得
$$
\kappa_tr_t+\sum_{s<t}G_{st}r_s=h_t-u_t ,
$$
即 (2.3)。$u=\Phi_PW_0^\top\in\operatorname{ran}\mathrm{Ev}_P$ 由 (0.1)。$\square$

### 注 2.5（常数步长 $\eta\in(0,2)$）

若 (2.1) 换成 $W_t=W_{t-1}+\eta r_t\varphi_t^*$（$\eta$ 常数），则因子
$I-\eta\nu_t\nu_t^*$ 满足
$\|(I-\eta\nu\nu^*)z\|^2=\|z\|^2-\eta(2-\eta)|\langle z,\nu\rangle|^2$，
在 $0<\eta<2$ 时是压缩且等号 $\iff z\perp\nu$，故引理 2.1 的证明逐字成立（$A_\eta$ 在 $V$ 上严格压缩）。
闭包变为 $\sum_t\eta_tr_t\varphi_t=0$（即 $r\in N_\eta$），稳态方程变为
$$
\kappa_tr_t+\sum_{s<t}G_{st}\eta_sr_s=h_t-u_t ,
$$
即 $(D+L_\eta)r=h-u$，$D=\operatorname{diag}(\kappa_t)$、$(L_\eta)_{ts}=G_{st}\eta_s$。
于是定理 2(4) 的判据不变，定理 3 的常数换成 $\sigma(M_N^\eta)$。$\eta=1$ 即 (2.1)。
（机器核对：CK-02 在 $\eta=1/2,3/4,3/2$ 上与周期映射的精确不动点逐位相同。）

### 引理 2.2（$M_N$ 可逆）

设 $Z$ 为 $N_P$ 的基（$P\times m$），$M_N=Z^\top(D+L)Z$。则 $M_N$ 可逆。

*证明.* 反设 $M_N\rho=0$，$\rho\ne0$，$r=Z\rho\ne0$。则对一切 $z\in N_P$，$z^\top(D+L)r=0$，
即 $(D+L)r\perp N_P$，故 $u:=-(D+L)r\in(N_P^\perp)^d=(\operatorname{col}\Phi_P)^d$；
由 (0.2) 存在 $W_0$ 使 $W_0\varphi_t=u_t$。于是 $(r,W_0)$ 满足零目标 ($h=0$) 的 (2.3)，
且 $\sum_tr_t\varphi_t=\Phi_P^\top r=0$（因 $r\in N_P$）。定义 $W_t=W_0+\sum_{s\le t}r_s\varphi_s^*$；
则 $W_P=W_0$，且由 (2.1) 的逆推 $W_t=W_{t-1}P_t+0\cdot\varphi_t^*$，故 $W_0$ 是 $T_0(W)=WA$
的不动点。由引理 2.1，$W_0$ 的行属于 $V^\perp$，故 $u_t=W_0\varphi_t=0$；于是 $(D+L)r=0$，
$D+L$ 下三角且对角 $\kappa_t>0$ 可逆，$r=0$，矛盾。$\square$

### 定理 2 的证明

1. 由引理 2.3。
2. 由命题 2.4。
3. 在 (2.3) 两端左乘 $Z^\top$：因 $r\in N_P^d$ 可写 $r=Z\rho$，且 $Z^\top u=0$（$u\in(N_P^\perp)^d$），得
   $$
   Z^\top(D+L)Z\,\rho=Z^\top h\ \Longrightarrow\ \rho=M_N^{-1}Z^\top h\ \Longrightarrow\ r=ZM_N^{-1}Z^\top h .
   $$
   周期平均由 $\|r\|_F^2=\operatorname{tr}(r^\top r)=\operatorname{tr}(\rho^\top Z^\top Z\rho)$（$Z$ 正交时 $=\|\rho\|^2$）与
   $r=ZM_N^{-1}Z^\top h$ 直接得到。
4. $r=0\iff Z^\top h=0\iff h\in\operatorname{ran}\mathrm{Ev}_P$（定理 1）。
   反向：若 $h\in\operatorname{ran}\mathrm{Ev}_P$，取插值算子 $W_h$（只看其在 $V$ 上的限制）；它满足
   $W_h\varphi_t=h_t$，故由 (2.1) 每步都是不动点 $W_h=W_hP_t+y_t\varphi_t^*$，从而是 $T$ 的不动点。
   由引理 2.3 的唯一性，$W_*=W_h|_V$（模 $V^\perp$），故 $r_t=y_t-W_h\varphi_t/\kappa_t=y_t-h_t/\kappa_t=0$。
5. $u_t=W_0\varphi_t$，而 $W_0=W_*+W_0^\perp$ 且 $W_0^\perp\varphi_t=0$；$W_*$ 与初始值无关，故 $r$ 与 $W_0$ 无关。
   $\square$

---

## 3. 定理 3（双边界与正下界）

*证明.* 取 $Z$ 正交（$Z^\top Z=I_m$）。由 (3.4)，$r=ZM_N^{-1}Z^\top h$。
正交列给出 $\|Zx\|_F=\|x\|_F$，故
$$
\|r\|_F=\|M_N^{-1}Z^\top h\|_F,\qquad
\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P)=\|P_N^\top h\|_F=\|Z^\top h\|_F ,
$$
最后一步因 $P_N=ZZ^\top$。于是
$$
\sigma_{\max}(M_N)^{-1}\|Z^\top h\|_F\le\|M_N^{-1}Z^\top h\|_F\le\sigma_{\min}(M_N)^{-1}\|Z^\top h\|_F .
$$
又 $\|r\|_F^2=\sum_t\|r_t\|_2^2\le P\max_t\|r_t\|_2^2$，得 (4.2)。$\square$

**注 3.1.** $\sigma_{\min}(M_N)>0$ 由引理 2.2；$\operatorname{dist}_F>0\iff h\notin\operatorname{ran}\mathrm{Ev}_P$ 由定理 1。
故 (4.2) 是"非消失"的**实例级**下界，常数可由 $G$ 显式计算。

---

## 4. 定理 3′（$\kappa$ 变异度）

**(i)** 取 $Z$ 正交。由定理 1 的矩阵形式，$Z^\top h=Q_\kappa B^\top$，$Q_\kappa=Z^\top D_\kappa\Phi_P$。
对任意常数 $\bar\kappa$，
$$
Q_\kappa=Z^\top D_\kappa\Phi_P=Z^\top(D_\kappa-\bar\kappa I)\Phi_P+\bar\kappa Z^\top\Phi_P
=Z^\top(D_\kappa-\bar\kappa I)\Phi_P ,
$$
因 $Z^\top\Phi_P=0$。于是
$$
\|Q_\kappa\|_2\le\|Z\|_2\,\|D_\kappa-\bar\kappa I\|_2\,\|\Phi_P\|_2
=\|\kappa-\bar\kappa\|_\infty\|\Phi_P\|_2 ,
$$
（$\|Z\|_2=1$，$\|D_\kappa-\bar\kappa I\|_2=\max_t|\kappa_t-\bar\kappa|$），且
$$
\operatorname{dist}_F=\|Q_\kappa B^\top\|_F\le\|Q_\kappa\|_2\|B\|_F .
$$
又 $\|\Phi_P\|_2^2=\lambda_{\max}(\Phi_P^\top\Phi_P)=\lambda_{\max}(G)\le\operatorname{tr}G=\sum_t\kappa_t$。
合并即 (5.1)。

**(ii)** 对 $x=B^\top\in\mathbb R^n$ 作正交分解 $x=x_1+x_0$，$x_1\in\operatorname{row}(Q_\kappa)$，$x_0\in\ker Q_\kappa$。
则 $Q_\kappa x=Q_\kappa x_1$，且对 $x_1\in\operatorname{row}(Q_\kappa)$ 有
$\|Q_\kappa x_1\|_2\ge\sigma_{\min}^+(Q_\kappa)\|x_1\|_2$。取范数并用定理 3 得 (5.2)。
$\delta_B=0\iff x_1=0\iff B^\top\in\ker Q_\kappa\iff Q_\kappa B^\top=0\iff h\in\operatorname{ran}\mathrm{Ev}_P$，
此时 $r=0$，与 (5.2) 一致（右端为 0）。

**(iii)** 见 §7。

---

## 5. 定理 4（不存在一致下界）

*证明.* 取 `statement.md` §7 的有理族。验证：
- $\varphi_1+\varphi_2+\varphi_3=(1,0)+(-1/2,b)+(-1/2,-b)=0$，故 $z=(1,1,1)\in N_P$；
- $r_P=2$（$\varphi_1,\varphi_2$ 线性无关，$b\ne0$），$N_P=\operatorname{span}\{z\}$；
- $\kappa=(1,\tfrac14+b^2,\tfrac14+b^2)$，$y=(1,-\tfrac12,-\tfrac12)$，$h=(1,-\tfrac12(\tfrac14+b^2),-\tfrac12(\tfrac14+b^2))$；
- $z^\top h=1-(\tfrac14+b^2)=\tfrac34-b^2$；
- $z^\top(D+L)z=\sum_{t,s}M_{ts}=\sum_t\kappa_t+\sum_{s<t}G_{st}
  =\sum_t\kappa_t+\tfrac12\bigl(\|\sum_t\varphi_t\|^2-\sum_t\kappa_t\bigr)
  =\tfrac12\sum_t\kappa_t=\tfrac34+b^2$；
- 由 (3.4)，$r=z\,\dfrac{z^\top h}{z^\top(D+L)z}$，故 $r_t=\dfrac{3/4-b^2}{3/4+b^2}$；
- $\|h\|_\infty=\max\{1,\tfrac12(\tfrac14+b^2)\}=1$（$b^2<7/4$）。
当 $b^2\to3/4$ 时 $\sup_t|r_t|=\dfrac{|3/4-b^2|}{3/4+b^2}\to0$，而 $\|h\|_\infty\equiv1$。
故对任何 $c>0$，取有理数 $b$ 充分接近 $\sqrt3/2$ 即得 $\sup_t|r_t|<c\|h\|_\infty$，(7.1) 不成立。$\square$

**注 5.1.** 同一族的 $\max\kappa/\min\kappa=(1/4+b^2)\to1$，故"只依赖 $\kappa$ 范围"的正下界也被否定
（在 $c$ 关于该比值一致的意义下）。Gram 阵对每个 $b$ 都是 $3\times3$ 秩 2（奇异，条件数 $\infty$），故本族**不**否定"依赖 Gram 条件数"的形式；
那个形式由 §7 的固定实例否定。

---

## 6. 定理 5（有限周期 vs 一般/稠密轨道）

**(a) 有限周期.** 沿在线迭代，$r_t$ 收敛到周期稳态值 $r^*_1,\dots,r^*_P$（引理 2.3 的 $\rho^k$ 速率）。
若 $r_t\to0$，则每个 $r^*_t=0$；由定理 2(4)，$h\in\operatorname{ran}\mathrm{Ev}_P$。反向由定理 2(4) 直接。
故在有限周期上
$$
r_t\to0\iff r_t\equiv0\iff h\in\operatorname{ran}\mathrm{Ev}_P .
\tag{6.1}
$$
机制是：稳态残差序列是 $P$-周期的，一个收敛到 $0$ 的周期序列必恒为 $0$。

**(b) 一般轨道：等价失效（严格反例）.** 取 $d=1$，$\mathcal H=\mathbb R^2$，$v=(1,0)$，
$$
\varphi_1=2v,\qquad \varphi_t=v\ (t\ge2),\qquad y_1=2,\quad y_t=1\ (t\ge2),
$$
即 $y_t=W_g\varphi_t$，$W_g=(1,0)$（$W_g(2v)=2$，$W_gv=1$）。则
- $\kappa_1=4$，$\kappa_t=1\ (t\ge2)$；
- $h_1=\kappa_1y_1=8$，$h_t=1\ (t\ge2)$；
- 若存在单个 $W$ 使 $W\varphi_t=h_t$ 对一切 $t$，则尾部迫使 $Wv=1$，于是
  $W\varphi_1=W(2v)=2\ne8=h_1$，矛盾；故 $h\notin\operatorname{ran}\mathrm{Ev}_\infty$；
- 在线残差（精确有理数）：$r_1=2$，$r_2=-3$，$r_t=0\ (t\ge3)$（$W_1=(4,0)$，$W_2=(1,0)$），
  故 $r_t\to0$（事实上最终为 $0$）。
所以 (6.1) 在非周期轨道上**失效**。原因：有限周期上"$P$ 个相位都要满足"强制 $r\equiv0$；
一般轨道上，早期方向不再出现，残差可以先非零后归零，而全局目标仍不可实现。

**(c) 光滑衰减轨道的数值例（非证明）.** $\varphi_t=(1,1,2^{-t})$，$y_t=1$，$\kappa_t=2+4^{-t}$
（仿射核 $K(x,y)=1+x\cdot y$ 在点列 $p_t=(1,2^{-t})$ 上；$y_t=W_g\varphi_t$，$W_g=(0,1,0)$）。
$h_t=\kappa_t=2+4^{-t}$ **不可**实现：否则存在 $w=(w_0,w_1,w_2)$ 使
$w_0+w_1+w_2s=2+s^2$ 对一切 $s\in\{2^{-t}\}$ 成立；右端是 $s$ 的非线性二次多项式，
若与线性函数在无穷多个 $s$ 上相等，则差为零多项式，但其 $s^2$ 系数为 $1$，矛盾。
数值上 raw CKD 的 $|r_t|$ 在 $t=10,20,30,40$ 为
$2.40\times10^{-4},2.36\times10^{-7},2.30\times10^{-10},2.25\times10^{-13}$（`counterexamples.py` CE-07b），
即 $r_t\to0$ 而 $h$ 不可实现。该收敛**仅作数值一致性**记录，不构成本节的证明；
严格的反例是 (b)。

**(d) 稠密/等分布轨道.** 此时 $V$ 取闭张成，$h\in\operatorname{ran}\mathrm{Ev}_\infty$ 是无穷多个约束的
同时可实现性（典型的空或闭子空间条件），与有限周期的线性代数判据**不是同一对象**。
算子恢复的正确工具是 T1-B 的 $\Delta=\|W_g(I-P_V)\|^2_{\HS}$（需 $Q_N\to P_{V^\perp}$），
其无条件版本已被 T1-B CE-03/CE-04 否定。本文件不对稠密轨道作任何正面断言。

---

## 7. 被推翻的候选：T2 §4(3) 的 $\kappa$ 变异度正下界

### 7.1 被检验的命题（逐字量词）

> $(P_3)$ 存在常数 $c>0$，只依赖 $\max_t\kappa_t/\min_t\kappa_t$ 与周期 Gram 阵 $G$ 的条件数，
> 使得对**一切**有限周期实例（$P$、$\varphi_t$、$\kappa_t$、$y_t=B\varphi_t$），
> $$
> \frac1P\sum_{t=1}^P\frac{\|r_t\|^2}{\kappa_t}\ \ge\ c\,\|B\|_{\mathrm{op}}^2 .
> $$

（这是 T2 §4 "要证三件事" 的第 (3) 条，按最字面的读法：$c>0$ 且只依赖所述两个量。）

### 7.2 反例（精确有理数）

取仿射核 $K(p,q)=1+p^\top q$，$9/7$ 轨道（例 A′）：
$$
P=3,\quad \varphi_t=(1,p_t)=(1,2,1),(1,-3,2),(1,1,-3),\quad
\kappa=(6,14,11),\quad y=(-3,1,2),\quad B=(0,1,-1).
$$
- $\operatorname{rank}\Phi_P=3$（三向量行列式 $21\ne0$），故 $N_P=\{0\}$，$h\in\operatorname{ran}\mathrm{Ev}_P$；
- 定理 2：$r=(0,0,0)$，故左端 $=0$；
- $\|B\|_{\mathrm{op}}^2=\|B\|_2^2=2>0$；
- $\max\kappa/\min\kappa=14/6=7/3$，$G=\begin{pmatrix}6&-3&0\\-3&14&-8\\0&-8&11\end{pmatrix}$
  的特征值为 $3,7,21$，条件数 $=7$（有限、温和）。

于是对任意 $c>0$，$(P_3)$ 要求 $0\ge 2c>0$，矛盾。**故 $(P_3)$ 为假**；
被推翻的量词是"对一切实例"（存在一个实例使结论对每个 $c>0$ 都失败），
且该实例的两个"允许依赖量"都取有限值，堵住了"$c$ 可退化"的退路。

### 7.3 剩下什么

- 若允许 $c$ 依赖 $B$ 的方向（如 (5.2) 的 $\delta_B$），正下界成立；
- 若允许 $c=0$，$(P_3)$ 空洞；
- 正确的"依赖 $\kappa$ 变异度"陈述是 (5.1) 的**上界**：残差的量级不超过
  $\|\kappa-\bar\kappa\|_\infty$ 乘以几何因子。这与"$\kappa$ 常数 $\Rightarrow$ 残差为 0"一致，
  但不能反向给出正下界。

**处理.** 该分支按任务要求**停止**（见 `STOP.md`）：不再尝试把 $(P_3)$ 修成正面定理；
T3 交付的是定理 1–3、3′(i)(ii)、4、5。

---

## 8. 证明依赖图与检查对应

| 结论 | 依赖 | 机器检查 |
|---|---|---|
| 定理 1 | (0.1)–(0.3) | CK-01（300 精确实例）、CK-06 |
| 推论 1.1 | $Z^\top\Phi=0$ | CK-04、CK-14（原稿 $G_{1/2}$ 度量控制） |
| 推论 1.2 | $G\succ0$ | CK-05（指数核 $P=3,5$） |
| 引理 2.1 | 等式情形（C-01） | CK-08（顺序）、CK-09（$W_0$） |
| 引理 2.2 | 引理 2.1 + $D+L$ 可逆 | CK-02（闭式 = 精确不动点） |
| 定理 2 | 引理 2.1–2.3、命题 2.4 | CK-02、CK-03（60 周期）、CK-10（$\eta$） |
| 定理 3 | (3.4) + 奇异值 | CK-07 |
| 定理 3′(i) | $Q_\kappa=Z^\top(D-\bar\kappa I)\Phi$ | CK-12 |
| 定理 3′(iii) | 反例 | CE-02、CE-05 |
| 定理 4 | 有理族 | CE-06 |
| 定理 5 | 周期序列 + 倍增例 | CE-07a、CE-07b |

**没有一项结论依赖 T1C-6 的对齐约定或 T1-B L-4 的错误步骤。**
