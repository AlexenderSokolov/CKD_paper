# Q1 混合法向奇块的权重勘误与证据范围

本回执独立核对[混合法向系数 v01](cobalt_mixed_normal_score_v01/README.md)与[缩放归约 v01](cobalt_normal_dilation_criterion_v01/README.md)共用的 $\psi$ 轴奇块系数。核对固定原核和实际权重。首处缺式是混合法向稿的式 (3) 在 $v=1$ 的第二个等式。该式及其后续几何密度中的 $Q_1(t)$ 应取 $4t-1$。

## 常数修正

取 $n=2k+1$，$C=2j+v$，令 $T=1-t$。在第 $(k,j)$ 个实际 $\psi$ 轴 Bernstein 权重下，$T$ 的归一化密度正比于 $e^{2T}T^{j-1/2}(1-T)^{k-j-1/2}$。把 $e^{2T}T^{j+1/2}(1-T)^{k-j+1/2}$ 的导数积分，两端均为零，得到
$$
 (n+1)\mathbb E T=2j+1+4\mathbb E[T(1-T)] .
$$
所以
$$
 n(\mathbb E T-C/n)=\mathbb E[1-v-T+4T(1-T)]
 =\mathbb E[\omega_v(t)Q_v(t)],\qquad
 Q_0(t)=5-4t,\quad Q_1(t)=4t-1 .
$$
在 $v=1$ 块，原式的右端比正确值少 $2\mathbb E(1-t)>0$。也可由[齐次表示](director_normal_source_homogeneous_v01.md)中的 $\partial_\phi\partial_\psi(bW)$ 推得。其 $\psi$ 因子 $5-4v-4t$ 恰等于 $(-1)^vQ_v(t)$。混合法向稿的计数恒等式、原二阶降阶项和 $\phi$ 轴多项式保持原公式。

## 共同下界与缩放推论

对 $v=1$，$|(1-t)(4t-1)|\le1$。对 $v=0$，$\max_{0\le t\le1}t(5-4t)=25/16$。故中央符号判定使用的共同 $25/16$ 界仍成立。

原混合法向稿式 (8) 中，几何项与径向正项之比为
$$
 \frac{(-1)^{u+v}}{n^2}\mathbb E_{u}P_u\,\mathbb E_{v}Q_v ,
$$
这里 $\mathbb E_{u},\mathbb E_{v}$ 是在实际两轴 Beta 权重上再分别乘 $\omega_u,\omega_v$ 后的概率期望。块 $11$ 的负损失至多 $3/n^2$，因为 $P_1\in[-1,1]$、$Q_1\in[-1,3]$。块 $01$ 的二阶降阶项非负。其几何项在 $n\ge5$ 时的负损失至多 $9/n^2$，给出 $1-9/25>61/189$。$n=3$ 时，去掉指数倾斜后的 $\mathbb E_{1}t=(3/2-j)/3\le1/2$。乘递减权重 $e^{-2t}$ 只会降低该期望，因为 $\mathbb E[t e^{-2t}]\le\mathbb E[t]\mathbb E[e^{-2t}]$。因而 $\mathbb E_1(4t-1)\le1$，此时负损失至多 $3/n^2$。块 $00,10$ 沿用原项与原界。$n=1$ 时两边际计数是 $u,v$，原式 (2) 的均值偏差乘积在计入 $(-1)^{u+v}$ 后非负，二阶降阶项为零。因此式 (8) 的共同常数 $61/189$ 仍成立。

[缩放归约 v01](cobalt_normal_dilation_criterion_v01/README.md)式 (2) 应使用修正的 $h^g_{uv}=Y_{uv}P_u Q_v$。原径向导数不变。几何项在第 $j$ 个奇层的 $1/j$ 来自 $\int_0^1\rho^{j-1}\,d\rho$。混合行列式在实际轨道上等于 $-2Q$，其中 $Q(\xi)=\xi_{10}\xi_{01}/\sqrt{\lambda_{10}\lambda_{01}}$。乘积张量关系给出该替换，乘任一齐次合成层后仍可在可见投影中使用。第三项的 $1/(j+2)$ 来自 $\int_0^1 \rho^{j+1}\,d\rho$。因此三项结构与原预算论证保持。$p$ 阶单侧差分按节点分配 $Rt/\sum_i|a_i|$ 的原预算，合成误差为 $O_p(t^p+R^{-\beta}t^{-\beta-1})$。两个积分用 $d\rho/\rho$ 和 $\rho\,d\rho$ 分配预算，前者在 $\rho=0$ 处有 $O(\rho)$ 的奇源控制。若修正后的三族确有共同统一距离指数 $\beta>0$，任意 $0<\gamma<\beta$ 的条件结论仍成立。这个共同统一界是待证明的输入。

## 原有限记录

冻结提交 6f51f10a120cd90a1e66ad4a2410d10431211ab9 的检查器 check_normal_dilation_family.py 在 GEOMETRY 的 $\psi$ 奇块中使用 $(-3,4)$，并在直接对照和合成编译中共享这个常数。[第 7 阶校准](cobalt_normal_dilation_family_v01/README.md)的两个 $v=1$ 几何响应实际使用旧密度，应从正确物理几何族的证据中移出。其余两个几何响应、四个径向响应和四个二次响应的密度定义未受该处改动。[Bernstein 预算稿](cobalt_dilation_bernstein_budget_v01/README.md)的插值估计适用于修正后的候选，其统一指数仍需对修正后的实际族证明。

第 63 阶节点和第 79 阶完整源的证书直接使用实际物理源，属于各自原有限范围。[第 63 阶回执](cobalt_n63_attenuation_review_v01/README.md)与[第 79 阶证书](cobalt_n79_source_decomposition_v01/README.md)。各原始运行、稿件和第 7 阶校准保留原始版本。第 31、63 阶的后续缩放计划按阶段范围挂起，本次勘误只用已有公式和冻结检查器。全大预算正幂率与二阶逆谱端点继续开放。

| 核对输入 | SHA-256 |
|:--|:--|
| [混合法向 v01](cobalt_mixed_normal_score_v01/README.md) | c0072cdbbfc5cf6f340c41b3ac91df38aae184b7b0ca729e3f285cd04a739d81 |
| [缩放归约 v01](cobalt_normal_dilation_criterion_v01/README.md) | 0f94d50786286ed58bad79fb8c52454485d1d8a60d1fb61d077af2f0f09dba40 |
| [齐次表示 v01](director_normal_source_homogeneous_v01.md) | 15cab2241aae0d035bc1af5a99520ff3953872cabffbe27e90baa9c3700a5e4d |
| [第 7 阶校准](cobalt_normal_dilation_family_v01/README.md) | b633e83c855260b9c3f0a02bba94a3f4ed6011f790afb858795ad3b2d45ea4d1 |
| [Bernstein 预算](cobalt_dilation_bernstein_budget_v01/README.md) | d04ba2eb5dd792b2de45a632bab301680a74e5ea23ca6381f816da79fd451512 |
