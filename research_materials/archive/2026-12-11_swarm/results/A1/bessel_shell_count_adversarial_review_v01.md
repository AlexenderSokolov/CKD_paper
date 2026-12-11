# A1 移动 Bessel 质量层计数 v01：独立对抗复核

日期：2026-12-11。审阅者：chat_0f057da3-f0c9-a7cb-2340-18e6536a97af，非作者；作者及委派方为主控 chat_35081e20-aaa9-4698-8f03-a23df9519883。

**裁定：接受指定冻结稿的计数命题及其恢复的全整数低谷下界。** 在原固定 $\alpha=(\sqrt2-1,2-\sqrt3)$ 轨道和实际 Bessel 权重上，滑动质量靶的定义、舍入后的双侧角距、混合 Fourier 小除数加权、选定收缩半径处的背景估计和真实 Hardy 尾回接均未发现硬缺式。所得为所有充分大整数 $N$ 的 $Y_N\ge cX^{3/2}/(\log X)^2$；精确低谷指数和普通算术端点仍未判定。

## 1. 冻结输入及采用范围

共享根为 `E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11`。以下 SHA-256 均为本轮实际读取字节重新计算，正文与指定值一致。

| 实际输入（相对共享根） | 实测 SHA-256 |
|---|---|
| results/A1/director_bessel_shell_count_v01.md | 36443e39bf6f8f6fc0934371060e14295588901f89dd11bfa5c163f9726f8a67 |
| sources/background/06_A1_FIXED_RADICAL.txt | 3c90257baf3e245607dedd1f3b675d526d364ef0eec0fe2e4571171f718f7491 |
| sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_two_frequency_target_tail_remainders.md | ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301 |

以下 L 行号指新计数稿。直接读取正文、背景的真实轨道与质量层接口，以及完整谱稿，重点核其式 (4)、(6)、(7) 和物理分子定义。全谱外盘零点与 Hardy 接口按冻结背景继承，独立核对本次在所选原子上的条件和求和方式；本回执不重新验收整篇全谱相对等价长证明或外部 Hardy 理论。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/A1/director_bessel_shell_count_v01.md" />

## 2. 攻击一：滑动质量层是否只在少数 N 或错位质量上成立

### 2.1 实际质量与均匀曲率

原白化两半径均为 1，质量确为 $p_k=e^{-2}I_{|k_1|}(1)I_{|k_2|}(1)$。本文不改变物理半径；$\rho$ 是计数靶宽度。Bessel 正项级数给 $I_j(1)$ 与 $2^{-j}/j!$ 的固定双侧比较，故在两坐标都与 $X$ 可比时

$$
-\log p_k=\ell(k_1)+\ell(k_2)+\log X+O(1),
\quad\ell(t)=t\log(2t)-t.
$$

被保留的线性项和 $\log X$ 都影响常倍质量窗，不能省略后仍称同一薄层。这里的 $O(1)$ 对所用坐标比例区间一致。

对 $\rho\in[K_0\log X/\sqrt X,\rho_0]$，$|\log\rho|=O(\log X)$，而 $\log N\sim X\log X$。因此隐式大解在整个 $u\in[X/4,X/3]$ 一致满足 $X/2\le\phi(u)\le X$，且

$$
\phi'=-\frac{\log(2u)}{\log(2\phi)},\qquad
\phi''=-\frac{1/u+(\phi')^2/\phi}{\log(2\phi)}
\asymp-\frac1{X\log X}.
$$

分子为正，不会因滑动 $N$ 或 $\rho$ 抵消曲率。需要计算端点差分时，可在原区间两端各扩展一个固定单位定义同一大解，以上一致界不变。

### 2.2 舍入补偿是精确的

在计数和中仅取整数 $u$。当 $F>0$ 时，$v=\{\phi(u)\}\in(1-3\epsilon,1-\epsilon)$，所以 $k_2=\lceil\phi(u)\rceil$、$k_2-\phi(u)=1-v\in(\epsilon,3\epsilon)$。因 $\epsilon=1/\log X$，质量对数改变至多 $3\epsilon\sup\ell'=O(1)$，得到

$$
p_{(u,k_2)}\asymp(N\rho^2)^{-1}.
$$

角度没有使用误差包络 $O(\epsilon)$ 代替实际舍入。式 (6) 中精确保留 $\alpha_2(1-v)$，因此

$$
w+\alpha_2(1-v)=\alpha_1u+\alpha_2\lceil\phi(u)\rceil\pmod1.
$$

命中即表示实际角点在 $(\theta+2\rho,\theta+4\rho)$ 的有向短弧。取正文允许的“小 $\rho_0$”满足 $\rho_0<1/8$，这整段偏移小于半圈，准确推出 $2\rho\le\|k\cdot\alpha-\theta\|\le4\rho$。舍入位移本可远大于最小 $\rho$，但该精确补偿避免了这处失效。

$F$ 在 $v$ 的周期拼接附近恒为零，故斜向平移不妨碍其在二维环面的光滑性。每个 $u$ 只给一个索引，且不同 $u$ 的第一坐标不同，不会重复计数。

## 3. 攻击二：混合 Fourier 权重是否漏掉最近整数模式

先对 $w$ 展开，再对 $v$ 积分，直接得到（忽略模一相位因子）

$$
\widehat F(m,h)
=\rho\widehat g(\rho h)\,\epsilon\widehat g(\epsilon(m+h\alpha_2))
\times\text{模一因子}.
$$

因此第二个衰减中心是 $m=-h\alpha_2$，不是 $m=0$。$\theta$ 和 $3\rho$ 只进入模一因子，靶移动不改变绝对 Fourier 界。原式 (8) 正确保留这个混合权重。

代入曲线后相位恰为 $h\alpha_1u+(m+h\alpha_2)\phi(u)$。$\alpha_2$ 无理，除零模外 $k_*=m+h\alpha_2\ne0$。二阶导数同号且模与 $|k_*|/(X\log X)$ 双侧可比。正文的单调差分分部求和证明给

$$
|S_{m,h}|\le C\sqrt X\left(\sqrt{|k_*|/\log X}
+\sqrt{\log X/|k_*|}\right).
$$

当二阶导数不小时平凡界也被右端控制；小导数时，近整数差分的坏区和剩余单调区间均为 $O(X\sqrt\lambda+\lambda^{-1/2})$，包含区间端点，未假设 $k_*$ 有固定下界。

对每个 $h\ne0$，使 $|k_*|$ 最小的那个整数 $m$ 被明确单列。在平方根倒数项里，它产生

$$
C\epsilon\|h\alpha_2\|^{-1/2},
$$

其余项才按离最近整数的距离逐项积分比较。故式 (9) 第二行中的这一项不能删；原稿没有删除它。

实际 $\alpha_2=2-\sqrt3$ 的二次范数给 $\|h\alpha_2\|\ge c/|h|$。对 $|h|\le H$ 的点，到零及两两间距均有 $c'/H$ 的下界；将到零距离排序后，

$$
\sum_{1\le|h|\le H}\|h\alpha_2\|^{-1/2}\le CH.
$$

这使用可积奇性 $t^{-1/2}$，没有多付一项对数。结合 $|h|\le1/\rho$ 与后续二倍壳分组，得到式 (10) 的统一常数；远壳因子为 $O(2^{(1-A)j})$，$A>3$ 足够。

这样全部非零模式的总误差至多

$$
C\sqrt X\left((\epsilon\log X)^{-1/2}
+\sqrt{\epsilon\log X}+\epsilon\sqrt{\log X}\right)
=O(\sqrt X).
$$

$h=0,m\ne0$ 另行处理，未误用不存在的最近整数奇性；零模为 $\epsilon\rho(\int g)^2$。结论同时说明 Fourier 展开后的绝对误差和可求和，没有用发散的上界交换两层求和。

因 $|I\cap\mathbb Z|=X/12+O(1)$，主项为正的常数倍 $X\rho/\log X$，且误差独立于 $N,\rho,\theta$。先固定足够大的 $K_0$ 吸收误差，再取 $N$ 足够大保证区间非空，便得到计数。该证明为每个整数 $N$ 分别定义曲线，所有常数一致，不需要从连续质量尺度向整数 $N$ 另取子列。

**判断：最近整数模式没有遗漏，逐整数滑动计数成立。**

## 4. 攻击三：背景估计 (12) 是否忽略了其他近谱点

物理应用此时固定 $\rho=K_0\log X/\sqrt X\to0$，而不是对整个允许半径区间继续声称 (12)。选一个实际非零物理系数 $v_a$，$a\in E$，取实际靶 $\theta=a\cdot\alpha$。命中角点满足相对该物理极点的双侧距离，$K=\|k\|_\infty\asymp X$。

双二次域范数给全部非零差频的有效三次下界：最近整数后的 $m+h_1\sqrt2-h_2\sqrt3$ 非零、范数是非零整数，其他三个共轭均至多 $C\|h\|_\infty$，故 $\|h\cdot\alpha\|\ge c\|h\|_\infty^{-3}$。该较弱而统一的指数 3 足以调用冻结全谱式 (4)、(7)，不要求普通端点的临界指数 2 已解决。

取固定足够大 $C_5$，$J_0=\lfloor C_5\log X/\log\log X\rfloor$ 给实际 Bessel 尾 $O(X^{-10})$，且 $J_0\ll K$。关键是此处所选 $\rho=o(J_0^{-3})$。于是对 $\|l\|_\infty\le J_0,l\ne a$，原 $l$ 与 $a$ 的谱距至少 $c(1+\|l-a\|)^{-3}$；从 $\zeta_a$ 移到 $\zeta_k$ 后仍保留固定比例的该下界。因此

$$
\sum_{\|l\|\le J_0,l\ne a}\left|\frac{p_l}{1-\zeta_k\bar\zeta_l}\right|
\le C\sum_l p_l(1+\|l-a\|)^3<\infty.
$$

这是绝对上界，不借助不同谱项抵消。盒内剩余 $J_0<\|l\|\le6K,l\ne k$ 的差频大小最多 $7K$，由三次频距，分母至少 $cK^{-3}$，整段至多 $CK^3X^{-10}=O(X^{-7})$。因此没有遗漏虽然质量小、角距却可能很近的中高频项。

这里 $b_k$ 按上游定义始终是去掉 $k$ 的 $[-6K,6K]^2$ 有限背景。盒外无限谱不是被重新定义进该 $b_k$ 后忽略；它由已采用的完整外盘零点式 (4) 统一控制，其尾质量相对 $p_k^2$ 更小。于是

$$
b_k=\frac{p_a}{1-\zeta_k\bar\zeta_a}+O(1),\qquad
|b_k|\asymp\rho^{-1}.
$$

双侧角距保证主项有上下相同量级，$\rho\to0$ 又排除 $O(1)$ 背景抵消主量。原式 (12) 在实际使用的半径上成立；若半径保持一个固定正数，上述 $\rho=o(J_0^{-3})$ 证明不可直接使用，新稿未在物理回接中这样使用。

## 5. 真实物理分子、逐原子 Hardy 尾及 D_N²

命中质量是实际 $p_k\asymp(N\rho^2)^{-1}$。全部命中索引 $K\asymp X\to\infty$，且 $p_k$ 以 $N$ 的量级衰减，故冻结外盘式 (4) 的所有多项式余项一致趋零，得到

$$
\delta_k\asymp p_k/|b_k|^2\asymp1/N,
\qquad |z_k-\zeta_k|=O(p_k)=o(\rho).
$$

物理分子是真实有限支撑的

$$
B_{\rm phys}(z)=\sum_{a'\in E}\frac{v_{a'}}{1-z\bar\zeta_{a'}},
\qquad V^2=\sum_{a'\in E}\|v_{a'}\|^2/p_{a'}.
$$

只选择一个已存在的非零 $v_a$，没有自由改变其谱系数。其余物理极点与 $a$ 固定分离，贡献至多 $C V$；所选项由角距和 $z_k$ 的小位移给 $c\|v_a\|/\rho$。三角不等式即得 $\|B_{\rm phys}(z_k)\|\ge c_{\rm phys}V/\rho$。该常数可依赖固定物理输出；不要求其他极点项的向量与所选项正交。

因为 $N\delta_k$ 在固定正区间内，$N\delta_k(1+\delta_k)^{-N}$ 有统一正下界，每个命中项满足

$$
N E_k(N)/V^2\ge c\rho^{-2}.
$$

将许多原子相加时必须保留实际 Hardy Gram 因子。冻结式 (7) 正是

$$
D_N^2\ge(1+\varepsilon_L)^{-1}\sum_{\|k\|\ge L}
\delta_k(1+\delta_k)^{-N}\|B_{\rm phys}(z_k)\|^2.
$$

它允许任意有限或稀疏选集。可取 $L=\lfloor X/4\rfloor$，全部命中均在其外，$\varepsilon_L\to0$。该接口来自完整外盘零点的全谱 Gram 分离，包含同壳及远壳，不是将各个单点下界直接相加而忽略交叉作用。

其径向指数与真实尾的下标也一致：$w_k=1/\bar z_k$，$|w_k|^2=(1+\delta_k)^{-1}$；由 $\overline{B_{\rm phys}(z_k)}=-w_kG_F(w_k)$，有

$$
(1-|w_k|^2)|w_k|^{2N}\|G_F(w_k)\|^2
=\delta_k(1+\delta_k)^{-N}\|B_{\rm phys}(z_k)\|^2.
$$

没有把第 $N$ 项起的 Hardy 系数尾改成 $N+1$，也未将已使用标签数 $N$ 当作预测深度。原单遍 source、零初始化、单位增益和同一可见 HS 误差 $D_N$ 均保留。

最终将命中数 $cX\rho/\log X$ 与逐项 $c\rho^{-2}$ 相乘：

$$
Y_N\ge c\frac{X}{\rho\log X}
\ge c'\frac{X^{3/2}}{(\log X)^2}
$$

在所选 $\rho=K_0\log X/\sqrt X$ 上对每个充分大整数 $N$ 成立，$K_0$ 为固定常数。**背景、物理分子及 Hardy 回接攻击均未成立。**

## 6. 接受范围、最小文字补充与停止边界

接受：保持原 $\sqrt2,\sqrt3$ 轨道、真实质量和物理目标。计数对每个充分大整数 $N$、每个靶 $\theta$ 及整个指定半径区间成立，比较常数独立于这些参数。物理式 (12) 及式 (2) 在后续实际选择的最小半径上使用，给已知低谷下侧的独立计数证明。

声明域内首个硬缺式：无。无需数学修正。为避免误读，引用或后续排版时可明写 $\rho_0<1/8$、生成索引时 $u\in I\cap\mathbb Z$，以及式 (12) 采用的是已选定的趋零半径；这些都是原证明已经使用、且与其量词相容的选择。

当前 $O(\sqrt X)$ 误差在 $\rho\asymp\log X/\sqrt X$ 才能被固定正主项压住，不能直接外推至 $X^{-1+\epsilon}$ 的更窄桥梁。新稿没有改变精确低谷指数的未决范围；普通端点也仍未判定。

本次完成解析对抗复核与三项输入字节绑定，没有外部检索、数值或实验；只新增本回执，冻结原稿与依赖保留原字节，不提交或发布。
