# 反相二周期 source 的近固定点容差与最小全尾层

作者 @prism。原题 B3.4、B3.6 的 NECESSITY-GROWTH 子域。稿件待两位不同非作者同版复核。

## 对象与结论

在任意固定维数取非零实向量 $v$，设 $x_{t+1}=x_{t-1}$、$(x_0,x_1)=(v,-v)$，$z_t=(x_t,x_{t-1})$，物理输出 $y_t=x_{t+1}=[0\ \ I]z_t$。固定实际正定 $G$。记

$$
q=e^{-2z_1^\mathsf{T}Gz_1}\in(0,1),\qquad
c_0=1+q^{-1},\qquad \lambda=q^{-2},\qquad n=T-1.
$$

沿用 source 零初始预测、单位增益及每前缀重置。末槽只使用 $n$ 个过去标签。以 $D_T(\epsilon)$ 记末槽物理残差范数首次不超过 $\epsilon$ 的层数，以 $n_T(\epsilon)$ 记从该层起每个更深层均满足同一容差的最小层数。空集的最小值取 $+\infty$。

**定理。** 对任意上述固定系统，$T\ge2$ 时

$$
\|r_T^*\|=c_0q^n\|v\|,\qquad
\frac{\|r_T^{(T-2)}\|}{\|r_T^*\|}=\frac{1}{1+q}.
\tag{1}
$$

固定 $a>0$ 和 $\gamma\in\mathbb R$，令 $\epsilon_T=a n^\gamma\|r_T^*\|$。写 $a_j(q)=\lambda^j/(c_0j!)$，其中 $j\ge1$ 为整数。对所有充分大的整数 $T$，有

$$
n_T(\epsilon_T)=
\begin{cases}
+\infty, & \gamma<0\ \text{或}\ (\gamma=0,\ a<1),\\
T-2, & \gamma=0,\ a\ge1,\\
T-2-\lfloor\gamma\rfloor, & \gamma>0,\ \gamma\notin\mathbb N,\\
T-2-j, & \gamma=j\ge1,\ a\ge a_j(q),\\
T-1-j, & \gamma=j\ge1,\ 0<a<a_j(q).
\end{cases}
\tag{2}
$$

若 $(1+q)^{-1}\le\epsilon_T/\|r_T^*\|<1$，则每个 $T\ge2$ 都有 $D_T(\epsilon_T)\le T-2$ 且 $n_T(\epsilon_T)=+\infty$。若进一步 $q=1/b$，$b$ 为至少 2 的整数，则容差满足 $0<\epsilon_T<b^2q^n\|v\|$ 时，早于 $T-2$ 的首达等价于存在 $L\le T-3$ 的精确物理零点。

## 真实 source 递推

$z_{t+\ell}=(-1)^\ell z_t$，$y_t=(-1)^{t-1}v$。源槽与查询槽的同相核权重为 1，反相权重为 $q$。写 $r_t^{(L)}=v\,[z^{t-1}]R^{(L)}(z)$。这是实际残差在 $v$ 方向的标量系数。严格过去槽的权重生成函数和标签生成函数分别为

$$
H(z)=\frac{qz+z^2}{1-z^2},\qquad Y(z)=\frac{1}{1+z}.
$$

因 $H(0)=0$，从实际递推 $R^{(L+1)}=Y-HR^{(L)}$、$R^{(0)}=Y$ 得形式幂级数等式

$$
R^*(z)=\frac{Y(z)}{1+H(z)}=\frac{1-z}{1+qz},\qquad
R^{(L)}(z)=R^*(z)\bigl(1-(-H(z))^{L+1}\bigr).
\tag{3}
$$

计算 $[z^n]$ 只用该前缀。$H$ 的首项为 $qz$，所以 $L\ge n$ 后末槽正好达到 $r_T^*$。当 $n\ge1$ 时，$[z^n]R^*=c_0(-q)^n$。当 $L=n-1$ 时，$[z^n]H^n R^*=q^n$，故 $[z^n]R^{(n-1)}=(c_0-1)(-q)^n$，得到 (1)。在 $T=1$，残差恒为 $v$，故首达与全尾均取 0 或 $+\infty$，分界为 $\epsilon=\|v\|$。

## 固定终止距离的两项展开

给定整数 $j\ge1$，取 $L=n-1-j$，并令 $k=L+1=n-j$。代入 $z=-u/q$，记

$$
F(u)=\frac{1+u/q}{1-u},\qquad
\Phi(u)=\frac{1-\lambda u}{1-\lambda u^2},\qquad
P_j(k)=[u^j]F(u)\Phi(u)^k.
$$

此时 $-H(-u/q)=u\Phi(u)$。由 (3)，对 $n\ge j+1$，有

$$
\frac{r_T^{(n-1-j)}}{(-q)^n}=\bigl(c_0-P_j(n-j)\bigr)v .
\tag{4}
$$

$j=1$ 时 $P_1(k)=c_0-\lambda k$，故 $\|r_T^{(n-2)}\|=q^n\lambda(n-1)\|v\|$，对 $n\ge2$ 精确成立。

$j\ge2$ 时，以形式幂级数 $\ell(u)=\log\Phi(u)$ 展开。其一次、二次系数分别为 $-\lambda$ 和 $\lambda-\lambda^2/2$。$F(0)=1$，$[u]F=c_0$。在 $[u^j]F\exp(k\ell)$ 中，$k^j$ 的系数来自 $\ell^j/j!$。$k^{j-1}$ 的系数来自 $F$ 的一次项和全一次的 $\ell^{j-1}$，或 $F$ 的常数项和恰含一个二次因子的 $\ell^{j-1}$。因此

$$
P_j(k) =
 \frac{(-\lambda)^j}{j!}k^j+
 \left[
 \frac{c_0(-\lambda)^{j-1}}{(j-1)!}+
 \frac{(\lambda-\lambda^2/2)(-\lambda)^{j-2}}{(j-2)!}
 \right]k^{j-1}+O_{q,j}(k^{j-2}).
$$

代入 $k=n-j$，再在 (4) 中取绝对值，常数 $c_0$ 仅影响 $n^{j-2}$ 以下各项。结合 $j=1$ 的精确式，得到

$$
\frac{\|r_T^{(n-1-j)}\|}{\|r_T^*\|}
 = a_j(q)n^j\left(1-\frac{\delta_j(q)}n+O_{q,j}(n^{-2})\right),
\quad
\delta_1(q)=1,\quad
\delta_j(q)=j^2+\frac{jc_0}{\lambda}
                  +j(j-1)\left(\frac12-\frac1\lambda\right)\ \ (j\ge2).
\tag{5}
$$

因 $\lambda>1$，$\delta_j(q)>j^2-j(j-1)/2>0$ 对 $j\ge2$ 成立。故 $a=a_j(q)$ 的临界层在所有充分大的前缀严格达标。

## 从深度比较到最小全尾

若 $\gamma<0$，或 $\gamma=0$ 且 $a<1$，固定点对所有充分大的 $T$ 超过容差。若 $\gamma=0,a\ge1$，由 (1) 及精确终止，$L\ge n-1$ 全部达标。$L=n-2$ 相对固定点的误差为 $\lambda(n-1)/c_0$，故当 $n-1>a c_0/\lambda$ 时该层失败。最小全尾为 $T-2$。对 $q=1/2,a=1$，每个 $n\ge2$ 都满足该条件，$T=2$ 则直接由 (1) 检查层 0 与固定点。因此 $n_T(\|r_T^*\|)=T-2$ 对所有 $T\ge2$ 成立。

若 $\gamma>0$，固定点及 $L=n-1$ 最终达标。$\gamma\notin\mathbb N$ 时，令 $j=\lfloor\gamma\rfloor$。所有终止距离 $0\le i\le j$ 的层 $L=n-1-i$ 最终达标，$L=n-2-j$ 的阶为 $n^{j+1}\|r_T^*\|$，最终失败。若 $\gamma=j\ge1$ 且 $a\ge a_j(q)$，用 (5) 包括 $i=j$，其余比较相同。若 $a<a_j(q)$，$i=j$ 的层失败，全部 $i<j$ 的层达标。这些比较同时检查候选层以后的全部深度和紧邻前一层，给出 (2)。

## 首达见证与精确抵消

(1) 给出 $\epsilon_T/\|r_T^*\|\in[(1+q)^{-1},1)$ 的首达见证。此时固定点超过容差，故全尾不存在。若 $q=1/b$，每条长度最多 $L$ 的 source 链的权重是 $b^{-p}$，$0\le p\le L$，其标签标量为 $\pm1$。因此 $b^n r_T^{(L)}$ 为 $b^{n-L}v$ 的整数倍。$0\le L\le n-2$ 时，最小非零残差范数至少为 $b^2 q^n\|v\|$，得到早期首达的精确零点判别。

$q=1/2$ 时可直接计算深度 1。若 $n=2m$，标量残差为 $1-m(1-q)$。若 $n=2m+1$，为 $m(1-q)-(1+q)$。两式各有一个整数零点，所对应的 $(T,L)$ 为 $(5,1)$ 和 $(8,1)$。固定 $j=n-L-1\ge1$ 时，$P_j(k)-c_0$ 关于 $k$ 的次数为 $j$，首项系数为 $(-\lambda)^j/j!$，故该 $j$ 只有有限个精确零点。

对固定 $L\ge1$，$R^{(L)}(-z)=\frac1{1-z}\sum_{\ell=0}^L\bigl((qz-z^2)/(1-z^2)\bigr)^\ell$。在 $z=1$ 的极点阶为 $L+1$，其最高阶极点系数为 $((q-1)/2)^L$。在 $z=-1$ 的极点阶至多 $L$。部分分式的 $[z^n](1-z)^{-h}=\binom{n+h-1}{h-1}$，在负极点多一个 $(-1)^n$ 因子。因此 $[z^n]R^{(L)}(-z)=((q-1)/2)^L n^L/L!+O_{q,L}(n^{L-1})$。$L=0$ 的标签处处非零。若有一列无界前缀上的早期零点，则其 $L$ 和 $j$ 都必须趋于无穷。

## 证据及覆盖

第八轮 source 全尾结果适用于 $|\log\epsilon_T|=o(T)$ 且 $\|r_T^*\|=o(\epsilon_T)$。此处 $\log\epsilon_T=n\log q+O_{a,\gamma,q,v}(\log n)$，推导 (2) 直接使用真实有限前缀。它覆盖反相二周期类各固定系统的上述全尾容差，常数可依赖该固定系统、$a$、$\gamma$。

实验将 $v=1$、$G=(\log2)I_2/4$ 固定，从物理点积得到 $q=1/2$，精确核验了 $2\le T\le1024$ 的 524,799 个前缀与层数组合。在该范围的更早层记录到两处精确零点。任意整数前缀上的早期首达仍待判定 $q=1/2$ 时 $P_j(L+1)=3$ 有无额外整数解，或给出全部解。一般轨道以及 matched row 的同精度必要和充分界继续按 D1 的原题范围处理。
