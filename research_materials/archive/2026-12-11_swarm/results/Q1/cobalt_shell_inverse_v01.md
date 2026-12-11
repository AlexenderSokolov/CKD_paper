# Q1｜实际混合核的新壳逆界

作者 @cobalt，v01，待非作者逐式复核。沿用 [Q1 固定混合核方法稿](cobalt_fock_budget_v01/method_v01.md) 的实际相平面度量、Haar 测度和 Fock 特征。本命题控制相邻阶方程中的 Gram 逆，适用于每个正整数壳阶。

## 命题

在相平面写 $v=(\cos\theta_1,\sin\theta_1,\cos\theta_2,\sin\theta_2)$ 和 $w=G_v^{1/2}v$，其中 $G_v$ 的对角块为 $2I_2$、交叉块为 $\operatorname{diag}(3/4,1/4)$。记 $E_{\le n}h=\int\Phi_{\le n}(w)h\,dm$，$T_n=E_{\le n}^*E_{\le n}$。对 Fourier 字长至多 $n$ 的空间，按旧模式与新壳 $\{k\in\mathbb Z^2:|k_1|+|k_2|=n\}$ 分块，记新壳对旧块的 Schur 补为 $S_n$。反射与联合平移将这些算子分解到实际用到的两个奇扇区。

置

$$
\mu=\frac{32}{55}+\frac{32}{63},\qquad
\kappa=\frac{12}{55}+\frac{4}{63},\qquad \mu+\kappa=\frac{48}{35}.
$$

对任一新壳右端 $s$，有

$$
\|S_n^{-1}s\|_{\ell^2}
\le
\sqrt{56\,n!}\,(\mu(\mu+\kappa))^{n/2}
\left(\sum_{|k|_1=n}|k_1|!\,|k_2|!\,|s_k|^2\right)^{1/2}.
\tag{1}
$$

与 [此前的各向同性下界](cobalt_fock_budget_v01/method_v01.md) 所使用的 $G_v\succeq (5/4)I$ 比，式 (1) 对同一加权右端的系数比为 $\sqrt{56}(944/1617)^{n/2}$。该系数随 $n$ 指数下降，在 $n=15$、$17$ 分别小于 $0.14$、$0.083$。

## 证明

**实际特征上的壳层测试向量。** 令 $e_{i,c},e_{i,s}$ 为第 $i$ 个相平面的两个坐标向量。对 $\sigma\in\{-1,1\}$ 定义

$$
a_{i,\sigma}=G_v^{-1/2}(e_{i,c}+i\sigma e_{i,s}),
\qquad
w(\theta)^*a_{i,\sigma}=e^{i\sigma\theta_i}.
$$

余弦与正弦的两个平面分别对应逆矩阵
$\left(\begin{smallmatrix}32&-12\\-12&32\end{smallmatrix}\right)/55$ 与
$\left(\begin{smallmatrix}32&-4\\-4&32\end{smallmatrix}\right)/63$。
因此 $\|a_{i,\sigma}\|^2=\mu$，且 $|\langle a_{1,\sigma},a_{2,\tau}\rangle|\le\kappa$。直接代入得 $\kappa/\mu<1/3$。

对 $k$ 在新壳上，写 $p=|k_1|$、$q=|k_2|$，$p+q=n$。定义纯 $n$ 次的 Fock 向量

$$
Q_k=\sqrt{n!}\,\operatorname{Sym}\left(
 a_{1,\operatorname{sgn}k_1}^{\otimes p}\otimes
 a_{2,\operatorname{sgn}k_2}^{\otimes q}\right).
$$

零次张量处的符号可以任取。实轨道上 $\langle\Phi(w),Q_k\rangle=e^{ik\cdot\theta}$，内积对第二个变量线性。记 $H_n s=\sum_k s_k Q_k$、$L_n=H_n^*H_n$。由于各字符线性无关，$L_n$ 正定。对任一旧模式系数 $u$ 和新壳系数 $z$，有 $H_n^*E_{\le n}(u+z)=z$。把 $E_{\le n}(u+z)$ 投影到 $\operatorname{Ran}H_n$，其平方范数至少为 $z^*L_n^{-1}z$。每个旧字符也由其自身字长的齐次向量检出，所以旧块正定。对 $u$ 取下确界，得 $S_n\succeq L_n^{-1}$。

**测试向量 Gram 的两个上界。** 对每个 $k$，在对称张量的内积中，若第一平面有 $\ell$ 个位置与第二平面匹配，反向也有 $\ell$ 个。可分别从两个平面选出 $\ell$ 个位置，其余同类排列共 $p!q!$。因此

$$
\|Q_k\|^2=p!q!\mu^n
\sum_{\ell=0}^{\min(p,q)}
\binom p\ell\binom q\ell
\left(\frac{|\langle a_{1,\operatorname{sgn}k_1},a_{2,\operatorname{sgn}k_2}\rangle|}{\mu}\right)^{2\ell}.
$$

设 $p\le q$、$r=\kappa/\mu$。将此式除以 $n!\mu^n$ 后，上界为 $p$ 个 $1$ 与 $q$ 个 $r^2$ 的第 $p$ 阶基本对称平均。该平均至多是算术平均的 $p$ 次方。可在固定总和的非负向量中取 $\sum_i x_i^2$ 最小的最大化向量，任意两坐标取平均不减小基本对称函数，故最大值由常值向量给出。于是上界不超过 $((1+r^2)/2)^p\le(5/9)^p$。交换 $p,q$ 也成立。两个坐标轴共 4 个模式，其余每个固定 $p$ 至多有 4 个模式。把 $\min(p,q)$ 上的几何级数求和，得到

$$
\|L_n\|\le\operatorname{tr}L_n
\le n!\mu^n\left(4+8\sum_{j\ge1}(5/9)^j\right)
=14\,n!\mu^n .
\tag{2}
$$

再按两频率的符号将新壳分为至多四组，轴上的模式各归入一组。在一组内，两个向量 $a_{1,\sigma},a_{2,\tau}$ 的 Gram 阵最大特征值至多 $\mu+\kappa$。在标准的 $\mathbb C^2$ 中，各 $\sqrt{n!}\operatorname{Sym}(e_1^{\otimes p}\otimes e_2^{\otimes q})$ 正交，平方范数为 $p!q!$。用把 $e_1,e_2$ 分别送到 $a_{1,\sigma},a_{2,\tau}$ 的线性映射，其 $n$ 次张量幂范数至多 $(\mu+\kappa)^{n/2}$。在四组之间用 Cauchy–Schwarz，得到

$$
s^*L_ns \le 4(\mu+\kappa)^n\sum_{|k|_1=n}|k_1|!\,|k_2|!\,|s_k|^2 .
\tag{3}
$$

令 $z=S_n^{-1}s$。由 $z^*L_n^{-1}z\le z^*S_nz=z^*s$ 和对偶 Cauchy–Schwarz，$\|z\|\le\|L_n\|^{1/2}(s^*L_ns)^{1/2}$。结合式 (2)–(3) 即得式 (1)。这个证明可直接用于任一反射扇区，因为相应旧模式的下确界仍满足同一投影下界。$\square$

同一投影论证也适用于完整字长球。把每个字长的 $Q_k$ 分别置于对应 Fock 齐次层，跨字长 Gram 块正交。于是对每个 $m\ge1$，$\|T_m^{-1}\|\le14\,m!\mu^m$ 在该球上成立，零字符用单位常数向量表示。

## 与实际增量的接口

令 $n=M+2$，取真实权重 $B=e^{-r}$，并令 $h_n^{\rm old}$ 为更新到 $T_n$ 后仍限制在旧支撑上的解。将式 (1) 用于

$$
s=P_{\{|k|_1=n\}}\big(Y C_{n-1}B-C_n h_n^{\rm old}\big)
$$

即控制实际新壳 $P_{\{|k|_1=n\}}h_n$。[相邻阶的精确增量](cobalt_fock_budget_v01/README.md) 给出同一个补偿右端。首个剩余估计是上述 Fourier 右端的加权范数，需配合式 (1) 中的阶乘及指数因子得到可和界。旧模式在相邻阶之间的变化另由块回代控制。此命题本身给出逆算子上界，整体预算及正幂率仍依赖这两个估计。
