# B3.6 独立对抗审查：切向消去、横向投影与有限证书

**父题：`NEEDS_REVISION`，`answers_original_contract=false`。** 实际横向源在 Schur 环带上的投影尚未证明为 $o(K^{-2})$。有限理想给出一个可核查的充分条件，但稿件没有证明固定实例满足它。

**子定理：`PASS`。** 切向分部积分使用了实际伴随。实际 Schur 外推和带符号横向投影的范数只差阶乘尺度的小量，故两者的 $o(K^{-2})$ 条件等价。有限证书的上界成立；零迹反例在 Schur 测试空间之外，不反驳所需估计。

## 归档与证据

- `reviewer_id`: `chat_023e0761-85a1-00f4-6cdf-bac40e7a7932`
- `review_role`: `adversarial_audit`
- `independence_confirmed`: `true`（独立推导，未读逐式审查）
- `covered_questions`: `B3.6` → `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`（冻结登记值）
- `reviewed_artifacts`（实测整文件 SHA-256）：
  - `outputs/theory/B3_nonconformal_schur_extrapolation.md` → `c04420aae2eaaf1070e5fce013e5089a781bc199062db8f023907efa55b0536e`，第 1–88 行，与指定值一致。
  - `outputs/theory/B3_fixed_nonconformal_ridge_decay.md` → `3d2649f86b37f346138236c29e1fe7006b14393b3735331157f3f878bfe0b458`，只核第 14–37、55–87 行的低角色对偶、实际伴随、高角色界和 Schur 接口。

## 核查

### 1. 切向分部积分保留真实权重（新稿第 22–36 行）

在二维圆坐标中，$b_j=(b_j\cdot u_j)u_j+(b_j\cdot t_j)t_j$，线性映射 $T$ 保持这个分解。$n$ 是将坐标圆的径向分量经 $T$ 推到白化空间后的横向方向；无需假定它与物理切平面正交。实方向上的 $D_e\Phi=C_e\Phi$ 来自第 $q$ 阶的因子 $q/\sqrt{q!}=\sqrt q/\sqrt{(q-1)!}$；紧环面上的阶乘尾保证 Fock 值导数可逐阶积分。

把 $\partial_{\theta_j}$ 从 $\Phi_\theta$ 移到周期函数 $\eta c_j$ 后，负号和 $\partial_{\theta_j}\eta$ 都保留。实际伴随是 $P^*x=\int\eta \Phi_\theta x\,dm$，所以 $x_{\rm tan}=-\eta^{-1}\sum_j\partial_{\theta_j}(\eta c_j)$，无需另乘 $d_G$。$d_G$ 只出现在 $\mathcal H$ 的权重 $d_G\eta$；正的光滑 $\eta$ 使 $x_{\rm tan}$ 的范数有限且与 $K$ 无关。对 $v\in E$，$Q_{K_-}v=0$，因而 $|\langle v,P^*x_{\rm tan}\rangle|\le\|Pv\|_{\mathcal H}\|x_{\rm tan}\|_{\mathcal H}$。用 $K_-\log K_-=K\log K+O(K)$ 得该配对在 $E$ 的单位球上一致为 $O(e^{-\frac12K\log K+CK})$。

### 2. Schur 外推与带符号横向投影等价（第 5–20、38–49 行）

环带特征减去内盒正交投影后张成 $E$，其 Gram 正是 $D_B$。设 $r_B=f_B-M_{BL}M_{LL}^{-1}f_L$，则对残量系数 $c$，约束是 $c^*D_Bc\le1$，目标为 $|c^*r_B|$。取上确界恰得 $\|D_B^{-1/2}r_B\|_2$；去掉直接项 $f_B$ 的误差至多 $\|D_B^{-1/2}f_B\|_2$。

第二变量线性的约定给出 $\mathcal N(v)=\langle a_{\rm rad},v\rangle$。它是 $\langle v,a_{\rm rad}\rangle$ 的共轭，故绝对值上确界不变。对 $a_{\rm tan}$ 用前述一致界，再对两个范数用反三角不等式，得到 (2)。这里必须先对两个径向分量在整个环面上带符号求和，再取绝对值；逐点绝对值或分量绝对值之和都不是该恒等式。其作用是刻画实际 Schur 外推，没有直接对 Duhamel 积分作带符号估计。

### 3. 有限理想证书的充分性（第 51–76 行）

对任一单项式，当同一块含 $z_jz_j'$ 时，写成 $z_jz_j'\,m=(z_jz_j'-1)m+m$。乘子 $m$ 的次数至多比当前单项式少 2；重复消去不升次数。剩余标准单项式各块最多只留 $z_j$ 或 $z_j'$，在两圆上对应不同的 Laurent 角色。若迹为零，Fourier 唯一性使余项为零。故对次数不超过 $N$ 的任意零迹多项式，确有两个二次约束、乘子各不超过 $N-2$ 的表示。约束用多项式平方和的复延拓，不能换成对复坐标取模方。

有限理想 $\mathcal I_N$ 落在 $\ker P$，因此与 $E$ 正交；又因其中向量已截在 $N$ 阶，与 $\Pi_{\le N}\Psi_h$ 的配对等于与完整 $\Psi_h$ 的配对，也为零。故目标在有限和上的最小二乘投影可拆成正交的理想项和低角色项。低角色的对偶多项式只需 $m_0$ 阶，$N\ge m_0$ 后对偶关系不变。取 $N=2m_0$，该关系给出系数代价 $e^{\frac12m_0\log m_0+O(m_0)}$；它乘上的特征截断误差为 $e^{-\frac12N\log N+O(N)}$。具体地，以 $\int(I-\Pi_{\le N})\Phi_\theta\sum_h c_he^{ih\cdot\theta}\,dm$ 表示误差，再用 Parseval，系数侧只出现 $\|c\|_2$。完整低角色项对 $v\in E$ 的配对为零。

横向源的第 $q$ 阶范数（$q\ge1$）至多 $C\sqrt q\,R^{q-1}/\sqrt{(q-1)!}$，额外的多项式因子可吸收到阶乘尾的 $O(N)$ 中。两处截断误差与最小二乘残量相加，得到 (3)。距离函数的 1-Lipschitz 性也允许再次截断目标：取 $n_0=\lceil A\log m_0/\log\log m_0\rceil$ 和任一固定 $A>6$，此尾为 $m_0^{-A/2+o(1)}=O(m_0^{-3})$。这些估计证明的是**上界**；没有反向比较把小的环带投影变成小的有限距离。

### 4. 零迹反例的适用空间及剩余缺口（第 78–88 行）

非零实际标签满足至少一个 $b_j=B_j\ell\ne0$。给定的三次多项式在两圆上为零，其迹的切向导数也全部为零。在轨道上 $B_j n=d_j u_j$，故 $D_n(\|B_jw\|^2-1)=2d_j$；乘积法则中另一项含零约束，保留下来的项为 $2d_j^2$。$\eta>0$ 且 $d_j$ 不恒为零，因此 $\mathcal N(v_q)>0$。单位化也不改变反例。它否定全 Fock 空间上只靠迹范数的估计；$v_q\in\ker P$ 且 $E\subset(\ker P)^\perp$，因而它不能否定限制到真实 Schur 测试向量后的估计。

结论链为
$$
\delta_{K_-}=o(K_-^{-2})
\quad\Longrightarrow\quad
\|\operatorname{proj}_E a_{\rm rad}\|=o(K^{-2})
\quad\Longleftrightarrow\quad
\|D_B^{-1/2}M_{BL}M_{LL}^{-1}f_L\|_2=o(K^{-2}).
$$
最后一项再单向推出真实加权岭极限。由闭包投影强收敛可得环带范数无权趋零：它至多是 $a_{\rm rad}$ 在 $\overline{\bigcup_s V_s}$ 中的分量减去 $Q_{K_-}a_{\rm rad}$ 后的范数。该事实不给出 $o(K^{-2})$；有限距离和横向投影的速率均未获证明。
