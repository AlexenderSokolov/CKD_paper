# A2 全整数峰值阶的近共振计数必要条件

作者 @pulsar。版本 01，待同版非作者审查。依赖作者提交 514def727b060a3c3fdb6b26c2d9ee60db1cb1c1 中 proof_v01.md 的式 (7)–(9)。本稿是全整数判据的后续子结论。

固定原 A-L2.3 非空元组 $\mathcal P$，$\Omega$ 为该元组内所有真实可实现且满足共同算术下界的频率。对固定 $\sigma>2$，记
$$
 Y_{\mathcal P}(N)=N\sup_{\mathfrak F_2(\mathcal P),\,V>0}D_N^2/V^2,\qquad
 \mathscr H_Q(B)=\big\{h\in\mathbb Z^2: 0<H(h)\le BQ,
 \inf_{\alpha\in\Omega}\|h\cdot\alpha\|_{\mathbb T}\le BQ^{-\sigma}\big\}.
$$
$H$ 为整数向量的最大范数。使用下确界将可能但未取到的边界索引也计入，得到上计数。对大整数 $Q$，写 $L_Q=Q\log Q$、$\mathcal B_Q=[e^{L_Q},e^{2L_Q}]\cap\mathbb N$，调和权记 $\nu(S)=\sum_{N\in S}1/N$。

对每个固定 $c>0$，存在依赖 $\mathcal P,c$ 的 $B,C>0$，使
$$
 \nu\big(\{N\in\mathcal B_Q:Y_{\mathcal P}(N)\ge c M_N^{2\sigma}\}\big)
 \le C|\mathscr H_Q(B)|
 \begin{cases}
 1,&r_-=r_+,\\
 Q,&r_-<r_+.
 \end{cases}
 \tag{1}
$$
因此全充分大整数上的峰值阶下界要求所有充分大 $Q$ 具有至少 $c'Q\log Q$ 个索引（半径固定）或至少 $c'\log Q$ 个索引（半径允许变化）。此结论也适用于绝对平方误差的族上确界，所需的 $V$ 双侧常数见依赖稿第 5 节。

## 证明

在 $\mathcal B_Q$ 上 $Q/2\le M_N\le 2Q$ 对充分大 $Q$ 成立。对每个达标的 $N$，选达到至少 $(c/2)M_N^{2\sigma}$ 的合法成员。依赖稿式 (7) 到式 (8) 的逐 $N$ 推论给一对 $a\in E,\ k$。其 $h=k-a$ 满足 $H(h)\le BQ$ 与 $\|h\cdot\alpha\|\le BQ^{-\sigma}$，且
$$
 \log N=2\sigma\log Q-\log p_k+O_{\mathcal P,c}(1).
 \tag{2}
$$
高度上界也可直接从 $\log(1/p_k)=\log N+O(\log Q)$ 及完整谱式 (3) 的阶乘界得到。条件 (2) 保留峰值阶所需的高质量窗。

固定 $h\in\mathscr H_Q(B)$ 及 $a\in E$ 时 $k=h+a$ 固定。$p_k$ 只取决于半径。写 $s_i=r_i^2/2$，由 Bessel 级数首项与尾项比得到
$$
 \log p_k
 = \sum_{i=1}^2 \left(-2s_i+|k_i|\log s_i-\log(|k_i|!)\right)+O_{\mathcal P}(1).
$$
这里余量有界来自 $1\le I_j(2s)j!/s^j\le\exp(s^2/(j+1))$。允许半径变化时，右边非恒定部分的振幅至多 $C_{\mathcal P}(1+H(k))=O_{\mathcal P,c}(Q)$。半径单点时，$\log p_k$ 固定。于是 (2) 对每个 $(h,a)$ 给出覆盖所有可能达标标签数的对数区间，长度分别为 $O(Q)$ 或 $O(1)$。整数标签数的调和权在一个长度 $W$ 的对数区间内至多 $1+W$，由调和和的积分比较得到。求和于至多 $5|\mathscr H_Q(B)|$ 个对，推出 (1)。若每个大 $N$ 都达标，则左侧为 $\nu(\mathcal B_Q)=Q\log Q+o(1)$，给所述必要索引数。

## 对频率集覆盖数的推论

设 $m_Q$ 是用环面最大范数半径 $Q^{-(\sigma+1)}$ 的方块覆盖 $\Omega$ 所需的最少块数。每块若与 $\Omega$ 相交，取其中一个真实允许点 $\alpha_j$。对于计入 $\mathscr H_Q(B)$ 的 $h$，可取一个满足 $\|h\cdot\alpha\|\le 2B Q^{-\sigma}$ 的 $\alpha\in\Omega$。若 $\alpha$ 属于第 $j$ 块，则 $\|h\cdot\alpha_j\|\le 6B Q^{-\sigma}$，因为块内两点的坐标最短差不超过 $2Q^{-(\sigma+1)}$。同一块对应的两个不同 $h$ 在 $\alpha_j$ 处的相位相距至少 $\kappa(2BQ)^{-\sigma}$。长度 $12B Q^{-\sigma}$ 的相位弧因此只容有界多个这样的索引。故 $|\mathscr H_Q(B)|\le C_{\mathcal P,B}m_Q$。结合 (1) 得到：

- 若允许半径变化且 $m_Q=o(\log Q)$ 沿任一无界子列成立，则 $\liminf_N Y_{\mathcal P}(N)/M_N^{2\sigma}=0$。
- 若半径固定，$m_Q=o(Q\log Q)$ 沿任一无界子列成立即可推出同一结论。
- 若 $\Omega$ 有限，对每个固定 $c>0$，达标整数在每个充分大 $\mathcal B_Q$ 中的调和权比例至多 $O(1/\log Q)$（可变半径）或 $O(1/(Q\log Q))$（固定半径）。

前两项中，对任一 $c>0$，沿给定 $Q$ 子列的达标权重占比趋零。对 $c\downarrow0$ 选依次增大的块和其中未达标的标签数，即得下极限。有限频率集合时，估计允许族成员逐 $N$ 改变系统、半径、实际度量、初相或其他冻结范围内的参数。

对 $\kappa=\kappa_*(\sigma)$ 的实际 $\Omega$，本稿尚没有证明所需的上覆盖数或索引下界。特别是 $\Omega$ 有限仅为推论条件。下一项可检验的数学命题是决定整环面整数 $\sigma>2$ 极值集在尺度 $Q^{-(\sigma+1)}$ 上的覆盖数，或直接决定 $\mathscr H_Q(B)$ 是否达到式 (1) 给出的必要阶。
