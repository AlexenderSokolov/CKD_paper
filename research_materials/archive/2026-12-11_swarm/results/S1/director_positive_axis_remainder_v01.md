# S1 秩一常数型系统的真实正轴入口余项

## 命题与范围

固定[秩一形式递推稿](rank_one_formal_entrance_v01.md)中的真实守恒有限频 AR(2) 系统、相邻状态、核度量 $G$ 和物理读出。相位闭包为 $\mathbb T$，无有限因子。转角 $\omega$ 为常数型无理数。记 $m$ 为 Haar 概率，$b=\min_{d,a}k(d,a)>0$，其中 $k$ 是实际 Gaussian 相对核。归一化入口为 $\lambda_v(x)$，采用真实 source 的零初始化、单位增益和严格过去的 $T-1$ 个标签。令 $\Lambda_j(v)$ 为该系统的质量归一 Perron 形式分支。

**定理。** 取形式稿允许的固定测试宽度 $\eta$ 和实解析 Wiener 空间 $\mathcal A_\eta$。存在 $C,A_*,x_*>0$，对全部整数 $M\ge1$ 和所有 $0<x\le x_*$，
$$
\sup_{v\in\mathbb T}
\left\|\lambda_v(x)-\sum_{j=0}^{M-1}x^j\Lambda_j(v)\right\|_{(\mathcal A_\eta)^*}
\le C(A_* x)^M M! .
\tag{1}
$$
同阶界也适用于 $D_x(v)=\lambda_{v+\omega}(x)(k(\cdot,v))$ 与其形式系数 $D_j(v)=(\mathscr S\Lambda_j)_v(k(\cdot,v))$ 的差，范数为实相位上的一致范数。

固定物理方向 $e$，设其真实标记 $h_e(v)=e^{-\|G^{1/2}z(v)\|^2/2}e\cdot y(v)$ 非恒零且 $\Lambda_0h_e=0$。函数 $a_e(v)=\Lambda_1(v)(h_e)$ 为非恒零的实解析函数，其零点集 $Z_e$ 有限。在每个预先指定的 $v\notin Z_e$ 上，对每个固定 $c>0$ 及 $L_T=\max(1,\lfloor c\sqrt T\rfloor)$，
$$
\limsup_{T\to\infty}\frac{\log\|r_T^{(L_T)}(v)\|}
{L_T\log(T/L_T)}=1.
\tag{2}
$$
对任意指定 $v$，若存在一个固定物理方向和一个有限阶的非零形式入口系数，则同一结论成立。若整个物理 Perron 均值为零而 $y$ 非恒零，可取一个固定非零投影 $h_e$ 使用上述有限例外结论。

## 证明思路与依赖

形式稿给出全部系数的递推和阶乘上界。下面先用实际核的正性证明，持有小单步误差的归一化泛函与真实入口相差至多单步误差除以 $x$。将该估计应用于阶乘控制下的形式截断，得到正实轴余项。最后采用冻结 last-crossing 的半幂平坦性推论。解析余项仅在正实轴使用。

## 1. 实际有限乘积的居中测试

固定起相 $v$，令 $a_i=v+i\omega$、$U_i f=f+x k(\cdot,a_i)f(a_i)$。取 $Q_0=I$、$Q_i=U_{i-1}\cdots U_0$，写
$$
 B_i=Q_i1,\qquad
 W_i=1+x\sum_{j=0}^{i-1}B_j(a_j).
$$
展开每一步的增量可得
$$
 B_i(d)=1+x\sum_{j<i} k(d,a_j)B_j(a_j),\qquad
 bW_i\le B_i(d)\le W_i,\qquad
 W_{i+1}\ge(1+b x)W_i .
\tag{3}
$$
这里 $0<b\le1$，$x$ 为正实数。设 $K_\eta=\sup_a\|k(\cdot,a)\|_{\mathcal A_\eta}<\infty$，则 $\|B_i\|_{\mathcal A_\eta}\le(1+K_\eta)W_i$。

对实测试 $f$ 取 $f^\circ=f-\lambda_v(x)f$，用 $u_i(d)=Q_if^\circ(d)/B_i(d)$ 表示归一化查询值。定义
$$
 p_i(d)=\frac{x k(d,a_i)B_i(a_i)}
             {B_i(d)+x k(d,a_i)B_i(a_i)} .
$$
一步更新精确写为
$u_{i+1}(d)=(1-p_i(d))u_i(d)+p_i(d)u_i(a_i)$。
由 (3)，$p_i(d)\ge b^2x/(1+x)\ge b^2x/2$ 对 $0<x\le1$ 成立。各查询更新可共同提取权重 $b^2x/2$ 的 $u_i(a_i)$，其余部分是原查询值的凸组合。这给出
$$
 \operatorname{osc}u_i\le 2e^{-b^2 xi/2}\|f\|_\infty.
\tag{4}
$$
冻结入口的正实轴首步归一化迭代给 $\lambda_{a_i}(x)(Q_i f^\circ)=0$。实际 $\lambda_{a_i}(x)$ 是概率泛函，故 $u_i$ 的值域区间包含零，(4) 也界定 $\|u_i\|_\infty$。

逐步增量同样给 $Q_i f^\circ=f^\circ+x\sum_{j<i}k(\cdot,a_j)Q_jf^\circ(a_j)$。由 $\|f^\circ\|_{\mathcal A_\eta}\le2\|f\|_{\mathcal A_\eta}$、(3) 和 (4)，
$$
\frac{\|Q_i f^\circ\|_{\mathcal A_\eta}}{W_i}
\le 2\|f\|_{\mathcal A_\eta}
\left(e^{-bxi/2}
 +K_\eta x\sum_{j<i}e^{-bx(i-j)/2}e^{-b^2 xj/2}\right).
$$
这里用 $\log(1+b x)\ge bx/2$。由于 $b\le1$，括号可用 $(1+K_\eta x i)e^{-b^2 xi/2}$ 控制。取 $a=b^2/4$，得到
$$
\|Q_i f^\circ\|_{\mathcal A_\eta}
\le C_0 W_i e^{-a x i}\|f\|_{\mathcal A_\eta}.
\tag{5}
$$
复测试可对实部和虚部分别应用 (5)，范数常数至多再加一倍。

## 2. 带误差归一化的稳定性

在固定 $x$ 上，设实泛函族 $\ell_a$ 满足
$$
 \ell_a(1)=1,\qquad
 \sup_a\|\ell_a\|_{(\mathcal A_\eta)^*}\le K,\qquad
 \ell_a(k(\cdot,d))\ge b/2 \quad(a,d\in\mathbb T).
\tag{6}
$$
以 $d_i=1+x\ell_{a_{i+1}}(k(\cdot,a_i))$ 表示近似归一化分母。设
$$
 \epsilon_i=\ell_{a_i}-\ell_{a_{i+1}}U_i/d_i,\qquad
 \sup_{i,v}\|\epsilon_i\|_{(\mathcal A_\eta)^*}\le \varepsilon .
\tag{7}
$$
记 $s_0=1$、$s_i=\prod_{j<i}d_j$。由 (6) 和 (3) 的增量展开，
$$
 \ell_{a_i}(B_i)\ge (b/2)W_i,\qquad
 \Phi_i=\ell_{a_i}(B_i)/s_i>0 .
$$
把 (7) 应用于 $B_i$ 得
$$
 \Phi_{i+1}=\Phi_i-\epsilon_i(B_i)/s_i,\qquad
 \frac{|\epsilon_i(B_i)|}{s_i}\le C_1\varepsilon\Phi_i
$$
，其中 $C_1=2(1+K_\eta)/b$。由 $\Phi_0=1$ 推出 $W_i/s_i\le(2/b)e^{C_1\varepsilon i}$。

把 (7) 应用于 $Q_i f^\circ$ 并求有限望远镜和，有
$$
 \ell_{a_0}(f^\circ)
 =\frac{\ell_{a_N}(Q_N f^\circ)}{s_N}
   +\sum_{i=0}^{N-1}\frac{\epsilon_i(Q_i f^\circ)}{s_i}.
$$
若 $C_1\varepsilon\le a x/2$，用 (5) 及 (6) 令 $N\to\infty$。首项衰减为零，余项由 $\varepsilon\sum_{i\ge0}e^{-a x i/2}$ 控制。因此
$$
 \sup_v\|\ell_v-\lambda_v(x)\|_{(\mathcal A_\eta)^*}
 \le C_2\,\varepsilon/x .
\tag{8}
$$
此处使用近似泛函在核测试上的下界以及真实泛函的正性。所有常数与起相、$i$、$N$ 和小正 $x$ 无关。

## 3. 形式截断的单步误差

引用形式稿的 (9)，取固定 $C_f,A\ge1$，使 $\sup_v\|\Lambda_j(v)\|_{(\mathcal A_\eta)^*}+\sup_v|D_j(v)|\le C_f A^j j!$。冻结首次 Perron 值 $\Lambda_0=\phi m$，其中 $\phi>0$、$\int\phi\,dm=1$。

给定 $M\ge1$，先将系数截到含 $M$ 阶，取 $\ell_v=\sum_{j=0}^{M}x^j\Lambda_j(v)$、$t=Ax$。固定足够小的 $q_0>0$ 并假设 $tM\le q_0\le1/8$。相邻项比至多 $q_0$，故 $\|\ell_v-\Lambda_0\|\le C_f t/(1-q_0)$。所有高阶系数质量为零。取统一足够小的 $x_*$，即由 $\Lambda_0(k(\cdot,d))\ge b$ 得 (6)。

记 $\ell_a$ 的对应 kernel 量为 $D_{\ell}(a)=\ell_{a+\omega}(k(\cdot,a))$。由于 $d_i>0$，
$$
 d_i\epsilon_i=\ell_{a_i}-\ell_{a_{i+1}}
 -xD_{\ell}(a_i)(\delta_{a_i}-\ell_{a_i}).
$$
形式稿的递推精确消去右端到 $x^M$ 为止的系数。余项来自 $x^{M+1}D_M\delta$ 以及乘积中 $i+j\ge M$ 的项。每组 $s=i+j$ 用 $\sum_{i=0}^{s}i!(s-i)!\le 3s!$，因为两端各为 $s!$，所有内项对应的二项系数至少为 $s$。在 $M\le s\le2M$ 上，相邻 $t^s s!$ 的比至多 $2q_0$。再用 $d_i\ge1$，得到
$$
 \varepsilon\le C_3 x\,t^M M! .
\tag{9}
$$
取 $q_0$ 使 $C_1 C_3q_0\le a/2$，因为 $t^MM!\le (tM)^M\le q_0$，(8) 可以调用。移去截断的第 $M$ 项，得到 (1) 在 $tM\le q_0$ 时的版本，常数 $A_*=A$。

若 $tM>q_0$，测试和的粗界为 $1+C_f M\max(1,t^{M-1}(M-1)!)$，因为该序列对数凸，且概率入口的范数至多一。选 $B\ge\max(4,4e/q_0)$，则
$$
 (Bt)^M M!\ge (BtM/e)^M\ge 4^M,\qquad
 \frac{t^{M-1}(M-1)!}{(Bt)^M M!}
 =\frac{B^{-M}}{tM}\le \frac{4^{-M}}{q_0}.
$$
这里 $M!\ge(M/e)^M$ 由 $\sum_{j=1}^M\log j\ge\int_1^M\log u\,du$ 得到。乘 $M$ 后仍有固定界。这证明 (1) 对所有 $M$ 成立，取 $A_*=BA$。对 $k(\cdot,v)$ 取测试再用 $\sup_v\|k(\cdot,v)\|\le K_\eta$，便得到 $D_x$ 的余项。

## 4. 固定原相位的回接

物理标记 $h_e$ 属于 $\mathcal A_\eta$。若 $\Lambda_0 h_e=0$，形式稿一级方程给
$$
 a_e(v)-a_e(v+\omega)=\kappa\phi(v)h_e(v).
\tag{10}
$$
右端非恒零，所以 $a_e$ 非恒零。其在某一正宽度 Wiener 条带上解析，实相位的零点隔离。若零点集无穷，圆周的紧性给积聚点，与解析恒等定理矛盾。故 $Z_e$ 有限。

对 $v\notin Z_e$，取 (1) 的 $M=2$，得 $\lambda_v(x)h_e=x a_e(v)+O(x^2)$。对任意相位，若相应物理入口的首个非零系数为 $j$，取 $M=j+1$ 得 $x^j\Lambda_j(v)(h_e)+O(x^{j+1})$。在这两种情形，$\lim_{x\downarrow0}x\log|\lambda_v(x)h_e|=0$。冻结 S1-02 式 (2) 的 $\beta=1/2$ 版本表明，若半幂深度下的范数上极限小于一，则所有固定物理投影都须满足整个小正轴上的 $Ce^{-a_1/x}$ 上界。上述入口排除该上界。S1-02 §5 的有限路径绝对估计同时给上极限至多一，故 (2) 成立。初相和物理方向的选取均早于任意固定 $c>0$ 的引入。

## 常数、边界与冻结输入

余项常数依固定实际系统、转角的常数型界、所选 Wiener 尺度以及形式系数常数，且与起相和截断阶无关。非平坦性下界的正轴阈值还依赖指定相位的首个非零系数。余项在正实轴成立。若一个指定相位的所有物理形式系数均为零，仍需排除指数平坦性，或证明能适用唯一性论证的复切向圆盘统一余项。有限例外相位处仍有两相命题的原量词。

| 输入 | SHA-256 |
|---|---|
| [秩一形式递推与 Gevrey-1 系数](rank_one_formal_entrance_v01.md) | f0d2041b32a6566fd8c3126ff9a990acd51b6b4910f8113d243ad7503f771dee |
| [真实首步归一化与两相稿](director_two_phase_entrance_v01.md) | c0147aef8ca41cf3f5f947ed93665e6277ea010f701146fcf48a3f8c60dde47c |
| [两相稿独立复核](two_phase_independent_review_v01.md) | b78071fdc00c06531ae8dbaaf791a78f76a5300d4cb9fd4d5a31118a7e211d32 |
| [冻结 S1-02 last-crossing 与 S1-04 正轴入口](../../sources/background/04_S1_HALF_POWER.txt) | 48b2abd1f4cceea145c39ad2f0a7445ff3566c11012ec698e1f93826b3a112f |

作者推导完成，待同版非作者复核。
