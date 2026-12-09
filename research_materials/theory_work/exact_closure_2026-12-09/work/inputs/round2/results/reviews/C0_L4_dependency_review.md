# C0 → C1：L4 依赖核对

- 涉及 `L4-BETA`、`REVIEW-L4-GAMMA`。作者 @cobalt；核对者 Director，未参与该稿推导。
- 对象：[C0 §3](../C_L3_L4/C0_RESTART_THEOREMS.md)，提交 `9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618`，正文 SHA-256 `57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df`；本地共享正文与提交 blob 一致。
- 放行范围：固定真实物理目标、均匀白化球 i.i.d. 单行重启、原 source、完整平方 HS 误差的 (4)–(7)，以及同一单位盘的短步认证上界。C0 全稿仍由非作者按原安排审查。

## 决定性核对

1. 对 $\mathsf C h=0$，$\langle h,\nu(w)\rangle$ 在球内几乎处处为零，由连续性在球内为零，再用开集解析唯一性得到 $h=0$。小球构造的半径比例是 $h/(2R_0)$，因此低谱质量为 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$。实一次块的差分取 $t=\ell\lambda^{a/6}$，其投影项和误差项分别有幂次 $a/2-a/6$、$2a/6$，得到 (4)。谱尾积分分别要求 $\gamma<a$、$\gamma<2a/3$；端点没有纳入。
2. (5) 由独立重启和 $E_{n+1}=E_nP_w$ 得出。$Q_n$ 正迹类，且 $\operatorname{tr}(P_wQ_nP_w)=\operatorname{tr}(Q_nP_w)$。对有界截断，$\mathsf C H_\delta\succeq\mathsf C$，故投影展开的增量在与 $Q_n$ 配对后至多 $(K_\gamma-2)_+ d_n$。望远镜和是 $a_0-a_n$，不需要 $Q_n$ 与 $\mathsf C$ 交换。正谱测度在零点无质量，单调收敛合法。
3. 对同一谱测度用 Hölder 得 $d_n\ge b_\gamma^{-1/\gamma} a_n^{1+1/\gamma}$。正误差步骤的归一化递推给 $r_{n+1}^{-1/\gamma}\ge r_n^{-1/\gamma}+1/\gamma$；误差为零即保持零。任意已认证的 $a_m\le U_m$ 都可作该递推的起点。取 $\gamma=\beta$ 给 $K_\beta<5/4$ 且 $b_\beta=b_*$。
4. [精确矩核验日志](../checks/check_restart_moments_exact.log)使用同一 $B=(0,-1)$、$G=I_2$、单位盘和完整平方 HS 指标，给 $a_2\le 0.71356243$，可作 $U_2$。它没有认证任何渐近速度或实际达标样本量。

**处理：** C1 可以用上述前提开始有限包络及整数证书。C1 的新推导和证书仍按其实际版本独立复核。
