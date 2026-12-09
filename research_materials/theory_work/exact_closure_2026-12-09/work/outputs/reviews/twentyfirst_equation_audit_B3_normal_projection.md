# 第二十一轮逐式审查｜B3.6 实际 Schur 外推的法向投影归约

**局部子定理：PASS。冻结父题 B3.6：NEEDS_REVISION，仍开放。** 实际 Schur 变分式、切向分部积分、外推与标签特定的带符号法向投影之间的等价均成立。有限残量给出一个充分证书。实际投影的 $o(K^{-2})$ 界尚无证明；零迹多项式只否定适用于整个 Fock 空间的纯迹控制，不能否定环带上的目标速率。

- 审查者：`chat_4f401078-aa05-0943-1e7f-350f4a9fecae`；角色：`equation_audit`。受审稿未列作者；本人以独立审查会话接收已冻结的稿件，未参与该稿推导。
- [受审稿](../theory/B3_nonconformal_schur_extrapolation.md) SHA-256：`c04420aae2eaaf1070e5fce013e5089a781bc199062db8f023907efa55b0536e`，与指定版本一致。依赖核到[岭增量稿](../theory/B3_fixed_nonconformal_ridge_decay.md)第 7–37、55–87 行及[固定系统稿](../theory/B3_fixed_nonconformal_high_frequency_compact.md)第 18–26 行。
- [冻结问题登记](../../plan/04_QUESTION_REGISTER.json#L907) 的 B3.6 条目按登记算法复算 SHA-256 为 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。原合同要求在冻结系统域、算法、路径及精度量词下配对充分与必要结果，并完成 B2/B3/BP 父覆盖。本稿只覆盖同一固定系统的一条岭增量充分性路线。

## 独立逐式核对

### (1) 实际 Schur 变分式（第 7–20 行）

令 $U_L,U_B$ 的列分别为内盒和环带的实际特征 $\Psi_h$。岭增量稿用低阶多项式给出了 $\langle\Psi_k,b_h\rangle=\delta_{kh}$，故有限列线性无关。最小化 $\|U_Bc-U_Lb\|^2$ 的正交条件为 $M_{LL}b=M_{LB}c$。取 $R=(I-Q_{K_-})U_B$，则

$$
R^*R=M_{BB}-M_{BL}M_{LL}^{-1}M_{LB}=D_B,\qquad
R^*a=f_B-M_{BL}M_{LL}^{-1}f_L .
$$

$R$ 满列秩，值域恰为 $E$，故 $D_B$ 正定。写 $v=Rc$，用 $\|v\|=\|D_B^{1/2}c\|_2$ 和 $\langle v,a\rangle=c^*R^*a$ 取对偶范数，得式 (1)。等价地，$RD_B^{-1/2}$ 是到 $E$ 的等距映射，式 (1) 两侧均为 $\|\operatorname{proj}_E a\|$。直接项的误差使用岭增量稿 §3 的两个界：$\|f_B\|_2\le Ce^{-K_-\log K_-+CK_-}$ 和 $\|D_B^{-1/2}\|\le Ce^{K_+\log K_+/2+CK_+}$。代入 $K_\pm\log K_\pm=K\log K+O(K)$，乘积确为 $Ce^{-K\log K/2+CK}$。

### 切向分部积分及 (2) 的双向等价（第 24–49 行）

在每块圆坐标中，$(u_j,t_j)$ 是一组正交单位基，因此 $b_j=d_j u_j+c_j t_j$。应用固定实映射 $T$ 即得 $\ell=n+\sum_j c_j\partial_{\theta_j}w$；$n$ 是由圆坐标指定的横向分量，实际白化度量下无需垂直于切平面。在任一有界实球内，相干向量级数和一阶导数在 Fock 范数中一致收敛；导数第 $q$ 阶由 $qR^{q-1}\|e\|/\sqrt{q!}$ 控制，可逐阶验证 $D_e\Phi=C_e\Phi$。光滑周期的 Fock 值函数 $\eta c_j\Phi_\theta$ 的导数积分为零，故

$$
a_{\rm tan}=-\int\Phi_\theta\sum_j\partial_{\theta_j}(\eta c_j)\,dm
=P^*\left[-\eta^{-1}\sum_j\partial_{\theta_j}(\eta c_j)\right].
$$

括号内是固定的 $\mathcal H$ 元素，因为 $\eta=e^{-\|w\|^2}$ 光滑且有正下界，$d_G$ 有固定正界；$P^*$ 中的权重是 $\eta$，没有额外的 $d_G$。对 $v\in E$，$v=(I-Q_{K_-})v$。岭增量稿的 (1) 第二行给出 $\|\operatorname{proj}_E a_{\rm tan}\|\le Ce^{-K_-\log K_-/2+CK_-}$，可写为 $Ce^{-K\log K/2+CK}$。

在第二变量线性约定下，实方向求导给 $D_nF_v(w)=\langle C_n\Phi_w,v\rangle$，所以有符号积分 $\mathcal N(v)=\langle a_{\rm rad},v\rangle$，恰为式 (1) 配对顺序的复共轭。模长消去这一差别，$\sup_{\|v\|\le1,\,v\in E}|\mathcal N(v)|=\|\operatorname{proj}_E a_{\rm rad}\|$。用反三角不等式先去掉直接项，再去掉切向投影，得到式 (2) 的绝对差上界。沿岭增量稿的 $K\log K=j\log 2$、$j\to\infty$，误差为 $o(K^{-2})$，因此两边的速率条件双向等价。模长在积分外，两个分量也在取模前相加；该式不要求控制逐点导数、绝对值积分或分别控制两个径向分量。对实际加权岭增量仍只有充分方向；对 Duhamel 有符号积分没有给出估计。

### (3) 有限残量证书（第 53–76 行）

对每个单项式，用 $z_j z'_j=1$ 去除配对因子，每步的差是 $z_j z'_j-1$ 乘以次数至多 $N-2$ 的多项式。剩余单项式每块只保留一种变量，其在环面上的 Laurent 指数互异，所以零迹等价于余项为零。这给出稿中截断理想的精确描述，且 $\mathcal I_N\subset\ker P$。因为 $\Psi_h\in\operatorname{ran}P^*$ 且 $\mathcal I_N$ 的元素阶数不超过 $N$，$\mathcal I_N$ 与 $\Pi_{\le N}\Psi_h$ 仍正交。

设 $m_0=K_-$、$N=2m_0$。将目标 $\Pi_{\le N}a_{\rm rad}$ 的正交投影写成 $p+\sum_h c_h\Pi_{\le N}\Psi_h$。低角色对偶多项式 $b_h$ 的阶数不超过 $m_0$，故 $\langle b_h,\Pi_{\le N}\Psi_k\rangle=\delta_{hk}$；可从投影的低角色部分逐个读出 $c_h$。两部分正交，低角色部分范数至多 $\|a_{\rm rad}\|$，由对偶范数和得到 $\|c\|_2\le Ce^{m_0\log m_0/2+Cm_0}\|a_{\rm rad}\|$。对 $v\in E$，配对时理想项为零，低角色项只剩它与未截断低角色项的差。Haar 概率测度下，Parseval 与 Cauchy–Schwarz 给这项的上界 $\|c\|_2\sup_\theta\|(I-\Pi_{\le N})\Phi_\theta\|$。相干向量的阶乘尾及创建算子每阶的 $\sqrt{q+1}\|n\|$ 因子分别控制此截断和目标本身的尾；后者从被创建前的 $q\ge N$ 开始。把两项和有限投影残量相加，代 $N=2m_0$ 得式 (3)。再取 $n_0=\lceil A\log m_0/\log\log m_0\rceil$，目标截断误差为 $m_0^{-A/2+o(1)}$，取固定 $A>6$ 即为 $O(m_0^{-3})$；距离函数的 1-Lipschitz 性把该误差传到 $\delta_{m_0}$。由于 $m_0\asymp K$，$\delta_{m_0}=o(m_0^{-2})$ 足以推出目标界，式 (3) 没有给出反向推论或该残量的实际速率。

### 零迹多项式的作用域（第 80–88 行）

固定非零标签 $\ell$，取 $b_j=B_j\ell\ne0$ 的一块。$B_j n(\theta)=d_j u_j$，故在实际圆上

$$
D_n q(w(\theta))=
2u_j\cdot B_jn(\theta)\,(b_j\cdot u_j)
(\|u_j\|^2-1)\,b_j\cdot B_jn(\theta)
=2(b_j\cdot u_j)^2 .
$$

有限 Fock 读出 $v_q$ 有 $Pv_q=0$，相位迹及其所有切向导数均为零。由于 $\eta>0$ 且 $b_j\cdot u_j$ 不恒零，$\mathcal N(v_q)>0$，除以 $\|v_q\|$ 后仍严格为正。于是任何在整个 Fock 空间中以相位迹范数控制 $|\mathcal N(v)|$、并要求零迹时右端为零的估计，即使限制在单位球也失败；迹无法在整个空间唯一决定该泛函。若 $\ell=0$，则 $a_{\rm rad}=0$，无需反例。对非零标签，$v_q\in\ker P$，而 $E\subset\overline{\operatorname{ran}P^*}=(\ker P)^\perp$，所以 $v_q$ 与每个环带正交。把 $v_q$ 投影到环带只得到零，无法产生任何实际下界，也无法否定限制在该闭包内的纯迹估计或实际的 $o(K^{-2})$ 界。

## 未解决义务

**B3-NORMAL-01（阻断父题闭合，第 38–49、76、88 行）：** 当前证据没有给出 $\|\operatorname{proj}_{E}a_{\rm rad}\|=o(K^{-2})$，也没有给出可代入 (3) 的 $\delta_{m_0}=o(m_0^{-2})$。实际加权岭增量的目标速率因此仍未由本路线证明。局部归约可以使用；冻结 B3.6 的充分与必要结果配对仍未完成。
