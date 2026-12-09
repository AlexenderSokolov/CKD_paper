# C3.2 样本和一次物理行的低谱尾

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结注册表及任务卡的数学合同适用。当前为待两名非作者审查的作者稿。

沿用 [冻结分布族](C3_distribution_family.md)。令 $\nu(w)=e^{-\|w\|^2/2}\Phi(w)$，$\mathsf C=\mathbb E_\mu[\nu(w)\nu(w)^*]$，$S_\lambda=\mathbf1_{[0,\lambda]}(\mathsf C)$，$0<\lambda\le1$。$\mathsf C$ 为正迹类算子，迹为一，且由支撑覆盖 $\ker\mathsf C=\{0\}$。记 $g_e=\iota_1 e$，$e$ 为任意单位状态方向。

## 局部体积接口

归一化核内积为 $e^{-\|w-v\|^2/2}$，故 $\|\nu(w)-\nu(v)\|\le\|w-v\|$。设 $s=\|S_\lambda\nu(w)\|>0$、$f=S_\lambda\nu(w)/s$，令 $h=(\ell/2)s$、$\ell=\min(1,2s_+)$。在 $B(w,h)$ 内有 $|\langle f,\nu(v)\rangle|\ge s/2$，并且 $0<h\le s_+$。从 $\langle f,\mathsf C f\rangle\le\lambda$ 和 C3.1 的体积界得到
$$
\|S_\lambda\nu(w)\|^2\le A_{\rm loc}\lambda^{2/(p+2)},\qquad
A_{\rm loc}=\left(\frac{2^{p+2}}{\eta_0(2s_+)^{-p}\ell^p}\right)^{2/(p+2)} .
$$
$s=0$ 时直接成立。两节点差分 $(\nu(te)-\nu(-te))/(2t)$ 的平方余项为
$(1-e^{-t^2/2})^2+e^{-t^2}(\sinh(t^2)-t^2)/t^2\le (1/4+1/6)t^4$。第一项由 $1-e^{-x}\le x$，第二项由 $\sinh x-x\le x^3 e^x/6$ 的阶乘逐项比较。取 $t=\min(s_-,1)\lambda^{1/[3(p+2)]}$，三角不等式得目标尾指数 $4/[3(p+2)]$，其常数可取 $(\sqrt{A_{\rm loc}}/\min(s_-,1)+\min(s_-,1)^2)^2$。

## 多项式逼近给出更强的同域尾

记 $M=\max(1,\lceil 6s_+^2\rceil)$、$m=m(\lambda)=\max(M,\lceil\log_2(1/\lambda)\rceil)$。对任意单位 $f\in\operatorname{ran} S_\lambda$，令 $F=\langle f,\Phi\rangle$，$P$ 为其总次数至多 $m$ 的截取。对所有 $w$ 在闭椭球内，Cauchy–Schwarz 及 $k!\ge(k/e)^k$ 给
$$
\|F-P\|_\infty^2\le\sum_{k>m}\frac{s_+^{2k}}{k!}\le 2^{-m}\le\lambda .
$$
阶乘下界来自 $\sum_{j=1}^k\log j\ge\int_1^k\log x\,dx$。由 $\langle f,\mathsf C f\rangle\le\lambda$，
$$
\|P\|_{L^2(U_\Omega)}\le(\eta_0^{-1/2}e^{s_+^2/2}+1)\sqrt\lambda .
$$

对任意实一元次数至多 $m$ 的多项式 $q$，展开 $q(\cos v)$ 为有限余弦级数。系数绝对值至多 $2\|q\|_\infty$，且 $|\sin(kv)|\le k|\sin v|$ 由几何和成立。因 $\sum_{k=1}^m k^2\le m^3$，得到 $[-1,1]$ 上 $\|q'\|_\infty\le 2m^3\|q\|_\infty$，端点按导数连续性处理。缩到 $[0,1]$ 的常数乘二。

令 $x$ 在闭椭球上达到 $U=\|P\|_\infty$。将 $P$ 限制到从 $x$ 到任意其他 $y\in\Omega$ 的线段，取 $b=1/(8m^3)$，于是 $|P((1-b)x+by)|\ge U/2$。由同轴体积比为 $b^p$，得 $U\le 2(8m^3)^{p/2}\|P\|_{L^2(U_\Omega)}$。在 $[-s_-,s_-]e$ 用导数界，有 $|\partial_e P(0)|\le2m^3 U/s_-$，且 $P$ 和 $F$ 的一次系数相同。

定义
$$
D=2\,8^{p/2}(\eta_0^{-1/2}e^{s_+^2/2}+1),\quad
A=(D+1)^2,\quad J=(2D/s_-)^2 .
$$
对所有固定支撑点 $w$、任意实单位 $e$ 和全部 $0<\lambda\le1$，对上述单位 $f$ 取上确界得
$$
\|S_\lambda\nu(w)\|^2\le A\lambda m(\lambda)^{3p},\qquad
\|S_\lambda g_e\|^2\le J\lambda m(\lambda)^{3p+6}.
$$
旋转换基、污染原子以及边界点都使用同一个体积与截断模型。这里不比较不交换算子的谱投影。$\log2\ge1/2$ 给 $m\le M+1+2\log(1/\lambda)$。固定 $\gamma\in(0,1)$，定义
$$
F_q(\gamma)=\sum_{j=0}^q {q\choose j}(M+1)^{q-j}2^j j!(1-\gamma)^{-j-1} .
$$
将两条尾界代入 $x^{-\gamma}=1+\gamma\int_x^1t^{-\gamma-1}dt$ 并作 $u=\log(1/t)$，利用正性换序及 $\int_0^\infty e^{-c u}u^jdu=j!/c^{j+1}$，可取全支撑的样本负矩上界 $K_\gamma=1+\gamma A F_{3p}(\gamma)$，单位一次方向的上界 $J_\gamma=1+\gamma J F_{3p+6}(\gamma)$。无零点谱质量，所有二次型均为有限。常数依赖只来自 $p,\eta_0,s_\pm,\gamma$。

例取真实 $A_1=0,A_2=-1,G=I_2$。$p=2$ 时，$\mathsf L=I_2,\eta=1/2,\nu_\Omega=\delta_0$ 给有原点原子的分布。$\mathsf L=\operatorname{diag}(1,1/2),\eta=1$ 给各向异性椭球。两者都合法，定量证书在 [有限整数与模型实例](../checks/C3_finite_N_certificate.json)。
