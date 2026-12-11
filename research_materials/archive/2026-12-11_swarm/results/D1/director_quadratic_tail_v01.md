# D1｜两种奇偶分支的二次前缀尾

**命题。** 固定反相二周期 source 与 $q=1/2$。设 $n=T-1$。对全部整数 $L\ge13$ 和 $n\ge48L^2$，真实末槽残差非零。论证使用 [奇分支大根 v01](cobalt_large_root_v01/proof_v01.md) 的极点系数界及根的严格定位，SHA-256 为 6f68877edd8897a13a1723a67f9a0fbaa67e5080e4317b4bb8d68f50e41f37df。本命题作者为本轮主控，待独立复核。

## 从系数界控制两支

沿用 v01 的实多项式 $A_L(n),B_L(n)$。去符号后的真实两支分别为 $A_L+B_L$ 和 $A_L-B_L$。置
$$
W=8L^2,\qquad N=\frac{L3^L}{2},\qquad \rho=\frac WN=\frac{16L}{3^L}.
$$
首项系数满足 $\beta_L/\alpha_L=N$，所以 $\alpha_L,\beta_L$ 同号。由 v01 的系数估计 $|a_j|,|b_j|\le4W^j$，对实 $n>W$ 有
$$
A_L(n)=\alpha_L n^L(1+u_n),\qquad
B_L(n)=\beta_L n^{L-1}(1+v_n),\qquad
|u_n|,|v_n|\le \varepsilon_n:=\frac{4W}{n-W}.
$$
若 $n\ge6W=48L^2$，则 $\varepsilon_n\le4/5$。因而 $A_L,B_L$ 严格同号，偶分支非零。

## 奇分支在根区以下的符号

写
$$
F_L(n)=\frac{A_L(n)-B_L(n)}{\alpha_L n^{L-1}}
=n(1+u_n)-N(1+v_n).
$$
从 $L=13$ 开始有 $\rho<1/64$。确切地，$\rho_{13}=208/1594323<1/64$，且 $\rho_{L+1}/\rho_L=(L+1)/(3L)<1$。故 $N>64W$，区间 $[6W,N/2]$ 非空。对其上的实 $n$，
$$
F_L(n)\le n(1+\varepsilon_n)-N(1-\varepsilon_n)
=\frac{n^2+(3W-N)n+5NW}{n-W}.
$$
分子是关于 $n$ 的凸二次式。在 $6W$ 处等于 $54W^2-NW<0$，在 $N/2$ 处等于 $-N^2/4+13NW/2<0$。凸性给出区间内处处为负，故奇分支在 $[6W,N/2]$ 无根。

## 奇分支从 $N/2$ 起的唯一根

对 $n\ge N/2$，记 $\eta=W/n\le2\rho<1/32$。逐项微分归一化多项式，并分别求和 $(j-1)\eta^j$ 和 $j\eta^j$，得
$$
|F_L'(n)-1|
\le 4\frac{\eta^2+(N/n)\eta}{(1-\eta)^2}
\le \frac{260}{961}<\frac12.
$$
因此 $F_L$ 在 $[N/2,\infty)$ 严格递增。v01 已在 $n\ge N$ 给出一个实根，其在 $m=(n-1)/2$ 坐标中的位置严格属于 $(m_{\mathrm{pred}}-1/12,m_{\mathrm{pred}})$。由单调性，它仍是扩大区间的唯一实根。v01 的显式中心 $m_{\mathrm{pred}}=(3L3^L+8L^2+20L-1)/12$ 属于 $(1/12)\mathbb Z$，所以该开区间没有整数 $m$。这排除了此区所有实际奇槽的整数零点。

连同通过双审的 $3\le L\le128$ 全整数前缀结论，任一仍未排除的整数零点只能位于 $L\ge129$、$T\le48L^2$。这里给出的是余域上界，余域内的逐整数符号还需进一步研究。
