# A1 移动 Bessel 质量层计数：同版独立逐式复核

## 1. 裁定、范围与版本绑定

**裁定：接受本版的移动质量层计数及其对既知 $3/2$ 次阶全整数下界的独立回接。** 未发现需要先行修正的缺式。式 (11) 的 $O(\sqrt X)$ 是光滑加权计数的误差；本稿由它推出实际整数命中的下界，并未证明硬边界计数具有相同的渐近误差。

精确可采用范围如下。固定正文原系统
$$
 \alpha=(\sqrt2-1,\,2-\sqrt3),\qquad
 p_k=e^{-2}I_{|k_1|}(1)I_{|k_2|}(1),\qquad
 X=\frac{\log N}{\log\log N}.
$$
存在固定 $K_0,c>0$ 及足够小的 $\rho_0>0$，使每个充分大的整数 $N$、每个 $\theta\in\mathbb T$ 及每个
$$
 K_0\frac{\log X}{\sqrt X}\le \rho\le\rho_0
$$
均有至少 $cX\rho/\log X$ 个不同的正坐标整数 $k$，满足 $k_1\in[X/4,X/3]$、$k_2\asymp X$、
$$
 p_k\asymp (N\rho^2)^{-1},\qquad
 2\rho\le\|k\cdot\alpha-\theta\|_{\mathbb T}\le4\rho.
$$
计数与质量比较常数对上述 $N,\theta,\rho$ 一致。回接固定的真实非零物理输出后，有
$$
 \frac{ND_N^2}{V^2}\ge c_{\rm phys}
       \frac{X^{3/2}}{(\log X)^2}
$$
对全部充分大的整数 $N$ 成立；物理常数允许依赖该固定输出。

审阅对象、直接输入的 SHA-256 均按实际文件计算：

| 文件（相对于交接根目录） | 实测 SHA-256 |
|---|---|
| results/A1/director_bessel_shell_count_v01.md | 36443e39bf6f8f6fc0934371060e14295588901f89dd11bfa5c163f9726f8a67 |
| sources/background/06_A1_FIXED_RADICAL.txt | 3c90257baf3e245607dedd1f3b675d526d364ef0eec0fe2e4571171f718f7491 |
| sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_two_frequency_target_tail_remainders.md | ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301 |

以下按正文编号复核。最后一个输入简称 FS，只复用其完整外盘零点式 (4)、Gram/Bessel 下界式 (6)–(7) 及其原物理分子定义；本回执不重新审查 FS 全文或借用其后部更强结论。审阅由非作者独立完成，依据为解析推导；没有使用数值样本或扫描。

## 2. 式 (3)–(5)：半对数、移动等质量线和曲率

真实 Bessel 级数给
$$
 I_j(1)=\frac{2^{-j}}{j!}
 \sum_{r\ge0}\frac{j!}{r!(j+r)!4^r}.
$$
括号内介于 $1$ 与 $e^{1/4}$ 之间。对 $\log t$ 的单位区间梯形误差求和得到有界总误差，故
$$
 \log(j!)=j\log j-j+\tfrac12\log j+O(1).
$$
因此在两个坐标均与 $X$ 可比时，
$$
 -\log p_k=\ell(k_1)+\ell(k_2)
       +\tfrac12\log k_1+\tfrac12\log k_2+O(1)
 =\ell(k_1)+\ell(k_2)+\log X+O(1).
$$
式 (3) 正确，且这里的 $\log X$ 必须保留。式 (4) 中的 $-\log X$ 与它相消，得
$$
 -\log p_k=\log N+2\log\rho+O(1)
$$
才会产生所需的 $(N\rho^2)^{-1}$，符号正确。

在允许的半径区间中 $|\log\rho|=O(\log X)$。又
$\log N/(X\log X)\to1$，对 $u/X\in[1/4,1/3]$，
$$
 \frac{\ell(u)+\ell(X/2)}{X\log X}\le5/6+o(1),\qquad
 \frac{\ell(u)+\ell(X)}{X\log X}\ge5/4+o(1).
$$
由 $\ell'(t)=\log(2t)>0$ 得到唯一的大正解
$\phi(u)\in[X/2,X]$，界对 $\rho$ 一致。隐式微分给
$$
 \phi'=-\frac{\log(2u)}{\log(2\phi)},\qquad
 \phi''=-\frac{u^{-1}+(\phi')^2/\phi}{\log(2\phi)}.
$$
分子介于常数倍 $X^{-1}$ 之间，分母与 $\log X$ 可比，故
$$
 \phi''<0,\qquad
 \frac{c}{X\log X}\le|\phi''|\le\frac{C}{X\log X}.
$$
式 (5) 的符号、上下界及一致性均成立。

## 3. 式 (6)：ceil 落点和真实相位

固定光滑 bump 的支撑给
$$
 1-3\epsilon<v<1-\epsilon,\qquad
 \epsilon<1-v<3\epsilon,\qquad \epsilon=(\log X)^{-1}.
$$
故 $F>0$ 时 $\phi(u)$ 不为整数，且
$$
 k_2=\lceil\phi(u)\rceil,\qquad k_2-\phi(u)=1-v.
$$
中值定理给
$$
 0<\ell(k_2)-\ell(\phi(u))
 \le3\epsilon\,\sup_{t\asymp X}\log(2t)=O(1).
$$
结合第 2 节，实际整数质量确实落在同一常数倍质量层内。

斜向参数也具有所需的精确恒等式：
$$
 w+\alpha_2(1-v)
 \equiv \alpha_1u+\alpha_2\lceil\phi(u)\rceil\pmod1.
$$
因此第二个 bump 检验的正是实际整数相位，落在
$(\theta+2\rho,\theta+4\rho)$。取固定 $\rho_0<1/8$ 即可把它转换为声明的圆周距离。非整数剪切不妨碍 $F$ 成为环面上的光滑函数：第一个 bump 在 $v=0,1$ 的邻域恒为零，拼接处的所有导数也为零；$w$ 方向本来就是周期函数。每个不同的整数 $u$ 产生不同的 $k$，没有重计数。

## 4. 式 (7)：二阶导数估计的直接证明

对非零模态令
$$
 q=m+h\alpha_2\ne0,\qquad
 H(u)=h\alpha_1u+q\phi(u),\qquad
 \lambda=\frac{|q|}{X\log X}.
$$
因 $\alpha_2$ 无理，只有 $(m,h)=(0,0)$ 时 $q=0$。第 2 节说明 $H''$ 同号且绝对值与 $\lambda$ 可比。

补全正文中坏区间的整数点计数如下。对小的 $\lambda$，取
$\eta=\sqrt\lambda<1/4$。差分
$D(t)=H(t+1)-H(t)$ 满足 $D'$ 同号、$|D'|\asymp\lambda$，值域长度为 $O(X\lambda)$。其落在某个整数的 $\eta$ 邻域的原像是一段长 $O(\eta/\lambda)$ 的区间，原像段数为 $O(1+X\lambda)$。因此坏整数点数至多
$$
 C(1+X\lambda)(1+\eta/\lambda)
 \le C(X\sqrt\lambda+\lambda^{-1/2}).
$$
第二步也吸收了每段增加的一个整数点。

在其余各段，$D$ 单调且位于一个整数间隙内，到端点距离至少 $\eta$。令
$a_u=(e(D(u))-1)^{-1}$，利用
$$
 e(H(u))=a_u\big(e(H(u+1))-e(H(u))\big)
$$
作离散分部求和。由于
$$
 (e(t)-1)^{-1}=-\tfrac12-\tfrac i2\cot(\pi t),
$$
实部固定、虚部单调，每段的端点大小与总变差为 $O(\eta^{-1})$。段数 $O(1+X\lambda)$，好点贡献同样为
$O(X\sqrt\lambda+\lambda^{-1/2})$。最后一个端点的 $O(1)$ 可吸收；也可将 $\phi$ 向相邻单位区间延伸，前述隐式解与曲率界仍成立。

当 $\lambda$ 有固定正下界时，平凡界 $O(X)$ 被 $CX\sqrt\lambda$ 覆盖。合并两种情况并代回 $\lambda$，得到
$$
 |S_{m,h}|
 \le C\left(X\sqrt\lambda+\lambda^{-1/2}\right)
 =C\sqrt X\left(
 \sqrt{\frac{|q|}{\log X}}+
 \sqrt{\frac{\log X}{|q|}}\right).
$$
所以式 (7) 不需要额外的三阶导数或单调二阶导数条件，正文所给初等证明足够。

## 5. 式 (8)–(11)：Fourier 模态和与小除数平均

先展开 $w$，再对 $v$ 积分，可把 Fourier 系数写成模为一的常数乘以
$$
 \rho\,\widehat g(\rho h)
 \int f_\epsilon(v)e(-(m+h\alpha_2)v)\,dv.
$$
因 bump 支撑在单个周期内部，最后一个积分是在实频率
$m+h\alpha_2$ 上的光滑 Fourier 积分；无边界项。缩放与分部积分给式 (8)，常数对 $\theta,\rho,\epsilon$ 一致。将环面 Fourier 级数代回曲线时，整数 $m$ 又给
$e(m\{\phi\})=e(m\phi)$，故所用模态恰为式 (7) 的 $S_{m,h}$，没有遗漏 floor 相位。

将 $m$ 中距离 $-h\alpha_2$ 最近的一项单列，其余按整数间距分组。对 $A>3$，积分比较分别给
$$
 \epsilon\sum_{j\ge1}j^{1/2}(1+\epsilon j)^{-A}
       \le C\epsilon^{-1/2},
\quad
 \epsilon\sum_{j\ge1}j^{-1/2}(1+\epsilon j)^{-A}
       \le C\sqrt\epsilon.
$$
最近项在第一个和中为 $O(\epsilon)$，可吸收；第二个和须保留
$C\epsilon\|h\alpha_2\|^{-1/2}$。$h=0$ 时排除 $m=0$，不存在该奇异项。式 (9) 正确。

对 $h\ne0$，令 $p$ 为最近整数。非零整数
$$
 (2h-p)^2-3h^2
$$
的另一个共轭因子大小为 $O(|h|)$，所以
$\|h\alpha_2\|\ge c/|h|$。对 $1\le|h|\le H$，把正负指标合并时也只有常数变化：任意两个不同点的指标差不超过 $2H$，故点间距至少 $c/H$，且各点到零至少 $c/H$。按到零的距离排序，第 $j$ 项至少为 $c'j/H$，于是
$$
 \sum_{1\le|h|\le H}\|h\alpha_2\|^{-1/2}
 \le C\sqrt H\sum_{j\le2H}j^{-1/2}\le CH.
$$
这一步所用的是分离后的平均界。仅逐项使用
$\|h\alpha_2\|^{-1/2}\le C\sqrt{|h|}$ 不能得到同样的最终误差。

在 $|h|\le1/\rho$ 上应用该平均界，在
$2^j/\rho<|h|\le2^{j+1}/\rho$ 上逐组应用，得到
$$
 \sum_{h\ne0}\rho(1+\rho|h|)^{-A}
                 \|h\alpha_2\|^{-1/2}
 \le C\left(1+\sum_{j\ge0}2^{(1-A)j}\right)\le C.
$$
这是式 (10)。同时
$\sum_h\rho(1+\rho|h|)^{-A}\le C$，因而所有非零模态的绝对贡献至多
$$
 C\sqrt X\left[
 \frac{\epsilon^{-1/2}}{\sqrt{\log X}}
 +\sqrt{\epsilon\log X}
 +\epsilon\sqrt{\log X}\right]
 \le C'\sqrt X.
$$
这也足以交换 Fourier 展开与有限整数求和。零模为
$\epsilon\rho(\int_{\mathbb R}g)^2$，不受剪切或 $\theta$ 影响。故式 (11) 成立且误差对全部允许的 $\theta,\rho$ 一致。

记 $G=\int g>0$，则 $|I\cap\mathbb Z|=X/12+O(1)$，主项为
$$
 (G^2/12+o(1))\frac{X\rho}{\log X}.
$$
固定 $K_0$ 足够大，就可在整个允许区间把 $C'\sqrt X$ 吸收入主项的一半。因 $0\le F\le1$，加权和提供上述实际命中数下界。此处没有从“某个子列”跳到“每个整数”的量词变化；参数和估计对每个充分大的 $N$ 直接成立。

## 6. 式 (12) 与真实 Hardy 尾的独立回接

固定实际非零物理系数 $v_a$，取 $\theta=a\cdot\alpha$ 及
$\rho=K_0\log X/\sqrt X$。对任意非零整数向量 $h$，最近整数化后的线性式属于 $\mathbb Q(\sqrt2,\sqrt3)$，由 $1,\sqrt2,\sqrt3$ 的线性无关性非零，代数范数为非零整数；其余三个共轭大小均为 $O(\|h\|_\infty)$。因此
$$
 \|h\cdot\alpha\|\ge c\|h\|_\infty^{-3}.
$$
这为 FS 的共同频距条件提供固定 $\sigma=3$。

对命中点 $K=\|k\|_\infty\asymp X$，取
$J_0=\lfloor C_5\log X/\log\log X\rfloor$。真实阶乘尾使足够大的固定 $C_5$ 满足
$\sum_{\|l\|_\infty>J_0}p_l=O(X^{-10})$。又
$$
 \rho J_0^3\longrightarrow0.
$$
所以对低频 $l\ne a$，从 $\zeta_a$ 移到 $\zeta_k$ 后，分母仍至少为
$c(1+\|l-a\|_\infty)^{-3}$。于是低频其余项总和由
$$
 C\sum_l p_l(1+\|l-a\|_\infty)^3<\infty
$$
控制。高频部分在 $[-6K,6K]^2$ 内使用 $cK^{-3}$ 的弦距下界，再乘 $O(X^{-10})$ 尾质量，得到 $O(X^{-7})$。故确有
$$
 b_k=\frac{p_a}{1-\zeta_k\bar\zeta_a}+O(1),
 \qquad |b_k|\asymp\rho^{-1}.
$$
这里弧距介于 $2\rho$ 和 $4\rho$，并且 $p_a>0$ 固定；主项发散，$O(1)$ 余项不能抵消它。

所选质量满足 $p_k\asymp1/(N\rho^2)$，故
$p_kK^{12}\to0$ 且 $p_k=o(\rho)$。FS 式 (4) 可一致应用，给
$$
 z_k-\zeta_k=O(p_k),\qquad
 \delta_k\asymp p_k/|b_k|^2\asymp1/N.
$$
FS 中 $1-\tau_{6K}-p_k$ 趋于 $1$，误差因子也趋于 $1$，没有把角向近共振误用成径向尺度。

物理分子是原有限和
$$
 B_{\rm phys}(z)=\sum_{b\in E}\frac{v_b}{1-z\bar\zeta_b}.
$$
因为 $v_a\ne0$，其 $a$ 项在 $z_k$ 的范数与 $\|v_a\|/\rho$ 可比；其余有限极点与 $\zeta_a$ 固定分离，贡献一致为 $O(V)$。由反三角不等式，
$$
 \|B_{\rm phys}(z_k)\|\ge c_{\rm phys}V/\rho.
$$
这一结论允许常数依赖已固定的非零物理系数，足以支撑正文固定系统的声明。

全部命中点的 $K$ 至少为常数倍 $X\to\infty$，FS 保证其完整外盘零点相异且简单，并允许在 Gram/Bessel 下界中保留任意有限选集。由于 $N\delta_k$ 夹在两个固定正数之间，
$$
 N\delta_k(1+\delta_k)^{-N}
       \frac{\|B_{\rm phys}(z_k)\|^2}{V^2}
 \ge c_{\rm phys}\rho^{-2}.
$$
乘上命中数 $cX\rho/\log X$，再吸收 FS 的
$(1+\varepsilon_L)^{-1}$，得到
$$
 \frac{ND_N^2}{V^2}
 \ge c_{\rm phys}\frac{X}{\rho\log X}
 =c'_{\rm phys}\frac{X^{3/2}}{(\log X)^2}.
$$
这条回接保留真实分子、原共同频率、原物理输出和已使用标签数 $N$。不需要从全谱等价式或有限实验推断全整数结论。

## 7. 可引用边界

可引用的新接口是第 1 节声明的全整数、全中心、允许变半径的质量层计数，以及式 (11) 的光滑加权 $O(\sqrt X)$ 误差。它在真实 Hardy 尾上重新给出已知 $3/2$ 次阶下侧，尚未提高冻结材料的精确低谷指数结论。

对于固定 $0<\varepsilon<1/2$，目标半径
$\rho=X^{-1+\varepsilon}$ 小于本稿的有效下限。此时主项
$X\rho/\log X=X^\varepsilon/\log X$ 不能吸收当前的 $O(\sqrt X)$ 误差，所以本证明未给出该尺度逐整数命中。原 A1-04 更小半径桥梁所需的义务、精确低谷指数及普通算术端点，均继续保留为未决。

本回执仅新增于指定结果目录，冻结正文与直接输入保持原版。

