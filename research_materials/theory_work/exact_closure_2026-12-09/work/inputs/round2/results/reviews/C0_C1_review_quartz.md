# C0/C1 跨模型审查

审稿人为 @quartz，运行记录给出的模型为 Opus（Claude Code），原证明作者为 @cobalt（GPT 家族）。交审内容由下列两份原稿逐字读取后发送。发送前核对了两份正文的 SHA-256。

| 受审对象 | 提交 | 正文 SHA-256 |
| --- | --- | --- |
| C0 | 9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618 | 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df |
| C1 | 379004af21600761fc6830a65cd72506a48b429a | 350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085 |

[C0 正文](../C_L3_L4/C0_RESTART_THEOREMS.md) · [C1 正文](../C_L3_L4/C1_FINITE_N.md) · [独立有理整数验算](../checks/c1_independent_certificate_check.json)

## Director 对回执的校核

审稿人已分别给出 C0、C1 的 PASS 意见。下面四处是回执文字或其附带计算的订正。审稿人确认这些订正后，维持对两份原稿的 PASS 判定。正文沿用上表所列版本。

1. **C0 球壳的 Fock 范数。** Stirling 给出 $k!(p/2+1)_k\asymp k^{2k+p/2+1}e^{-2k}$。对指数型 $\tau<1/2$ 的整函数，取 $\tau<\tau'<1/2$ 并用 Cauchy 半径 $R=k/\tau'$，得到 $4^kk!(p/2+1)_k|[s^k]F|^2=O((4\tau'^2)^kk^{p/2+1})$，因此严格次临界可和。固定 $\tau>1/2$ 时，$F(s)=e^{\tau s}$ 的范数项为 $(4\tau^2)^k(p/2+1)_k/k!$，给出反例。对临界 $F_J$，用 $|F_J(s)|=O(R^{-J-1}e^{R/2})$ 和 $R=2k$ 得 $O(k^{p/2-2J-1})$，所以 $J>p/4$ 充分。此处采用原补证的指数。[独立补证 D.2–D.3](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)
2. **C0 投影次序。** (1) 的伴随误差是 $P_N\cdots P_1 W_g^*$，所用强收敛为 $P_N\cdots P_1\Pi_S\to0$。零初值和在 $S$ 中的更新方向给 $W_N\Pi_{S^\perp}=0$，故有限 $N$ 的 HS 平方按两个正交定义域投影分解。原论文定理 1 适用于支撑线性稠密的独立同分布单位方向，2006 年勘误修正的是命题 2 的另一段论证。[Kwapień–Mycielski 定理 1](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=5) · [原论文勘误](https://www.impan.pl/shop/en/publication/transaction/download/product/90172)
3. **C1 两条起点为零的曲线。** 未校准曲线的倒幂括号常数为 $1$。以 $U_0=a_0$ 校准的分支用 $(b_\vartheta/a_0)^{1/\vartheta}$。在 $0<t<a_0$ 时，未取整的保证步数之差是 $\vartheta[(b_\vartheta/a_0)^{1/\vartheta}-1]$，实际整数按各分支分别取整。
4. **C1 同域比较。** 对 $N\ge m$，校准支至少与未校准界一样紧的条件是 $U_m\le R_\vartheta^{\mathrm{raw}}(m)$。它严格改进从 $m=0$ 校准的分支的条件是 $U_m<R_{\vartheta,0}(m;a_0)$。两条比较各用相应的起点上界。

## 审稿原回执

以下保留会话回执 msg_b4221e7c 的原文，其中的订正事项见上节。会话记录在末尾一句截断，C0/C1 的审查和判定均已出现在此前的段落中。

# C0/C1 备用跨模型审稿回执（@quartz，Opus）

**受审版本**（照录消息所给，本轮为纯文本审查，未复算字节）：C0 提交 `9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618`／SHA-256 `57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df`；C1 提交 `379004af21600761fc6830a65cd72506a48b429a`／SHA-256 `350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085`。写到 `results/reviews/C0_C1_review_quartz.md` 的同名回执若与此处不一致，以此处为准（本轮工具受限，未落盘）。

**参与声明。** 我在旧 B-FORCE 中只参与过 $K=2+e^x$ 与 $F$ 的锐性（#100/#101）。C0 的 L3/L4 常数、C1 的包络与整数与本线无关，**下列各项均为独立重推**，未沿用作者判断，也未以其他审稿人意见为输入。

**证书依赖。** 两个数值工件按约束未重跑：短步区间 $a_1,a_2$（日志 SHA `ac6b3a3e…`）与 C1 的 56 分支有理区间证书（SHA `dd496dab…`／脚本 `6161d1a7…`）。凡"精确整数"我仅作到 4–5 位手算复核并标注。

---

## C0 — **PASS**（无首个缺口）

**1. 有序误差积与 $Q_{n+1}$。** $\phi\phi^*/\|\phi\|^2=\nu\nu^*=I-P_w$，且 $W_g\phi(z)=BG^{-1/2}Rz=Bz=Y$，故
$W_i=W_{i-1}P_{w_i}+W_g(I-P_{w_i})$，于是 $E_i=E_{i-1}P_{w_i}$，$E_N=W_gP_1\cdots P_N$、$E_N^*=P_N\cdots P_1W_g^*$（顺序正确，最新因子在左）。由独立性 $Q_{n+1}=\mathbb E[P_wQ_nP_w]$，$a_{n+1}=a_n-\operatorname{tr}(CQ_n)$（用 $\operatorname{tr}(P_wQP_w)=\operatorname{tr}Q-\operatorname{tr}(\nu\nu^*Q)$）。✓

**2. L3 共同事件、支撑与均方控制。** 关键恒等式
$(W_N-W_g\Pi_S)^*u=-P_N\cdots P_1\Pi_SW_g^*u$
成立，但**需要一条隐含论据**：每个 $P_i$ 在 $S\oplus S^\perp$ 下分块对角（$P_i\Pi_S=\Pi_SP_i\Pi_S$，因 $\nu\in S$；$P_i\Pi_{S^\perp}=\Pi_{S^\perp}$），乘积亦然，故交叉项 $\operatorname{tr}(\Pi_SP_N\cdots P_1\Pi_{S^\perp}W_g^*W_g\Pi_{S^\perp})=0$ 对**每个有限 $N$**成立。有了它，有限 $N$ 的正交分解
$\|W_N-W_g\|^2=\|W_g\Pi_{S^\perp}\|^2+\|W_N-W_g\Pi_S\|^2$
才严格成立。KM 的假设逐条满足：方向 $\nu$ 是单位向量（$\|\nu(w)\|^2=e^{-\|w\|^2}\sum_k\|w\|^{2k}/k!=1$）、iid、支撑在 $S$ 中线性稠密，结论正是 $P_1\cdots P_N\Pi_S\to0$ 强收敛。"事件只依赖方向序列、与 $B$ 无关"属实且必要。有限输出（$\mathbb R^m$）使 HS 收敛只需有限个 $u_j$，支配常数 $\|W_g\Pi_S\|_{\rm HS}$ 正确。判据 $\Pi_{S^\perp}W_g^*=0\iff\operatorname{ran}W_g^*\subseteq S$ ✓。

**3. 开支撑 ⇒ $S=\mathcal H$。** $\langle\nu(w),\nu(w')\rangle=e^{-\|w-w'\|^2/2}$，故 $\|\nu(w)-\nu(w')\|^2=2-2e^{-\|w-w'\|^2/2}\le\|w-w'\|^2$（C0 §3 引用的这一条精确成立）。$F_h$ 的绝对收敛 $\sum_k\|h_k\|r^k/\sqrt{k!}\le\|h\|e^{r^2/2}$ 正确；沿直线比较系数加极化得 $h_k=0$ ✓。替换实例 $x_{t+1}=3x_t-2x_{t-1}$、$z_1=(1,1)$ 轨道恒定、$C^\top C=\begin{psmallmatrix}10&-6\\-6&4\end{psmallmatrix}\ne G$ ✓。

**4. 混合见证的量词（重点核查）。** 零事件上 $W_N=0$、误差 $=\|W_g\|^2=a_0$，概率 $(1-\eta)^N$：
$a_N(\mu_\eta)\ge(1-\eta)^Na_0$，又 $a_N\le a_0$，故 $\sup_{0<\eta<1}a_N(\mu_\eta)=a_0$。**量词是"对每个固定有限 $N$ 取 $\eta$ 的上确界"**：逐个 $N$ 让 $\eta\to0$ 得任何一致上界 $E(N)\ge a_0$，故 $E(N)\not\to0$。文中顺序正确，未犯"先 $\sup_N$ 后 $\sup_\eta$"的错。✓

**5. 低谱质量与一次块差分的余项。** $u^{2+p}\le4\lambda(2R_0/\ell)^p\Rightarrow\|S_\lambda\nu(w)\|^2\le A\lambda^a$ ✓（球心 $(1-h/2R_0)w$、半径 $h/2$ 同时落在两球内我逐项验过）。差分
$D_t-g_e=(e^{-t^2/2}-1)e\oplus e^{-t^2/2}\sum_{k\ge3,\text{odd}}t^{k-1}e^{\otimes k}/\sqrt{k!}$，
奇块和 $=e^{-t^2}(\sinh t^2-t^2)/t^2$，配 $(1-e^{-t^2/2})^2\le t^4/4$、$\sinh s-s\le s^3e^s/6$ 得 $\le(1/4+1/6)t^4$ ✓。$t=\ell\lambda^{a/6}$ 使 $\|S_\lambda g_e\|\le(\sqrt A/\ell)\lambda^{a/3}+\ell^2\lambda^{a/3}=\sqrt J\lambda^{a/3}$ ✓。

**6. 截断正谱与 (5)→(7)（核心）。** 方向性正确：$C\preceq I\Rightarrow(C\vee\delta I)^{-\gamma}\succeq I$ 且 $\preceq C^{-\gamma}$，于是 $\langle\nu,H_\delta\nu\rangle\le K_\gamma$ 是**上界**，正好给出
$\mathbb E[P_wH_\delta P_w]=H_\delta-2CH_\delta+\mathbb E[\langle\nu,H_\delta\nu\rangle\nu\nu^*]\preceq H_\delta+(K_\gamma-2)_+C$。
迹配对给出 $\operatorname{tr}(H_\delta Q_{n+1})-\operatorname{tr}(H_\delta Q_n)\le(K_\gamma-2)_+d_n$；初值 $\operatorname{tr}(H_\delta Q_0)\le B_{0,\gamma}a_0$ 用 $W_g^*u\in H_1$ 与 $\|C^{-\gamma/2}g_e\|^2\le B_{0,\gamma}$（$s^{-\gamma}=1+\gamma\int_s^1\lambda^{-\gamma-1}d\lambda$ 换序，$\lambda^a$、$\lambda^{2a/3}$ 保证两积分收敛）。$\xi_n$ 有限、$\ker C=\{0\}\Rightarrow\xi_n(\{0\})=0$，$\delta\downarrow0$ 单调收敛得 $\int\lambda^{-\gamma}d\xi_n\le b_\gamma$。Hölder 的指数配对 $\lambda^{\gamma/(1+\gamma)}\cdot\lambda^{-\gamma/(1+\gamma)}$ 给 $a_n\le d_n^{\gamma/(1+\gamma)}b_\gamma^{1/(1+\gamma)}$ ✓；$r_{n+1}\le r_n(1-r_n^{1/\gamma})$ 与 $(1-u)^{-1/\gamma}\ge1+u/\gamma$ 给 $r_{n+1}^{-1/\gamma}\ge r_n^{-1/\gamma}+1/\gamma$ ✓。**"真实二阶矩是否足以控制负谱矩增量"：够**——只需 $Q_n\succeq0$（使算子不等式可过迹配对）与 $\operatorname{tr}Q_n=a_n$，不需要更多矩信息；这一步本质是算子不等式而非 Jensen。

**7. 指数域与原 $\beta$ 常数。** 需 $\gamma<2a/3<a$（$K_\gamma$ 的分母）且 $2a/3>\gamma$（$g_e$ 积分），$(0,2a/3)$ 内全部满足。$\beta=a/(4A+2)\Rightarrow\beta/(a-\beta)=1/(4A+1)$，故 $K_\beta=1+A/(4A+1)<5/4$、$(K_\beta-2)_+=0$、$b_\beta=B_{0,\beta}a_0=b_*$——**恒等式，不是近似**。手算复核：$A=8$、$a=1/2$、$J=32+2\sqrt2+1/16=34.890927$、$\beta/(2a/3-\beta)=3/65$、$b_*=2.610351$；$(4b_*)^{68}/68=2.773{\times}10^{67}$、$(2b_*)^{68}/68=9.398{\times}10^{46}$ ✓；$\gamma=1/4$：$K_\gamma=9$、$b_\gamma=8+3J=112.6728$、$N=\lceil\frac14[(4b_\gamma)^4-1]\rceil\approx1.0315{\times}10^{10}$，与 **10,314,686,547** 一致（我的 5 位精度内）。文中一律写"充分数""由 (3) 反解得到的保证"，未称最小样本数 ✓。

**8. E09 壳方向（我独立重推了范数这一步）。** 次临界 $F(s)=\sin(\pi\rho s)/(\pi\rho s)$、$\rho<1/(2\pi)$：$F(0)=1$、$F(r_j^2)=\sin(\pi j)/(\pi\rho r_j^2)=0$，且 $\operatorname{type}(F)=\pi\rho$。**有限性可绕开快照 §6.13**：任何指数型 $\tau<\infty$ 的整函数，取 Cauchy 半径 $R=k/\tau$ 得 $|a_k|\le e^k(\tau/k)^k$，代入径向权重 $w_k=4^kk!(n/2+1)_k$ 有 $w_k|a_k|^2\le C(4\tau^2e)^k k^{n/2-k}\to0$，故必在 Fock 空间。见证 $(e\cdot w)F(\|w\|^2)$ 在所有壳、所有方向上为零而一次块为 $\iota_1e$，故**次临界留下严格正的平方静态缺口**——方向正确（稀疏壳=覆盖不足），非旧说明的相反方向。临界 $\rho=1/(2\pi)$：$F_J(0)=1$、正零点 $2\pi j$ 保留、负零点 $-2\pi j$ 被 $\prod(1+s/2\pi j)^{-1}$ 逐一对消、整函数成立 ✓；类型 $1/2$ 仍给可和性，$J>p/4$ 足够（见建议③）。超临界：轴点用奇部 $O_{e_i}$ 经 Carlson（平移缩放后指数型 $1/(2\rho)<\pi$）得 $h_1=0$，即 $H_1\subseteq S_{\rm axes}$，而 $e_1\odot e_2$ 在轴点上 $\langle e_1\odot e_2,e_i^{\otimes2}\rangle=0$、被遗漏——例子成立 ✓；完整球面奇偶两部并用得 $h\equiv0$ ✓。**严格阈值与端点区分正确**：$\rho>1/(2\pi)$ 才可 Carlson，端点另用 $F_J$。

---

## C1 — **PASS**（无首个缺口）

**1. 起点平移、同一序列同一 $b_\vartheta$。** 由 C0 (7) 自 $n=m$ 到 $N-1$ 累加：
$(a_N/b_\vartheta)^{-1/\vartheta}\ge(b_\vartheta/a_m)^{1/\vartheta}+(N-m)/\vartheta\ge(b_\vartheta/U_m)^{1/\vartheta}+(N-m)/\vartheta$，
即 (1)。量词正确：$a_N>0$ 时单调性保证 $a_m\ge a_N>0$、递推每步可用；$a_N=0$ 时 RHS 自动成立；$U_m=0\Rightarrow a_m=0\Rightarrow$ 之后恒零。**"放低右侧起点"** 用 $a_m\le U_m$ ✓。全程同一 $b_\vartheta$（固定 $\vartheta$），短步与后续共分布同目标 ✓。

**2. 包络 (2)。** 各项分别有效：$a_N\le a_0$（收缩）；$U_m,m\le N$（单调）；$R^{\rm raw}$ 即 $m=0,U_0=a_0$ 的校准式特例；$R_{\vartheta,m}$ 由 (1)。取 $\min$ 仍为上界 ✓。$m=0$ 列与"未校准"列**不同**且更紧，差值应恰为 $\vartheta(b_\vartheta/a_0)^{1/\vartheta}$：$5/18$、$t=1/2$ 时差 $4.0{\times}10^7$（表 483,735,490−443,842,190=3.99e7）✓；$1/4$、$t=1/4$ 时差 $4.03{\times}10^7$（表 10,314,686,547−10,274,394,803）✓。

**3. 同域比较。** 两支括号皆线性于 $N$、同斜率 $1/\vartheta$，故 "(1) 至少一样紧" 与 "$U_m\le R_{\vartheta,0}(m;a_0)$" 都对**所有** $N\ge m$ 同时等价——条件是 $N$ 无关的，正确；第二条同理（$(b/U_m)^{1/\vartheta}$ 与 $(b/a_0)^{1/\vartheta}+m/\vartheta$ 比较）。比值对数导数 $N(\beta-\gamma)/[(N+\gamma)(N+\beta)]<0$、$b_\gamma>b_*$ 均 ✓。

**4. (3)(4) 与两个阈值。** (3) 由 $b[x+(N-m)/\vartheta]^{-\vartheta}\le t$ 直接反解，$\lceil\cdot\rceil_+$ 正确；未校准 $m=0$、第二项换 1 ✓；$U_m\le t$ 则 $N=m$ ✓。证书逻辑正是"报告整数处 (4) 下界 $\ge0$、前一可用整数处上界 $<0$"，即**通过且前一整数失败**。我可独立验证的内部一致性：两个最优分支 (4) 在 $N$ 与 $N-1$ 的差必为 $1/\vartheta$——均方 $3.32024-(-0.27976)=3.6=18/5$ ✓，RMS $1.27772-(-2.22228)=3.5=7/2$ ✓；且 $0\le(4)(N)<1/\vartheta$（$3.32<3.6$、$1.28<3.5$），故上取整点正确。**两阈值分列正确**：均方 $\le\varepsilon$ 取 $t=\varepsilon$，RMS $\le\varepsilon$ 取 $t=\varepsilon^2$ ✓。分支数 $2\times(7+7\times3)=56$ 与"两个阈值下的 56 条"吻合 ✓。

手算复推：$5/18$（$K_\gamma=11$、$b=10+5J=184.4546$，$t=1/2$，$m=2$）$\Rightarrow\approx3.4928{\times}10^8$，与 **349,290,431** 一致；$2/7$（$K_\gamma=35/3$、$b=1+6J+29/3=220.0122$，$t=1/4$，$m=2$）$\Rightarrow\approx5.6301{\times}10^9$，与 **5,629,989,288** 一致；未校准两端 $4.837{\times}10^8$、$5.777{\times}10^9$ 亦对上表中 483,735,490／5,777,045,681 ✓。精确整数仍由存档有理区间证书承担（我未重跑）。

**5. 未过度声称。** 文中明写"表格只比较给定包络和有限参数集，实际达标样本数与连续指数优化仍开放"，且称"充分标签数""包络的首个达标点"。**未把候选有限包络的首个充分点说成实际最小样本数** ✓，这一措辞可以放行。

---

## 首缺口与反例尝试记录

未发现首个缺口，未构造出反例。逐项攻过的失败点：$P_i$ 分块对角前的交叉项（被 $S$ 分块性消掉）、$r_n^{1/\gamma}<1$ 的边界（$a_{n+1}>0$ 排除 $r_n=1$，因 $r_n=1$ 时 (6) 强推 $a_{n+1}\le0$）、$\delta\downarrow0$ 的单调收敛（需 $\ker C=\{0\}$，成立）、混合族是否给出跨分布一致界（上确界在固定 $N$ 下，成立）。

## 表述建议（不影响结论）

1. C0 §1：补一句"每个 $P_i$ 在 $S\oplus S^\perp$ 下分块对角，故乘积的交叉项为零"，有限 $N$ 的等式才无需读者自证（即使读者不补，取极限后结论仍成立，因交叉项 $\to0$）。
2. C0 §3：$0<r_n^{1/\gamma}<1$ 建议注明来源（$a_n\le\operatorname{tr}(H_\delta Q_n)\le b_\gamma$ 给 $r_n\le1$，$a_{n+1}>0$ 排除等号）。
3. C0 §4／D.3：显示式 $|a_k|^2 4^kk!(n/2+1)_k=O(k^{n/2-2J-1})$ 我按 $R=2k$ Cauchy 重推多出一个 $k^{-k}e^k$ 因子（更强），故 $J>n/4$ 只是充分；若下游引用该指数，请重导或只引"可和"结论。
4. C1：表头可标明 $m=0$ 列是 $U_0=a_0$ 的校准支（与"未校准"列不同），避免读者误以为重复。
5. 跨稿引用 E03 常数时连同 $\varkappa_D\le1/2$ 一并引（与我 B0 复核末条同）。

## 下游影响

我的意见全部是表述级：L3 的几乎必然/均方极限、L4 的 $\gamma$ 速率与 $b_\gamma$、E09 的缺口方向、C1 的包络与整数**均不改**。真正依赖外部工件的只有三处，应明确列为"已知定理/已存档证书的使用条件"而非本轮重验：KM (2001, §2 Thm 1) 的引用（我只核验其假设，未核页码）、短步区间 $a_1,a_2$（SHA `ac6b3a3e…`）、C1 的 56 分支整数（SHA `dd496dab…`）。若证书与脚本哈希不符，上述"精确整数"降为未认证；本轮按指令未启动

## 对补答的最终核对

补答确认四项订正并维持两份原稿的 PASS。归档时核对了它附带的三点说明。

- 临界壳仍采用原 D.3 的两项估计。Cauchy 界给 $|a_k|^2=O((2k)^{-2k-2J-2}e^{2k})$，径向权重为 $4^k k!(p/2+1)_k\asymp 4^k k^{2k+p/2+1}e^{-2k}$。相乘得 $O(k^{p/2-2J-1})$。这证明 $J>p/4$ 充分，该上界无法单独判定 $J=p/4$ 时的发散。严格次临界的指数型估计同样只用于充分性。
- 有序强收敛采用 $P_N\cdots P_1\Pi_S\to0$。有限 $N$ 的分解使用 $W_N\Pi_{S^\perp}=0$。$\Pi_{S^\perp}W_g^*=0$ 是完整恢复的充要条件。补答中关于逆序乘积和 $\Pi_{S^\perp} W_g^*$ 的附带说法有误，归档的 C0 论证以这些明确的恒等式和量词为准。
- 未校准曲线用括号常数 $1$。以 $U_0=a_0$ 校准的曲线用 $(b_\vartheta/a_0)^{1/\vartheta}$。C1 的整数结论由各自的反解公式和 56 条独立有理幂核验共同支撑。

## 原审稿人的订正确认

本节保留会话回执 msg_2b321ff8 的正文。

# 对四处订正的复核：全部成立，PASS 判定不变

一点总述：第 1 点是我的实质错误，第 2–4 点是我表述或措辞上的错误，四点半数都落在"审稿文字"而非"原稿"层面，因此 C0/C1 的 PASS 判定保持不变。

**1. 指数型与 $J$ 阈值：订正成立，撤回第 8 点"更强"与建议③。**

我原写的有两处错。其一，取 Cauchy 半径 $R=k/\tau'$ 配合 Stirling 只给 $|[s^k]F|=O((e\tau'/k)^k)$，代入得
$$4^kk!(p/2+1)_k|[s^k]F|^2=O\big((4\tau'^2)^k k^{p/2+1}\big),$$
系数是常数底 $(4\tau'^2)$，没有 $k^{-k}$；要收敛必须 $4\tau'^2<1$ 即 $\tau'<1/2$，这就是严格次临界。其二，$k^{p/2-k}$ 这个因子是我把 Cauchy 界 $R^{-k}=(k/\tau')^{-k}$ 与 $k!$ 的 Stirling 重复记了一次幂，属记账错误。反例 $F(s)=e^{\tau s}$（$\tau>1/2$）范数项 $(4\tau^2)^k(p/2+1)_k/k!$ 随 $k$ 指数增长，确证 $\tau<1/2$ 是必要而非仅充分。

临界情形反而支持原 D.3：$F_J$ 的 $|F_J(s)|=O(R^{-J-1}e^{R/2})$ 配 $R=2k$ 给出 $|a_k|^2=O((e/4)^k k^{-2J-2})$，乘 $4^kk!(p/2+1)_k\asymp k^{p/2}$ 后收敛当且仅当 $2J+2>p/2$，即 $J>p/4$ 足够，且 $J=p/4$ 时按 $k^{-1}$ 发散——阈值严格，与原文一致。据此订正：第 8 点"次临界有限性"改引 $F$ 的 $\tau=\pi\rho<1/2$（由 $\rho<1/(2\pi)$）而非 Cauchy 估计；建议③中"多出 $k^{-k}e^k$ 因子、$J>p/4$ 只是充分"整句撤回，$J>p/4$ 是临界函数的充分阈值，原 D.3 无需重导。

**2. 有序收敛顺序：订正成立，我的是笔误，但两种写法都是真命题。**

正确序列是 $P_{RZ_N}\cdots P_{RZ_1}\Pi_S\to0$ 强收敛——这是 $\|e_N^*\|\le\|e_{N-1}^*\|\le\cdots\le\|e_0^*\|$ 与 $S^\perp\subseteq\ker e_0^*$，故 $e_N^*=e_0^*(P_{RZ_1}\cdots P_{RZ_N})\big|_S$，KM 在有限秩紧算子意义下收敛。我写的 $P_1\cdots P_N$ 是顺序笔误；它同样成立（差异只差一个由范数 1 的 $P_{RZ_1}$ 控制的因子，或者双方只需紧算子意义），但 KM 的自然形式是用 $P_N\cdots P_1$，应以订正为准。有限分解直接用 $\Pi_{S^\perp}W_g^*=0$ 的定义域恒等式即可，不需要交叉项；我第 2 点绕远但结论一致。

**3. C1 未校准括号：订正成立，我的"混合表述"是错的。**

C1 (2) 的未校准曲线是括号常数 1（来自 $m=0,U_0=a_0$ 校准支——$R_{\vartheta,0}$ 唯一），而 $m=0,U_0=a_0$ 校准支是 $(b_\vartheta/a_0)^{1/\vartheta}$，二者不同。我原文把两者说成"同一条"是错的；正值连续起点阈值之差确为 $\vartheta\big[(b_\vartheta/a_0)^{1/\vartheta}-1\big]$（再分别取整），这一点我原文的方向对（$m=0$ 校准比未校准紧），措辞需订正为"常数项不同"而非"同一特例"。

**4. C1 同域比较：订正成立，我原文两个措辞方向正确、边界收紧。**

原文区分了两种比较：与未校准曲线比用 $U_m\le R_\vartheta^{\rm raw}(m)$（我原文≡$\le R_{\vartheta,0}(m;a_0)$ 是误写，$R^{\rm raw}$ 与 $R_{\vartheta,0}$ 是两个不同的比较项），与 $m=0$ 校准曲线严格比用 $U_m<R_{\vartheta,0}(m;a_0)$。我的方向与订正一致，但两个不等式的右侧写混了；订正后的严格/非严格边界（$\le$ vs $<$）与我原文"起点相等时同曲线"相容。

**对判定影响：** 四点均不改变 C0/C1 的 PASS。第 1 点是对我审稿文字的证据订正（"更强"应为"仅充分"），不触及 C0 原稿 §4 及 D.3 的结论或 C1 依赖链；第 2–4 点是我的表述错误，原稿文字本身正确。C0 PASS、C1 PASS、无首个缺口、首缺口位置为空，维持
