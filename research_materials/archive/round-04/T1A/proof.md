# T1-A 证明：从定义独立推导

> 本文件给出 `statement.md` 全部命题的逐步证明。每一步注明依据；不使用
> “显然 / 易见”。乘序、转置与 $t$ 的范围在出现处逐一核对。
> 与 R02-D、R03-B 的一致性**不作为依据**；§7 才作对照。

---

## 0. 约定与初等事实

固定 $m\ge2$，$L\ge1$。$u_t\in\mathbb R^m$，$\|u_t\|_2=1$，$P_t=I_m-u_tu_t^\top$。
$\Phi(t,L)=P_{t+L-1}\cdots P_{t+1}P_t$（**最左因子为最大下标**），$E_t=E_{t-1}P_t\in\mathbb R^{1\times m}$。
固定窗口时记 $P_s:=P_{t+s-1}$、$u_s:=u_{t+s-1}$（$s=1,\dots,L$），$\Phi:=P_LP_{L-1}\cdots P_1$。

**引理 0.1（投影）.** $P_s$ 对称、幂等、$\|P_s\|_2=1$；$\ker P_s=\operatorname{span}\{u_s\}$；
$P_s$ 在 $u_s^\perp$ 上为恒等。

*证明.* $P_s^\top=P_s$，$P_s^2=I-2u_su_s^\top+u_su_s^\top u_su_s^\top=I-u_su_s^\top=P_s$。
$\operatorname{im}P_s\subseteq u_s^\perp$ 且 $\dim\ker P_s=1$、$\ker P_s=\operatorname{span}u_s$。
$P_s$ 在 $u_s^\perp$ 上是恒等、在 $u_s$ 上为 $0$，故特征值只有 $1,0$，$\|P_s\|_2=1$。$\square$

**引理 0.2（望远镜）.** 令 $z_0=v\in\mathbb R^m$，$z_s=P_sz_{s-1}$，$d_s:=z_{s-1}^\top u_s$。则
$$
z_s=z_{s-1}-d_su_s,\qquad \|z_s\|^2=\|z_{s-1}\|^2-d_s^2,
\qquad
\|v\|^2-\|\Phi v\|^2=\sum_{s=1}^{L}d_s^2=:\delta .
$$
*证明.* $P_sz_{s-1}=z_{s-1}-u_s(u_s^\top z_{s-1})=z_{s-1}-d_su_s$。
$\|z_s\|^2=\|z_{s-1}\|^2-2d_s(z_{s-1}^\top u_s)+d_s^2\|u_s\|^2=\|z_{s-1}\|^2-d_s^2$。
对 $s=1..L$ 求和并注意 $z_L=P_L\cdots P_1v=\Phi v$、$z_0=v$，得第二式。$\square$

**引理 0.3（$a_s$ 恒等式）.** 定义 $a_s:=P_1P_2\cdots P_{s-1}u_s$（$s=1$ 时 $a_1=u_1$）。则
$$
d_s=v^\top a_s,\qquad
I-\Phi^\top\Phi=\sum_{s=1}^{L}a_sa_s^\top .
$$
*证明.* 因 $P_r=P_r^\top$，$(P_{s-1}\cdots P_1)^\top=P_1\cdots P_{s-1}$，故
$d_s=z_{s-1}^\top u_s=(P_{s-1}\cdots P_1v)^\top u_s=v^\top P_1\cdots P_{s-1}u_s=v^\top a_s$。
对任意 $v$：$v^\top(I-\Phi^\top\Phi)v=\|v\|^2-\|\Phi v\|^2=\sum_s d_s^2=\sum_s(v^\top a_s)^2
=v^\top\bigl(\sum_sa_sa_s^\top\bigr)v$（引理 0.2）。左右两端对一切 $v$ 相等且均为对称阵，故矩阵相等。$\square$

**引理 0.4（$a_s$ 展开）.** 对 $1\le s\le L$，
$$
u_s=a_s+\sum_{r=1}^{s-1}(u_r^\top u_s)\,a_r .\tag{0.1}
$$
*证明.* $I-P_1\cdots P_{s-1}=\sum_{r=1}^{s-1}P_1\cdots P_{r-1}(I-P_r)
=\sum_{r=1}^{s-1}(P_1\cdots P_{r-1}u_r)u_r^\top=\sum_{r=1}^{s-1}a_ru_r^\top$，其中用了
$P_1\cdots P_{r-1}-P_1\cdots P_r=P_1\cdots P_{r-1}(I-P_r)$ 与 $I-P_r=u_ru_r^\top$。
于是 $(I-P_1\cdots P_{s-1})u_s=\sum_{r<s}a_r(u_r^\top u_s)$，即 $u_s-a_s=\sum_{r<s}(u_r^\top u_s)a_r$。$\square$

**引理 0.5（2D 乘积公式）.** 若 $m=2$，$u_s=(\cos\theta_s,\sin\theta_s)$，则
$$
\Bigl\|P_{\theta_L}\cdots P_{\theta_1}\Bigr\|_2=\prod_{s=1}^{L-1}\bigl|\cos(\theta_{s+1}-\theta_s)\bigr|.
$$
*证明.* 记 $w_s=(-\sin\theta_s,\cos\theta_s)=u_s^\perp$，单位且 $P_{\theta_s}=w_sw_s^\top$。
$P_{\theta_{s+1}}P_{\theta_s}=(w_{s+1}^\top w_s)\,w_{s+1}w_s^\top=\cos(\theta_{s+1}-\theta_s)\,w_{s+1}w_s^\top$，
连乘为 $\bigl(\prod_s\cos(\theta_{s+1}-\theta_s)\bigr)w_Lw_1^\top$，秩一，谱范数为诸余弦绝对值之积。$\square$

---

## 1. 误差递推的独立核验（转置、乘序、边界）

**命题 1.1.** 对一切 $t\ge1$、$L\ge1$：
$$
E_{t+L-1}=E_{t-1}\,\Phi(t,L)^\top
=E_{t-1}\,\bigl(P_tP_{t+1}\cdots P_{t+L-1}\bigr).\tag{1.1}
$$
作为矩阵恒等式，右侧写成 $E_{t-1}\Phi(t,L)$ **一般是错的**。

*证明.* 由 $E_j=E_{j-1}P_j$ 逐次右乘：
$E_{t+L-1}=E_{t-1}P_tP_{t+1}\cdots P_{t+L-1}$。
而 $\Phi(t,L)^\top=(P_{t+L-1}\cdots P_t)^\top=P_t^\top\cdots P_{t+L-1}^\top=P_t\cdots P_{t+L-1}$
（用 $P_j^\top=P_j$），与上式一致，得 (1.1)。
若改写成 $E_{t-1}\Phi(t,L)$，则乘积顺序被反转；由于 $P$ 一般不对易，二者之差一般非零：
取 $m=2$、$\theta_1=0,\theta_2=\pi/3,\theta_3=\pi/2$，$E_{t-1}=(1,0)$，则
$E_{t-1}(\Phi-\Phi^\top)\ne0$（`checks.py` B 段对多组精确有理配置给出严格不等）。
范数不受影响，因 $\|\Phi\|_2=\|\Phi^\top\|_2$。$\square$

**推论 1.2（边界与 $t$ 的范围）.** (i) $t=1$ 时 $E_{t-1}=E_0$，窗口为 $\{1,\dots,L\}$：
$E_L=E_0\Phi(1,L)^\top$。(ii) $L=1$：$E_t=E_{t-1}P_t=E_{t-1}\Phi(t,1)^\top$，$\Phi(t,1)=P_t$。
(iii) 一般 $t\ge1$ 时 $E_{t-1}$ 总有定义（$t-1\ge0$）；不存在“负下标”边界项。
(iv) 维数：$E_{t-1}\in\mathbb R^{1\times m}$，$\Phi^\top\in\mathbb R^{m\times m}$，乘积为 $\mathbb R^{1\times m}$，与 $E_{t+L-1}$ 同型。

**块迭代的乘序（后文 T1 用）.** 令 $B_k:=P_{kL+1}P_{kL+2}\cdots P_{(k+1)L}$（**增序**）。则
$$
E_{(k+1)L}=E_{kL}B_k,\qquad
B_k^\top=P_{(k+1)L}\cdots P_{kL+1}=\Phi(kL+1,L).\tag{1.2}
$$
核对：$\Phi(kL+1,L)=P_{(kL+1)+L-1}\cdots P_{kL+1}=P_{(k+1)L}\cdots P_{kL+1}$，与 $B_k^\top$ 逐字相同。
故 $\|B_k\|_2=\|B_k^\top\|_2=\|\Phi(kL+1,L)\|_2$。

---

## 2. 定理 T1：PE-3 ⇒ 窗口收缩与几何恢复

**定理 T1.** 设 PE-3 以 $(L,\mu)$ 成立。记 $S_L=\sum_{k=0}^{L-1}(1+\sqrt k)^2$，
$q=\sqrt{1-\mu/S_L}$。则
$$
\|\Phi(t,L)\|_2\le q\le\sqrt{1-\frac{\mu}{4L^2}}<1,\qquad
\|E_t\|_2\le q^{\lfloor t/L\rfloor}\|E_0\|_2\ (t\ge0).
$$

*证明.* **第 1 步（固定窗口，任意单位 $v$）.** 由引理 0.2，$\delta=\sum_s d_s^2=1-\|\Phi v\|^2$。
于是每个 $|d_s|\le\sqrt\delta$。

**第 2 步（位移估计）.** 由引理 0.2，$v-z_{s-1}=\sum_{r=1}^{s-1}(z_{r-1}-z_r)=\sum_{r<s}d_ru_r$。故
$$
\|v-z_{s-1}\|\le\sum_{r<s}|d_r|\le\sqrt{s-1}\,\sqrt{\textstyle\sum_{r<s}d_r^2}\le\sqrt{(s-1)\delta},
$$
最后一步用 Cauchy–Schwarz。

**第 3 步（$|v^\top u_s|$ 的界）.** 用 $d_s=z_{s-1}^\top u_s$：
$$
|v^\top u_s|=|d_s+(v-z_{s-1})^\top u_s|\le|d_s|+\|v-z_{s-1}\|\le\sqrt\delta\bigl(1+\sqrt{s-1}\bigr).
$$

**第 4 步（对 Gram 求和）.** $\langle v,Gv\rangle=\sum_{s=1}^L(v^\top u_s)^2
\le\delta\sum_{s=1}^L(1+\sqrt{s-1})^2=\delta S_L$。

**第 5 步（下界转上界）.** $G\succeq\mu I$ 给出 $\langle v,Gv\rangle\ge\mu\|v\|^2=\mu$。
与第 4 步合并：$\delta\ge\mu/S_L$，即
$$
\|\Phi v\|^2=1-\delta\le1-\frac{\mu}{S_L}.
$$
此式对**每个**单位 $v$ 成立，故 $\|\Phi\|_2^2=\sup_{\|v\|=1}\|\Phi v\|^2\le1-\mu/S_L$。

**第 6 步（根号有定义）.** $\mu\le\operatorname{tr}G=L\le S_L$（$S_L\ge L$，因每项 $\ge1$），故
$1-\mu/S_L\in[0,1)$，$q$ 为实数且 $<1$。

**第 7 步（块迭代）.** 由 (1.2)，$E_{(k+1)L}=E_{kL}B_k$，且
$\|B_k\|=\|\Phi(kL+1,L)\|\le q$。故 $\|E_{(k+1)L}\|\le q\|E_{kL}\|$，归纳得
$\|E_{kL}\|\le q^k\|E_0\|$。对一般 $t\ge0$，令 $k=\lfloor t/L\rfloor$，则
$E_t=E_{kL}P_{kL+1}\cdots P_t$，因 $\|P_j\|=1$ 有 $\|E_t\|\le\|E_{kL}\|\le q^k\|E_0\|$。
（$t<L$ 时 $k=0$，$\|E_t\|\le\|E_0\|$，与 $q^0=1$ 相符。）$\square$

**推论 2.1（PE-3 ⇒ PE-5）.** 取 $\gamma=1-q\in(0,1]$，则 $\forall t:\|\Phi(t,L)\|\le1-\gamma$。
且 $q=\sqrt{1-\mu/S_L}\le1-\frac{\mu}{2S_L}$（用 $\sqrt{1-x}\le1-x/2$），故
$\gamma\ge\frac{\mu}{2S_L}\ge\frac{\mu}{8L^2}$。

### 2.3 定理 T2：更锐的 $2L^2$ 常数

**命题 2.2（$S_L\le2L^2$）.** 对一切整数 $L\ge1$，$S_L\le2L^2$。

*证明.* $S_L=\sum_{k=0}^{L-1}(1+2\sqrt k+k)=L+2\sum_{k=1}^{L-1}\sqrt k+\frac{L(L-1)}2$。
由 $\sqrt x$ 单调递增，$\sum_{k=1}^{L-1}\sqrt k\le\int_0^{L}\sqrt x\,dx=\frac23L^{3/2}$。故
$$
S_L\le L+\frac43L^{3/2}+\frac{L(L-1)}2=\frac L2+\frac{L^2}2+\frac43L^{3/2}.
$$
要证 $\le2L^2$，等价于（$L>0$ 除之）$\frac43\sqrt L+\frac12\le\frac32L$。
令 $h(L)=\frac32L-\frac43\sqrt L-\frac12$。$h(2)=3-\frac43\sqrt2-\frac12>0$；且
$h'(L)=\frac32-\frac{2}{3\sqrt L}>0$（$L\ge1$），故 $L\ge2$ 时 $h>0$。
$L=1$ 时 $S_1=1\le2$ 直接成立。$\square$

**推论 2.3.** $q\le\sqrt{1-\mu/(2L^2)}\le\sqrt{1-\mu/(4L^2)}$。即 spec 的 $4L^2$ 界**正确但非最优**
（同一论证给出因子 2 的改进）。又 $S_L=\frac{L^2}2+O(L^{3/2})$，故该论证的常数自然尺度约为 $\frac12$，
欲再改进须换论证（例如利用 $u_s$ 之间的夹角结构，而非仅用 $|u_r^\top u_s|\le1$）。

（备用：更粗的 $4L^2$ 亦可直接由 $(1+\sqrt k)^2\le4L$（$k\le L-1$）求和得到，与 R02 一致。）

---

## 3. 定理 T3：反向候选（PE-5 ⇒ PE-3），完整证明

**定理 T3.** 设 $\forall t:\|\Phi(t,L)\|_2\le1-\gamma$，$\gamma\in(0,1]$。则
$$
G_{t,L}\succeq\frac{\gamma^2}{(2^L-1)^2}\,I_m\qquad(\forall t\ge1).
$$

*证明.* 固定窗口，沿用 §0 记号，$\Phi=P_L\cdots P_1$，并设 $v\in\mathbb R^m$ 为任意单位向量。
记
$$
\varepsilon:=v^\top Gv=\sum_{s=1}^{L}(v^\top u_s)^2,\qquad b_s:=v^\top a_s\ (s=1,\dots,L).
$$

**(i) 逐项界.** 由 $\varepsilon=\sum_r(v^\top u_r)^2$ 得对每个 $s$：$|v^\top u_s|\le\sqrt\varepsilon$。

**(ii) 恒等式 $v-\Phi v=\sum_s b_su_s$.** 由引理 0.2，$z_{s-1}-z_s=d_su_s$。对 $s=1..L$ 求和：
$v-\Phi v=z_0-z_L=\sum_sd_su_s$。由引理 0.3，$d_s=v^\top a_s=b_s$。故 $v-\Phi v=\sum_sb_su_s$。

**(iii) 递推.** 对 (0.1) 左乘 $v^\top$：$v^\top u_s=b_s+\sum_{r<s}(u_r^\top u_s)b_r$。于是
$$
|b_s|\le|v^\top u_s|+\sum_{r<s}|u_r^\top u_s|\,|b_r|\le\sqrt\varepsilon+\sum_{r<s}|b_r|,
\tag{3.1}
$$
最后一步用 $|u_r^\top u_s|\le\|u_r\|\|u_s\|=1$。

**(iv) 求和界.** 令 $B_s=\sum_{r=1}^{s}|b_r|$。由 (3.1)，$B_s=B_{s-1}+|b_s|\le2B_{s-1}+\sqrt\varepsilon$，
且 $B_1\le\sqrt\varepsilon$。归纳：若 $B_{s-1}\le(2^{s-1}-1)\sqrt\varepsilon$，则
$B_s\le2(2^{s-1}-1)\sqrt\varepsilon+\sqrt\varepsilon=(2^{s}-1)\sqrt\varepsilon$。故
$$
B_L=\sum_{s=1}^{L}|b_s|\le(2^{L}-1)\sqrt\varepsilon.\tag{3.2}
$$

**(v) 三角不等式.** 由 (ii)，$\|v-\Phi v\|\le\sum_s|b_s|\,\|u_s\|=B_L$。又
$\|\Phi v\|\ge\|v\|-\|v-\Phi v\|=1-\|v-\Phi v\|$，即 $1-\|\Phi v\|\le\|v-\Phi v\|$。合并：
$$
1-\|\Phi v\|\le B_L\le(2^L-1)\sqrt\varepsilon.\tag{3.3}
$$

**(vi) 用假设.** 因 $\|\Phi v\|\le\|\Phi\|_2\le1-\gamma$，有 $1-\|\Phi v\|\ge\gamma$。代入 (3.3)：
$\gamma\le(2^L-1)\sqrt\varepsilon$，即
$$
v^\top Gv=\varepsilon\ge\frac{\gamma^2}{(2^L-1)^2}.
$$
$v$ 为任意单位向量，故 $G\succeq\frac{\gamma^2}{(2^L-1)^2}I$。$\square$

### 3.1 常数、量词与 $L$ 范围逐项核对

| 检查点 | 结论 |
|---|---|
| 常数 $2^L-1$ 的来源 | (iv) 的递推 $B_s\le2B_{s-1}+\sqrt\varepsilon$，初值 $B_1\le\sqrt\varepsilon$，解为 $B_s\le(2^s-1)\sqrt\varepsilon$。核对 $s=1,2,3$：$1,3,7$ 倍 $\sqrt\varepsilon$，与 $2^s-1$ 相符 |
| 是否有隐含放大 | (iii) 只用到 $\|u_s\|=1$、$|u_r^\top u_s|\le1$；(v) 只用三角不等式；无其它假设 |
| 量词 | 对**每个**单位 $v$ 成立，故给出**算子**下界 $G\succeq\mu I$；$L$ 与假设中的 $L$ **相同**；$\mu$ 不依赖 $t$ |
| $L=1$ | $\Phi=P_t$，$\|\Phi\|=1$（$m\ge2$），假设 $\|\Phi\|\le1-\gamma$（$\gamma>0$）**不可能**，蕴含空真；$m=1$ 时 $P_t=0$、$G=1\ge\gamma^2$ 成立 |
| $L\ge2$ 非平凡 | 由 P4（§4.1），非平凡还需 $L\ge m$；此时 $\gamma^2/(2^L-1)^2\le1\le L/m=\operatorname{tr}G/m$，与 $\lambda_{\min}\le\operatorname{tr}/m$ 相容，结论**可行**，不产生矛盾 |
| 常数是否可改进 | 可以，且可指数级改进：见 §5 的 P5/P6 与 §5.3 的尺度分析。T3 的常数**正确但极保守** |

**T3 与 R03-B 的关系**：R03-B 首次写出同一候选并给出同量级的证明；本 §3 是从引理 0.1–0.4 与
恒等式 (ii) 独立重建的证明（组织方式不同：以 $B_s$ 的求和递推代替 $e_s=\|z_s-v\|$ 的逐步递推，
并显式核对 $\|\Phi v\|\le\|\Phi\|$ 这一步），结论一致，故**确证**该候选为真。

---

## 4. 非平凡性、PE 关系与分离

### 4.1 P4：$L<m$ 时两个条件都不可能成立

**命题 P4.** 设 $L<m$。则对每个 $t$：$\|\Phi(t,L)\|_2=1$ 且 $\lambda_{\min}(G_{t,L})=0$。
故 PE-5（$\gamma>0$）与 PE-3（$\mu>0$）都**不可能**成立。又 $L=1,m\ge2$ 时同样失败。

*证明.* 令 $W=\bigcap_{s=t}^{t+L-1}u_s^\perp$。每个 $u_s^\perp$ 维数 $m-1$，$L$ 个交集维数
$\ge m-L\ge1$。取单位 $w\in W$，则 $P_sw=w$ 对 $s=t,\dots,t+L-1$，故 $\Phi(t,L)w=w$，
$\|\Phi\|\ge1$；结合 $\|\Phi\|\le\prod_s\|P_s\|=1$ 得 $\|\Phi\|=1$。
又 $Gw=\sum_su_s(u_s^\top w)=0$，$G$ 奇异，$\lambda_{\min}(G)=0$。$\square$

（$L\ge m$ 时两条件可以成立：取任意 $m$ 个正交单位向量构成一窗，$G=I$，$\mu=1$；
乘积 $\Phi=0$，$\gamma=1$。）

### 4.2 R3：PE-3 ⇒ PE-2

**命题 R3.** 若 PE-3 以 $(L,\mu)$ 成立，则 $\liminf_{T}\lambda_{\min}(S_T/T)\ge\mu/L>0$。

*证明.* 对 $T\ge L$，把 $\{1,\dots,\lfloor T/L\rfloor L\}$ 分成 $J=\lfloor T/L\rfloor$ 个不相交的
长度 $L$ 窗口 $\{jL+1,\dots,(j+1)L\}$。每个窗口的 Gram $G_{jL+1,L}\succeq\mu I$，求和得
$S_T\succeq\sum_{j=0}^{J-1}G_{jL+1,L}\succeq J\mu I$（余项 PSD）。故
$\lambda_{\min}(S_T/T)\ge\frac{\mu J}{T}\ge\frac{\mu}{L}\bigl(1-\frac LT\bigr)\to\frac\mu L$。$\square$

### 4.3 R4/R5：PE-2 ⇏ PE-3（⇏ PE-5），且 PE-2 ⇏ 恢复

**构造（慢转周期，X1）.** 周期 $k=1,2,\dots$ 长 $N_k=4^k$；在第 $k$ 周期内
$u$ 依次取角 $\theta_j=2\pi j/N_k$（$j=0,\dots,N_k-1$），即 $u=(\cos\theta_j,\sin\theta_j)$。

**引理 4.1（整周期 Gram）.** $\sum_{j=0}^{N-1}u_ju_j^\top=\frac N2I_2$（$N>2$）。

*证明.* 令 $\omega=e^{2\pi i/N}$。$\sum_j\cos^2\theta_j=\frac N2+\frac12\Re\sum_j\omega^{2j}$，
$\sum_j\sin^2\theta_j=\frac N2-\frac12\Re\sum_j\omega^{2j}$，$\sum_j\cos\theta_j\sin\theta_j=\frac12\Im\sum_j\omega^{2j}$。
几何级数：$(\omega^2)^N=1$、$\omega^2\ne1$（$N>2$），故 $\sum_{j=0}^{N-1}\omega^{2j}=\frac{\omega^{2N}-1}{\omega^2-1}=0$。
于是三式为 $N/2,N/2,0$。$\square$

**R4：PE-3 失败.** 固定 $L\ge2$。对充分大的 $k$，存在完全落在第 $k$ 周期内的长度 $L$ 窗口，
其中 $L$ 个角落在宽 $\beta=2\pi(L-1)/N_k$ 的弧内。取该弧中点方向 $e$、$v=e^\perp$（单位），则
$v^\top u_j=\sin(\theta_j-\theta_e)$，$|v^\top u_j|\le\sin(\beta/2)$，故
$$
\lambda_{\min}(G_{t,L})\le v^\top G_{t,L}v=\sum_j(v^\top u_j)^2\le L\sin^2\!\bigl(\tfrac{\beta}{2}\bigr)
=L\sin^2\!\Bigl(\tfrac{\pi(L-1)}{N_k}\Bigr)\xrightarrow[k\to\infty]{}0 .
$$
于是 $\inf_t\lambda_{\min}(G_{t,L})=0$，对任何 $\mu>0$ 都破坏 PE-3。由 T3 的等价性，PE-5 亦失败。

**PE-2 成立.** 设 $T$ 落在第 $k$ 周期（$T=\sum_{j<k}N_j+m$，$1\le m\le N_k$）。由引理 4.1，前 $k-1$ 个
整周期贡献 $\bigl(\sum_{j<k}N_j/2\bigr)I$；当前周期只取部分和，为 PSD。故
$$
S_T\succeq\frac{\sum_{j<k}N_j}{2}I,\qquad T\le\sum_{j\le k}N_j,
\qquad
\frac{\lambda_{\min}(S_T/T)}{1}\ge\frac{\sum_{j<k}N_j/2}{\sum_{j\le k}N_j}
=\frac{4^k-4}{2(4^{k+1}-4)}\xrightarrow[k\to\infty]{}\frac18 .
$$
（$k=2$ 时比值 $=1/10$，随 $k$ 单调升向 $1/8$。）故 $\liminf_T\lambda_{\min}(S_T/T)\ge1/8>0$：PE-2 成立。

**R5：PE-2 不保证恢复.** 改用 $N_k=8^k$（无 $\cos(\pi/2)=0$ 的因子）。$m=2$ 时由引理 0.5，
$\Pi_t:=P_{\theta_t}\cdots P_{\theta_1}=\bigl(\prod_{s=1}^{t-1}\cos\Delta_s\bigr)\,w_{\theta_t}w_{\theta_1}^\top$
（秩一），$E_t=E_0\Pi_t$，$\Delta_s=2\pi/N_k$（第 $k$ 周期内的每步角增量）。

**累计乘积不趋于零.** 对 $0\le x\le\pi/4$ 有 $-\log\cos x=\int_0^x\tan u\,du\le x^2$
（因 $u\le\pi/4$ 时 $\tan u\le2u$）。于是
$$
\prod_{s\le t}|\cos\Delta_s|\ \ge\ \exp\Bigl(-\sum_{s\le t}\Delta_s^2\Bigr)
\ \ge\ \exp\Bigl(-4\pi^2\sum_{k\ge1}8^{-k}\Bigr)=e^{-4\pi^2/7}>0
$$
（用 $\sum_s\Delta_s^2=\sum_kN_k(2\pi/N_k)^2=4\pi^2\sum_kN_k^{-1}=4\pi^2/7$）。记为 $c:=e^{-4\pi^2/7}$。

**误差不收敛到零.** 对任意固定的 $E_0\ne0$，$E_t=\bigl(\prod_{s<t}\cos\Delta_s\bigr)(E_0\cdot w_{\theta_t})\,w_{\theta_1}^\top$。
每个周期内 $\theta_t$ 扫过整圆，故存在无限多 $t$ 使 $E_0\cdot w_{\theta_t}\ge\frac12\|E_0\|$。沿该子列
$$
\|E_t\|\ \ge\ \tfrac12\|E_0\|\prod_{s<t}|\cos\Delta_s|\ \ge\ \tfrac c2\|E_0\|>0,
$$
故 $\limsup_t\|E_t\|>0$，$\|E_t\|\not\to0$：**恢复失败**；而 PE-2 仍成立（同 §4.3 的整周期论证）。
（数值：$\prod\cos$ 的实际极限 $\approx0.044$，`counterexamples.log`；解析下界 $c=e^{-4\pi^2/7}\approx0.0036$。）
即 **PE-2 既不能推出 PE-3，也不足以保证算子恢复。**

### 4.4 R6：PE-3/PE-5 不是恢复的必要条件（X2）

**构造.** 周期（块）$k=2,3,\dots$：先重复 $k$ 次 $e_1$，再重复 $k$ 次 $u_k$，其中
$$
u_k=\Bigl(\frac{k-1}{k},\ \frac{\sqrt{2k-1}}{k}\Bigr),\qquad \|u_k\|=1,\qquad e_1^\top u_k=\frac{k-1}{k}.
$$

**PE-3/PE-5 失败.** 固定 $L$。取 $k\ge L$，落在第 $k$ 块前半（全为 $e_1$）的长度 $L$ 窗口满足
$G_{t,L}=Le_1e_1^\top$，$\lambda_{\min}=0$；且 $\Phi=P_{e_1}^L=P_{e_1}$，$\|\Phi\|=1$。
故 $\inf_t\lambda_{\min}(G_{t,L})=0$、$\sup_t\|\Phi(t,L)\|=1$：PE-3 与 PE-5 均失败。

**恢复成立.** 块内方向恒定，$P_{e_1}^k=P_{e_1}$、$P_{u_k}^k=P_{u_k}$（幂等）。故第 $k$ 块的乘子为
$M_k=P_{e_1}P_{u_k}$（先 $k$ 次 $e_1$ 再 $k$ 次 $u_k$，右乘顺序）。由 2D 公式（引理 0.5 的秩一计算），
$\|M_k\|=\|P_{u_k}P_{e_1}\|=|e_1^\top u_k|=\frac{k-1}{k}$（两式互为转置，谱范数相同）。取 $E_0=w_1^\top$
（$w_1=e_1^\perp$，$E_0w_1\ne0$），则经 $K$ 块后
$$
\|E\|\le\|E_0\|\prod_{k=2}^{K}\frac{k-1}{k}=\frac{\|E_0\|}{K}\xrightarrow[K\to\infty]{}0
$$
（望远镜 $\prod_{k=2}^K\frac{k-1}{k}=\frac1K$）。故恢复成立而 PE 失败：**PE-3/PE-5 对恢复不必要。**
（`counterexamples.py` X2 以有理数/代数数精确核验 $\|P_{u_k}P_{e_1}\|=(k-1)/k$ 与望远镜。）

### 4.5 小结（充分/必要/不充分）

- 充分：PE-3（T1）、PE-5（T3）对收缩；配合 §6 的 (a)–(d) 对恢复。
- 必要：PE-2 对 PE-3（R3 的逆否）；PE-3/PE-5 **不**是恢复之必要（R6）。
- 不充分：PE-2 对 PE-3（R4）与对恢复（R5）。
- 等价：PE-3 $\Leftrightarrow$ PE-5（同一 $L$；常数不对称：$\gamma\ge\mu/(2S_L)$、$\mu\ge\gamma^2/(2^L-1)^2$）。

---

## 5. 结构恒等式 P5 与条件性锐化 P6

### 5.1 命题 P5（精确）

**命题 P5.** 令 $U=[u_1\cdots u_L]\in\mathbb R^{m\times L}$、$A=[a_1\cdots a_L]\in\mathbb R^{m\times L}$、
$T\in\mathbb R^{L\times L}$ 为单位上三角、$T_{rs}=u_r^\top u_s\ (r<s)$、$T_{ss}=1$。则
$$
U=AT,\qquad G=UU^\top=A\,TT^\top A^\top,\qquad H:=I-\Phi^\top\Phi=AA^\top .
$$

*证明.* $U=AT$ 即 (0.1) 的列写法：$u_s=\sum_{r\le s}T_{rs}a_r$。
$G=\sum_su_su_s^\top=UU^\top=(AT)(AT)^\top=A\,TT^\top A^\top$。
$H=\sum_sa_sa_s^\top=AA^\top$ 由引理 0.3。$\square$

**推论 5.1.** $G=A\,TT^\top A^\top\succeq\lambda_{\min}(TT^\top)\,AA^\top
=\lambda_{\min}(TT^\top)H\succeq\lambda_{\min}(TT^\top)\,(1-\|\Phi\|_2^2)\,I$。故
$$
\mu=\lambda_{\min}(G)\ \ge\ \lambda_{\min}(TT^\top)\,(2\gamma-\gamma^2)
\quad\text{（在 PE-5 下）}.
$$
（用 $\lambda_{\min}(H)=1-\lambda_{\max}(\Phi^\top\Phi)=1-\|\Phi\|^2$，及 $1-(1-\gamma)^2=2\gamma-\gamma^2$。）

*证明.* 若 $TT^\top\succeq\lambda I$，则 $A(TT^\top-\lambda I)A^\top\succeq0$（同余保序），即
$G\succeq\lambda AA^\top$。其余为谱定义。$\square$

### 5.2 P6（条件性）：引理 T

**引理 T（未证）.** 对上述 $T$，$\|T^{-1}\|_2\le2$，等价 $\lambda_{\min}(TT^\top)\ge\frac14$。

**若引理 T 成立**，则由推论 5.1：$\mu\ge\frac14(2\gamma-\gamma^2)=\frac{\gamma(2-\gamma)}4\ge\frac\gamma4$
（$\gamma\in[0,1]$）；且 $\gamma\to0$ 时右端主项为 $\frac\gamma2$。

**证据分级**：
- **精确**：$L=3$ 时 $T=\begin{pmatrix}1&c_{12}&c_{13}\\0&1&c_{23}\\0&0&1\end{pmatrix}$（$c_{rs}=u_r^\top u_s$），
  解 $Tx=e_3$ 得 $T^{-1}$ 的 $(1,3)$ 元 $=c_{12}c_{23}-c_{13}$；其余非对角元为 $-c_{12},-c_{23}$，对角为 $1$。
  由 $3\times3$ Gram $G_3=\begin{pmatrix}1&c_{12}&c_{13}\\c_{12}&1&c_{23}\\c_{13}&c_{23}&1\end{pmatrix}\succeq0$
  取前 $2\times2$ 块的 Schur 补：$(c_{13}-c_{12}c_{23})^2\le(1-c_{12}^2)(1-c_{23}^2)\le1$，故
  $|c_{12}c_{23}-c_{13}|\le1$。于是 $L=3$ 时 $|(T^{-1})_{rs}|\le1$，$\|T^{-1}\|_F\le\sqrt6$，
  $\lambda_{\min}(TT^\top)\ge1/6$。
- **数值**：随机 6 万例 $\max|T^{-1}_{rs}|=1$（对角为 1，故恰为 1），$\min\lambda_{\min}(TT^\top)=0.2584$；
  2D 对抗优化 $\max\|T^{-1}\|_2=2\cos\frac{\pi}{2L+1}\to2$（$L\to\infty$），极值由全平行配置取到。
- **未完成**：一般 $m$、一般 $L$ 的解析证明（归纳/非交叉路径计数）尚未给出。故 P6 标 `conditional`，
  **不得**作为定理写入签字清单。

### 5.3 尺度（为何 T3 的常数指数保守）

以 2D 族 $u_s=(\cos((s-1)\Delta),\sin((s-1)\Delta))$ 为例（$\Delta\to0$，$L$ 固定）。角度样本
$0,\Delta,\dots,(L-1)\Delta$ 的方差为 $\Delta^2(L^2-1)/12$，且小角度下
$\lambda_{\min}(G)\approx L\cdot\operatorname{Var}(\theta)$，故
$$
\mu\ \approx\ \frac{L(L^2-1)}{12}\Delta^2,\qquad
\gamma=1-\cos^{L-1}\Delta\ \approx\ \frac{L-1}{2}\Delta^2,
\qquad
\frac\mu\gamma\ \approx\ \frac{L(L+1)}{6}\xrightarrow[L\to\infty]{}\infty .
$$
（数值核对：$L=4,5,8$ 时 $\mu/\Delta^2=5.0,10.0,42.0$，与 $L(L^2-1)/12$ 完全一致。）
另一方面，对**所有**配置做对抗优化（`checks.py` C4 与独立 2D Nelder–Mead 多起点）给出
$\inf\mu/\gamma=\dfrac{1}{1+\cos(\pi/L)}\to\frac12$。故真实关系是 $\mu\asymp\gamma$（同阶线性），
而 T3 只给 $\mu\asymp\gamma^2/4^L$。**结论**：T3 只能作定性等价；若论文需要一个可用的定量界，
应改用 P6（若引理 T 得证）或直接陈述 $\mu\ge c_L(1-\|\Phi\|^2)$ 形式。

---

## 6. 抽象 $u_t$ 结果用于二阶 AR / pair-state

### 6.1 设定与还原

$x_{t+1}=a x_t+b x_{t-1}$，$p_t=(x_t,x_{t-1})^\top\in\mathbb R^2$，$W_\ast=(a,b)\in\mathbb R^{1\times2}$，
$y_t=x_{t+1}=W_\ast p_t$，$\kappa_t=\|p_t\|^2$，
$W_t=W_{t-1}+(y_t-W_{t-1}p_t)p_t^\top/\kappa_t$。令 $E_t=W_t-W_\ast$、$u_t=p_t/\|p_t\|$。则
（无噪、步长 1、$\kappa_t=\|p_t\|^2$）
$$
r_t=y_t-W_{t-1}p_t=E_{t-1}p_t,\qquad
E_t=E_{t-1}\bigl(I-u_tu_t^\top\bigr)=E_{t-1}P_t .
$$
*证明.* $W_t p_t=W_{t-1}p_t+r_t=W_{t-1}p_t+(y_t-W_{t-1}p_t)=y_t$，故 $W_t$ 是 $W_{t-1}$ 到
$\{W:Wp_t=y_t\}$ 的正交投影；$E_t=W_t-W_\ast=E_{t-1}(I-p_tp_t^\top/\kappa_t)$。$\square$

于是 T1/T3 可用于 $\{u_t\}$，给出：**若 $\{u_t\}$ 满足 PE-3，则 $\|E_t\|_2\le q^{\lfloor t/L\rfloor}\|E_0\|\to0$，
即 $W_t\to W_\ast$。**

### 6.2 额外条件（缺一不可）

1. **(a) 无噪精确可实现**：$y_t=W_\ast p_t$。否则 $E_t=E_{t-1}P_t+\eta_t$（$\eta_t$ 为噪声项），一般 $\not\to0$。
2. **(b) 定步长、度量匹配**：步长 $=1$ 且 $\kappa_t=\|p_t\|^2$，使乘子恰为投影 $I-u_tu_t^\top$。否则为
   $I-\eta\,u_tu_t^\top$，非投影，T1/T3 的谱论证失效。
3. **(c) 特征类匹配**：$y_t$ 须为 pair-state 的线性泛函（degree-one 核 $\phi(p)=p$），使 $W_\ast$ 等于 AR 系数。
4. **(d) 轨道满足 PE-3**：这是关于 $\{p_t\}$ 的**动力学**性质，依赖 AR 谱与初值，**不由方程自动保证**。

### 6.3 精确反例（缺 (d)）

**命题 6.1.** 取 $a=3/2$、$b=-1/2$，初值 $x_0=x_1=1$。则 $x_t\equiv1$ 是精确解，$p_t=(1,1)$、
$u_t=(1,1)/\sqrt2$ 恒定；$W_0=0$ 时 $W_1=(1/2,1/2)$，此后 $r_t=0$（$t\ge2$），但
$W_t\equiv(1/2,1/2)\ne W_\ast=(3/2,-1/2)$，$E_t\equiv(-1,1)$，$\|E_t\|=\sqrt2\not\to0$；且
$G_{t,L}=L\,uu^\top$ 秩一、$\lambda_{\min}=0$，PE-3 失败。

*证明.* 直接代入：$x_{t+1}=\frac32\cdot1-\frac12\cdot1=1$，归纳得 $x_t\equiv1$。
$y_t=x_{t+1}=1=(\frac32)(1)+(-\frac12)(1)=W_\ast p_t$。$\kappa_t=2$，$r_1=1$，$W_1=(1,1)/2$。
$W_1p_2=(1/2+1/2)=1=y_2$，故 $r_2=0$，$W_2=W_1$；归纳 $W_t=(1/2,1/2)$。
$E_t=(-1,1)$。$u_t$ 恒为 $(1,1)/\sqrt2$，$G_{t,L}=Luu^\top$，$\lambda_{\min}=0$。$\square$

**含义**：(i) 预测一致 $r_t\to0$ 与算子恢复 $W_t\to W_\ast$ 是**两件事**（此处预测从第 2 步起精确，算子却停在错误值）；
(ii) 抽象 $u_t$ 定理不能“自动”用于 AR，必须把 PE-3 作为轨道假设验证；恒定/收敛轨道恰好破坏它
（渐近版 $x_t=1-2^{-t}$：$u_t\to(1,1)/\sqrt2$，$\|E_t\|\to0.4125>0$，`counterexamples` X3）。

---

## 7. 与旧稿的逐条核对（仅对照，不作依据）

1. **R02-D 引理 2.2 / 推论 2.3**：本 §2 独立重推同一前向界，并改进 $4L^2\to2L^2$。结论方向一致。
2. **R02-D 式 (0.1)**：写作 $E_{t+L-1}=E_{t-1}\Phi(t,L)$。本 §1 证明正确形式是 $E_{t-1}\Phi(t,L)^\top$；
   作为矩阵恒等式旧式**为假**（`checks.py` B 精确反例），但两侧范数相同，故其后所有范数界不受影响。
3. **R03-B §2.5**：本 §3 独立证明同一反向候选，结论**正确**；并补 (a) 常数/量词/$L$ 范围核验、(b) 锐性批评、
   (c) 可行性检查。
4. **R02-D D5⇒D3 标 `unverified`**：本 T3 将其升级为 `proved_independent`（与 R03-B 独立一致）。
5. **R02-D T3（2D 锐化 $e^{-2h_0^2/(L-1)}$）**：本包未重推该式；§4 只使用 2D 乘积公式（引理 0.5），
   未使用其 $h_0$ 论证，故不构成依赖。该式状态维持 R02 原判。
6. **R03-B 对 $m\ge3$ 角度刻画**标 `not-reviewed`：本包不处理 $m\ge3$ 的角度刻画，只做 $m\ge3$ 数值压力测试。
