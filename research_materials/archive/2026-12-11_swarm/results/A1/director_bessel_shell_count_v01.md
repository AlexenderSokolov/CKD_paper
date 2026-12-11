# A1 固定根式轨道的移动 Bessel 质量层计数

## 对象与结论

保持[冻结 A1 轨道](../../sources/background/06_A1_FIXED_RADICAL.txt)的真实 AR(2)、实际守恒度量、初始相邻状态与物理标签。频率固定为 $\alpha=(\sqrt2-1,2-\sqrt3)$，实际谱权重为
$$
 p_k=e^{-2}I_{|k_1|}(1)I_{|k_2|}(1),\qquad \zeta_k=e^{2\pi i k\cdot\alpha}.
$$
记 $X=\log N/\log\log N$，其中 $N$ 是已经揭晓并用于原单遍 source 的标签数。以下对每个充分大的整数 $N$ 构造移动质量层。

**计数命题。** 存在固定 $K_0>0$ 及小 $\rho_0>0$，使对任意相位靶 $\theta\in\mathbb T$ 和
$$
 K_0\frac{\log X}{\sqrt X}\le\rho\le \rho_0,
$$
至少有 $c X\rho/\log X$ 个不同的正坐标 $k$，满足 $k_1\in[X/4,X/3]$、$k_2\asymp X$，且
$$
 p_k\asymp (N\rho^2)^{-1},\qquad 2\rho\le \|k\cdot\alpha-\theta\|_{\mathbb T}\le4\rho.
\tag{1}
$$
证明给出一个带正主项及 $O(\sqrt X)$ 一致误差的平滑计数式。所有比较常数独立于 $N,\theta,\rho$。取 $\rho=K_0\log X/\sqrt X$ 和实际非零物理极点作靶，这一计数独立回得既有全整数低谷下界
$$
 Y_N=\frac{N D_N^2}{V^2}\ \ge\ c\frac{X^{3/2}}{(\log X)^2}.
\tag{2}
$$
这里 $D_N$ 为实际可见 HS 恢复误差，$V$ 为同一可见目标的 HS 范数。该计数声称的半径下限为 $\log X/\sqrt X$，尚未达到冻结 A1-04 式 (11) 通往精确低谷指数所需的 $X^{-1+\epsilon}$。

## 1. 保留实际 Bessel 质量的光滑等值线

令 $\ell(t)=t\log(2t)-t$。真 Bessel 级数满足
$I_j(1)\asymp 2^{-j}/j!$，首项给下界，其余项与首项之比至多 $\sum_{r\ge0}(1/4)^r/r!$。又有
$\log(j!)=j\log j-j+\frac12\log j+O(1)$。例如将 $\sum\log i$ 与积分按单位区间作梯形比较，各段误差 $O(i^{-2})$ 可和。故对 $k_1,k_2\asymp X$，
$$
 -\log p_k=\ell(k_1)+\ell(k_2)+\log X+O(1).
\tag{3}
$$
这里 $\log X$ 来自 $\tfrac12\log k_1+\tfrac12\log k_2$，在寻找常倍质量带时需保留。

在实区间 $I=[X/4,X/3]$ 上定义 $\phi(u)$ 为方程
$$
 \ell(u)+\ell(\phi(u))=\log N+2\log\rho-\log X
\tag{4}
$$
的正的大解。因 $\log N/(X\log X)\to1$、$|\log\rho|=O(\log X)$，且 $\ell(\lambda X)/(X\log X)\to\lambda$ 对紧致正 $\lambda$ 一致，单调性给 $\phi(u)\in[X/2,X]$ 对大 $X$ 一致成立。隐式微分给
$$
 \phi'(u)=-\frac{\log(2u)}{\log(2\phi(u))},\qquad
 \phi''(u)=-\frac{1/u+(\phi'(u))^2/\phi(u)}{\log(2\phi(u))}
 \asymp -\frac1{X\log X}.
\tag{5}
$$
最后一个关系表示负号固定且绝对值双侧可比。

## 2. 平滑计数与舍入后的角距

取固定光滑非负函数 $g$，支撑在 $(-1,1)$ 内，不恒零，$\|g\|_\infty\le1$。设 $\epsilon=1/\log X$。在 $\mathbb T$ 以 $f_\epsilon(v)=g((v-(1-2\epsilon))/\epsilon)$ 表示支撑于 $(1-3\epsilon,1-\epsilon)$ 的周期函数，并记 $g_\rho$ 为 $w\mapsto g(w/\rho)$ 的周期化。定义
$$
 F(v,w)=f_\epsilon(v)\,g_\rho(w+\alpha_2(1-v)-\theta-3\rho).
\tag{6}
$$
因为 $f_\epsilon$ 支撑远离周期拼接处，整个 $F$ 是 $\mathbb T^2$ 上光滑函数，满足 $0\le F\le1$。把
$$
 v=\{\phi(u)\},\qquad w=\alpha_1 u+\alpha_2\phi(u)\pmod 1
$$
代入。若 $F>0$，则 $k=(u,\lceil\phi(u)\rceil)$ 为整数索引，且 $0<k_2-\phi(u)\le3\epsilon$。这个舍入变化使 $\ell(k_2)-\ell(\phi(u))=O(1)$。结合 (3)–(4) 得 (1) 的质量条件。式 (6) 中的斜向平移精确补回 $\alpha_2(k_2-\phi(u))$，实际圆周相位因而落入 $(\theta+2\rho,\theta+4\rho)$ 模一的短弧，给 (1) 的角距条件。

### 2.1 指数和估计

对 $e(t)=e^{2\pi i t}$ 写
$$
 S_{m,h}=\sum_{u\in I\cap\mathbb Z}
   e\!\left(h\alpha_1 u+(m+h\alpha_2)\phi(u)\right).
$$
记 $k_*=m+h\alpha_2$。除 $(m,h)=(0,0)$，有 $k_*\ne0$。由 (5)，
$$
 |S_{m,h}|\le C\sqrt X
 \left(\sqrt{\frac{|k_*|}{\log X}}+
       \sqrt{\frac{\log X}{|k_*|}}\right).
\tag{7}
$$
为给出这个估计的初等依据，设实相位 $F_0$ 的二阶导数同号，且其绝对值与 $\lambda$ 上下可比，求和区间长度为 $O(X)$。若 $\lambda$ 有固定正下界，用平凡上界 $O(X)$。否则取 $\eta_0=\sqrt\lambda<1/4$。差分函数 $D(u)=F_0(u+1)-F_0(u)$ 的导数仍同号并与 $\lambda$ 可比，值域长度为 $O(X\lambda)$。距离整数不超过 $\eta_0$ 的差分落在 $O(1+X\lambda)$ 个区间中，各原像长度为 $O(\eta_0/\lambda)$，对应整数点共 $O(X\sqrt\lambda+\lambda^{-1/2})$。在其余每个连续区间，差分单调并与整数保持 $\eta_0$ 的距离。写
$$
 e(F_0(u))=\frac{e(F_0(u+1))-e(F_0(u))}
 {e(D(u))-1}.
$$
对这一式分部求和。固定整数间隔内，$(e(t)-1)^{-1}$ 的实部固定、虚部为单调余切的倍数，故总变差及端点项均为 $O(1/\eta_0)$。这样的区间有 $O(1+X\lambda)$ 个，加上可能的最后一个点，得 $O(X\sqrt\lambda+\lambda^{-1/2})$。对 (5) 取 $\lambda=|k_*|/(X\log X)$ 即得 (7)。

### 2.2 对小除数加权求和

式 (6) 的 Fourier 系数满足，对每个固定 $A>0$，
$$
 |\widehat F(m,h)|
 \le C_A\, \rho(1+\rho|h|)^{-A}\,
             \epsilon(1+\epsilon|m+h\alpha_2|)^{-A}.
\tag{8}
$$
这是先对 $w$ 展开 $g_\rho$，再对 $v$ 积分的直接结果。第二个频率为 $m+h\alpha_2$，因为保留了舍入补偿。通过对固定光滑 bump 的 Fourier 积分分部求导可得任意固定 $A$。

对 $h\ne0$，把 $m$ 中使 $|m+h\alpha_2|$ 最小的一项单列，再逐整数距离求和。取 $A>3$ 有
$$
\begin{aligned}
 \sum_m \epsilon(1+\epsilon|k_*|)^{-A}\sqrt{|k_*|}
     &\le C\epsilon^{-1/2},\\
 \sum_m \epsilon(1+\epsilon|k_*|)^{-A}|k_*|^{-1/2}
     &\le C\sqrt\epsilon+C\epsilon\|h\alpha_2\|^{-1/2}.
\end{aligned}
\tag{9}
$$
对 $h=0$ 排除 $m=0$ 后同样成立，第二式无最后项。两式可将离最近整数距离 $j\ge1$ 的项以 $|k_*|\asymp j$ 比较，并用积分控制 $\sum j^{\pm1/2}(1+\epsilon j)^{-A}$。

实际 $\alpha_2=2-\sqrt3$ 满足 $\|h\alpha_2\|\ge c/|h|$。对最近整数 $p$，这是利用非零整数 $(2h-p)^2-3h^2$ 和有界于 $C|h|$ 的共轭因子得到。因而 $1\le h\le H$ 的圆周点彼此间隔至少 $c/H$，到零也至少 $c/H$。按到零短弧的距离排序，第 $j$ 项距离至少 $c'j/H$，故
$$
 \sum_{1\le|h|\le H}\|h\alpha_2\|^{-1/2}\le C H .
$$
先对 $|h|\le1/\rho$ 使用这个界，再按 $2^j/\rho$ 对高频分组，可得
$$
 \sum_{h\ne0}\rho(1+\rho|h|)^{-A}\|h\alpha_2\|^{-1/2}\le C .
\tag{10}
$$
因此最近整数项可在实际固定频率上直接平均。

式 (7)–(10) 显示所有非零 Fourier 模的绝对贡献合计至多
$$
 C\sqrt X\left((\epsilon\log X)^{-1/2}
   +\sqrt{\epsilon\log X}+\epsilon\sqrt{\log X}\right)
 \le C'\sqrt X .
$$
该估计也保证展开与求和相容。零模为 $\epsilon\rho(\int g)^2$。于是得到加权计数恒等式
$$
 \sum_{u\in I\cap\mathbb Z}F(\{\phi(u)\},\alpha_1u+\alpha_2\phi(u))
 = |I\cap\mathbb Z|\ \epsilon\rho(\textstyle\int g)^2+O(\sqrt X).
\tag{11}
$$
误差对靶中心 $\theta$ 一致。取固定 $K_0$ 大到当 $\rho\ge K_0(\log X)/\sqrt X$ 时主项吸收误差。由 $0\le F\le1$ 及每个不同的 $u$ 给不同的整数 $k$，(1) 的计数命题成立。

## 3. 代入真实物理 Hardy 尾

现在取真实非零物理极点 $a$，即 $v_a\ne0$，令 $\theta=a\cdot\alpha$，$\rho=K_0(\log X)/\sqrt X$。采用[已审完整谱尾](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_two_frequency_target_tail_remainders.md)的逐原子径向量 $\delta_k=|z_k|^2-1$ 及式 (7)。其频距假设对本固定轨道可取有效三次型：$1,\sqrt2,\sqrt3$ 有理线性无关，最近整数后的表达 $m+h_1\sqrt2-h_2\sqrt3$ 在双二次域中有非零整数范数，其余三个共轭均至多 $C\|h\|_\infty$，故
$\|h\cdot\alpha\|\ge c \|h\|_\infty^{-3}$。

须核对物理近极点处有限背景 $b_k$ 的规模。按完整谱稿 §1，$b_k=\sum_{l\in[-6K,6K]^2\setminus\{k\}}p_l/(1-\zeta_k\bar\zeta_l)$，$K=\|k\|_\infty\asymp X$。取 $J_0=\lfloor C_5\log X/\log\log X\rfloor$，使真实 Bessel 尾 $\sum_{\|l\|_\infty>J_0}p_l=O(X^{-10})$。对 $\|l\|_\infty\le J_0$、$l\ne a$，$\zeta_l$ 与 $\zeta_a$ 的距离至少 $c(1+\|l-a\|_\infty)^{-3}$，且 $\rho=o(J_0^{-3})$，因此 $\zeta_k$ 与这些点的距离仍有同阶下界。经 Bessel 尾求和，除了 $a$ 的低频项总和有界。对剩下的高频区域，在盒内用频距 $cK^{-3}$，再乘 $O(X^{-10})$ 的尾质量。因此
$$
 b_k=\frac{p_a}{1-\zeta_k\bar\zeta_a}+O(1),\qquad
 |b_k|\asymp\rho^{-1}.
\tag{12}
$$
同一谱稿式 (4) 给 $z_k-\zeta_k=O(p_k)$ 及 $\delta_k\asymp p_k/|b_k|^2$。故由 (1)、(12)，$\delta_k\asymp 1/N$。又因为 $\zeta_k$ 到 $\zeta_a$ 的弦距与 $\rho$ 可比，而 $p_k=o(\rho)$，有限真实物理分子满足
$$
 \|B_{\rm phys}(z_k)\|\ge c_{\rm phys} V/\rho.
$$
这里 $a$ 项由 $v_a\ne0$ 给出主量，其他有限物理极点固定分离，其贡献一致有界。全部命中索引的 $K$ 都趋无穷，故可在谱稿式 (7) 选取这些项求和。每项归一权重满足
$$
 N\delta_k(1+\delta_k)^{-N}\frac{\|B_{\rm phys}(z_k)\|^2}{V^2}
 \ge c\rho^{-2}.
$$
将该下界与 (11) 的计数结合，得到 (2)。

## 适用范围与证明进度

计数保持原固定角频率、实际双 Bessel 质量、固定物理输出及逐整数 $N$。所证下界恢复了冻结材料中的低谷下侧，并给出一个可独立检查的移动质量层计数接口。若要在同一路线把半径缩到 $X^{-1+\epsilon}$，当前 $O(\sqrt X)$ 的平滑计数误差还需下降到 $o(X\rho/\log X)$，或改用能提供至少一次实际命中的其他估计。精确低谷指数和普通算术端点各自仍待证明。

| 冻结输入 | SHA-256 |
|---|---|
| [固定根式轨道与移动质量层目标](../../sources/background/06_A1_FIXED_RADICAL.txt) | 3c90257baf3e245607dedd1f3b675d526d364ef0eec0fe2e4571171f718f7491 |
| [实际 Hardy 尾与逐原子界](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_two_frequency_target_tail_remainders.md) | ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301 |

作者推导完成，待同版非作者审阅。
