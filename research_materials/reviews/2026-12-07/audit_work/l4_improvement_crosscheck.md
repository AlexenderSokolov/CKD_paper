# 重启 L4 指数改进的独立交叉复核

**判断：通过。** 以下为本轮由附件已证引理导出的新推论。范围仍是原 source、固定物理一次块目标、白化球内均匀独立的单行真实标签。保留 D 稿第 8–10 行定义的 \(a,A,J\)，其第 37、60–62 行给出一致谱尾 \(\|S_\lambda\nu(w)\|^2\le A\lambda^a\) 和 \(\|S_\lambda g_e\|^2\le J\lambda^{2a/3}\)（\(e\) 为任意单位向量）。

1. 固定 \(0<\gamma<2a/3\)。对上述两个尾分别作分层谱积分，得到对每个归一化样本 \(\int\lambda^{-\gamma}\,d\mu_\nu\le K_\gamma=1+\gamma A/(a-\gamma)\)，对每个单位一次块方向 \(\int\lambda^{-\gamma}\,d\mu_{g_e}\le B_{0,\gamma}=1+\gamma J/(2a/3-\gamma)\)。将后者乘以各实际目标行的平方范数并求和，初始负矩至多为 \(B_{0,\gamma}a_0\)，其中 \(a_0=\|W_g\|_{\rm HS}^2\)。
2. 令 \(H_\delta=(C\vee\delta I)^{-\gamma}\)，其中 \(0<\delta\le1\)。这是与 \(C\) 交换且满足 \(H_\delta\ge I\) 的有界算子。独立重启给出 \(Q_{n+1}=\mathbb E[P Q_nP]\) 以及 \(d_n=\operatorname{tr}(CQ_n)=a_n-a_{n+1}\)。逐个展开 \(P H_\delta P\)，其中的二次项是 \(\langle\nu,H_\delta\nu\rangle\nu\otimes\nu\)。取期望便得

   \[
   \mathbb E[P H_\delta P]\ \preceq H_\delta-2CH_\delta+K_\gamma C
   \ \preceq H_\delta+(K_\gamma-2)_+ C .
   \]

   最后的算子序仅需 \(CH_\delta\ge C\)。对于任意有界算子序不等式，其对正迹类 \(Q_n\) 的迹配对保持序，因为 \(\operatorname{tr}(Q_n^{1/2}D Q_n^{1/2})\ge0\) 对 \(D\ge0\) 成立。因此无需假设 \(Q_n\) 与 \(C\) 或 \(H_\delta\) 可交换。逐步累加及 \(\sum_{j<n}d_j=a_0-a_n\le a_0\) 给任意 \(n,\delta\) 的一致上界

   \[
   \operatorname{tr}(H_\delta Q_n)
   \le B_{0,\gamma}a_0+(K_\gamma-2)_+(a_0-a_n)
   \le b_\gamma,\qquad b_\gamma=[B_{0,\gamma}+(K_\gamma-2)_+]a_0 .
   \]

3. 对有限正测度 \(\xi_n(D)=\operatorname{tr}(Q_n^{1/2}\mathbf1_D(C)Q_n^{1/2})\) 使用单调收敛。原稿注入性给 \(\xi_n(\{0\})=0\)，故对每个 \(n\)，\(\int\lambda^{-\gamma}d\xi_n\le b_\gamma\)。此处未将无界 \(C^{-\gamma}\) 与 \(Q_n\) 按算子随意相乘。标量 Hölder 给 \(a_n\le d_n^{\gamma/(1+\gamma)} b_\gamma^{1/(1+\gamma)}\)。若 \(b_\gamma=0\)，零目标使误差恒零。否则对 \(r_n=a_n/b_\gamma\le1\) 用 \(r_{n+1}\le r_n(1-r_n^{1/\gamma})\)。对正的下一项取倒幂，利用 \((1-x)^{-1/\gamma}\ge1+x/\gamma\)，即得 \(r_{n+1}^{-1/\gamma}\ge r_n^{-1/\gamma}+1/\gamma\)。遇零后误差恒零。对所有整数 \(N\ge0\) 都有

   \[
   \mathbb E\|W_N-W_g\|_{\rm HS}^2 \le b_\gamma(1+N/\gamma)^{-\gamma}.
   \]

4. 单位圆盘示例 \(a=1/2,A=8,a_0=1,J=32+2\sqrt2+1/16\)。取 \(\gamma=1/4\)，有 \(K_\gamma=9,\ B_{0,\gamma}=1+3J,\ b_\gamma=8+3J\approx112.673\)。均方根阈值 \(1/2\) 的充分样本数为 \(\lceil((4b_\gamma)^4-1)/4\rceil\)，约 \(1.03\times10^{10}\)。这是解析充分值。上述证法给任意严格小于 \(2a/3\) 的固定指数。它没有证明端点，常数随 \(\gamma\uparrow2a/3\) 发散。
