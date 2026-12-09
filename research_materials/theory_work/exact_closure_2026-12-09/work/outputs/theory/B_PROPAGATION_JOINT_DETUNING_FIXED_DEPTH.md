# BP.3 四相位联合失谐的固定深度极限

作者 @prism。使用第一层联合失谐稿的实际 AR(2) 家族、度量 $G=\operatorname{diag}(2,1)$ 与四阶失谐商。BP.3 题哈希 3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe；第一层稿 SHA-256 7d078823647343f7b04dcdccd361d7685cdc3c4d2b32157cb858bf364a26798a。设 $m$ 经过 4 的正倍数，根的失谐 $\beta_p=\pi/2-\alpha_p$ 满足 $m\beta_p\to c\ge0$。对每个 $c\ge0$ 都可取整数 $p=p(m)$（$c>0$ 时取 $p/m\to1/c$，$c=0$ 时取 $p/m\to\infty$）。

令 $z_r(u)=(\cos(r\pi/2-cu),\sin(r\pi/2-cu))$，$q_{rk}(u,v)=\exp(z_r(u)^\top Gz_k(v)-z_k(v)^\top Gz_k(v))$。连续因果算子和第一层输入为
$$
(\mathcal A_c f)_r(u)=\frac{\sum_k\int_0^u q_{rk}(u,v)f_k(v)\,dv}{\sum_k\int_0^u q_{rk}(u,v)\,dv},
\qquad
h_{c,r}(u)=\frac{4g_c(u)}{\sum_k\int_0^u q_{rk}(u,v)\,dv},
$$
其中 $g_c(u)=(1-e^{-4icu})/(4ic)$ 对 $c>0$，$g_0(u)=u$。在 $u=0$ 将每个积分的变量换为 $v=us$，约掉分子分母公共因子 $u$ 后连续延拓。设 $V_0=0$，$V_{j+1}=V_j-\mathcal A_c V_j+h_c$。

**固定层的实际极限。** 令 $v_{m,j}=(I-U^j)Q^{-1}b_p$，其中 $b_{p,t}=(\lambda_p^{4(t-1)}-1)/(\lambda_p^4-1)$，并沿实际因果前缀计算。对每个固定 $j$ 与 $\epsilon>0$，在 $\epsilon m\le t\le m$ 上，$v_{m,j,t}-V_{j,(t-1)\bmod4}((t-1)/m)$ 一致趋零。对末槽 $t=m+r$，固定整数 $r\ge0$ 时，极限为 $V_{j,(r-1)\bmod4}(1)$。

由 $I-U=D^{-1}Q$，实际递推为 $v_{m,j+1}=v_{m,j}-A v_{m,j}+D^{-1}b_p$。第一层稿的状态一致逼近与按相位分组的 Riemann 和在 $t\ge\epsilon m$ 上一致适用。可用同一个模连续性界控制所有部分和的网格误差，分母除以 $m$ 有统一正下界。几何和说明 $b_{p,t}/m$ 一致趋于 $g_c((t-1)/m)$，且模恒不超过 $(t-1)/m$。所有轨道的核有共同正下界，故第一层输入在全网格上一致有界。由 $\|A\|_\infty=1$ 得每个固定 $j$ 的实际响应一致有界，连续递推也有同样的有限层性质。

归纳时，取 $0<\delta<\epsilon$。在查询 $t\ge\epsilon m$ 上，历史 $s<\delta m$ 的实际加权贡献与连续积分贡献各至多 $C_j\delta/\epsilon$，因为核与输入均有界且因果分母有线性下界。其余历史用上一层在 $s\ge\delta m$ 上的一致收敛，以及按相位分组的 Riemann 和。先令 $m\to\infty$，再令 $\delta\downarrow0$，完成归纳。对有限个 $t=m+r$，用同样的归纳，同时补上的有限个来源总质量为 $O(m^{-1})$。这给出固定深度极限；层数随 $m$ 增长时需要额外控制。

**首层零值与第二层非零。** 令 $c=\pi/2$。此时 $g_c(1)=0$，故四个末槽相位的 $V_{1,r}(1)$ 均为零。但 $\operatorname{Im} g_c(v)=-\sin^2(\pi v)/\pi$，在 $0<v<1$ 严格为负。由于 $q_{rk}>0$，$\operatorname{Im}V_{2,r}(1)=-(\mathcal A_c\operatorname{Im} h_c)_r(1)>0$。还可用 $e^{-4}\le q_{rk}\le e^{1/2}<2$，只积分 $1/4\le v\le3/4$，得该虚部至少为 $e^{-4}/(16\pi)$。这说明零末槽输入只消去第一层的直接响应，第二层已读取前缀内部的非零输入。

运行 99aba1d6-518f-49ac-96ac-db2b9b526ed8 的 256 层浮点诊断显示，$c=\pi/2$ 的两轴观测峰值约为 3.66967、4.63300，峰值层位为 9、11；$c=0.5$ 的第一轴观测峰值在第 68 层。最高两阶网格的最大响应差小于 $2.27\times10^{-13}$。这些是数值诊断值，固定层收敛证明与第二层正下界独立于网格。

