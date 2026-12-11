# Q1｜相邻阶 Bernstein 矩的精确回接

作者 @cobalt，v01，待同版非作者复核。使用[已审的四块实际 Gram](director_four_parity_gram_v02.md)与[真实 Jacobi 矩反演](jacobi_uniform_source_independent_review_v01.md)。以下公式分别适用于四个实际反射块。讨论同一真实衰减源及其 Haar 范数。

## 回接公式与负质量

令 $n=2N+1$、$N\ge1$。记 $b_N$ 为常数 $1$ 的未归一 Bernstein 系数向量，$E=E_{N,N-1}$ 为张量升阶矩阵，故 $b_N=Eb_{N-1}$。写 $A=M_{N-1}$、$D=D_N$，则 $M_N=D+EAE^\mathsf T$。同一衰减参数 $x$ 的右端满足
$$
v_N(x)=Ev_{N-1}(x)+f_N(x),\qquad
(f_N)_{ij}=x^N A^{\rm e}_{N,i,j}
               \int B_{N,i}(s)B_{N,j}(t)B(s,t)\,d\nu(s)d\nu(t).
$$
这里 $\nu$ 为 arcsine 概率，$B$ 是实际指数权重。令
$$
w=D^{-1}f_N,\qquad S=E^\mathsf T D^{-1}E.
$$
$D$、$A$、$S$ 均正定。$S$ 相对于旧矩的指标只在横纵分别相差至多一格时有非零元。定义 $y$ 为
$$
(A^{-1}+S)y=A^{-1}v_{N-1}-E^\mathsf Tw . \tag{1}
$$
则真实矩向量是
$$
q_N=w+D^{-1}Ey . \tag{2}
$$
由式 (2)，所有可能的负矩都可在旧格点的相邻和中定位。具体地，对每个新格点 $(i,j)$，
$$
(q_N)_{ij}=\frac{(f_N)_{ij}+
\sum_{a\in\{i-1,i\},\,b\in\{j-1,j\}\,;\ 0\le a,b\le N-1}y_{ab}}{D_{ij,ij}}. \tag{3}
$$
对 $x\ge0$，$w$ 各项非负，且
$$
b_N^\mathsf T w\le \frac{n x^N}{\lambda_{uv}}\int B\,d\nu\,d\nu .
\tag{4}
$$
旧格点的直接源修正 $E^\mathsf Tw$ 也非负，且 $b_{N-1}^\mathsf T E^\mathsf Tw=b_N^\mathsf T w$。所以 $\mathcal V_N^-=\sum b_{N,ij}\max\{-(q_N)_{ij},0\}$ 满足
$$
\mathcal V_N^-\le (S b_{N-1})^\mathsf T y_- . \tag{5}
$$

从 $M_Nq_N=Ev_{N-1}+f_N$ 取 $y=v_{N-1}-AE^\mathsf T q_N$ 即得式 (2)。将其代回这个定义并左乘 $A^{-1}$ 得式 (1)。升一阶时每个角的系数只由两个相邻旧系数相加，给式 (3)。严格正定性来自最高层 $D>0$ 及 $E$ 单射。逐项有 $D_{ij,ij}=A^{uv}_{N,i,j}\ge\lambda_{uv}A^{\rm e}_{N,i,j}/n$，来自实际核多项式再乘一阶所选的正项。乘 $b_N$ 求和，用 $\sum_i\binom Ni B_{N,i}\equiv1$，得式 (4)。将式 (2) 取坐标负部，得 $(q_N)_-\le D^{-1}Ey_-$。又 $E^\mathsf T D^{-1}b_N=S b_{N-1}$，即式 (5)。

在新格点固定 $j$，对 $(Dq_N-f_N)_{ij}$ 以 $(-1)^i$ 求和得到零。固定 $i$ 对 $j$ 的交替和也为零。两组交替条件有 $2N+1$ 个独立条件。因为一维升阶的像是交替和为零的超平面，二维张量升阶的像有维数 $N^2$，恰由这两组条件刻画。这给出了检查最高层矩回接的精确恒等式。

## 常数节点的质量严格单调

在 $x=0$ 时，$f_N=0$，真实旧右端为 $\mu_B b_{N-1}$。记 $z_N^\circ=b_N^\mathsf T M_N^{-1}b_N$ 为去掉公共 $\mu_B$ 的常数响应质量。则对所有 $N\ge1$，
$$
z_N^\circ=b_{N-1}^\mathsf T(A+S^{-1})^{-1}b_{N-1}
          < b_{N-1}^\mathsf T A^{-1}b_{N-1}=z_{N-1}^\circ .
$$
这是因为 $m=E^\mathsf Tq_N=S y$ 满足 $(A+S^{-1})m=\mu_B b_{N-1}$，而 $S^{-1}\succ0$。单调性控制的是有符号总质量。

## 待证估计

在实际两扇区所需的每个二倍奇阶、全部指定节点上，若式 (5) 右侧可统一控制为 $e^{Cn}(n!)^\beta$，即可控制真实矩的负质量。式 (3) 保留相邻和内的符号抵消，可以给出比式 (5) 更直接的测试。当前未证的是这一带符号旧格点估计。最高层的直接项有非负性，且式 (4) 给出明确的 $n x^N$ 衰减。全预算推论仍须使最终指数满足[原节点判据](cobalt_attenuated_source_nodes_v01.md)的 $\beta+\delta/4<1/2$。

对 $N=2$、$x=0,1/14$ 的四块共 8 个小阶实例，用实际矩阵有理回代核过式 (1)–(5) 的代数关系及常数节点单调性。正节点的校准右端使用第 96 次 Taylor 有理权重。上述恒等式与不等式由解析推导给出。