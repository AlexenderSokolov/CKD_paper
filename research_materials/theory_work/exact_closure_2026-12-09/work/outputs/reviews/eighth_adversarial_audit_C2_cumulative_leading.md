# C2.6 真实累计均方首项独立对抗审查

**PASS，仅限累计首项。** 对每个固定 $p=2d\ge2$、$R_0>0$ 及非零物理一次读出，原独立单行重启的真实二阶矩满足
$$
\sum_{n=0}^{N-1}a_n
\sim \frac{a_0}{R_0^2(d+1)(d!)^2}
\left(\frac{\log N}{2\log\log N}\right)^{p+2}.
$$
零读出时各项恒零。C2.6 的逐点最优尺度仍开放。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| C2.6 | b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2 |

作者为 cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）与 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。原合同使用冻结 C 卡 C2.6，实际任务卡 SHA-256 为 e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/C2_cumulative_leading_term.md](../theory/C2_cumulative_leading_term.md) | ea842f702771aa0227ccbcf179859717c999fd73d6c5971f5e7ab4218afdac77 |
| [outputs/theory/C2_discounted_second_moment.md](../theory/C2_discounted_second_moment.md) | 3fea92119026dbd7a0a012425f62a0e05b0932c81740751053439de0afa438bc |
| [outputs/theory/C2_logarithmic_sharpness_bounds.md](../theory/C2_logarithmic_sharpness_bounds.md) | dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee |
| [outputs/theory/C2_cumulative_actual_error.md](../theory/C2_cumulative_actual_error.md) | 0e0b26664122571df40dbd2bdb9f6c99a7df59d31f56a2d339df888e883355a5 |
| [outputs/theory/C2_sharpness.md](../theory/C2_sharpness.md) | ba6e0376150e07f877a06605045bfee6b60b4a7366620930159955b4e193f184 |

## 加权评价常数和 Fock 截断

对多项式未乘指数时的测度 $u^ddu$，从 Rodrigues 式分部积分重做端点评价。端点值为 $\binom{j+d}{j}$，平方范数为 $1/(2j+d+1)$。以有理积分对 $d=1,2,3$、$j\le5$ 复核了端点评价正交基的归一化。高阶和的首项由 $2j^{2d+1}/(d!)^2$ 求和给 $[(d+1)(d!)^2]^{-1}m^{2d+2}$。有指数权时，乘 $S_k^-$ 转到无指数权上界，次数升至 $m+k$。从无指数权的 $m-k$ 次极小试验函数乘 $S_k^+$，得到有指数权的下界。两乘子在零点都恰为 1，并在整个闭区间相对误差趋零。由于 $k=o(m)$，两界夹出同一个首项，权重在零点的值没有改变该常数。

对 Fock 截断多项式，球面上向 $\theta_1$ 投影得 $r\theta_1Q(u)$。一般复系数亦可按实球面角度作复线性投影。奇次项 $2j+1$ 投影后留下 $u^j$，偶次项积分消去。$Q(0)$ 是目标一次系数。球面坐标平方平均是 $1/p$，径向 $u$ 的密度是 $d u^{d-1}$。两因子合成 $R_0^2/2$，等号由 $P=w_1Q(u)$ 取得。

令 $s=\log(1/\delta)$。先固定 $\eta>0$。上侧取 $m=\lceil(1+\eta)s/(2\log s)\rceil$，总次数截到 $2m+1$，正好保留目标配对。利用阶乘尾得 $\log\tau_m=-(1+\eta+o(1))s$，因而尾评价至多 $\sqrt{\tau_m}\|f\|=o(\sqrt{E(f)})$，一致于全部原 Fock 试验向量。下侧取 $m=\lfloor(1-\eta)s/(2\log s)\rfloor$，Jacobi 单项式系数、Taylor 乘子和 $u=\sum_iw_i^2/R_0^2$ 的代入合在一起仍只有指数级系数和。对称 Fock 中单项式 $w^\alpha$ 的平方范数为 $\alpha!$，控制最坏总阶即给 $\log\|f\|^2\le 2m\log m+O(m)$。于是 $\delta\|f\|^2$ 指数小于逆矩试验所需的 $m^{-(p+2)}$。先令 $\delta\downarrow0$，再令 $\eta\downarrow0$，得单位一次方向的精确逆矩首项。真实多输出的行秩一项经球的旋转对称具有同一单位方向常数，合计恰乘 $a_0$。

## 二阶折扣余项与解除折扣

从真实 $Q_{n+1}=\mathbb E[(I-\nu\nu^*)Q_n(I-\nu\nu^*)]$ 展开配对算子。$H_\delta$ 有界且只需与 $\mathsf C$ 交换，$Q_n$ 可不交换。两条交叉项和 $2\delta H_\delta$ 合为 $2I$。最后的双侧项恰为 $J_\delta$，且 $0\preceq J_\delta\preceq K_\delta\mathsf C$。正迹类 Neumann 解 $X_\delta=z\sum_{n\ge0}z^nQ_n$ 给 $R_\delta=2\operatorname{tr}X_\delta-\operatorname{tr}(J_\delta X_\delta)$。损失恒等式 $\operatorname{tr}(\mathsf C Q_n)=a_n-a_{n+1}$ 使余项至多 $zK_\delta a_0$。

独立核对样本逆矩粗界所需的维数阶。均匀 $p$ 球是 $S^{p+1}$ 的前 $p$ 坐标边缘，球面次数 $m$ 的限制空间以消去一个平方坐标给 $O(m^{p+1})$ 维，旋转不变给统一点值评价。Fock 截断把样本逆矩压到 $O((s/\log s)^{p+1})$，比真实一次方向的 $R_\delta/a_0$ 低一个因子 $s/\log s$。于是折扣和的首项确为 $R_\delta/2$。这一因子来自真实二阶算子的两条交叉项和低阶正余量。

对固定 $c>0$，取 $z=e^{-c/N}$ 后折扣项是 $e^{-c(n+1)/N}$，且 $\delta=(e^{c/N}-1)/2$。因此 $s/(2\log s)\sim \log N/(2\log\log N)$，常数与固定 $c$ 无关。上界利用 $n<N$ 的每个权重至少为 $e^{-c}$，先取 $N\to\infty$ 再令 $c\downarrow0$。下界在 $n\ge N$ 的折扣尾用另一固定尺度 $c/2$，代价至多 $e^{-c/2}$，先取 $N\to\infty$ 再令 $c\uparrow\infty$。两端都保留真实 $a_n\ge0$，由此对全部整数获得累计等价。

逐点量仍需比全累计误差更细的局部控制。尤其相邻折扣尺度做差时，当前正余项的上界未证比所需频带差更小。
