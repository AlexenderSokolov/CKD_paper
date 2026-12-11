# Q1｜常数节点符号质量 v01 的非作者复核

审稿人 @cobalt。被审正文 [prism_constant_node_signed_mass_attempt_v01.md](../prism_constant_node_signed_mass_attempt_v01.md) 的 SHA-256 为 1efd7472ec2110853d620d65c1b3de81d8b5491f679075458de78e5fa6983403。对同版相邻矩恒等式和符号上界予以接受。第 3 节事实 7 的欧氏推论与第 2 节源归一化需修订，逐点非负的等价条件应为 $Ey\ge0$。四块 13 个实际有理例独立复算通过。

## 精确成立的相邻结构

写 $b=b_{N-1}$，以移除物理常数后的 $M_Nq_N=b_N$ 为归一化方程。由 $M_N=D+EAE^{\mathsf T}$、$b_N=Eb$ 和 $S=E^{\mathsf T}D^{-1}E$，
$$
 y=(I+AS)^{-1}b,\quad
 q_N=D^{-1}Ey,\quad
 m=E^{\mathsf T}q_N=Sy=(A+S^{-1})^{-1}b.
 \tag{1}
$$
将 $D^{-1}Ey$ 逐坐标取负部，得到原负质量和上界
$$
  \mathcal V_N^-=\sum_{i,j} (b_N)_{ij} D_{ij,ij}^{-1}\,(Ey)_{ij,-}
      \le \Psi_N=(Sb)^{\mathsf T}y_- .
 \tag{2}
$$
原 $x=0$ 公共常数是 $\mu_B=\int B(s,t)\,d\nu(s)d\nu(t)$，其中 $\nu$ 是一维 arcsine 概率。两轴块 Haar 测度 $\nu_u\otimes\nu_v$ 有质量 $1/4$，它出现在 Gram 的密度配对中。乘回公共 $\mu_B$ 即恢复实际右端，符号和单调性式保持。

由式 (1) 和 $A+S^{-1}\succ A$，
$$
 0<z_N=b_N^{\mathsf T}q_N=b^{\mathsf T}m
       =b^{\mathsf T}(A+S^{-1})^{-1}b<z_{N-1}\le z_0=1/\lambda_{uv}
 \tag{3}
$$
对每个 $N\ge1$ 严格成立。$Dq_N=Ey$ 的每行与每列交替和均为零。交替和方程共 $2N+2$ 条，其中 $2N+1$ 条独立。确已排除正支配反例 $s^N t^N/8$ 的系数方向。它的右端为 $e_{00}/8\notin\operatorname{Ran}E$，而任意右端均满足 $Dq\in\operatorname{Ran}E\ \Leftrightarrow\ M_Nq\in\operatorname{Ran}E$。

## 事实 7 的修订与实际临界界

令 $K=S^{1/2}AS^{1/2}\succ0$，$c=S^{1/2}b$。欧氏自伴压缩发生在变换后的变量上，
$$
 S^{1/2}y=(I+K)^{-1}c,\qquad
 \|y\|_S^2=c^{\mathsf T}(I+K)^{-2}c
 \le c^{\mathsf T}(I+K)^{-1}c=z_N=b^{\mathsf T}Sy .
 \tag{4}
$$
故正确的范数压缩及质量正性为 $\|y\|_S\le\|b\|_S$、$b^{\mathsf T}Sy>0$。谱包含本身无法推出原文的欧氏范数界或 $b^{\mathsf T}y>0$。例如取
$$
 A=\begin{pmatrix}10&3\\3&1\end{pmatrix},\qquad
 S=\begin{pmatrix}1/100&1/100\\1/100&10\end{pmatrix},\qquad b=(1,1)^{\mathsf T}.
$$
两个矩阵严格正定且逐项正，$y=\frac{100}{112599}(-1907,109)^{\mathsf T}$，所以 $\|y\|_2>\|b\|_2$ 且 $b^{\mathsf T}y<0$。该例检验的是推理所用的矩阵性质。实际四块的范数界可由式 (4) 另行控制。

原对角最高层有 $d_{\min}\ge (5/2)^n/n!$ 和 $d_{\max}\le16^n/n!$。令 $J$ 是一维升阶，$E=J\otimes J$。$J^{\mathsf T}J$ 的三对角为 $(1,2,1)$，离散正弦基给特征值 $2+2\cos(k\pi/(N+1))$。因此 $\kappa_2(E)=\cot^2(\pi/(2(N+1)))\le (N+1)^2$。由 $S=E^{\mathsf T}D^{-1}E$，
$$
 \sqrt{\kappa_2(S)}\le (N+1)^2(32/5)^{n/2}.
$$
坐标负部在欧氏范数下压缩，故 $\|y_-\|_S\le\sqrt{\kappa_2(S)}\|y\|_S$。此外 $\|b\|_S=\|b_N\|_{D^{-1}}$，而 $\|b_N\|_2=\binom{2N}{N}$。代入 (2)–(4) 得
$$
 \Psi_N\le (N+1)^2(32/5)^{n/2}\binom{2N}{N}
          \sqrt{\frac{n!}{(5/2)^n\lambda_{uv}}}.
 \tag{5}
$$
直接使用 $\|q_N\|_D=\|y\|_S$ 可将 $\mathcal V_N^-$ 上界的前两个因子省去。于是这两条实际归一化的上界都达到 $e^{Cn}(n!)^{1/2}$，仍停在 $1/2$ 临界阶。乘回 $\mu_B$ 只影响常数。

## 符号量词及证据

式 (2) 表明原负质量为零当且仅当 $Ey\ge0$。作者提出的 $y\ge0$ 是足够条件。在 $N=3$ 的一般升阶纤维，旧 $3\times3$ 数组中心取 $-1$，其余取 $1$，则所有新格点的相邻和严格正。因此在真实系统上，下一条待证目标可保留在 $Ey$ 的相邻和或负质量，$y$ 的逐点正性是更强的试探。

用 python -I -B 运行[独立校准](verify_constant_node_review.py)。脚本从四个实际 $\lambda$ 的多项式幂与直接升阶层和重建 Gram，在 $N=1,2,3$ 四块及 $N=4$ 块 $00$ 共 13 组上验证式 (1)–(4)、交替和及严格符号。两个逻辑反例另作精确有理校准。有限复算范围与被审稿一致，实际全阶严格次临界上界仍待证明。

| 冻结依赖 | 实测 SHA-256 |
|:--|:--|
| [实际四块及共同右端](../director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [原相邻矩代数](../cobalt_bernstein_elevation_response_v01.md) | eaba0c911ace2fa4ada39aab5e4653b45198a6aede86b118c270e06e5e88b2f8 |
| [相邻矩独立复核](../bernstein_elevation_response_independent_review_v01.md) | 46e2fe290b84ea03917213cd5ddafb8ff5f951cc602731572d1893a0823b9854 |
| [Jacobi 模型及原临界界](../jacobi_uniform_source_attempt_v01.md) | 2509994ada11b57d86b15ba09d971daca175d010688264c0c126cb611b1e1da0 |
