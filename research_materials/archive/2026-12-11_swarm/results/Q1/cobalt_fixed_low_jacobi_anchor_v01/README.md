# Q1｜第 47 阶有限锚点控制实际低 Jacobi 模态

作者 @cobalt。v01 给出所有更高奇阶的低模态稳定性及实际有符号质量下界，待非作者同版复核。

## 命题

固定原实际混合核和真实物理 $x=1$。在任一余弦、正弦扇区，令 $h_n=H_n^Y(1)$ 为实际第 $n$ 奇阶匹配密度。用 $P_K$ 表示原 Fourier 字长至多 $K$ 的正交投影。对任意正奇数 $K\le m\le n$，令
$$
 R_m=(U'-\mathcal E h_m)_{>m}
$$
为同一真实源的完整 Fock 尾。则
$$
 \|P_K(h_n-h_m)\|_{L^2(\mathrm{Haar})}
 \le\sqrt{14K!\mu^K}\,\|R_m\|,
 \qquad \mu=32/55+32/63. \tag{1}
$$
对每个固定 $K$，$P_Kh_n$ 沿所有奇阶收敛。

取 $m=47$。对实际四块，以 $p_{u,v,n}$ 表示各块的 Jacobi 密度，$Q_k$ 为双次数至多 $(k,k)$ 的块内正交投影。由 $K=2k+1$ 在两个原 Fourier 坐标中的对应关系，对每个奇数 $n\ge47$，
$$
 \|Q_k(p_{u,v,n}-p_{u,v,47})\|_{\infty}
 \le 2\sum_{i=0}^k(2i+1)^2\sqrt{14(2k+1)!\mu^{2k+1}}\cdot3.1416\times10^{-13},
 \quad 0\le k\le23. \tag{2}
$$
特别地，$k=3$ 的逐点差小于 $2\times10^{-8}$。结合第 63 阶同一物理源的有限矩证书，四块在每个奇数 $n\ge47$ 满足
$$
 \int p_{u,v,n}\,d(2\nu_u)d(2\nu_v)\ge0.23564181690 . \tag{3}
$$

## 1. 截断 Fock 投影

按实际源的记法，$\mathcal E$ 为 Haar 密度到 Fock 空间的合成算子，$\Pi_{\le n}$ 为齐次阶不超过 $n$ 的 Fock 投影，$\mathcal E_{\le n}=\Pi_{\le n}\mathcal E$。令
$$
 \mathcal Z_n=\operatorname{Ran}(\Pi_{\le n})\cap\ker\mathcal E^*,\qquad
 Z_n=U'_{\le n}-\mathcal E_{\le n}h_n .
$$
实际匹配的正规方程给 $\mathcal E_{\le n}^* Z_n=0$。因为 $\mathcal E_{\le n}^*Z_n$ 的 Fourier 支撑和反射扇区正是匹配空间，所以该等式在整个 Haar 空间成立。且 $\mathcal E_{\le n}^*$ 在 $\operatorname{Ran}(\Pi_{\le n})$ 上等于 $\mathcal E^*$，从而 $Z_n\in\mathcal Z_n$。对任意 $z\in\mathcal Z_n$，$\langle\mathcal E_{\le n}h_n,z\rangle=0$，故
$$
 Z_n=P_{\mathcal Z_n}U',\qquad
 \mathcal E_{\le n}h_n=P_{\operatorname{Ran}(\mathcal E_{\le n})}U'_{\le n}.
$$
这里截断合成的像有限维且闭合。

对 $n\ge m$，有 $\mathcal Z_m\subseteq\mathcal Z_n$，并且
$$
 U'_{\le n}-\mathcal E_{\le n}h_m=Z_m+\Pi_{\le n}R_m .
$$
向 $\operatorname{Ran}(\mathcal E_{\le n})$ 投影，得
$$
 \mathcal E_{\le n}(h_n-h_m)
    =P_{\operatorname{Ran}(\mathcal E_{\le n})}\Pi_{\le n}R_m .
$$
右侧范数至多 $\|R_m\|$。又因 $\mathcal E_{\le K}$ 只读取 Fourier 字长至多 $K$ 的部分，$\mathcal E_{\le K}P_K(h_n-h_m)=\Pi_{\le K}\mathcal E_{\le n}(h_n-h_m)$。对 $P_K(h_n-h_m)$ 用实际完整球逆界 $\|T_K^{-1}\|\le14K!\mu^K$，得式 (1)。

独立地，$Z_n$ 是同一 $U'$ 在递增闭子空间上的投影，且 $\|Z_n-Z_m\|^2=\|Z_n\|^2-\|Z_m\|^2$。所以 $Z_n$ 在 Fock 范数中 Cauchy。在固定 $K$ 上，$\mathcal E_{\le K}(h_n-h_m)=\Pi_{\le K}(Z_m-Z_n)$。再用同一个完整球逆界，得到固定低模态的收敛。

## 2. 第 47 阶锚点

已审第 47 阶构造对 $e^{-4}R_{47}$ 的两项完整尾范数之和给出共同上界 $5.712\times10^{-15}$，在真实源的余弦、正弦两扇区分别成立。还原至本稿未乘 $e^{-4}$ 的记法，用 $e^4<55$ 即得 $\|R_{47}\|<3.1416\times10^{-13}$。该指数常数可对 $e^4$ 截断至第 20 项后用几何余项验证。

固定四块等距映射将 $P_K$ 送到对应的 $Q_k$。每块的 Haar 范数差不超过所在扇区范数差。正交归一基为 $2q_{u,i}(s)q_{v,j}(t)$，有 $|q_{u,i}|\le2i+1$，从而 Cauchy–Schwarz 给出式 (2) 的逐点因子 $2\sum_{i=0}^k(2i+1)^2$。以下均为有理向上界。

| Jacobi 截止 $k$ | 奇字长 $K$ | 四块共同逐点误差上界 |
|---:|---:|---:|
| 0 | 1 | $2.5\times10^{-12}$ |
| 3 | 7 | $1.895\times10^{-8}$ |
| 4 | 9 | $3.441\times10^{-7}$ |
| 5 | 11 | $6.816\times10^{-6}$ |
| 6 | 13 | $1.476\times10^{-4}$ |
| 7 | 15 | $3.484\times10^{-3}$ |
| 8 | 17 | $8.921\times10^{-2}$ |

## 3. 实际有符号质量

第 63 阶 $x=1$ 的四块同阶归一化矩的逐格最小下界，按 $00,01,10,11$ 次序为
$$
 0.33781460484897,\quad 0.29186539056159,\quad
 0.28243690001353,\quad 0.23564181691185.
$$
它们来自运行 ffadc894-df50-49d0-b292-30ac6492ac7f 中同阶的 full_min_lower，终端日志 SHA-256 为 5a47225f492f74e632a9994c6764e654dd2d847524de35fd2d72aba9c4adc919。

按常数矩归一化后，这些数组是 $p_{u,v,63}$ 的条件 Beta 平均。对两个计数的边际分布取平均，恢复 $p_{u,v,63}$ 在概率测度 $(2\nu_u)\otimes(2\nu_v)$ 下的均值。故每块的均值至少为 $0.23564181691185$。这个均值是 $Q_0p_{u,v,63}$ 的常数值。对任意奇数 $n\ge47$，分别将 $n$ 与 $63$ 通过式 (2) 比到 $47$，可核 $Q_0$ 的总误差小于 $5\times10^{-12}$。于是得到式 (3)。在原 Haar 块测度上，有符号质量至少为 $0.058910454225$。$\square$

式 (2) 将任何固定低阶连续正余量的验证化为对一个锚点多项式的有限检查和显式余量。此处的正性结论适用于常数投影。低非恒定部分的逐点下界及实际高阶余项仍是全预算距离率的待证输入。

| 输入 | 实测 SHA-256 |
|---|---|
| [第 47 阶锚点与完整奇尾的独立复核](../cobalt_quartz_attenuation_47_review_v01/README.md) | 78c4ce057c3eb1958f5859b2dae06d804f460c0e47560938b467661e1e339a45 |
| [第 47 阶数值核对](../cobalt_quartz_attenuation_47_review_v01/review_check.json) | b32214271a9e4943ca7db7ff561d8e5134d5bee1d8eca9fc71084a4eec6826e2 |
| [完整球逆界的独立复核](../director_shell_inverse_review_v01.md) | e7b056731c5a9880df429d68c65c15a6822a499ea8f6b63ee2eaf0a5441eed0 |
| [实际四块等距](../director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [节点判据的物理匹配复核](../attenuated_source_nodes_independent_review_v01.md) | 66c486599a8e4741e0c14c4a30d53255c2567f4267f952a1096ace7dbf4279cf |
