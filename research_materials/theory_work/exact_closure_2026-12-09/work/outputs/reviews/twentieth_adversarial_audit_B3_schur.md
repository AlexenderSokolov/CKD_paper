# B3.6 独立对抗审查：实际 Schur 环带与创建源

**父题：`NEEDS_REVISION`，`answers_original_contract=false`。** 这条近似范围路线仍缺实际 Schur 外推范数为 $o(K^{-2})$ 的证明，或另一条足以建立真实加权岭极限的估计。

**子定理：`PASS`。** 低角色和远高角色压缩、Schur 环带恒等式、直接目标项估计及实际创建源的正距离均成立。外推范数的 $o(K^{-2})$ 等价于本稿 (4)，并足以推出真实加权岭极限；稿件没有证明反向蕴含。

## 归档与证据

- `reviewer_id`: `chat_023e0761-85a1-00f4-6cdf-bac40e7a7932`
- `review_role`: `adversarial_audit`
- `independence_confirmed`: `true`（独立核查，未读逐式审查）
- `covered_questions`: `B3.6` → `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`（冻结登记值）
- `reviewed_artifacts`: `outputs/theory/B3_fixed_nonconformal_ridge_decay.md` → `3d2649f86b37f346138236c29e1fe7006b14393b3735331157f3f878bfe0b458`（第 1–100 行；实测整文件 SHA-256 与指定值一致）

## 核查

### 1. 低角色与远高角色界（第 14–59 行）

在第二变量线性的约定下，$\langle\Psi_k,b_h\rangle=\int e^{-ik\cdot\theta}e^{ih\cdot\theta}\,dm=\mathbf1_{k=h}$。所以对 $v=\sum_h c_h\Psi_h$，$\langle b_h,v\rangle=c_h$。角色的单阶 Fock 表示给出 $\|b_h\|\le C_0^{|h|_1}\sqrt{|h|_1!}$；角色数是 $O((1+K)^2)$，可吸收到指数中的 $O(K)$。取 $x_K=\xi^{-2}\sum_h c_he^{ih\cdot\theta}$，实际伴随恰好给 $P^*x_K=v$，权重有界与 Parseval 给出 $x_K$ 的代价。这里的双对偶关系也保证有限 Gram 可逆。

远高角色一侧，$u=(I-Q_K)v$ 的 $L_K$ 内系数严格为零。在 $\langle\Phi_\theta,u\rangle$ 的和式外施加 Haar 正交投影 $I-\Pi_K$，即可去掉 $n\le K$ 的所有 Fock 阶。高阶本身仍可能含低角色，所用上界只需 $\|(I-\Pi_K)f\|_2\le\|f\|_2$。乘 $d_G^{-1}$ 前得到 $\|v\|\sum_{n>K}R^n/\sqrt{n!}$；乘回后，$\mathcal H$ 范数由有界的 $\xi^2/d_G$ 控制。首项与相邻项比值给出 (1) 的 $-\tfrac12 K\log K+O(K)$。

对低角色预像，$\lambda g_r(\lambda)\le r/2$ 给出 $\|g_r(S)^{1/2}P^*\|\le\sqrt{r/2}$。对远高角色，$g_r(\lambda)\le\lambda/r$ 与 $\|S^{1/2}u\|=\|Pu\|$ 给出 $r^{-1/2}$ 倍的高角色算子界。代入 $K\log K=j\log 2$ 后，首末两项的主指数都为 $-A_0K/2+O(K)+o(K)$，取 $A_0$ 大于两侧误差常数的两倍即可。取整造成 $O(\log K)$ 的误差，不影响指数衰减；充分大 $K$ 时 $K_-\ge2$。这个选择只用固定系统的常数。

### 2. Schur 环带恒等式和蕴含方向（第 60–87 行）

在第二变量线性的约定下，$Q_{K_-}\Psi_h$ 的内盒系数为 $M_{LL}^{-1}M_{Lh}$。因此环带残量的 Gram 为 $D_B$，和真实源的配对向量为 $b=f_B-M_{BL}M_{LL}^{-1}f_L$。解残量投影的正规方程 $D_Bc=b$，其范数平方为 $c^*D_Bc=b^*D_B^{-1}b$，故 (5) 无需假设环带和谱投影对齐。若全盒 Gram 下界是 $\eta I$，则
$$
z^*D_B z=\min_x (x,z)^*M(x,z)\ \ge\ \eta\|z\|^2.
$$
该下界足以控制 $D_B^{-1/2}f_B$。

真实标签只有一阶角色。$d_Gy$ 的指数展开乘 $y$ 后，第 $n$ 项仅含 $|h|_1\le n+1$，故投影到 $B$ 只需从 $n\ge K_-$ 求和。直接项的 $\exp[-K_-\log K_-+O(K_-)]$ 与 $D_B^{-1/2}$ 的 $\exp[\tfrac12 K_+\log K_++O(K_+)]$ 相乘，给出 $\exp[-\tfrac12 K\log K+O(K)]$。这一步无须估计 $M_{LL}^{-1}f_L$ 的传播。

记 $E_K=D_B^{-1/2}M_{BL}M_{LL}^{-1}f_L$。反三角不等式给出
$$
\left|\|(Q_{K_+}-Q_{K_-})a\|-\|E_K\|\right|
\le \|D_B^{-1/2}f_B\| .
$$
因此两者的 $o(K^{-2})$ 条件等价。由于 $W_j\asymp K$，本稿 (3) 和 (6) 给出正确的充分链：
$$
\|E_K\|=o(K^{-2})
\quad\Longrightarrow\quad W_j^4\Delta(2^{-j})\longrightarrow0 .
$$
核查时尝试反读 (3)：中项只通过 $g_r\le C$ 进入上界；没有 $g_r(S)$ 在环带子空间上统一离零的结论。环带是角色投影，谱滤波由 $S$ 决定。故从右侧的岭极限不能借该不等式倒推外推范数；$o(K^{-2})$ 是此路线未完成的充分估计。

### 3. 实际 Fock 创建源的正距离（第 89–100 行）

堆叠的两个 $B_j$ 给出实际白化坐标的逆变换，所以非零物理读出 $\ell$ 至少有一个 $B_j\ell\ne0$。实多项式 $p(w)=(\|B_jw\|^2-1)L(w)$ 在实际两圆上恒为零，其有限阶读出 $b_p\in\ker P$。在第二变量线性约定下，创建算子移到第一项为伴随；按 Fock 归一化，$\langle \Phi_w,C_\ell^*b_p\rangle=\partial_\ell p(w)$。这些多项式及配对在实坐标上取实值。对 $p$ 用乘积法则，第二项含 $\|B_jw\|^2-1$，在轨道闭包上为零，留下 $2L(w)^2$。$B_j\ell\ne0$ 使 $L$ 在该圆上不恒为零，正权 Haar 积分严格为正。因此
$$
\operatorname{dist}(a_y,\overline{\operatorname{ran}P^*})
\ge \frac{2\int \xi_\varphi^2L(w(\varphi))^2\,dm(\varphi)}{\|b_p\|}>0.
$$
这不妨碍岭估计：$\ker S=\ker P$ 且 $g_r(0)=0$；$Q_K$ 也只看 $\overline{\operatorname{ran}P^*}$ 内分量。正距离驳回了用未投影 $a_y$ 的阶数逼近来直接得到范围逼近的做法，对实际环带衰减没有反证意义。

第 100 行有一处表述可收紧：(1) 的远高角色界使用的是**特征的** Fock 阶乘尾，对输入向量任意成立；它未调用创建向量自身的阶数尾。这不改变任一结论。
