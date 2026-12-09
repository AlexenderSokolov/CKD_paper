# C2.6 两相邻径向谱权的 Jensen 下界

**局部 PASS，原 C2.6 保持 PARTIAL。** 对每个固定偶数维 $p=2d\ge2$、本题固定正半径 $R_0$ 和非零实际物理一次读出，真均方在所有充分大整数 $N$ 上均满足 $a_N/a_0\ge cM_N^{p-1}\log M_N/N$，$M_N=\log N/\log\log N$。在无界子序列 $\widetilde N_j=\lceil2\log j/\lambda_j\rceil$，均值误差平方 $J_N$ 恰为该量级。真实二阶误差在该子序列有相同下界，其可能匹配的上界仍取决于方差。

原题 SHA-256 `b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2`，作者 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，与作者独立。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，冻结注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [C2_sharpness.md](../theory/C2_sharpness.md)，SHA-256 `ba6e0376150e07f877a06605045bfee6b60b4a7366620930159955b4e193f184`
- [C2_pointwise_radial_envelope.md](../theory/C2_pointwise_radial_envelope.md)，SHA-256 `ce1cb428ac0da83130b69a04778eecec57315cea644b61c5dcf02534bfb24d60`
- [C2_radial_gap_Jensen_lower.md](../theory/C2_radial_gap_Jensen_lower.md)，SHA-256 `a635100df02b032276e9ac2166aad423f0a42378e6bc50d26b5e582606d83d6d`

## 物理归约及 Jensen 的方向

实际读出为 $BG^{-1/2}\pi_1$。在固定均匀白化球、独立单行重启、零初始化和单位增益下，将 $W_g^*W_g$ 分解为物理一次行的秩一和。二阶转移与旋转共轭交换，且迹与转移线性，所以 $a_N/a_0$ 是单位一次方向 $g$ 的同一个二阶误差。写 $X_N=P_{w_N}\cdots P_{w_1}g$，独立性给 $\mathbb E X_N=(I-\mathsf C)^N g$。平方均值 $J_N=\|\mathbb E X_N\|^2$，并且
$$
a_N/a_0-J_N=\mathbb E\|X_N-\mathbb E X_N\|^2\ge0 .
$$
因此均值下界可以转移到实际平方均方，谷点的均值上界仍只约束 $J_N$。全段使用冻结径向谱稿通过的约化块、真实物理谱权 $w_j$ 和相邻特征值比。该块无核，$J_N=\sum_i(1-\lambda_i)^{2N}w_i$ 覆盖整个单位目标。

## 全整数下界

取 $\lambda_j\ge N^{-1}>\lambda_{j+1}$，$u=N\lambda_j\ge1$。$-\log\lambda_j=2j\log j+O(j)$ 给 $j\asymp M_N$。对足够大的 $j$，$\lambda_j,\lambda_{j+1}\le1/2$，由 $-\log(1-s)=\int_0^s(1-t)^{-1}dt\le2s$ 得第 $j$ 项核至少 $e^{-4u}$、下一项至少 $e^{-4}$。乘真目标权 $w_j\asymp\lambda_j j^{p+1}$、$w_{j+1}\asymp\lambda_{j+1}(j+1)^{p+1}$，用 $\lambda_{j+1}/\lambda_j\asymp j^{-2}$，得到
$$
NJ_N\ge c_1 j^{p+1}(ue^{-4u}+u/j^2).
$$
若 $u\ge(\log j)/2$，第二项已至少 $(\log j)/(2j^2)$。若 $1\le u<(\log j)/2$，$u e^{-4u}$ 在该区间递减，故至少是右端点值 $(\log j)/(2j^2)$。所有足够大的 $N$ 都落入其中一档，得到 $j^{p-1}\log j/N$ 的下界，并且 $\log j\asymp\log M_N$。

## Jensen 谷点的匹配

选 $\widetilde N_j=\lceil2\log j/\lambda_j\rceil$，则 $2\log j\le \widetilde N_j\lambda_j<2\log j+\lambda_j$，$\widetilde N_j\lambda_{j+1}\asymp(\log j)/j^2$。这两个量分别在阈值 1 的两边，而且 $j\asymp M_{\widetilde N_j}$。对 $k>j$，后谱段权尾由最终小于 $1/2$ 的带权比率给 $O(\lambda_{j+1}(j+1)^{p+1})$，乘 $\widetilde N_j$ 得 $O(j^{p-1}\log j)$。对 $k\le j$，用 $(1-\lambda_k)^{2N}\le e^{-2N\lambda_k}$ 及 $x e^{-2x}$ 在 $x\ge1$ 下降。每项乘 $N$ 后至多 $C(k+1)^{p+1}(2\log j)j^{-4}$。加总给 $O(j^{p-2}\log j)$，严格低于后谱段上界的阶。与全整数下界合用，得到所报 Jensen 谷点量级。

## 原合同首个缺口

尚需在这一类谷点上给真实方差 $a_N/a_0-J_N$ 或等价的真实二阶谱注入估计，才能认证真实均方是否也达到该下尺度。现有真实上包络与新的全整数下界仍相差量级 $M_N^2/\log M_N$，完整 C2.6 保留开放。
