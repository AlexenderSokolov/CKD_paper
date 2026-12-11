# Q1：Bernstein 降阶矩构造与条件距离率

作者：本委派席独立推导。版本 v01，2026-12-11。本文是新增构造稿，尚未经过另一席同版审阅。

## 结论与固定对象

固定原立方双频系统、实际混合核、Haar 概率、物理权重与原读出。保留四个反射块 $(u,v)\in\{0,1\}^2$；始终取真实源参数 $x=1$。写
$$
 B_{k,i}(s)=s^{k-i}(1-s)^i,\qquad
 b_{N,ij}=\binom Ni\binom Nj,\qquad
 \nu_{uv}=\nu_u\otimes\nu_v,
$$
其中 $\nu_u$ 为原未归一 Jacobi 权重，每个边际质量为 $1/2$。

令 $p_N^{uv}$ 为该块真实有限逆解，$q_N^{uv}$ 为其实际矩：
$$
 (q_N^{uv})_{ij}
   =\int p_N^{uv}(s,t)B_{N,i}(s)B_{N,j}(t)\,d\nu_{uv},
 \qquad M_N^{uv}q_N^{uv}=v_N(1).
 \tag{1}
$$
这里 $v_N(1)$ 是共同实际右端的 Bernstein 系数，不能换为常数节点的 $b_N$。定义
$$
 T_N=\max_{u,v}\sum_{i,j=0}^N b_{N,ij}|(q_N^{uv})_{ij}|.
 \tag{2}
$$

**降阶构造。** 若 $m,N$ 为整数、$1\le m\le\sqrt N/2$，可显式构造原 Haar 密度 $H_{N,m}$ 和同一物理问题的逼近元
$g_{N,m}=e^{-4}H_{N,m}/b$，满足
$$
 \|g_{N,m}\|_{\mathcal H}\le C(m+1)^3T_N.
 \tag{3}
$$
它与原全 $N$ 阶精确逆密度在全部 $2m+1$ 阶以下 Fock 坐标相同。无需估计原 $\|p_N^{uv}\|$，完整残差满足下文 (18)。

**条件率。** 在共同的指定二倍尺度
$$
 N_j=2^j-1,\qquad n_j=2N_j+1=2^{j+1}-1
 \tag{4}
$$
上，若四块的 (2) 满足 $T_{N_j}\le C_T(N_j+1)^a$，其中固定 $a\ge0$，则
$$
 d_{\bar U_1}(R)\le
 \exp[-cR^{1/(2a+3)}\log R]\qquad(R\ge R_0).
 \tag{5}
$$
若改为 $T_{N_j}\le C_T\exp(C_T\sqrt{N_j+1})$，则
$$
 d_{\bar U_1}(R)\le
 \exp[-c\log R\log\log R]\qquad(R\ge R_0).
 \tag{6}
$$
全部常数可依赖固定实际系统、物理读出及相应条件中的常数，不依赖 $j,R$。更一般地，(4) 可换为相邻尺度比有统一上界的共同无界整数序列。

(3) 和完整尾界是对每个有限 $N$ 的解析构造；(5)–(6) 是条件结论。**本稿没有证明实际 $T_N$ 的上述全尺度上界。**

## 1. 一维 Bernstein 算子的有界逆

采用标准 Bernstein 算子
$$
 (\mathsf B_Np)(x)=\mathbb E p(J/N),\qquad J\sim{\rm Bin}(N,x).
$$
它把次数至多 $m\le N$ 的多项式空间 $\mathcal P_m$ 映入自身。下面给出在该空间上的定量逆界。

先证加权二阶导数界。令 $Q(\theta)=p((1+\cos\theta)/2)$，则 $Q$ 为次数至多 $m$ 的三角多项式，且 $\|Q\|_\infty=\|p\|_\infty$。标准角度 Bernstein 不等式和区间 Markov 不等式分别给
$$
 \|Q''\|_\infty\le m^2\|p\|_\infty,\qquad
 \|p'\|_{[0,1],\infty}\le2m^2\|p\|_\infty.
$$
由精确微分恒等式
$$
 Q''(\theta)=x(1-x)p''(x)+(1/2-x)p'(x)
$$
得到
$$
 \|x(1-x)p''(x)\|_\infty\le2m^2\|p\|_\infty.
 \tag{7}
$$

对 $0<x<1$、$0\le y\le1$，二阶 Taylor 积分余项与 (7) 给
$$
 |p(y)-p(x)-p'(x)(y-x)|
 \le2m^2\|p\|_\infty D(y\|x),
$$
这里
$$
 D(y\|x)=y\log(y/x)+(1-y)\log((1-y)/(1-x)).
$$
确实，$D(\,\cdot\,\|x)$ 在 $x$ 处函数值及一阶导数均为零，二阶导数为 $1/[y(1-y)]$，恰与 Taylor 积分中使用的权重一致。$y=0,1$ 由连续极限处理。

令 $Y=J/N$。使用 $\log t\le t-1$，有
$$
 D(y\|x)\le\frac{(y-x)^2}{x(1-x)},\qquad
 \mathbb E D(Y\|x)\le\frac1N.
$$
一阶项因 $\mathbb EY=x$ 消失。因此
$$
 \|\mathsf B_Np-p\|_\infty
 \le\frac{2m^2}{N}\|p\|_\infty.
 \tag{8}
$$
当 $x=0,1$ 时 $Y=x$ 确定，误差为零，故端点也包含在该一致界内。

若 $4m^2\le N$，在有限维 $\mathcal P_m$ 上用 Neumann 级数得
$$
 \|(\mathsf B_N|_{\mathcal P_m})^{-1}\|_{\infty\to\infty}
 \le(1-2m^2/N)^{-1}\le2.
 \tag{9}
$$
特别地，令 $h=\mathsf B_N^{-1}p$，则原未归一基中的精确展开为
$$
 p(s)=\sum_{i=0}^N\binom Ni B_{N,i}(s)\,h(1-i/N).
 \tag{10}
$$
所以 $N$ 阶**归一化** Bernstein 系数的最大绝对值至多 $2\|p\|_\infty$。落点 $1-i/N$ 与本文基的反向编号一致。

## 2. 张量逆与高阶矩的低次数限制

对双次数至多 $(m,m)$ 的多项式 $P$，在两个坐标依次应用 (9)。每次都可逐固定另一变量使用同一上界，故
$$
 P(s,t)=\sum_{i,j=0}^N b_{N,ij}c_{ij}(P)
                       B_{N,i}(s)B_{N,j}(t),
 \qquad
 \max_{ij}|c_{ij}(P)|\le4\|P\|_\infty.
 \tag{11}
$$
具体地，$c_{ij}(P)$ 是
$(\mathsf B_N^{(s)})^{-1}(\mathsf B_N^{(t)})^{-1}P$
在 $(1-i/N,1-j/N)$ 上的值。它是精确系数，不是采样近似。

对固定块定义
$$
 \Lambda_N^{uv}(P)
 =\sum_{i,j}b_{N,ij}c_{ij}(P)(q_N^{uv})_{ij}.
$$
由 (1) 和精确展开，
$$
 \Lambda_N^{uv}(P)=\int p_N^{uv}P\,d\nu_{uv},\qquad
 |\Lambda_N^{uv}(P)|\le4T_N\|P\|_\infty
 \quad(P\in\mathcal P_{m,m}).
 \tag{12}
$$
这一步没有假设存在全阶有限测度。它只把已知的实际 $N$ 阶矩限制为低次数空间上的有界精确泛函。

## 3. Jacobi 重造及真实 Haar 预算

取原 Jacobi 多项式 $Q_{u,\ell}$，满足
$$
 \|Q_{u,\ell}\|_{\nu_u}^2=\tfrac12,\qquad
 \|Q_{u,\ell}\|_\infty\le2\ell+1,
$$
并记 $e_{u,\ell}=\sqrt2Q_{u,\ell}$。这两个性质来自原奇倍角多项式；端点按多项式连续延拓解释。令
$$
 L_{N,m}^{uv}
 =\sum_{a,b=0}^m
    \Lambda_N^{uv}(e_{u,a}e_{v,b})\,e_{u,a}e_{v,b}.
 \tag{13}
$$
正交性给出精确矩匹配
$$
 \int L_{N,m}^{uv}P\,d\nu_{uv}
 =\Lambda_N^{uv}(P)
 =\int p_N^{uv}P\,d\nu_{uv}\quad(P\in\mathcal P_{m,m}).
 \tag{14}
$$
由 (12)，
$$
 |\Lambda_N^{uv}(e_{u,a}e_{v,b})|
 \le8T_N(2a+1)(2b+1).
$$
因此
$$
 \|L_{N,m}^{uv}\|_{\nu_{uv}}
 \le8T_N S_m,\qquad
 S_m=\sum_{j=0}^m(2j+1)^2
     =\frac{(m+1)(2m+1)(2m+3)}3
     \le\frac43(m+1)^3.
 \tag{15}
$$

保留原反射因子 $W_{uv}=f_u(\phi)f_v(\psi)$，定义
$$
 H_{N,m}^{c}=W_{00}L_{N,m}^{00}-W_{11}L_{N,m}^{11},
 \qquad
 H_{N,m}^{s}=W_{10}L_{N,m}^{10}+W_{01}L_{N,m}^{01}.
$$
原物理读出为 $\gamma_c\cos\theta_1+\gamma_s\sin\theta_1$，其中原参数给
$\gamma_c=\cos\alpha_1,\ \gamma_s=-\sin\alpha_1$。取
$H_{N,m}=\gamma_cH_{N,m}^c+\gamma_sH_{N,m}^s$。
四块彼此正交，且 $\gamma_c^2+\gamma_s^2=1$，故
$$
 \|H_{N,m}\|_{L^2(m_{\rm Haar})}\le8\sqrt2\,T_NS_m.
$$
双覆盖把 Haar 概率送到原 Haar 概率，无额外覆盖倍数。原物理预算关系给
$\|e^{-4}H_{N,m}/b\|_{\mathcal H}\le\|H_{N,m}\|_2$，
从而证明 (3)。

## 4. 不经原全阶范数的中层控制

令 $H_N$ 为由实际精确逆 $p_N^{uv}$ 按同一物理系数组合的原全阶密度；它只用于证明。对任意 $k\le N$，
$$
 q_{N\downarrow k}^{uv}=E_{N,k}^{\mathsf T}q_N^{uv}
$$
是其低阶矩。升阶系数满足
$$
 0\le
 \frac{\binom{N-k}{i-a}}{\binom Ni}
 =\frac{(i)_a(N-i)_{k-a}}{(N)_k}
 \le1.
$$
两个坐标相乘，并把 $q_N$ 写成 $b_Nq_N$ 乘上述比值，得到
$$
 |(q_{N\downarrow k}^{uv})_{ab}|\le T_N
 \quad(0\le k\le N).
 \tag{16}
$$
越界二项式及相应整数落阶乘均按零计。

实际 $2k+1$ 阶 Fock 单项式按反射块归组后，坐标为相应矩乘真实单项式系数的平方根；同类平方系数和正是 $D_k^{uv}$ 的对角元。因此
$$
 \|(EH_N)_{2k+1}\|^2
 \le C T_N^2\sum_{u,v}\operatorname{tr}D_k^{uv}
 \le C'T_N^2\frac{16^{2k+1}}{(2k+1)!}.
 \tag{17}
$$
这里使用真实 Fock 坐标及实际物理系数。上界覆盖所有 $m<k\le N$，无需 $\|p_N^{uv}\|$ 或 $\|H_N\|_2$。

由 (14)，$EH_{N,m}$ 与 $EH_N$ 在全部 $2m+1$ 层以下逐坐标相同：每个坐标对应某块的 $W_{uv}B_{k,a}B_{k,b}$，其密度积分恰为实际 $\nu_{uv}$ 下的矩。偶数层由原奇对称性为零。

## 5. 先用全 N 精确头部，再投影与估完整尾

记 $\Pi_{\le d}$ 为 Fock 次数截断，$\mathcal F$ 为原实际闭特征空间。原源为同一个
$U'=\int B\,\partial_a\Phi\,dm_{\rm Haar}$，
$\bar U_1=e^{-4}\Pi_{\mathcal F}U'$。令
$$
 n=2N+1,\qquad \ell=2m+1.
$$
全 $N$ 阶精确 Gram 方程首先给出
$$
 Z_N:=\Pi_{\le n}(U'-EH_N)\perp\mathcal F.
$$
理由是 $Z_N$ 的轨道评价为所匹配的原奇 Fourier 球上的零多项式，全部可能 Fourier 系数均已包含。这里并未把 Gram 方程误写成 $U'$ 与 $EH_N$ 的逐坐标头部相等。

随后才用 $\Pi_{\mathcal F}Z_N=0$ 及 (14)，得到精确等式
$$
 \bar U_1-P^*g_{N,m}
 =e^{-4}\Pi_{\mathcal F}
 \left[
   \Pi_{\ell<d\le n}EH_N
   +\Pi_{>n}U'
   -\Pi_{>\ell}EH_{N,m}
 \right].
$$
定义三个完整尾量
$$
 A_m=\left(\sum_{k>m}\frac{16^{2k+1}}{(2k+1)!}\right)^{1/2},
 \quad
 B_\ell=\left(\sum_{r>\ell}\frac{\nu^r}{r!}\right)^{1/2},
 \quad
 C_n=\left(\sum_{r>n}\frac{r^2\nu^{r-1}}{r!}\right)^{1/2},
 \qquad \nu=11/2.
$$
(17)、(3) 的 Haar 密度界和实际导数源尾共同给
$$
 \boxed{\quad
 \|\bar U_1-P^*g_{N,m}\|
 \le C\left[T_NA_m+(m+1)^3T_N B_\ell+C_n\right].
 \quad}
 \tag{18}
$$
在 $C_n$ 中连偶数项也求和只是放大上界。没有遗漏 $m<k\le N$ 的中层，也没有使用原全阶密度的预算来控制它。

用阶乘尾首项与后续项比，存在固定常数 $C_1,C_2$ 使
$$
 \|\bar U_1-P^*g_{N,m}\|
 \le C_1T_N(m+1)^3
       \exp[-\tfrac12\ell\log\ell+C_2\ell]
       +C_1\exp[-\tfrac12 n\log n+C_2n].
 \tag{19}
$$
这是所需的有限 $N,m$ 无条件构造界。

## 6. 多项式 TV 条件与全部实预算

假设在 (4) 的所有充分大尺度上
$T_N\le C_T(N+1)^a$，固定 $a\ge0$。取
$$
 m=m(N)=\lfloor\sqrt N/2\rfloor.
$$
则 $m\asymp\sqrt N$，并由 (3)、(19) 得
$$
 \|g_{N,m}\|_{\mathcal H}\le C_B(N+1)^{a+3/2},
 \qquad
 \|\bar U_1-P^*g_{N,m}\|
 \le\exp[-c_0\sqrt N\log N]
$$
对全部充分大的指定尺度成立。$\log T_N=O(\log N)$ 及预算中的多项式因子均可吸收入负的主指数。

为得到全部实预算，取单调包络
$R_j=C_B(N_j+1)^{a+3/2}$。给定充分大的实数 $R$，选择满足 $R_j\le R$ 的最大 $j$。因为 $N_j+1=2^j$，
$$
 R_j\le R<R_{j+1}=2^{a+3/2}R_j,
 \qquad
 \sqrt{N_j}\asymp R^{1/(2a+3)}.
$$
使用这一个实际 $g_{N_j,m(N_j)}$ 即得 (5)。构造和延拓始终对应同一原物理源，不改变 $x$ 或核。

特别地，$a=0$ 给 $d(R)\le\exp[-cR^{1/3}\log R]$。
此处假设的是实际精确 $q_N$ 的 TV 有界；不需要先证明存在全阶矩测度。它与已审测度稿的结论相容，条件本身仍须另证。

## 7. exp(C√N) 条件与指数预算的比较

若在相同指定尺度上
$T_N\le C_T\exp(C_T\sqrt{N+1})$，仍取上述 $m(N)$。
(3)、(19) 给出固定 $A,c_0>0$：
$$
 \|g_{N,m}\|_{\mathcal H}\le\exp(A\sqrt{N+1}),\qquad
 \|\bar U_1-P^*g_{N,m}\|
 \le\exp[-c_0\sqrt N\log N].
$$
因 $\log T_N=O(\sqrt N)$，它被阶乘尾的
$\sqrt N\log N$ 主项吸收。

取预算包络 $\widetilde R_j=\exp(A\sqrt{N_j+1})$。
对 $\widetilde R_j\le R<\widetilde R_{j+1}$，有
$\sqrt{N_j}\asymp\log R$，从而得到 (6)，适用于所有充分大实预算。

与直接使用全阶 Jacobi 反演的区别可列为：

| 对实际 $T_N$ 的条件 | 直接全阶反演的预算包络 | 本文预算包络 | 本文距离率 |
|---|---|---|---|
| $O(N^a)$ | $\exp(O(N))$ | $O(N^{a+3/2})$ | $\exp[-cR^{1/(2a+3)}\log R]$ |
| $\exp(O(\sqrt N))$ | $\exp(O(N))$ | $\exp(O(\sqrt N))$ | $\exp[-c\log R\log\log R]$ |

表内全阶包络来自原 $\|p_N\|\le2(N+1)16^N T_N$。在多项式 TV 条件下，降阶把预算中该指数损失换为多项式代价，得到 (5)。在 $\exp(O(\sqrt N))$ 条件下，本文降低了按原高阶 $N$ 计的预算包络；由于保留的阶也降为 $\asymp\sqrt N$，最终率的函数形式仍与既有指数预算推论一致。这里只比较已列明条件下的构造，不把 TV 条件视为已经验证。

## 输入版本与证明边界

所有路径相对 results/Q1/。以下 SHA-256 为本次实测：

| 冻结输入 | SHA-256 |
|---|---|
| director_four_parity_gram_v02.md | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| director_weak_moment_measure_v01.md | 46601dc15de095cad3bf3c78d47e2ebad7f5d6ce77c20b173b1c892768ce93f8 |
| jacobi_uniform_source_attempt_v01.md | 2509994ada11b57d86b15ba09d971daca175d010688264c0c126cb611b1e1da0 |
| jacobi_uniform_source_independent_review_v01.md | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| cobalt_fock_budget_v01/method_v01.md | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |

本稿的有界任务已经闭合到有限阶构造 (3)、完整尾 (18) 及条件率 (5)–(6)。全阶或共同二倍尺度上的实际 signed TV 增长界仍未证明，故不据此关闭 Q1。证明依据为上述解析推导与实测输入绑定，没有新数值样本、扫描或原实验重跑。

