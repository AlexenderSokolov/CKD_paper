# C2.6 实际均方率的截断逆矩与对数下界

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本稿推进 [均匀球最优幂指数](C2_sharpness.md)。仍有一个对数阶的间隙。两份非作者审查尚未完成。

固定 $p=2d\ge2$、$R=R_0>0$ 和任一真实物理非零一次目标。使用同一均匀白化球的独立单行重启，原零初值和单位增益。记 $h_N=a_N/a_0$。方向归约及非交换二阶矩式同上稿。在每个固定系统内，下列常数只依赖 $p,R$：
$$
h_N=O\!\left(\frac{(\log N)^{p+2}}{N(\log\log N)^{p+2}}\right),\qquad
h_N\ne o\!\left(\frac{(\log N)^{p+1}}{N(\log\log N)^{p+2}}\right).
$$
第一条全大整数成立。第二条给正的上极限，未声称逐整数的同级下界。

## 球上多项式的两个有效评价界

将均匀球径向写成 $u=\|w\|^2/R^2$，密度 $du^{d-1}$，第一因子 $d$ 是维数的一半。对 $j\ge0$，定义
$$
Q_j(u)=\frac{u^{-d}}{j!}\frac{d^j}{du^j}
       [u^{j+d}(1-u)^j] .
$$
展开括号可见它是次数 $j$ 的多项式，常数项 $\binom{j+d}{d}$，首项系数 $(-1)^j\binom{2j+d}{j}$。对任一次数小于 $j$ 的多项式，按权 $u^d$ 积分，分部积分 $j$ 次后为零，边界导数因 $u^{j+d}(1-u)^j$ 的相应零阶而为零。对 $Q_j$ 自己同样算得
$$
\int_0^1u^d Q_j(u)^2\,du
=\binom{2j+d}{j}\int_0^1u^{j+d}(1-u)^j\,du
=\frac1{2j+d+1}.
$$
最后等式来自整数 Beta 积分。记 $\mathcal L_m=\sum_{j=0}^m(2j+d+1)\binom{j+d}{d}^2$，则 $\mathcal L_m\asymp_d(m+1)^{p+2}$，由逐项的阶乘乘积和半数末项下界。对次数至多 $m$ 的一元多项式 $Q$，Cauchy–Schwarz 给 $|Q(0)|^2\le\mathcal L_m\int_0^1u^d Q(u)^2du$。

对总次数至多 $m$ 的实白化多项式 $P$，在每个半径上正交提取单位方向 $e$ 的一次角分量。该分量为 $(e\cdot w)Q(u)$，其中 $\deg Q\le\lfloor(m-1)/2\rfloor$，且 $Q(0)=\partial_e P(0)$。验证可对每个齐次项取球面平均 $p\int(e\cdot\omega)P(r\omega)d\sigma$，偶数项取消，奇数项各给一个径向幂。该正交提取缩小均匀球 $L^2$ 范数，目标分量平方范数为 $(R^2/2)\int_0^1u^d Q(u)^2du$。于是
$$
|\partial_e P(0)|^2\le (2/R^2)\mathcal L_{\lfloor(m-1)/2\rfloor}\|P\|_{L^2(U_R)}^2
\quad(m\ge1).
$$

另一方面，均匀 $p$ 维单位球是单位球面 $S^{p+1}\subset\mathbb R^{p+2}$ 的前 $p$ 坐标边缘。证明用归一化独立高斯：前 $p$ 和后两个坐标平方和独立，变量变换为总和与比值后，比值密度为 $du^{d-1}$，前 $p$ 个坐标的角均匀且独立。把 $P$ 以该边缘映射提升到球面，$\|P\|_{L^2(U_R)}$ 保持。球面上次数至多 $m$ 的多项式限制空间是旋转不变的，任一正交基的平方和对评价位置恒定，积分等于空间维数。消去最后坐标的平方后，剩下次数至多 $m$ 的前 $p+1$ 变量多项式及最后坐标乘次数至多 $m-1$ 的多项式，因此维数至多 $2\binom{m+p+1}{p+1}$。评价的 Cauchy–Schwarz 给
$$
\max_{\|w\|\le R}|P(w)|^2
\le 2\binom{m+p+1}{p+1}\|P\|_{L^2(U_R)}^2 .
$$
该式包括球面边缘。

## 截断逆矩沿实际二阶递推传播

令 $\delta\in(0,1]$，取最小整数 $m\ge\max(1,\lceil2R^2\rceil)$ 满足 $2R^{2(m+1)}/(m+1)!\le\delta$。对任意 Fock 向量 $f$，将 $F_f(w)=\langle f,\Phi(w)\rangle$ 截至总次数 $m$ 得 $P_f$，则
$$
\|F_f-P_f\|_\infty\le\sqrt\delta\|f\|,\qquad
\|P_f\|_{L^2(U_R)}
\le e^{R^2/2}\|\mathsf C^{1/2}f\|+\sqrt\delta\|f\|.
$$
第一式用阶乘比率和 Cauchy–Schwarz 控制完整尾，第二式用归一化特征和协方差定义。目标的一次系数由 $P_f$ 保留。上两条多项式评价界分别给
$$
|\langle g_e,f\rangle|^2\le J_\delta\langle f,(\mathsf C+\delta I)f\rangle,\qquad
|\langle \nu(w),f\rangle|^2\le K_\delta\langle f,(\mathsf C+\delta I)f\rangle ,
$$
其中可取 $J_\delta=(4/R^2)e^{R^2}\mathcal L_{\lfloor(m-1)/2\rfloor}$，以及
$K_\delta=2(e^{R^2/2}\sqrt{2\binom{m+p+1}{p+1}}+1)^2$。目标式来自 $(x+y)^2\le2x^2+2y^2$，样本式先对 $P_f$ 用边缘评价，另加尾部 $\sqrt\delta\|f\|$。令 $H_\delta=(\mathsf C+\delta I)^{-1}$。对 $f=H_\delta g_e$ 及 $f=H_\delta\nu(w)$ 代入，分别给对应负矩上界 $J_\delta,K_\delta$。

真实递推仍是 $Q_{n+1}=\mathbb E[PQP]$，令 $d_n=a_n-a_{n+1}=\operatorname{tr}(\mathsf C Q_n)$。展开有界 $H_\delta$，丢弃非正的 $-2\mathsf C H_\delta$，得
$$
\operatorname{tr}(H_\delta Q_{n+1})\le
\operatorname{tr}(H_\delta Q_n)+K_\delta d_n,
\qquad \operatorname{tr}(H_\delta Q_n)\le a_0(J_\delta+K_\delta)=:b_\delta.
$$
迹配对合法因为 $Q_n$ 正迹类、$H_\delta$ 有界且样本归一。对同一正谱测度应用 Cauchy–Schwarz，$a_n^2\le b_\delta(d_n+\delta a_n)$。于是
$a_{n+1}\le(1+\delta)a_n-a_n^2/b_\delta$。令 $v_n=(1+\delta)^{-n}a_n$，可用倒数递推得到 $v_N\le (1+\delta)b_\delta/N$ 对 $N\ge1$ 成立；若某一步为零，随后的误差都为零。取 $\delta=(1+N)^{-1}$，得到 $a_N\le e b_\delta/N$。在固定 $R$ 下由 $\log k!=k\log k-k+O(\log k)$（对 $\log x$ 的相邻整数积分比较）得 $m=O_R(\log N/\log\log N)$，给所报全 $N$ 的上界。

## 必要对数量级的子序列下界

设 $g$ 为单位一次方向。令 $H_m(u)=\sum_{j=0}^m(2j+d+1)Q_j(0)Q_j(u)$，取 $P_m(w)=w_1H_m(u)/\mathcal L_m$。于是 $\langle g,P_m\rangle=1$，且
$$
\|\mathsf C^{1/2}P_m\|^2\le R^2/(2\mathcal L_m)
=O_{p,R}\bigl((m+1)^{-p-2}\bigr).
$$
幂系数展开为 $(-1)^k\binom jk\binom{j+d+k}{j}$，因而其绝对值至多 $2^{3m+d}$ 对 $j,k\le m$。结合有限和、因子 $R^{-2k}$ 和径向权重，得 $\log(1+\|P_m\|^2)=O_{p,R}(m\log(m+1))$。

反设 $h_N=o(G(\log N)/N)$，其中 $G(t)=t^{p+1}/(\log t)^{p+2}$ 在大 $t$ 定义。由均值 Jensen 下界和 $N=\lfloor1/\lambda\rfloor$ 时 $(1-\lambda)^{2N}\ge1/16$，单位目标谱质量满足 $\xi([0,\lambda])=o(\lambda G(\log(1/\lambda)))$。层饼及 $G$ 最终单调给
$$
\int_{(\lambda,1]}s^{-1}\,d\xi(s)=o(tG(t)),\qquad t=\log(1/\lambda).
$$
确实，积分的变动部分至多 $\int_\lambda^1 s^{-2}\xi([0,s])ds$；把足够小的 $s$ 换元为 $u=\log(1/s)$ 后，其上界可取任意小的常数乘 $\int^t G(u)\,du\le t G(t)$，其余区间贡献有界。

设 $\lambda_m=m^{-2p-8}(1+\|P_m\|^2)^{-2}$（$m\ge2$），$t_m=\log(1/\lambda_m)$。有 $t_m\to\infty$、$t_m=O_{p,R}(m\log(m+1))$，故 $t_mG(t_m)=O_{p,R}(m^{p+2})$。在 $\mathsf C$ 的谱上切分，得到
$$
1\le\sqrt{\xi([0,\lambda_m])}\|P_m\|
+\left(\int_{(\lambda_m,1]}s^{-1}\,d\xi(s)\right)^{1/2}
 \|\mathsf C^{1/2}P_m\|.
$$
第一项由 $\lambda_m\|P_m\|^2\le m^{-2p-8}$ 和 $G(t_m)$ 的多项式增长趋零。第二项由上述逆矩与 $\mathcal L_m$ 的增长也趋零，矛盾。

下一步是按每个重要变动的径向谱频带控制真实 $\mathcal T$ 的误差分配。当前两条对数尺度相差一个 $\log N$，并且下界在上极限意义成立。完整的非纯幂匹配和可能振荡仍开放。

