# A3.4 近 $1$ 的一阶交替分量与高滞后排除

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。作者稿，待独立双审。A3.4 原问题 SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，注册表 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，冻结清单 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`。采用 [近一稿](A3_expanding_near_one.md) `cf52f1e17c09bc1ecc1e99ee8ef13ff8e3363e6f5b6f1a776912c4a135110622` 和 [较高滞后稿](A3_expanding_higher_lag_roots.md) `a0e7f18562df99e03c5c29db75e49edbe05d6313e98e059c36c8ba960bd3458f`。

**已证的结构结论。** 在 $v\ge1/2$ 的半档，可以在固定近一尺度上把回解分解为一阶交替递推和具有统一逆界的剩余因子。有限前缀的主贡献只由 $\rho_{m-1}$ 这一标量决定，首两槽及其交替投影都有统一误差界。精确并列点的完整尾算子在任何有限余维的补空间上仍只有 $O(h)$ 的下界量级。主系数为零时还存在一个可独立认证的次主系数。已用有理区间证书排除完整的 $k=8$ 段，$k\ge9$ 的共同零点仍未判定。

## 1. 真实行和固定尺度

固定 $A_1=1+\lambda$、$A_2=-\lambda$、$G=(2\log2/5)I_2$、$Z_1=(\lambda,1)$，使用原单位增益、零初值的相邻源递推。记 $h=\log\lambda$、$q_t=\lambda^{t-1}$、$a=(2\log2/5)(1+\lambda^2)$、$y_t=\lambda^{t+1}$、$\rho_t=r_t/y_t$。取最小的 $k$ 使 $\lambda^{k+1}\ge1+\lambda$，记 $x=\lambda^{-k}$、$v=((1+\lambda)x-1)/(\lambda-1)$。近一域取 $0<h\le1/8$、$k\ge2$，覆盖本题的 $k\ge8$。记 $F_j=\lambda^{-j}(1-\lambda^{-j})$。在时刻 $s+k$ 除以主系数后，移位 $\ell$ 的权重是
$$
A_\ell(h,X_s,v)=e^{-h\ell}
 \exp\left[-\frac{a}{h^2}(F_k-F_{k+\ell})X_s^2\right],
\qquad X_s=hq_{s+k}.
$$
取 $A_\ell=0$ 当 $k+\ell<1$。对尾指标 $s\ge m$，把 $z_j=0$ 当 $j<m$，定义齐次尾算子 $(\mathcal A z)_s=\sum_\ell A_\ell(h,X_s,v)z_{s-\ell}$。原回解中更长的正偏移都落在被置零的位置。仿射项由标签和实际前缀 $\rho_i$（$i<m$）确定。固定 $X_m\ge X_0\ge16$，$X_s$ 随 $s$ 增大。

设 $a_0=4\log2/5$、$\sigma=a_0/4$，并记
$$
W_\ell(X,v)=e^{-\sigma X^2[\ell^2+(1-2v)\ell]},\qquad Q_X=e^{-\sigma X^2}.
$$
$\mathcal W$ 表示在每行采用 $W_\ell(X_s,v)$ 的算子。由上一稿，两邻居指数差为
$$
F_k-F_{k-1}=x(\lambda-1)^2v,\qquad
F_k-F_{k+1}=x(\lambda-1)^2(1-v)/\lambda^2.
$$
为作定量比较，记 $U(z)=\int_0^1e^{-tz}\,dt$。精确代数式
$$
\frac{F_k-F_{k+\ell}}{h^2}
=x(1-2v)\frac{\lambda-1}{h(1+\lambda)}\ell U(h\ell)
+x^2\ell^2 U(h\ell)^2
\tag{1}
$$
来自 $F_k-F_{k+\ell}=x(1-e^{-h\ell})[1-x(1+e^{-h\ell})]$。由于 $x=(1+v(\lambda-1))/(1+\lambda)$，式 (1) 在整个 $v\in[0,1]$ 上可一致使用。

## 2. 抽出一阶因子，统一控制剩余因子

先取 $1/2\le v\le1$。在 Laurent 变量 $\zeta$ 中，Jacobi 三重积给
$$
\sum_{\ell\in\mathbb Z}W_\ell(X,v)\zeta^\ell
=(1+b\zeta)P_{X,v}(\zeta),\qquad b=Q_X^{2(1-v)}.
$$
这里 $P_{X,v}$ 包含因子 $1+Q_X^{2v}\zeta^{-1}$、所有 $1-Q_X^{2j}$（$j\ge1$），及 $1+Q_X^{2j-2v}\zeta$ 与 $1+Q_X^{2j-2+2v}\zeta^{-1}$（$j\ge2$）。将三重积的变量换为 $Q_X^{1-2v}\zeta$ 即得。因 $0<Q_X<1$，这些积在绝对可和的 Laurent 系数空间收敛。[DLMF §20.5.9](https://dlmf.nist.gov/20.5#E9)

记 $Q_*=e^{-\sigma X_0^2}$。每个因子写作单位系数序列加一个单项扰动。用 $Q_*$ 替代各扰动系数的绝对值上界并作卷积积，得到与 $h,v,s$ 无关的非负包围序列 $M_\ell$，使 $\lvert (P_{X,v}-1)_\ell\rvert\le M_\ell$，且
$$
\sum_\ell (1+|\ell|) M_\ell
 \le \exp\left[2Q_*+\frac{5Q_*^2}{1-Q_*^2}\right]-1
 =:p_*(X_0)\longrightarrow0.
\tag{2}
$$
使用的是权 $1+|\ell|$ 的次乘性。定义 $\mathcal P$ 为在第 $s$ 行应用 $P_{X_s,v}$ 的 Laurent 系数，仍零延拓。由包围序列，$\mathcal P-I$ 的绝对行和、列和都至多 $p_*$。对充分大的 $X_0$，$p_*\le1/4$，所以 $\mathcal P$ 在 $\ell^\infty$ 和 $\ell^1$ 的逆范数均至多 $4/3$。

令 $\beta_s=A_1(h,X_s,v)=\lambda^{-1}e^{-a(F_k-F_{k+1})q_{s+k}^2}$，定义一阶差分
$$
(\mathcal D_\beta z)_s=z_s+\beta_s z_{s-1},\qquad z_{m-1}=0.
$$
真实行满足
$$
\mathcal A=\mathcal P\mathcal D_\beta+\mathcal E,\qquad
\|\mathcal E\|_{\infty\to\infty}\le h\,\omega(X_0),\qquad
\omega(X_0)\longrightarrow0.
\tag{3}
$$

**真实行的误差。** 在 $|h\ell|\le1/3$，由式 (1) 和 $|U(z)-1|\le C|z|$（$|z|\le1$），指数的系数相差至多 $Ch(1+|\ell|)\ell^2$。对 $|\ell|\ge2$，真实和极限指数系数都有 $c\ell^2$ 的共同正下界，真实侧使用近一稿的远滞后差界。指数函数中值不等式给权重之差至多 $Ch(1+|\ell|)e^{-c'X^2\ell^2}$，其中 $e^{-h\ell}$ 的误差也由该式控制。$\ell=-1$ 时，$v\ge1/2$ 使两侧指数系数都有共同正下界，故权重误差至多 $Ch e^{-c'X^2}$。在 $|h\ell|>1/3$，把 $h|\ell|\le1$ 的部分用高斯尾控制，把 $h\ell>1$ 的正偏移用 $(2/h)e^{-X^2/(256h^2)}$ 控制。高斯和在该截断外至多为 $C e^{-c'' X^2/h^2}$。这两项除以 $h$ 后，在 $X\ge X_0$ 的上确界仍趋零。真实行不存在的负偏移也只在这一部分，因为 $h(k-1)>1/3$。综上，去掉 $\ell=0,1$ 的行误差绝对和至多 $h\omega_1(X_0)$，且 $\omega_1(X_0)\to0$。$\ell=0$ 的误差为零。$\ell=1$ 的真实权重与 $b_s=Q_{X_s}^{2(1-v)}$ 之差为 $O(h)$，对全部 $X_s,v$ 一致，因为两个非负指数系数的比为 $1+O(h)$，并同时在 $v=1$ 处消失。

**移位与行因子的顺序。** 极限行先以冻结的 $b_s$ 分解。写成 $\mathcal P\mathcal D_b$ 时，误差含 $b_{s-\ell}-b_s$。函数 $X\mapsto e^{-\kappa X^2}$ 对 $\log X$ 的导数绝对值至多 $2/\mathrm e$，而 $\log X_{s-\ell}-\log X_s=-h\ell$。因此由 (2)，该项绝对行和至多 $(2/\mathrm e)h p_*$。在零延拓区域内，向过去的一阶递推仍为零，故这里没有额外边界项。最后把 $b_s$ 换为 $\beta_s$，极限行的 $\ell=1$ 误差与这一替换在单位因子上的贡献抵消。剩下的 $\mathcal P-I$ 乘以 $\beta-b$ 的误差至多 $Chp_*$。这给出 (3)。

若 $0<v\le1/2$，可在同一积中抽出 $1+Q_X^{2v}\zeta^{-1}$，令
$$
\gamma_s=A_{-1}(h,X_s,v)=\lambda e^{-a(F_k-F_{k-1})q_{s+k}^2},
\qquad (\mathcal D_\gamma z)_s=z_s+\gamma_s z_{s+1}.
$$
此时另一个因子系数不超过 $Q_*$。权重比较中 $\ell=1$ 的指数系数有共同正下界，$\ell=-1$ 的主误差对应 $\gamma_s-Q_{X_s}^{2v}$，其余估计仍由 (1) 给出。向未来移位在 $m-1$ 行会取到 $z_m$，所以
$$
\mathcal A=\mathcal P\mathcal D_\gamma+\mathcal K+\mathcal E,\qquad
(\mathcal K z)_s=\gamma_s\,p_{s-m+1}(X_s,v)z_m .
$$
这里 $p_\ell(X_s,v)$ 是抽去前移因子后剩余的 Laurent 系数。$\mathcal K$ 是一个秩至多一的边界项，$\|\mathcal E\|_{\infty\to\infty}\le h\omega(X_0)$ 仍成立。$\mathcal P$ 仍有统一逆界。前移的 $\gamma_s$ 在 $v$ 很小时可先大于 $1$，因此这个分解还不能给出该半档统一的尾范数。近一稿中的前移逆级数给出其中实质的相位依赖。

## 3. 左半档的局部输入和实际两槽投影

在 $v\ge1/2$ 的半档，$\beta_s\le\lambda^{-1}$，故 $\|\mathcal D_\beta^{-1}\|_{\infty\to\infty}\le(1-\lambda^{-1})^{-1}\le2/h$。零边界下每个逆系数的绝对值至多 $1$，还得到 $\|\mathcal D_\beta^{-1}\|_{1\to\infty}\le1$。取 $X_0$ 足够大使 $(8/3)\omega(X_0)\le1/2$，对 (3) 用 Neumann 逆，得到
$$
\|\mathcal A^{-1}\|_{\infty\to\infty}\le16/(3h),\qquad
\|\mathcal A^{-1}\|_{1\to\infty}\le8/3.
\tag{4}
$$

记 $P_{\rm pre}=\max(1,\max_{i<m}|\rho_i|)$。回解右侧可以写成 $-\beta_m\rho_{m-1}e_m+c_{\rm loc}$，其中 $e_m$ 是首槽单位向量。$c_{\rm loc}$ 含标签与其余前缀权重，满足 $\|c_{\rm loc}\|_1\le P_{\rm pre}\psi(X_0)$，$\psi(X_0)\to0$。证明时对正偏移 $\ell\ge2$，至多 $\ell$ 行会连接到旧前缀，故总权重由 $\sum_{\ell\ge2}\ell\sup_{X\ge X_0}A_\ell$ 控制。在 $h\ell\le1$ 上，近一稿的远滞后界使它至多为 $\sum_{\ell\ge2}\ell e^{-X_0^2\ell^2/256}$。在 $h\ell>1$ 上，利用 $\sum_{\ell\ge1}\ell e^{-h\ell}\le4/h^2$，得到 $4h^{-2}e^{-X_0^2/(256h^2)}$。两项对 $0<h\le1/8$ 合起来趋零。标签项至多以几何比 $e^{-X_0^2/(8h)}$ 衰减，首项至多 $3e^{-X_0^2/(16h^2)}$，它的绝对和也趋零。

把主边界响应单独写成
$$
z_s^0=(-1)^{s-m+1}\rho_{m-1}\prod_{j=m}^s\beta_j.
$$
它满足 $\mathcal D_\beta z^0=-\beta_m\rho_{m-1}e_m$ 且 $\|z^0\|_\infty\le P_{\rm pre}$。对唯一有界尾 $z^*$，有
$$
\mathcal A(z^*-z^0)=c_{\rm loc}+\beta_m\rho_{m-1}(\mathcal P-I)e_m-\mathcal E z^0.
$$
前两个输入用 (4) 的 $\ell^1\to\ell^\infty$ 界，最后一个用 $\ell^\infty\to\ell^\infty$ 界。结果是
$$
\|z^*-z^0\|_\infty\le
\delta(X_0)P_{\rm pre},\qquad
\delta(X_0)=\tfrac83(\psi(X_0)+p_*(X_0))+\tfrac{16}{3}\omega(X_0)\longrightarrow0.
\tag{5}
$$
因此固定 $X_0$ 就能统一分离这一维前缀幅度，精确并列点也在内。若真实尾差 $d_s=\rho_s-z_s^*$，则实际前两槽在 $(1,-1)$ 方向的投影满足
$$
\left|d_m-d_{m+1}
-\left[\rho_m-\rho_{m+1}+\beta_m(1+\beta_{m+1})\rho_{m-1}\right]\right|
\le2\delta(X_0)P_{\rm pre}.
\tag{6}
$$
另一方向 $(1,1)$ 的外显项为 $\rho_m+\rho_{m+1}+\beta_m(1-\beta_{m+1})\rho_{m-1}$，误差相同。任何一个外显项严格越过误差界，都排除两槽共同为零。尚需对实际源前缀在所有剩余候选参数验证其中一个比较。式 (5) 控制相对尾；在并列点若相对匹配成立，原单位交替常数仍按近一稿的独立级数判定。

## 4. 固定尺度上的有限余维限制

精确并列点 $\lambda=\mu_k$ 时 $v=1$，$\beta_s=\lambda^{-1}$。因此实际齐次尾算子在最大范数下最小模量至少为 $3h/16$，来自 (4)。反过来，任给有限余维为 $r$ 的线性子空间，取 $r+1$ 个支撑彼此分开且间隔至少两槽的向量 $(-1)^s\chi((s-s_i)/N)$，其中 $\chi(u)=\max(1-|u|,0)$，$s_i$ 取在 $m+N$ 之后。它们张成的空间与该子空间有非零交。用最大系数归一化，交点 $z$ 满足 $\|z\|_\infty=1$，且支撑分离给 $\|\mathcal D_\beta z\|_\infty\le1-\lambda^{-1}+1/N$。式 (3) 和 $\|\mathcal P\|\le5/4$ 给
$$
\|\mathcal A z\|_\infty\le\tfrac54(1-\lambda^{-1}+1/N)+h\omega(X_0).
$$
对任意有限 $r$ 可取 $N$ 任意大，得到补空间内最小模量仍至多 $C h$。这一结论允许子空间依赖 $h$。因此删去一个固定方向或任意有限维方向不能在最大范数下留下与 $h$ 无关的下界。式 (5) 的一维分离针对源前缀响应，其中其余输入的绝对和可控；它与最大范数下整个补空间的限制相容。

## 5. 主系数消去时的第二个尾系数

以下结论直接应用于真实源残差。它给出一个标量必要条件，但还没有判定该标量在任意接近 $1$ 的主系数零点上的符号。

固定 $\lambda>1$，令 $C=a/(\lambda+1)$、$S_t=C(q_t^2-1)$、$f_t=y_t e^{-S_t}$、$u_t=(-1)^{t-1}e^{-S_t}r_t$。沿用实际递推
$$
u_t=u_{t-1}+(-1)^{t-1}f_t+
 \sum_{s\le t-2}(-1)^{t-s+1}e^{-\Delta_{ts}}u_s,\qquad
\Delta_{ts}=C(q_t-q_s)(q_t-\lambda q_s).
$$
设 $u_\infty=0$。由于增量绝对可和，把该式从 $n=t+1$ 加到无穷得到
$$
u_t=\sum_{n>t}(-1)^n f_n+
 \sum_{n>t}\sum_{s\le n-2}(-1)^{n-s}e^{-\Delta_{ns}}u_s .
\tag{7}
$$
取 $\xi_t=C\lambda(\lambda-1)(q_t^2-1)$、$V_t=e^{\xi_t}u_t$。在式 (7) 中，$(n,s)=(t+1,t-1)$ 的指数差满足 $\Delta_{t+1,t-1}=\xi_t-\xi_{t-1}$，符号为正。其余项乘归一化后，指数是 $B_{t,n,s}=\Delta_{ns}-(\xi_t-\xi_s)$。

**其他项的可和界。** 当 $s\le t-1$，直接相减得
$$
B_{t,t+1,s}=C\lambda(q_t-q_s)(q_t-\lambda q_s)\ge0.
$$
若 $s\le t-2$，右边至少为 $C\lambda(1-\lambda^{-2})(1-\lambda^{-1})q_t^2$。对于 $n\ge t+2$、$s\le t-1$，有
$$
B_{t,n,s}-B_{t,t+1,s}
=C(q_n-q_{t+1})(q_n+q_{t+1}-(1+\lambda)q_s)
\ge C(1-\lambda^{-1})^2 q_n^2 .
$$
中间一步用 $(1+\lambda)q_s\le2q_{t+1}$，因为 $q_s\le q_{t+1}/\lambda^2$、$1+\lambda\le2\lambda^2$。若 $s\ge t$，则 $\xi_t\le\xi_s$，而 $s\le n-2$ 给 $B_{t,n,s}\ge\Delta_{ns}\ge C(1-\lambda^{-2})(1-\lambda^{-1})q_n^2$。故可取
$$
\gamma=C\min\{\lambda(1-\lambda^{-2})(1-\lambda^{-1}),\
              (1-\lambda^{-1})^2,\
              (1-\lambda^{-2})(1-\lambda^{-1})\}>0.
$$
非主项的绝对行和至多
$$
K_t=(t-2)e^{-\gamma q_t^2}+
       \sum_{n\ge t+2}(n-2)e^{-\gamma q_n^2}.
$$
$\sum_{t\ge2}K_t$ 由有限倍的 $\sum_n n^2e^{-\gamma q_n^2}$ 控制，故有限。源项也绝对可和：对于 $n>t$，有
$$
S_n-\xi_t\ge C\,[q_n^2/\lambda+\lambda(\lambda-1)-1],
$$
由 $q_t^2\le q_n^2/\lambda^2$ 得到。因此 $\sum_{t\ge2}\sum_{n>t}e^{\xi_t} f_n$ 由常数倍 $\sum_n n y_n e^{-Cq_n^2/\lambda}$ 控制。

**对真实序列的应用。** 将式 (7) 乘 $e^{\xi_t}$，分离主项后得到 $V_t-V_{t-1}$ 等于上述源项及系数受 $K_t$ 控制的非主线性项。选 $m\ge2$ 使 $\sum_{t\ge m}K_t<1/2$。用实际 $V_1,\ldots,V_{m-1}$ 作前缀，从 $m$ 行起将差分由 $V_{m-1}$ 累加。所得映射在有界尾空间上 Lipschitz 常数小于 $1/2$，因为每条累加行的线性绝对系数和不超过 $\sum_{t\ge m}K_t$。因此有唯一有界候选尾，并且它的差分绝对可和，存在有限极限。将该候选乘 $e^{-\xi_t}$，得满足式 (7) 的有界 $u$ 尾，有限前缀与原序列一致。再把 $m$ 取得足够大，使 $\sum_{n>m}H_n<1/2$，其中 $H_n=(n-2)e^{-a\lambda(\lambda-1)^2q_{n-2}^2}$ 是原递推的绝对非主行和上界。式 (7) 在原有界 $u$ 尾空间的差映射范数至多 $\sum_{n>m}H_n$。故候选与真实 $u$ 尾相同，实际 $V_\infty$ 存在。

若 $1<\lambda<\varphi=(1+\sqrt5)/2$、$u_\infty=0$ 且 $V_\infty\ne0$，则真实原单位残差有确定的次主指数：
$$
r_t=(-1)^{t-1}
 \exp\left[C\{1-\lambda(\lambda-1)\}(q_t^2-1)\right](V_\infty+o(1)).
\tag{8}
$$
指数系数严格为正，所以绝对和相对误差都趋于无穷。因此近 $1$ 的一致性候选必须满足 $u_\infty=V_\infty=0$。在紧参数段上可统一取足够大的 $m$，用相同的收缩和可和尾构造 $V_\infty$ 在主系数零集上的证书。该证书使用的是实际有限前缀，最终符号须由其可和余量认证。

近 $1$ 时可给出这个条件性重构的截止尺度。由 $0<h\le1/8$ 有 $C>1/6$、$1-\lambda^{-1}\ge h/2$、$1-\lambda^{-2}\ge h$，故 $\gamma\ge h^2/24$。令 $A=(h q_m)^2/24$。对 $A\ge1$，从 $q_{m+j}^2=q_m^2 e^{2hj}\ge q_m^2(1+2hj)$ 得
$
\sum_{t\ge m} K_t\le\sum_{n\ge m}n^2 e^{-\gamma q_n^2}
\le e^{-A}\left(\frac{2m^2}{h}+\frac4{h^3}\right).
$
最后一步展开几何加权平方和，并用 $1-e^{-2hA}\ge h$。同一右侧也控制 $\sum_{n>m}H_n$，因为 $a\lambda(\lambda-1)^2 q_{n-2}^2=a\lambda^{-3}(\lambda-1)^2q_n^2\ge h^2q_n^2/24$。例如取首个 $m$ 使 $h q_m\ge\sqrt{120\log(1/h)}$，则 $m=O(h^{-1}\log(1/h))$，两尾上界趋零。这给出近一条件性重构的一个可用尺度，源前缀中 $V_\infty$ 的非零性仍须另证。

## 6. $k=8$ 整段和并列端点的区间证书

用 [专用复算](../checks/A3_k_ge_8_certificate.py) 检验主系数及真实尾差。归约和初始条件与 [近一稿](A3_expanding_near_one.md) 相同。选降落尾界的区间左端 $1.085$、截断 $T=70$、指数阈值 $400$。前缀用有理区间及阶乘归一化的 Taylor 导数收紧，尾用源项及长跳行和的共同几何包围。各端点小数均为精确有理数。

| 参数区间 | 主系数或其导数的严格结论 |
| --- | --- |
| $[1.08506,1.0870]$ | 主系数正 |
| $[1.0870,1.0875]$ | 严格递减 |
| $[1.0875,1.0897]$ | 主系数负 |
| $[1.0897,1.0902]$ | 严格递增 |
| $[1.0902,1.0926]$ | 主系数正 |
| $[1.0926,1.0931]$ | 严格递减 |
| $[1.0931,1.0958]$ | 主系数负 |
| $[1.0958,1.0963]$ | 严格递增 |
| $[1.0963,1.0970]$ | 主系数正 |

每个单调段两端异号，故恰有一个零点。下表是进一步隔离的根盒。对整个根盒分别比较实际源前缀与候选尾的首两槽。回解行的逐项权重和取 $J=16$，均有 $\Gamma<19/20$。以较高滞后稿的 $R_m$ 表示候选尾的尺度界，在每个盒中认证
$$
(1-\Gamma)|u_m|>R_m,\qquad
(1-\Gamma)|u_{m+1}|>\lambda e^{-a(\lambda-1)q_m^2}R_m .
$$
第二式用相邻槽的精确尺度比 $y_{m+1}e^{-S_{m+1}}/(y_m e^{-S_m})=\lambda e^{-a(\lambda-1)q_m^2}$，故所列符号是实际源和有界候选之差的符号。

| 主系数根盒 | $m$ | $d_m$ | $d_{m+1}$ |
| --- | --- | --- | --- |
| $(1.0872224889,1.0872224893)$ | 34 | $+$ | $-$ |
| $(1.0899364825,1.0899364830)$ | 32 | $-$ | $+$ |
| $(1.0928557063,1.0928557069)$ | 31 | $-$ | $+$ |
| $(1.0960059430,1.0960059436)$ | 33 | $+$ | $-$ |

故根盒中的相对误差无界，绝对误差也无界。盒外的主系数非零，两种误差都趋于无穷。切换点 $\mu_8$ 是 $\lambda^9=\lambda+1$ 在 $(1,\infty)$ 的唯一根。多项式端点判定 $\mu_8\in(1.085070245491,1.085070245492)$，该精确并列点位于主系数严格正的区间。它的实际轨道已经相对匹配失败，原单位误差也发散。交替常数的等号判据只应用于先通过相对匹配的真实轨道。

因此整个 $[\mu_8,\mu_7)$ 的两种一致性均排除。包根复算命令为 `python -B outputs/checks/A3_k_ge_8_certificate.py`。附件核验前序复算的 SHA-256 `d2a0db800b48a80c6a212bcdac36bb213976dfbbd6b87e0ecf572b8db8ede573`，复用区间算术，当前证书独立核查闭区间覆盖、四个根盒及两槽符号。

## 7. 首个待证共同零条件

连续排除区间推进到 $[\mu_8,8/5)$。剩余开放域是 $1<\lambda<\mu_8$，其中 $\mu_9$ 的单点排除已在近一稿中给出。对剩余的真实主系数零点，式 (8) 将候选进一步限制到 $u_\infty=V_\infty=0$。当前缺少的第一步，是在这些参数上排除这个共同零，或用实际 $\rho_m,\rho_{m+1}$ 证明式 (6) 中的交替投影或同向投影严格超过误差余量。若这些两槽条件仍留有候选，需要检查后续衔接坐标。若某个精确并列点通过相对匹配，须以原单位的交替常数另行判定。有限的 $k=8$ 证书不给出对其余近一档的共同非零界。
