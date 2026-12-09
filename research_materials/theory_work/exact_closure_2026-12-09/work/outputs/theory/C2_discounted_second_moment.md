# C2.6　真实二阶投影的折扣累计主项

作者 cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）和 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。推导来源为本轮看板 #265，本文补严迹类预解与有限余量。原题 C2.6 保持开放。依赖 [真实累积两侧界](C2_cumulative_actual_error.md) 及 [物理目标与样本截断逆矩估计](C2_logarithmic_sharpness_bounds.md)。

固定实际白化均匀 \(p=2d\ge2\) 维球及正半径 \(R_0\)，固定真实物理一次读出 \(W_g\)。原随机算法仅用独立单行重启、零初值和单位投影增益。设 \(P_w=I-\nu(w)\nu(w)^*\)，\(Q_0=W_g^*W_g\)，\(Q_{n+1}=\mathcal T(Q_n)=\mathbb E[P_wQ_nP_w]\)，\(a_n=\operatorname{tr}Q_n\)。给每个 \(\delta>0\) 置 \(z=(1+2\delta)^{-1}\)、\(\mathsf C=\mathbb E[\nu\nu^*]\)、\(H_\delta=(\mathsf C+\delta I)^{-1}\)，\(R_\delta=\operatorname{tr}(H_\delta Q_0)\)，\(K_\delta=\sup_w\langle\nu(w),H_\delta\nu(w)\rangle\)。

对每个固定非零读出 \(W_g\)，下式的差为真实二阶投影的正余量，
\[
0\ \le\ z\sum_{n\ge0}z^n a_n-\tfrac12 R_\delta
\ \le\ \tfrac12 z K_\delta a_0,
\quad\text{且}\quad
z\sum_{n\ge0}z^n a_n\ \sim\ \tfrac12 R_\delta\quad(\delta\downarrow0).
\tag{1}
\]
当 \(W_g=0\)，所有量均为零。等价是固定球上 \(\delta\downarrow0\) 的折扣和结论。

## 证明

对有界 \(H\)，\(\mathcal T^\ast(H)=\mathbb E[P_w H P_w]\) 是迹类 \(\mathcal T\) 的配对算子。\(H_\delta\) 有界且与 \(\mathsf C\) 交换，而 \(\mathsf C H_\delta=I-\delta H_\delta\)。逐项展开两个真实投影得
\[
((1+2\delta)I-\mathcal T^\ast)H_\delta
=2I-J_\delta,\qquad
J_\delta=\mathbb E[\langle\nu,H_\delta\nu\rangle\nu\nu^*].
\]
其中 \(I\) 作用在算子上或 Fock 空间上，按式中对象区分。由 \(H_\delta\ge0\) 和 \(K_\delta\) 定义，\(0\preceq J_\delta\preceq K_\delta\mathsf C\)。\(\mathcal T\) 在迹范数下为收缩，因为每个左右投影乘积对迹范数收缩，期望不增范数。故
\[
X_\delta=z\sum_{n\ge0}z^n Q_n
\]
在迹范数中绝对收敛，由 Neumann 级数解 \(((1+2\delta)I-\mathcal T)X_\delta=Q_0\)。它为正，且 \(z<1\) 使对有界算子的迹配对可逐项求和。把这条等式和算子展开配对，得 \(R_\delta=2\operatorname{tr}X_\delta-\operatorname{tr}(J_\delta X_\delta)\)。再用 \(d_n=\operatorname{tr}(\mathsf C Q_n)=a_n-a_{n+1}\ge0\)，
\[
0\le\operatorname{tr}(J_\delta X_\delta)
\le zK_\delta\sum_{n\ge0}z^n d_n
\le z K_\delta a_0 .
\]
过程未交换 \(Q_n\) 与 \(\mathsf C\)，也未用平方一阶均值替代真实二阶量。记 \(m_\delta=\log(1/\delta)/\log\log(1/\delta)\)（\(\delta\) 充分小），同一球截断的均匀样本逆矩为 \(K_\delta=O_{p,R_0}(m_\delta^{p+1})\)，物理一次目标的 Christoffel 变分界给 \(R_\delta\gtrsim_{p,R_0} a_0 m_\delta^{p+2}\)。两个阶数都由各自有限多项式与认证尾得到，截断的整数上、下界只需分别和 \(m_\delta\) 同阶。对多输出真实读出，以各一次方向行分量配对，旋转对称使下界乘总初始能量 \(a_0\)。相对余量至多 \(O_{p,R_0}(1/m_\delta)\)，证毕。

接下来需要控制折扣解除后一个真实谱频带所对应的 \(a_N\)。式 (1) 的余量可以大于相邻尺度 \(R_{\delta/2}-R_\delta\) 的下界，因此直接相减还不能给真实逐整数率。
