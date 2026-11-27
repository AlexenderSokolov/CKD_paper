# Round 04 · 数学合作者签字包（最多 4 条）

**日期**：2026-11-25 · **状态**：私有未投稿材料 · **性质**：AI 独立证明 + 第二审复核（T1REV），**尚待人类数学合作者签字**。
**签署含义**：签字只表示"该命题的陈述、假设与证明在你独立阅读后可接受，可以进入候选稿"；不表示你认可其 novelty 或优先权（后者见 `T2_novelty/PRIORITY_VERDICT.md`）。
**不签的后果**：对应段落只能留在 `paper_candidate.tex` 的"未签字/条件"区，或删除。
**记号统一**：$P_t=I-\nu_t\nu_t^*$；行向量约定 $E_t=E_{t-1}P_t$；$\Phi(t,L)=P_{t+L-1}\cdots P_t$（最左为最大下标）。所有证明从定义出发；`[=]` 表示精确等式，`[≤]` 表示不等式，`[H]` 表示引用假设。

---

## S1. 周期残差预算与算子缺口判据

**状态**：`proved_independent`（(a) 无条件；(b) 周期充分；(c) 在 (b) 下成立；(d) 同 (b)）。
**原稿位置**：`thm:budget`（`sections/03_main_results.tex:45–62`，eq. (48)–(53)）；周期缺口对应 R02 `prop:r02-gap` 的候选段（原稿尚未收录）。
**依赖**：Hilbert 空间射影的初等性质；严格正定核的线性无关性（Vandermonde）；Haller–Szwarc 2005 p.124 的等号情形论证（仅作对照）。

### 假设
$\mathcal H$ 实 Hilbert；$\phi_t=\phi(p_t)$，$\kappa_t=\langle\phi_t,\phi_t\rangle>0$，$\nu_t=\phi_t/\sqrt{\kappa_t}$；$y_t=W_g\phi_t$，$W_g:\mathcal H\to\mathbb R^d$ Hilbert–Schmidt；源归一化 CKD
$$W_0=0,\qquad r_t=y_t-W_{t-1}\phi_t,\qquad W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*.$$
$E_t:=W_g-W_t$，$P_t:=I-\nu_t\nu_t^*$，$Q_N:=P_1P_2\cdots P_N$，$V:=\overline{\mathrm{span}}\{\phi_t:t\ge1\}$，$P_V$ 为到 $V$ 的正交投影，$\Delta:=\lim_{N\to\infty}\|W_g-W_N\|_{\HS}^2$。
**假设 (P)**：存在 $P\ge1$ 使 $p_{t+P}=p_t$ 对一切 $t\ge1$ 成立，且 $P$ 最小；核 $K$ 在相异点上严格正定。

### 陈述
**(a)** 对每个 $N$，
$$\|W_g-W_N\|_{\HS}^2=\|W_g\|_{\HS}^2-\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t},\qquad
\Delta=0\iff W_N\to W_g\ (\HS)\iff\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|_{\HS}^2 .$$
**(b)** 在 (P) 下：$\dim V=P$；$V$ 与 $V^\perp$ 在每个 $P_t$ 下不变；$R_0:=P_1\cdots P_P=(R_0|_V)\oplus I_{V^\perp}$ 且 $\rho:=\|R_0|_V\|<1$；对 $N=kP+r$（$0\le r<P$），$\|Q_N-P_{V^\perp}\|\le\rho^{\lfloor N/P\rfloor}$；从而 $W_N\to W_gP_V$（$\HS$）且
$$\Delta=\|W_g(I-P_V)\|_{\HS}^2 .$$
**(c)** 在 (b) 的结论 $Q_N\to P_{V^\perp}$ 下，
$$\Delta=0\iff\operatorname{ran}(W_g^*)\subseteq V\iff V^\perp\subseteq\ker W_g .$$
**(d)** 记 $c:=\|P_V|_{H_1}\|\in[0,1]$（$H_1$ 为 degree-one 直和项）。则 $\Delta\ge(1-c^2)\|W_g\|_{\HS}^2$，且 $c<1\iff V\cap H_1=\{0\}$。

### 证明
**(a)** 先证误差递推。由 $r_t=(W_g-W_{t-1})\phi_t=E_{t-1}\phi_t$ 与 $\phi_t\phi_t^*/\kappa_t=\nu_t\nu_t^*$，
$$E_t=E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*=E_{t-1}-E_{t-1}\frac{\phi_t\phi_t^*}{\kappa_t}=E_{t-1}(I-\nu_t\nu_t^*)=E_{t-1}P_t .$$
$P_t$ 是正交投影，故 $\|E_{t-1}\|^2-\|E_t\|^2=\|E_{t-1}\nu_t\|^2=\|r_t\|^2/\kappa_t$。望远镜求和即得第一式；$\Delta=\lim\|E_N\|^2$ 存在（非增有下界），且 $\Delta=0\iff\|E_N\|\to0$。**（这一步不依赖周期、不依赖 $\dim V<\infty$。）**

**(b) 第一步（$\dim V=P$）.** 若 $\phi(p)=\phi(q)$，则 $K(p,\cdot)=K(q,\cdot)$，严格正定性给 $p=q$；故 $\phi_1,\dots,\phi_P$ 两两相异。若 $\sum_i c_i\phi_i=0$，取 $u$ 使 $\lambda_i=\langle Gp^{(i)},u\rangle$ 两两相异（有限个真超平面的并有余集），则 $s\mapsto\sum_i c_ie^{\lambda_is}\equiv0$；互异指数函数线性无关（Vandermonde），故 $c_i=0$。于是 $\dim V=P$。

**第二步（不变分解）.** 对 $z\in V$，$P_tz=z-\nu_t\langle\nu_t,z\rangle\in V$；对 $z\in V^\perp$，$\langle\nu_t,z\rangle=0$，故 $P_tz=z$。于是 $R_0=(R_0|_V)\oplus I_{V^\perp}$。

**第三步（$\rho<1$；T1REV C-01 修正版）.** $V$ 有限维，$\|R_0|_V\|$ 在单位球上取到。反设存在单位 $v\in V$ 使 $\|R_0v\|=1$。令 $z_0=v$，$z_k=P_kz_{k-1}$。每步是压缩，故 $1=\|z_P\|\le\cdots\le\|z_0\|=1$，全部取等。由
$$\|P_kz\|^2=\|z\|^2-|\langle z,\nu_k\rangle|^2$$
得等号 $\iff z\perp\nu_k$。故 $z_0\perp\nu_1$ 且 $z_1=P_1z_0=z_0$；归纳得 $z_k=v$ 且 $v\perp\nu_k$ 对一切 $k$。但 $v\in V=\overline{\mathrm{span}}\{\nu_k\}$，故 $v\in V\cap V^\perp=\{0\}$，与 $\|v\|=1$ 矛盾。于是 $\rho<1$。$\square$
（**勘误**：本条旧稿曾写 $\ker(I-P_1)=\mathrm{span}\{\nu_1\}$；正确为 $\nu_1^\perp$。结论不变，论证即 Haller–Szwarc 2005 p.124。）

**第四步（速率与极限）.** 由周期性 $P_{jP+s}=P_s$，$Q_{kP+r}=(P_1\cdots P_P)^k(P_1\cdots P_r)=R_0^kQ_r$。在 $V^\perp$ 上 $Q_r=I$，故 $P_{V^\perp}Q_r=P_{V^\perp}$，于是
$$Q_N-P_{V^\perp}=(R_0^k-P_{V^\perp})Q_r,\qquad \|Q_N-P_{V^\perp}\|\le\|(R_0|_V)^k\|\le\rho^k .$$
又 $W_N=W_g(I-Q_N)$，故 $W_N-W_gP_V=W_g(P_{V^\perp}-Q_N)$，$\HS$ 范数 $\le\|W_g\|_{\HS}\rho^k\to0$。于是
$$\Delta=\lim\|W_g-W_N\|^2=\|W_g-W_gP_V\|^2=\|W_gP_{V^\perp}\|^2=\|W_g(I-P_V)\|^2 .$$

**(c)** $\Delta=\|W_gP_{V^\perp}\|_{\HS}^2$，故 $\Delta=0\iff W_gP_{V^\perp}=0\iff P_{V^\perp}(\mathcal H)\subseteq\ker W_g\iff V^\perp\subseteq\ker W_g$。最后用 $(\ker W_g)^\perp=\overline{\operatorname{ran}(W_g^*)}$：$V^\perp\subseteq\ker W_g\iff\operatorname{ran}(W_g^*)\subseteq V$。

**(d)** 写 $W_g=B_QR^{-1}\pi_1$（$\pi_1$ 为到 $H_1$ 的正交投影），$M=R^{-1}B_Q^\top B_QR^{-1}\succeq0$；则 $W_g^*W_g=\pi_1M\pi_1$，且 $\|W_g\|_{\HS}^2=\operatorname{tr}M$。于是
$$\Delta=\|W_gP_{V^\perp}\|^2=\operatorname{tr}(W_gP_{V^\perp}W_g^*)=\operatorname{tr}(M\,\pi_1P_{V^\perp}\pi_1)=\operatorname{tr}\bigl(M(I_{2d}-C_V)\bigr),$$
其中 $C_V=\pi_1P_V\iota_1$ 满足 $0\preceq C_V\preceq I$，$\lambda_{\max}(C_V)=c^2$。故 $I-C_V\succeq(1-c^2)I$，$M\succeq0$ 给出 $\Delta\ge(1-c^2)\operatorname{tr}M=(1-c^2)\|W_g\|^2$。
最后，$c<1$ $\iff$ $P_V$ 在 $H_1$ 的单位球上没有不动点 $\iff$ $H_1$ 中没有单位向量属于 $V$ $\iff$ $V\cap H_1=\{0\}$。$\square$

### 证据与计算
- 3-周期 Fock 轨道数值：$\Delta=0.5242760365$ 与 $\|W_g(I-P_V)\|^2$ 一致到 $10^{-10}$（T1REV `checks.py` B4）。
- 反例 CE-03（本文核、非周期）：$\Delta=0.7071718$ vs $1-1/e=0.6321206$，恒等式失效；CE-04（有限维）：$V=\mathbb R^2$ 而 $\Delta=0.9193954$，无条件判据失效。二者说明 **(c) 的条件不可去**。
- $C_V=c^2I$ 的 3-周期实例中 (d) 取等（`checks.py` CK-07）。

### 文献风险
预算恒等式 = Kwapień–Mycielski 2001 p.77 的能量恒等式（取 $x=W_g$）；(c) = Haller–Szwarc 2005 Thm 1 p.126 的 linear-density 一侧。**故本条不是你签的"新定理"，而是"正确归属 + 正确条件化"**。若审稿人指出 (d) 的常数已是经典谱论证，应直接把 (d) 降为引理注记。

### 待判断问题
1. (c) 的"仅当"是否要保留？目前充分方向无条件，反向在 $Q_N\to P_{V^\perp}$ 下成立；若正文不想写极限假设，删去"仅当"。
2. (d) 的 $(1-c^2)$ 是否值得单独列出，还是并入 (b) 的一句推论？
3. 周期假设是否改成"最终周期"？若改，$V$ 要换成尾部张成（见 `T1B/statement.md` 注 3.4）。

**若本条失败会推翻什么**：C3 的定量缺口（$\Delta$ 的显式表达）、T3 的动机句、以及候选稿 §3 的全部内容。不会推翻预算恒等式 (a)（它独立成立）。

---

## S2. 窗口持续激励的定量等价（PE-3 ⇔ PE-5）

**状态**：`proved_independent`（数学）；**优先权 `unverified`**（投影积文献未系统检索）。
**原稿位置**：原稿无 PE 命题；服务候选 §4 的"窗口条件 ⇒ 几何收缩"步骤（R03-B 的 PE-5⇒PE-3 候选）。
**依赖**：正交投影的望远镜恒等式；无外部定理。

### 假设
$m\ge2$，$u_t\in\mathbb R^m$ 单位，$P_t=I-u_tu_t^\top$，$G_{t,L}=\sum_{s=t}^{t+L-1}u_su_s^\top$，$\Phi(t,L)=P_{t+L-1}\cdots P_t$，
$$\text{PE-3: }\exists L\ \exists\mu>0\ \forall t\ge1:\ G_{t,L}\succeq\mu I_m;\qquad
\text{PE-5: }\exists L\ \exists\gamma\in(0,1]\ \forall t\ge1:\ \|\Phi(t,L)\|_2\le1-\gamma .$$
（$L,\mu,\gamma$ 均不依赖 $t$；窗口起点取一切 $t$。）

### 陈述
**(i)** PE-3$(L,\mu)$ ⇒ 对一切 $t$：$\|\Phi(t,L)\|_2\le q:=\sqrt{1-\mu/S_L}\le\sqrt{1-\mu/(2L^2)}<1$，其中 $S_L=\sum_{k=0}^{L-1}(1+\sqrt k)^2$；且 $\|E_t\|_2\le q^{\lfloor t/L\rfloor}\|E_0\|_2$。
**(ii)** PE-5$(L,\gamma)$ ⇒ $G_{t,L}\succeq\dfrac{\gamma^2}{(2^L-1)^2}I_m$ 对一切 $t$。
**(iii)** 故 PE-3 ⇔ PE-5（同一个 $L$，常数不对称：$\gamma\gtrsim\mu/L^2$ vs $\mu\asymp\gamma^2/4^L$）；PE-3 ⇒ PE-2，反之不然；三者都不是算子恢复的必要条件。
**(iv)** 若 $L<m$，则 $\|\Phi(t,L)\|_2=1$ 且 $\lambda_{\min}(G_{t,L})=0$，PE-3 与 PE-5 均不可能。

### 证明
固定窗口，记 $u_s:=u_{t+s-1}$，$P_s:=P_{t+s-1}$，$\Phi:=P_L\cdots P_1$。对单位 $v$，令 $z_0=v$，$z_s=P_sz_{s-1}$，$d_s=z_{s-1}^\top u_s$。

**(i) 第一步（望远镜）.** $\|z_s\|^2=\|z_{s-1}\|^2-d_s^2$，故
$$\delta:=1-\|\Phi v\|^2=\sum_{s=1}^L d_s^2,\qquad |d_s|\le\sqrt\delta .$$
**第二步（位移）.** $v-z_{s-1}=\sum_{r<s}(z_{r-1}-z_r)=\sum_{r<s}d_ru_r$，故 $\|v-z_{s-1}\|\le\sqrt{s-1}\sqrt{\sum_{r<s}d_r^2}\le\sqrt{(s-1)\delta}$。
**第三步.** $|v^\top u_s|=|d_s+(v-z_{s-1})^\top u_s|\le\sqrt\delta(1+\sqrt{s-1})$。
**第四步.** $\langle v,Gv\rangle=\sum_s(v^\top u_s)^2\le\delta S_L$。
**第五步.** 由 $G\succeq\mu I$ 得 $\langle v,Gv\rangle\ge\mu$，故 $\delta\ge\mu/S_L$，即 $\|\Phi v\|^2\le1-\mu/S_L$；对每个单位 $v$ 成立，取上确界即算子范数界。
**第六步（$S_L\le2L^2$）.** $S_L=L+2\sum_{k=1}^{L-1}\sqrt k+\frac{L(L-1)}2\le L+\frac43L^{3/2}+\frac{L(L-1)}2$。除以 $L$ 后等价于 $\frac43\sqrt L+\frac12\le\frac32L$；$h(L)=\frac32L-\frac43\sqrt L-\frac12$ 满足 $h(2)>0$、$h'(L)>0$（$L\ge1$），$L=1$ 直接成立。
**第七步（块迭代）.** $E_{(k+1)L}=E_{kL}B_k$，$\|B_k\|=\|\Phi(kL+1,L)\|\le q$，故 $\|E_{kL}\|\le q^k\|E_0\|$；一般 $t$ 用 $k=\lfloor t/L\rfloor$ 与 $\|P_j\|=1$。

**(ii) 第一步（恒等式）.** 定义 $a_s=P_1P_2\cdots P_{s-1}u_s$（$a_1=u_1$）。由望远镜 $I-P_1\cdots P_{s-1}=\sum_{r<s}P_1\cdots P_{r-1}(I-P_r)$ 与 $I-P_r=u_ru_r^\top$ 得
$$u_s=a_s+\sum_{r<s}(u_r^\top u_s)a_r .$$
**第二步.** 令 $\varepsilon=v^\top Gv=\sum_s(v^\top u_s)^2$，$b_s=v^\top a_s$。对恒等式左乘 $v^\top$：$v^\top u_s=b_s+\sum_{r<s}(u_r^\top u_s)b_r$，故
$$|b_s|\le\sqrt\varepsilon+\sum_{r<s}|b_r|\qquad(|u_r^\top u_s|\le1).$$
**第三步（递推）.** $B_s:=\sum_{r\le s}|b_r|\le2B_{s-1}+\sqrt\varepsilon$，$B_1\le\sqrt\varepsilon$，归纳得 $B_L\le(2^L-1)\sqrt\varepsilon$。
**第四步.** $v-\Phi v=\sum_s d_su_s=\sum_sb_su_s$，故 $\|v-\Phi v\|\le\sum_s|b_s|=B_L$；又 $1-\|\Phi v\|\le\|v-\Phi v\|$。合并：
$$\gamma\le1-\|\Phi v\|\le B_L\le(2^L-1)\sqrt\varepsilon\quad\Longrightarrow\quad v^\top Gv=\varepsilon\ge\frac{\gamma^2}{(2^L-1)^2}.$$
对每个单位 $v$ 成立，故 $G\succeq\gamma^2/(2^L-1)^2I$。

**(iii)** 由 (i)(ii) 直接得等价；PE-3⇒PE-2 用对齐块分解（每块 $\succeq\mu I$，余项 PSD，$\liminf\ge\mu/L$）；PE-2⇏PE-3 由慢转周期 $N_k=4^k$（整周期 Gram $=\frac{N_k}2I$，固定 $L$ 有窗口 $\lambda_{\min}\to0$）。PE 非恢复之必要：长驻留块 $\|E_K\|=1/K\to0$ 而 PE 失败。

**(iv)** $W=\bigcap_{s=t}^{t+L-1}u_s^\perp$ 的维数 $\ge m-L\ge1$；取单位 $w\in W$，$P_sw=w$，故 $\Phi w=w$、$\|\Phi\|\ge1$，结合 $\|\Phi\|\le1$ 得 $=1$；又 $\operatorname{rank}G\le L<m$，故 $\lambda_{\min}(G)=0$。$\square$

### 证据与计算
T1A `checks.py` 74/74 PASS（A 段精确有理数 PSD 证书；$L\le20000$ 的 $S_L\le2L^2$；C 段 120k 随机反向检验）；T1REV 独立复算 28/28 PASS、6000 组压测无违反，最小常数余量 9.0（说明 (ii) 极松）。

### 文献风险
"投影积的角度-压缩"是经典主题；H–S/K–M 只有定性二分类，本轮**没有**找到"窗口 Gram ↔ 窗口乘积"的定量换算，但**也没有系统检索**。因此：
- 数学上可放心用（两向都从定义证明）；
- **不得**写"我们首次证明 PE-3 ⇔ PE-5"；只能写"我们给出一个自足的定量版本，优先权待查"。

### 待判断问题
1. (ii) 的指数常数是否值得保留？它只支持定性等价；若正文不需要定量，直接写"等价（常数不对称）"。
2. 是否要把 (i) 的 $2L^2$ 降回 $4L^2$ 以匹配旧稿？数学上 $2L^2$ 更强，但会造成与 R02 的版本差异。
3. $L<m$ 的边界（iv）是否入正文？它会排除 $L=1$ 的退化用法。

**若本条失败会推翻什么**：候选稿 §4 的"窗口条件 ⇒ 收缩"整段；但原稿没有任何定理依赖 PE，故**不会**推翻原稿已写内容。

---

## S3. 有限深度的精确边界（常值轨道族）

**状态**：`proved_independent`（族内全称）。
**原稿位置**：`prop:depth`（`03_main_results.tex:90–101`）的边界补充；正面形式见 Sander–Péry 2025 Thm 1 末句 p.5。
**依赖**：严格下三角幂零性；二项式恒等式（曲棍球棒）。

### 假设
$d=1$，$Q=I$，$|\tau|<1$；常值轨道 $x_t\equiv a=1/\sqrt{2(1+\tau)}$，$p_t=(a,a)$，故 $p_t$ 是 $G_\tau$-单位向量、自核 $\ell_t\equiv1$；步长 $\eta=1$，初值 $v^0=0$，source-only 未归一化指数头，故核矩阵
$$L_{ts}=e^{p_t^\top G_\tau p_s-\ell_s}=1\ (s\le t),\qquad L_{ts}=0\ (s>t),$$
即 $L$ 为全 1 下三角、$\operatorname{diag}L=I$。固定前缀长度 $T\ge2$。

### 陈述
固定点 $v^\star$ 是 $Lv^\star=(L-I)\hat y$ 的唯一解，且 $v^\star=a(0,1,\dots,1)^\top\in\mathbb R^T$。对每个 $T\ge2$、每个 $\ell\ge1$、每个位置 $t\in\{2,\dots,T\}$，
$$[v^{(\ell)}-v^\star]_t=(-1)^{\ell+1}a\binom{t-2}{\ell},\qquad \binom{n}{k}:=0\ (k>n).$$
特别地末位 $[v^{(\ell)}-v^\star]_T=(-1)^{\ell+1}a\binom{T-2}{\ell}$，非零 $\iff1\le\ell\le T-2$；$\ell=T-1$ 已精确终止。
**量词**：对每个 $\ell\ge1$ 取 $T=\ell+2$ 得偏差 $\pm a$，故**不存在**与 $T$ 无关的 $\ell$ 使 $v^{(\ell)}=v^\star$ 对一切 $T$ 成立。
**不得越读**：只否定**精确固定点终止**；不否定有限深度预测一致性；也不适用于非常值轨道（周期 2 轨道使 $L$ 出现非 1 元素，公式失效）。

### 证明
**(1) 固定点.** 对 $t=1$：$Lv^\star|_1=v^\star_1$，右端 $(L-I)\hat y|_1=0$，故 $v^\star_1=0$。对 $t\ge2$：$\sum_{s\le t}v^\star_s-v^\star_t=\sum_{s<t}\hat y_s=(t-1)a$。归纳：设 $v^\star_2=\cdots=v^\star_{t-1}=a$，则 $\sum_{s<t}v^\star_s=(t-2)a$，故 $v^\star_t=(t-1)a-(t-2)a=a$。唯一性由 $L$ 单位下三角（对角 1）保证。

**(2) 误差递推.** 令 $e^{(\ell)}=v^{(\ell)}-v^\star$。迭代为 $v^{(\ell+1)}=v^{(\ell)}-\eta(Lv^{(\ell)}-(L-I)\hat y)$；代入 $Lv^\star=(L-I)\hat y$ 得 $e^{(\ell+1)}=(I-L)e^{(\ell)}$。于是
$$e^{(\ell)}=(I-L)^\ell e^{(0)}=(I-L)^\ell(-v^\star)=(-1)^{\ell+1}(L-I)^\ell v^\star .$$

**(3) 幂与组合和.** $N:=L-I$ 满足 $N_{ts}=1\ (s<t)$、否则 $0$。归纳（或曲棍球棒）得 $(N^\ell)_{ts}=\binom{t-s-1}{\ell-1}\ (t-s\ge\ell)$。故对 $t\ge2$，
$$[(L-I)^\ell v^\star]_t=\sum_{s=2}^{t-\ell}\binom{t-s-1}{\ell-1}a
=a\sum_{i=\ell-1}^{t-3}\binom{i}{\ell-1}=a\binom{t-2}{\ell},$$
最后一步是曲棍球棒恒等式；$t-\ell<2$ 时和为空、$\binom{t-2}{\ell}=0$，一致。代回 (2) 即得公式。

**(4) 量词.** $\binom{T-2}{\ell}\ne0$ 当且仅当 $0\le\ell\le T-2$；$\ell\ge1$ 时即 $1\le\ell\le T-2$。取 $T=\ell+2$ 得 $|e^{(\ell)}_T|=a$。$\square$

### 证据与计算
T1C `checks.py` S7-01…S7-06：$2\le T\le14$、$1\le\ell\le T+1$、$a\in\{1,3/7\}$，`Fraction` 精确，最大误差 0；T1REV 独立 `Fraction` 复核 $T\le12$，最大误差 0。族内反例：周期 2 轨道 $x=(1,2,1,2,\dots)$、$\tau=1/2$ 使 $L$ 出现 $1/14$，公式失效（$T=5$ 时偏差 0.1935/0.3437/0.2485）；$\eta=1/2$ 亦失效。

### 文献风险
正面形式（$n\ge t$ 精确）是 Sander–Péry 2025 Thm 1 末句 p.5；本条只是其逆否 + 常值轨道上的组合计算。**不要写成"我们证明固定深度不可能"**——只说"在该族中，精确到达需要 $T$ 层，$\ell<T-1$ 时误差为 $\pm a$"。

### 待判断问题
1. 正文是否值得保留这条？它只支撑一个注记；若版面紧张可删。
2. "族"的边界（$L\equiv1$）是否要写进正文？不写会被误读为对一般 shared-geometry 族成立。
3. 是否补一条非常值轨道的深度下界？目前没有（见 `OPEN_QUESTIONS.md` H2）。

**若本条失败会推翻什么**：候选稿 §4.1 的 BND 注记；不影响 C1/C2/C3 的任何定理。

---

## S4. 有限周期目标失配判据与"不存在一致下界"

**状态**：`proved_independent`（T3-1、T3-2、T3-3、T3-5）；T3-4 为 `refuted`（反例）。**优先权 `unverified`**（相容性判据是经典线性代数；循环投影极限可能与 Censor–Eggermont–Gordon 1983 重叠，本轮未读）。
**原稿位置**：`lem:target` 的 raw 分支（$c_t=1$）；`prop:counterexample` 的 $9/7$ 是低秩特例。原稿没有本条。
**依赖**：线性相容性；有限周期上投影积的严格压缩（S1 第三步）；奇异值不等式。

### 假设
(S1) 特征 $\phi_t=\phi(p_t)$，$\kappa_t=\langle\phi_t,\phi_t\rangle>0$，$\nu_t=\phi_t/\sqrt{\kappa_t}$；(S2) $y_t=W_g\phi_t$；(S3) raw CKD
$$r_t=y_t-\frac{W_{t-1}\phi_t}{\kappa_t},\qquad W_t=W_{t-1}+r_t\phi_t^*,\qquad W_0=0,\qquad h_t:=\kappa_ty_t ;$$
(S4) 有限周期 (P)：$p_{t+P}=p_t$ 对一切 $t\ge1$（非最小周期允许）；$\Phi_P$ 为 $P\times n$ 特征矩阵，$V_P=\operatorname{span}\{\phi_1,\dots,\phi_P\}$，$r_P=\operatorname{rank}\Phi_P$，$N_P=\ker\Phi_P^\top$，$D_\kappa=\operatorname{diag}(\kappa_t)$；
(S5) $\mathrm{Ev}_P:\mathcal L(\mathcal H,\mathbb R^d)\to\mathbb R^{P\times d}$，$W\mapsto(W\phi_1,\dots,W\phi_P)$。
**读法**：$h\in V$ 一律定义为 $h\in\operatorname{ran}\mathrm{Ev}_P$（存在线性 $W$ 使 $W\phi_t=h_t$ 对所有周期位置成立）。

### 陈述
**(1)** 设 $Z$ 为 $N_P$ 的基（$P\times m$，$m=P-r_P$）。则
$$h\in\operatorname{ran}\mathrm{Ev}_P\iff Z^\top h=0\iff Q_\kappa B^\top=0,\qquad Q_\kappa:=Z^\top D_\kappa\Phi_P\in\mathbb R^{m\times n},$$
其中 $B$ 是 $W_g|_{V_P}$ 在 $\{\phi_t\}$ 下的 $d\times n$ 矩阵。
**(2)** 若 $\kappa_t\equiv\kappa$ 于一个周期，则 $h\in\operatorname{ran}\mathrm{Ev}_P$，且 raw CKD 的周期残差 $r\equiv0$（取 $W=\kappa W_g$）。
**(3)** 若 $K$ 严格正定且 $p_1,\dots,p_P$ 两两相异，则 $\operatorname{rank}\Phi_P=P$，故对**任意** $h$ 有 $h\in\operatorname{ran}\mathrm{Ev}_P$、$r\equiv0$。特别地，对论文的指数核 $K(p,q)=e^{p^\top Gq}$（$G\succ0$），任何有限周期（相异点）上 raw 残差恒为零。
**(4)** 不存在常数 $c>0$ 使一切失配实例满足 $\sup_t\|r_t\|\ge c\|h\|_\infty$；从而也没有只依赖 $\|B\|$、$\kappa$ 的相对幅度或周期长度的一致正下界。
**(5)**（被推翻的候选）T2 §4(3) 的"$(1/P)\sum_t\|r_t\|^2/\kappa_t\ge c(\kappa)\|B\|_{\mathrm{op}}^2$，$c>0$ 只依赖 $\max\kappa/\min\kappa$ 与 $\operatorname{cond}G$"为**假**。

### 证明
**(1)** $\mathrm{Ev}_P(W)=\Phi_PW^\top$（把 $W$ 视为 $d\times n$ 行块），故 $\operatorname{ran}\mathrm{Ev}_P=(\operatorname{col}\Phi_P)^d=(N_P^\perp)^d$。于是 $h\in\operatorname{ran}\mathrm{Ev}_P\iff$ $h$ 的每一列属于 $N_P^\perp$ $\iff$ $Z^\top h=0$。又 $h_t=\kappa_tB\phi_t$，故
$$(Z^\top h)_{bt}=\sum_iZ_{ib}\kappa_i(B\phi_i)_t=(Z^\top D_\kappa\Phi_PB^\top)_{bt}=(Q_\kappa B^\top)_{bt}.$$

**(2)** $Q_\kappa=\kappa Z^\top\Phi_P=0$（因 $Z^\top\Phi_P=0$），故 $h\in\operatorname{ran}\mathrm{Ev}_P$。
取任一 $W_h$ 使 $\mathrm{Ev}_P(W_h)=h$。因 $W_h\phi_t=h_t=\kappa_ty_t$，有 $W_h\nu_t=\sqrt{\kappa_t}\,y_t$，故
$$W_hP_t=W_h-W_h\nu_t\nu_t^*=W_h-y_t\phi_t^*,\qquad W_hP_t+y_t\phi_t^*=W_h .$$
即 $W_h$ 是每一步更新的不动点，从而是周期映射的不动点。周期映射在 $V_P$ 分量上是严格压缩（S1 第三步），故任何周期稳态在 $V_P$ 上与 $W_h$ 一致；于是 $r_t=y_t-W_0\phi_t/\kappa_t=y_t-h_t/\kappa_t=0$。

**(3)** 若 $G=\Phi_P\Phi_P^\top\succ0$，则 $\Phi_P$ 行满秩，$r_P=P$，$N_P=\{0\}$，判据 (1) 空洞为真。严格正定性：$\sum c_t\phi_t=0\Rightarrow$ 对每个 $s$，$0=\langle\phi_s,\sum c_t\phi_t\rangle=(Gc)_s$，故 $c=0$；指数核 $e^{p^\top Gq}$ 的 Gram 阵即 $(e^{p_s^\top Gp_t})_{s,t}$，相异点 + $G\succ0$ 给出正定。

**(4) 显式有理族.** 取 $P=3$，$0<b<1$，
$$\phi_1=(1,0),\quad\phi_2=(-1/2,b),\quad\phi_3=(-1/2,-b)=-\phi_1-\phi_2,\quad B=(1,0).$$
则 $y=B\phi=(1,-1/2,-1/2)$，$\kappa=(1,\tfrac14+b^2,\tfrac14+b^2)$，$N_P=\operatorname{span}\{(1,1,1)\}$，$z=(1,1,1)$，
$$z^\top h=\sum_t\kappa_ty_t=1-(\tfrac14+b^2)=\tfrac34-b^2,\qquad z^\top(D+L)z=\tfrac34+b^2,$$
由上一段的稳态方程 $(D+L)r=h-u$：因 $N_P=\operatorname{span}\{z\}$，$r=\rho z$，且 $u\in(\operatorname{col}\Phi_P)^d$ 给出 $z^\top u=0$，故 $\rho\,z^\top(D+L)z=z^\top h$，即 $r_t=\dfrac{\tfrac34-b^2}{\tfrac34+b^2}$ 对 $t=1,2,3$，且 $\|h\|_\infty=\max_t\kappa_t|y_t|=1$。令 $b^2\to3/4$（$b^2\ne3/4$），则 $\sup_t|r_t|\to0$ 而 $\|h\|_\infty\equiv1$；任何 $c>0$ 被最终违反。

**(5) 反例（例 A′）.** 仿射核 $K(p,q)=1+p^\top q$，$\phi(p)=(1,p)\in\mathbb R^3$；轨道 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$，$T=3$：$p_1=(2,1),p_2=(-3,2),p_3=(1,-3)$，$\kappa=(6,14,11)$（非常数），$y=(-3,1,2)$，$B=(0,1,-1)\ne0$，$\operatorname{rank}\Phi_P=3$（$\det=21$），故 $N_P=\{0\}$、$h\in\operatorname{ran}\mathrm{Ev}_P$、$r\equiv0$。左端 $=0$，右端 $=c\cdot2>0$，对每个 $c>0$ 矛盾；且 $\max\kappa/\min\kappa=7/3$、$G$ 特征值 $3,7,21$、$\operatorname{cond}G=7$ 均有限温和。$\square$

### 证据与计算
T3 `checks.py` 14/14 PASS（300 个精确实例、$\eta\in\{1/2,3/4,3/2\}$、$W_0$ 无关性、周期平移）；`counterexamples.py` 13/13 CONFIRMED（精确有理数）；±4/5 例：$\operatorname{dist}_F=2\sqrt6$、$\|r\|_F=4\sqrt6/5$、双边界 $1.3189\le1.9596\le1.9596$。

### 文献风险
- (1) 是线性相容性判据，**经典**；本条的增量只在"精确落到 raw CKD 的 $Q_\kappa B^\top$ 形式"。
- (2) 的残差公式属"不相容线性组的循环投影极限"；**Censor–Eggermont–Gordon 1983 未读**，若其已给同型公式，本条降为 `prior_work_overlap`。
- (3) 是最重要的负结果：它**限制** C1，而不是支持 C1。审稿人可能反问"那你的失配故事只对低秩核成立？"——必须正面承认。

### 待判断问题
1. (1) 是否值得作为定理，还是只作引理 + 一句"这是线性相容性"？
2. (2) 的 $D+L$ 公式是否已有经典版本（需读 Censor et al. 1983）？
3. (3) 是否要写成"指数核上失配消失"的独立负结果？这会显著改变论文叙事（从"机制"变成"边界"）。

**若本条失败会推翻什么**：候选稿 §5 全部；T2 §4 的候选方向；以及"9/7 是低秩现象"这一本轮最重要的科学结论。

---

## 签字清单（请逐条勾选）

| 编号 | 命题 | 我接受陈述 | 我接受证明 | 需修改（写明） |
|---|---|---|---|---|
| S1 | 周期预算与缺口判据（含 L-4 修正） | ☐ | ☐ | |
| S2 | 窗口 PE 定量等价 | ☐ | ☐ | |
| S3 | 有限深度精确边界（常值族） | ☐ | ☐ | |
| S4 | 有限周期失配判据 + 无一致下界 | ☐ | ☐ | |

**签字人**：__________　**日期**：__________　**意见**：
