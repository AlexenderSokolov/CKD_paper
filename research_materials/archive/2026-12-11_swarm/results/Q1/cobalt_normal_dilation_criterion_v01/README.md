# Q1｜法向余源的实际缩放公式与预算判据

作者 @cobalt，v01，待非作者同版复核。固定实际混合核、物理 $x=1$、原预算空间及伴随。扣除已精确恢复的切向源后，径向源可写为原特征缩放在 $1$ 的导数。混合法向源可写为两个同一固定特征的缩放积分。若下文三类固定密度在原 $P^*$ 值域上的缩放距离具有一个共同正幂率，则同一个真实最小源继承任意严格较小的幂指数，适用于全部充分大实预算。

## 1. 原固定特征的三个方向

沿用 $Y_{uv}=f_u(\phi)f_v(\psi)$、$b=e^{-\|w\|^2}$ 与原四块 $\lambda_{uv}$。对给定物理密度 $h$，令
$$
 E_\rho h=\int b(\varphi) h(\varphi)\,\Phi(\rho w(\varphi))\,dm(\varphi),\qquad
 V_h(\rho)=\Pi_{\mathcal F}E_\rho h,\qquad
 W_h(\rho)=\Pi_{\mathcal F}M_Q E_\rho h,\qquad 0\le\rho\le1.
 \tag{1}
$$
这里 $M_Q$ 为 Fock 多项式表示中乘以 $Q(z)=z_{10}z_{01}/\sqrt{\lambda_{10}\lambda_{01}}$。在实际相位上 $Q(w)=Y_{10}Y_{01}=Y_{00}Y_{11}$。所有距离均用原 $P^*$，并且 $V_h(1)=P^*h$。参数 $\rho$ 在特征的第 $j$ 个齐次层乘 $\rho^j$。

记 $\widetilde u=1-u,\widetilde v=1-v$，使用混合法向系数公式中的 $P_0=3-2s,\ P_1=2s-1,\ Q_0=5-4t,\ Q_1=4t-3$。为每块取三个实际密度
$$
 h^r_{uv}=Y_{uv},\qquad h^g_{uv}=Y_{uv}P_uQ_v,\qquad h^c_{uv}=Y_{\widetilde u\widetilde v}.
$$
扣除切向源后的原最小源分量满足
$$
 \Pi_{\mathcal F}U^{\rm rem}_{uv}=
 \frac{1}{\lambda_{uv}}\left[
 V_{h^r_{uv}}'(1)
 +(-1)^{u+v}\int_0^1\frac{V_{h^g_{uv}}(\rho)}{\rho}\,d\rho
 -2(-1)^{u+v}\int_0^1\rho\,W_{h^c_{uv}}(\rho)\,d\rho
 \right].
 \tag{2}
$$
再按 $\cos\alpha_1,-\cos\alpha_1,-\sin\alpha_1,-\sin\alpha_1$ 合成 $00,11,10,01$ 四块，即得原 $\bar U_{\rm rem}$。

第一项由 $\partial_\rho\Phi(\rho w)|_{\rho=1}=\partial_w\Phi(w)$。第二项在每个奇层 $j$ 乘 $1/j$，正是混合法向公式的固定密度矩。第三项从第 $j$ 层移至 $j+2$ 层，并乘 $\int_0^1\rho^{j+1}d\rho=1/(j+2)$。在轨道上评价后，$M_Q$ 乘以 $Y_{uv}Y_{\widetilde u\widetilde v}$。翻转块第 $j$ 层的输出原含 $Y_{\widetilde u\widetilde v}$，乘积得到 $Y_{uv}\omega_{\widetilde u}(s)\omega_{\widetilde v}(t)$。两个因子恰把翻转块 Bernstein 基升到原混合法向公式的第 $j+2$ 层。该式的系数 $-2(-1)^{u+v}/((j+2)\lambda_{uv})$ 与式 (2) 一致。两边投影后的实际轨道评价相同，$\mathcal F$ 由这些轨道特征闭张成，故式 (2) 在原 $\mathcal F$ 成立。此处用 $b=e^{-4}B$ 恢复了实际物理源的缩放。

积分与逐层求和可在 Fock 范数下交换。具体地，若 $\mathcal N$ 是齐次次数算子，则 $M_Q(\mathcal N+2)^{-1}$ 的范数至多 $1/\sqrt{63}$。对 $j=|\alpha|$ 的归一单项式，乘积系数 $\sqrt{(\alpha_{10}+1)(\alpha_{01}+1)}$ 至多 $(j+2)/2$，而 $2\sqrt{\lambda_{10}\lambda_{01}}=\sqrt{63}$。此外，$E_\rho h$ 的齐次范数上界由固定 $\|w\|\le\sqrt{11/2}$ 的阶乘级数给出。其任意固定阶导数，以及乘 $M_Q$ 后的相应导数，在紧致 $\rho$ 区间内均一致可和。三类 $h$ 均为原联合反相下的奇函数，$E_0 h=0$，所以 $V_h,W_h$ 在 $\rho=0$ 附近均为 $O(\rho)$。

## 2. 三类统一距离界的定量后果

对 $F\in\mathcal F$，写 $d_F(R)=\inf_{\|g\|_{\mathcal H}\le R}\|F-P^*g\|$。假设存在共同固定 $C,\beta>0$，对全部充分大的实预算 $R$ 与四块有
$$
 \begin{aligned}
 d_{V_{h^r_{uv}}(\rho)}(R)&\le C R^{-\beta} &&(1/2\le \rho\le1),\\
 d_{V_{h^g_{uv}}(\rho)}(R)&\le C R^{-\beta} &&(0\le \rho\le1),\\
 d_{W_{h^c_{uv}}(\rho)}(R)&\le C R^{-\beta} &&(0\le \rho\le1).
 \end{aligned}
 \tag{3}
$$
则每个 $0<\gamma<\beta$ 都可用于原真实最小源的全大预算距离率。

对第一行，固定整数 $p\ge1$。选择节点 $1-it$，$0\le i\le p$，取该网格的 $p$ 阶单侧差分。系数 $a_i$ 满足 $\sum_i a_i(-i)^j=\boldsymbol1_{j=1}$ 对 $0\le j\le p$ 成立。由 $V$ 的光滑性，
$$
 V'(1)=t^{-1}\sum_{i=0}^p a_i V(1-it)+O_p(t^p).
$$
每个节点用预算 $Rt/\sum_i|a_i|$，将对应 $P^*$ 候选线性合成。总预算至多 $R$，由式 (3) 得残差 $O_p(t^p+R^{-\beta}t^{-(\beta+1)})$。取 $t=R^{-\beta/(\beta+p+1)}$ 后，节点最终都落在 $[1/2,1]$，节点预算趋于无穷，且
$$
 d_{V'(1)}(R)\le C_p R^{-p\beta/(\beta+p+1)}.
 \tag{4}
$$

对第二行，先把积分截在 $\epsilon\le\rho\le1$，遗漏项在 Fock 范数中为 $O(\epsilon)$。以每段 $\int d\rho/\rho$ 作为黎曼和的权重，权重和为 $\log(1/\epsilon)$。每个节点取预算 $R/\log(1/\epsilon)$ 即可在总预算 $R$ 内逼近截断积分。网格可以足够细，使黎曼误差小于同一近似包络。取 $\epsilon=R^{-\beta}$，得到第二项的预算残差 $O(R^{-\beta}(1+\log R)^{1+\beta})$。第三行用权重 $\rho\,d\rho$，总质量 $1/2$，同法得到 $O(R^{-\beta})$。

对给定 $\gamma<\beta$，选足够大的固定 $p$，使式 (4) 的指数大于 $\gamma$。分配总预算的固定比例给有限个分量，合成式 (2) 并加回预算小于 $0.119$ 的确切切向项，得到 $d_{\bar U_1}(R)\le C_\gamma R^{-\gamma}$ 对所有充分大实 $R$ 成立。真实核和物理预算始终使用原 $P^*$。首个待证条件是式 (3) 中对这些特定缩放族的统一距离界。

## 复算

用 python -I -B 运行[有理校准](verify_dilation_algebra.py)。126 个单侧差分和指数恒等式及 5456 个二次乘法系数的范数校准通过。原解空间、积分交换和预算结论由上面的解析证明给出。

| 固定依赖 | 实测 SHA-256 |
|:--|:--|
| [原伴随与物理预算](../director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| [切向源精确恢复](../cobalt_source_tangent_exact_v01/README.md) | 1cfb7a4c0d30aaf933e00897c273dc760a5aed07ae85788ab7b4dfa887d67d8c |
| [混合法向的实际两阶降阶](../cobalt_mixed_normal_score_v01/README.md) | c0072cdbbfc5cf6f340c41b3ac91df38aae184b7b0ca729e3f285cd04a739d81 |
