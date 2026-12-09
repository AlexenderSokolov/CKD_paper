# C4.1 完整球壳的一次目标与径向范数

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。对应冻结 C4 合同。当前为待双重非作者复核的作者稿。

固定实值 AR(2)、$G\succ0$、白化坐标 $w=G^{1/2}z$ 和实际 $W_g=BG^{-1/2}\pi_1$。状态空间维数 $p$ 在真实状态拼接中为偶数。下列径向等式对任意整数 $p\ge1$ 成立。设
$$
s_j=\frac{j+(-1)^j/4}{\rho},\qquad j\ge1,\quad \rho>0,
$$
并令 $S_\rho$ 为全部半径 $\sqrt{s_j}$ 的完整球面上指数核特征的闭张成。奇数 $j=2n+1$ 给 $(2n+3/4)/\rho$，偶数 $j=2n+2$ 给 $(2n+9/4)/\rho$，两列均从 $n=0$ 起。最小平方半径为 $3/(4\rho)$。

## 径向向量

设 $e\in\mathbb R^p$ 为单位向量，$L_e(w)=e\cdot w$，$R_k(w)=L_e(w)(w\cdot w)^k$。指数 Fock 的齐次多项式配对满足 $\langle w^\alpha,w^\beta\rangle=\alpha!\mathbf1_{\alpha=\beta}$，由核的多项式展开直接得到。乘以 $w\cdot w$ 的伴随为 Laplace 算子 $\Delta$。直接微分给
$$
\Delta R_k=4k(k+p/2)R_{k-1}\quad(k\ge1),\qquad\|R_0\|^2=1 .
$$
故在互相正交的次数 $2k+1$ 上，
$$
\|R_k\|^2=4^k k!(p/2+1)_k,\qquad
\|L_e(w)F(w\cdot w)\|^2=\sum_{k\ge0}|a_k|^2 4^k k!(p/2+1)_k
$$
当 $F(s)=\sum a_ks^k$。右侧有限时，Fock 评价级数在实紧集绝对一致收敛。并且对任意复 $s$，因 $(p/2+1)_k\ge k!$，
$$
|F(s)|\le\|F\|_{{\rm rad},p}
\left(\sum_{k\ge0}\frac{(|s|/2)^{2k}}{(k!)^2}\right)^{1/2}
\le\|F\|_{{\rm rad},p} e^{|s|/2}.
$$
第二步将非负对角项作为 $(\sum_k (|s|/2)^k/k!)^2$ 的子和，故该级数定义整函数。

## 从一般 Fock 正交函数提取角次数一

记 $P$ 为次数 $2k+1$ 的齐次多项式，$\omega$ 为单位球面均匀方向。对标准高斯 $\xi$，由分部积分及偶次高斯矩展开，
$$
\mathbb E[L_e(\xi)P(\xi)]
=\mathbb E[\partial_e P(\xi)]
=\frac{\Delta^k\partial_e P(0)}{2^kk!}
=\frac{\langle P,R_k\rangle}{2^kk!}.
$$
其中 $\mathbb E[X^{2m}]=(2m)!/(2^m m!)$、奇次矩为零，逐坐标乘积和多项式展开给中间等式。令 $\xi=R\omega$，半径和方向独立，$\mathbb E R^{2k+2}=2^{k+1}(p/2)_{k+1}=p2^k(p/2+1)_k$。于是
$$
p\int L_e(\omega)P(\omega)\,d\sigma(\omega)
=\frac{\langle P,R_k\rangle}{4^kk!(p/2+1)_k}.
$$
偶次数的积分为零。将任意实 Fock 元素 $h$ 正交投影到 $\{R_k:k\ge0\}$ 的闭线性张成，右式给出投影各系数 $a_k$，投影范数至多 $\|h\|$。逐壳在半径 $r$ 上积分 $\sum_m h_m(r\omega)$ 合法，因为 Cauchy–Schwarz 给全级数的绝对和至多 $\|h\|e^{r^2/2}$，同式用于剩余张量给一致尾界。得到 $p\int L_e(\omega)h(r\omega)\,d\sigma=rF(r^2)$。若 $h\perp S_\rho$，每个壳上 $h$ 均为零，故对应 $F(s_j)=0$，而 $F(0)=\langle h,L_e\rangle$。

因此单位一次目标 $L_e$ 的平方缺口为
$$
G_\rho^2
=\sup_{\substack{F\ne0,\ \|F\|_{{\rm rad},p}<\infty\\ F(s_j)=0\ (j\ge1)}}
\frac{|F(0)|^2}{\|F\|_{{\rm rad},p}^2},
$$
空上确界取零。证明用正交投影的对偶范数刻画。上段提取保持分子、缩小分母，反向把任意可行 $F$ 提升为 $L_e(w)F(w\cdot w)$。球面旋转使 $G_\rho$ 与 $e$ 无关。对 $W_g$ 的每个非零行取对应实际一次向量，按行平方求和给总静态平方缺口为 $\|W_g\|_{\rm HS}^2 G_\rho^2$，零行贡献为零。这也含 $W_g=0$。
