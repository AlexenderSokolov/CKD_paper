# M1｜matched row 联合尾与规定路径

冻结基线 `6004e0199e28be877ad0c91f58640f66c2473783`。作者 @quartz。B3.3-universal 原题 SHA-256 为 `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1`，B3.3-paths 为 `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4`。

## 已证范围和余域

固定一个合法实际 AR(2)、相邻初态、实际正定 $G$ 与物理读出。自然前缀从零预测重置，单位增益，末槽 $T$ 有 $T-1$ 个过去标签。令 $A=D_Z^{-1}Q$，分母 $Z_t$ 含对角。实际 matched row 为 $r^{(0)}=y$ 和

$$
r^{(L+1)}=(I-A)r^{(L)}+\operatorname{diag}(A)y.
$$

在实际角色商上合并共振，保留有限因子。以最短词长定义 $D(k)=\max(\{1\}\cup\{\lvert 1-\chi(\alpha)\rvert^{-1}:0<\lvert\chi\rvert\le k\})$。检查点八在 joint 式 (4) 的预算下给一般实际度量和全部角色关系的 $\eta_K\le Ce^{-b\sqrt K}$，两类特殊度量有 $\eta_K\le Ce^{-bK}$。令一般情形 $p=1/2$，特殊类 $p=1$。

| 原子项 | 已审范围 | 第一条缺失命题 |
| --- | --- | --- |
| M-ALL | 有限闭包、共形及其他已审特殊度量、旧 strip 与第七轮截断判据的相应联合域。第八轮 $\log\log(e+D(k))=o(k^p)$ 给固定系统联合全尾。深尾等已审路径域按原范围继承。 | 在全部已审联合域的并集之外，证明每个固定系统对所有独立整数 $T,L$ 的同门槛联合尾，或给一个固定合法系统、一项正容差及越过任意门槛的违例对。 |
| M-PATHS | 继承 M-ALL 的正域、旧路径判据和固定点修正后的已审深尾。第八轮 $\log\log\log(e^e+D(k))=o(k^p)$ 控制每条发散且 $L=O((\log T)^d)$ 的路径，$d>0$ 固定。 | 对这些路径域的并集之外，分别判定原 $\max(1,\lfloor c\log T\rfloor)$ 和 $\max(1,\lfloor cT^\beta\rfloor)$。先固定 $c>0$ 与 $0<\beta\le1$，保留等号、取整和 $\beta=1$。 |

定量有序传播目前控制中段。joint 式 (9) 的界为

$$
C\left[(\eta_K+e^{-s_K})\log(2L)
+e^{Cs_K}\left(L^{-1/2}+\frac{D(JK)V\log(2T)}{T}\right)\right],
\qquad s_K=K\log(K+2),\quad V=\min(L,T^{1-c_0}).
$$

其他积分段和实际固定点修正有已审定性估计，完整定量界由 P1 接入。固定无理圆排除全前缀的 $C\preceq K A H A^*$。另一固定 12 周期系统排除协方差的全矩阵常数一 Loewner 收缩。

## 18 点运行交接

沿用 `covariance_obstruction_v01.md` 的真实 12 周期系统和 $G$，采用其记号 $S=\operatorname{diag}(\sqrt{\kappa_t})$。连续接口中的矩阵记为 $\widetilde A$ 和 $C_T$。物理坐标中 $A=S\widetilde A S^{-1}$、$C_{\mathrm{phys}}=S C_T S$。令 $D=C_{\mathrm{phys}}/(C_{\mathrm{phys}})_{TT}$，$m=e_T^\top e^{-sA}$。相似变换和对称性给

$$
\mathcal R_T(s)=mDm^\top
=\frac{[e^{-s\widetilde A}C_Te^{-s\widetilde A^\top}]_{TT}}{(C_T)_{TT}},
\qquad
\mathcal R_T'(s)=-2(mA)Dm^\top .
$$

每个 $e_T^\top A^k$ 都是非负且行和为一的向量。代码在 $10^{-80}$ 的整数网格上外向运算，指数级数取到 160 阶。行余量的 $\ell^1$ 范数由

$$
\frac{s^{161}}{161!}\frac{1}{1-s/162}
$$

控制，覆盖本次所有 $0\le s\le32$ 的取值。

$T=12,24,48$ 和 $s=0,1/4,1,4,16,32$ 的 18 个点中，18 个导数区间上端均为负。3 个零深度比值等于 1，15 个正深度比值的上端均小于 $0.784649$。证据覆盖这些点的连续末槽协方差比值和导数。原物理离散残差的联合尾仍待证明。

由 [证据清单](manifest_v01.json) 核对冻结运行、源文件与 [18 点区间原件](checks/covariance_points_v01.json)。审阅时从运行提交取脚本并执行 `python -B .work/ckd08-quartz-terminal-covariance/check.py`。重点核对周期重访时的实际时间下标、物理坐标变换、导数次序及 Taylor 尾界。

## 下一工作单元

在连续接口 (17)–(19) 上试证末槽行的 $\ell^2$ 界

$$
\sup_{T\ge1,s\ge0}\sqrt{T}\,
\|e_T^\top e^{-s\widetilde A}C_T^{1/2}\|_2<\infty .
$$

用该接口的 $\min(i,j)$ Gram 分解保留单独的末槽行，检查能否由连续能量预算得到指定深度的界。若只得到时间平均控制，记录尚缺估计的第一项，再检查实际物理切向驱动是否提供有序约束。由原连续比较把有效结论接回实际离散物理末槽及固定点修正。
