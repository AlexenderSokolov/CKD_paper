# A1/A2 数学与文献审查

日期：2026-12-11。对象：用户上传的《CKD 二阶系统理论外部文献调查与下一轮证明路线深度研究报告》D.2、D.3、相应文献与决策段。页码以本轮48页渲染为准。本文属于研究建议审查，不改变原题验收状态。

## 一、逐项清单

| ID | 报告内容与位置 | 本轮判断 | 需要补充或纠正 | 下一步 |
|---|---|---|---|---|
| A101 | D.2，页33：Evertse固定S单位工具对原端点的作用 | 可吸收范围判断 | Theorem 2固定有限S；不能把常数对S的依赖抹去。报告关于一般变S有效性及“能绕开全部障碍”的断言未获足够证据 | 保留固定支撑障碍；变S方法单列候选 |
| A102 | D.2：Bennett指数1.79155未达到普通同时逼近临界1.5 | 核对通过 | 原文给有理数误差的有效下界；换成q乘的最近整数误差后需同步改指数 | 不把它当作lambda_d正性判定 |
| A103 | D.2：Chow–Yang/Littlewood边界 | 可吸收，保留单向归约 | 原文引言明确说明固定sqrt2/sqrt3对仍未解决；CKD lambda_d=0到Littlewood是单向。lambda_d>0与Littlewood也没有矛盾 | 从近期主攻中降级，保留精确开放命题 |
| A104 | D.2：2026 Matala-aho、Dhanda–Flynn–Haynes新稿 | 核实存在及摘要，全文本轮未成功打开 | 不继承报告“全文已核”的核验等级；摘要已显示前者特殊类、后者全数域基，仍需精确定理前提 | 取得原PDF后核查定理7/26及3，暂作线索 |
| A105 | D.2及B表：BHKV Theorem1–2作为收缩靶结论 | 引文定位需改 | 其Thm1是dim Bad_A=n，Thm2是分形交的满维结论；STP/MSTP陈述可在Dolgopyat–Fayad §6.1 Thm20–22定位 | 区分“坏靶集合大小”和“某固定靶必命中” |
| A106 | D.2：一般收缩靶文献不直接覆盖移动Bessel薄层、每个大整数N | 可吸收核心边界 | 还需强调原靶与频率固定、区域随N变化、真实物理支撑 | 以精确命中命题组织后续 |
| A107 | 页34：把Bessel等质量层写成k1 log k1+k2 log k2=log(N rho^2)附近1/log X薄带 | 候选近似需精化 | log(1/p_k)有(log2−1)(k1+k2)和对数项；其O(X)修正远大于要求O(1)的质量带宽。只保留首项不能定位这种薄带 | 用完整Bessel对数质量或有显式误差的Gamma展开定义曲线 |
| A108 | 页34：每个薄层有约X/log X格点、期望命中数发散 | 启发，缺逐整数计数定理 | 连续面积不直接给所有N的格点数；平均命中也不能给固定相位逐N命中 | 先给带边界项的格点数上下界 |
| A109 | 页34：Poisson加Fejer下逼近、双线性指数和 | 值得保留为路线 | 原报告未给权函数、负频率、零频项误差、薄层边界和均匀余项的完整构造 | 建立一份精确求和恒等式；再判断联合抵消需求 |
| A110 | 页34：逐m的van der Corput不足，需联合抵消才能突破低谷3/2 | 条件推算有方向价值 | 该阈值依赖A107–A109有效且误差统一；“至少X^(1/4+eta)”是所拟估计中的要求，不是普适不可能性 | 作为远期谐波分析任务，不压过近期短引理 |
| A201 | D.3，页34–35：A2-L1显式整数变换 | 精确代数核对通过，适合写成短候选命题 | 行列式1只针对(u,v,p)变换；后续清分母是有限指数嵌入。正性/零性等价在每个固定n成立，常数依赖n | 整理完整高度比较与双向序列映射，独立复核 |
| A202 | 页35：半整数极值族去epsilon端点等价于A1普通端点 | 有条件可吸收 | 需A2-03整稿通过、真实谱端点判据对该有限频率族适用、固定参数族统一常数和合法实现；没有解决端点本身 | 把两个攻关任务合并为同一困难的不同表述 |
| A203 | 页35：变半径使单原子径向窗口宽度从O(1)变为O(Q) | 合理结构提示 | 需把sup_r、对N求和、质量/零点随r的一致误差写全 | 先证一个原子的统一窗口估计 |
| A204 | 页35：据此猜测变半径族低谷能填到4 | 开放猜想，证据不足 | 老上界方法退化不能建立新下界；近共振索引约Q^gamma的逐Q计数未证；时间窗覆盖也未证 | 提出联合“选半径+共振+质量配对”命题，先查必要条件 |
| A205 | D.3：把整数16/32/61单尺度覆盖改为同对象多尺度递归 | 可吸收计划方向 | 三个指数是三个对象，不能互相拼成Q趋无穷；须有递归不变量和覆盖误差 | 固定一个sigma建立一层可重复的精确变换 |
| A206 | 页36：Briggs c*=0.2857082直接扩张共同kappa到约0.285 | 明确错误，应撤回 | c*是大高度liminf；项目b_2是全部高度inf。对任何二维频率，b_2<=1/4，所以kappa>1/4的原族为空 | 改成“候选坏逼近频率；共同kappa须另算低高度+无限尾” |
| A207 | 页36：坏逼近单点即可证明新范围每个N匹配 | 报告正确保留其不足，但前半非空性常数需先纠正 | 非空性、固定成员峰值子列、全整数族上确界是三步不同任务 | 分别立命题，不沿用0.285 |
| A208 | D.3：Schmidt子空间定理给每epsilon的4+epsilon上界 | 可继承已有候选范围 | Adiceam–Shirandami Thm1.1只是经典子空间定理重述，不能提供无epsilon端点或有效最大例外高度 | 保留已有候选，完成A2-03审查 |
| A209 | D.3及总表：A1a和A2无epsilon方向应降级，优先现有A2稿验收 | 赞同研究组织 | A2-L1双向归约给出了任务合并理由；其正确性要写成独立证明 | 先收小命题与既有稿，再投入新无穷尺度问题 |

## 二、两条可以直接检查的数学事实

### 1. 全高度共同常数不可能到0.285

原定义：
\[
b_2(\alpha)=\inf_{h\in\mathbb Z^2\setminus\{0\}}
\|h\|_\infty^2\|h\cdot\alpha\|_{\mathbb T}.
\]

考虑圆周上的四个点
\[
0,\quad\alpha_1,\quad\alpha_2,\quad\alpha_1+\alpha_2.
\]
若有重合，已有高度1的零距离；否则四个相邻圆弧中至少一个长度不超过1/4。对应的两点差为某个非零h·alpha，且h的两个坐标均在{-1,0,1}，所以||h||∞=1。故
\[
\boxed{b_2(\alpha)\le1/4\quad\text{对一切 }\alpha\in\mathbb T^2.}
\]
此论证也适用于任意指数sigma，因为见证高度等于1。

Briggs原文的c*为无穷解/liminf定义（原PDF页2–3），与b_2的量词不同。其例G（原PDF页5）给alpha≈0.4848739573、beta≈0.5404925035。仅用h=(1,1)就有
\[
b_2(\alpha,\beta)\le\|\alpha+\beta\|_{\mathbb T}\approx0.0253664608.
\]
这里的十进制演示用于说明；上面的全局1/4界是完全精确的证明，不依赖数值误差。

正确保留的文献用途：Briggs提供渐近坏逼近的显式数域频率线索。若要成为冻结族成员，应另算整个低高度域并认证无限尾，得到自己的kappa_global。

### 2. A2-L1的代数归约值得保留

固定整数n≥60，令
\[
a=2^{-(n+1)}\sqrt2,\quad b=3^{-(n+1)}\sqrt3,\quad
\kappa_*=(4+3a+b)^{-1},\quad
\alpha_*=(\kappa_*,(2+a)\kappa_*).
\]
对h=(h1,h2)、p∈Z，取
\[
u=h_1+2h_2-4p,\quad v=h_2-3p.
\]
则
\[
h\cdot\alpha_*-p=\kappa_*(u+va-pb).
\]
整数变换矩阵与逆矩阵为
\[
T=\begin{pmatrix}1&2&-4\\0&1&-3\\0&0&1\end{pmatrix},\quad
T^{-1}=\begin{pmatrix}1&-2&-2\\0&1&3\\0&0&1\end{pmatrix}.
\]
它们都为整数矩阵，det T=1。上述恒等式已用SymPy精确核对，结果为0。

正向清分母：
\[
M=6^{n+1}u,\quad A=3^{n+1}v,\quad B=-2^{n+1}p.
\]
于是
\[
h\cdot\alpha_*-p=\frac{\kappa_*}{6^{n+1}}
(M+A\sqrt2+B\sqrt3).
\]
原稿中|p|≤2H、|v|≤7H给H1=max(|A|,|B|)≤7·3^{n+1}H。
对趋近端点的序列，H1也趋于无穷；否则p、v有界且u无界，线性式不能趋零。

反向：对(A,B)及M取最近整数，令
\[
(u,v,p)=(M,2^{n+1}A,-3^{n+1}B).
\]
经T^{-1}返回h，则
\[
h\cdot\alpha_*-p=\kappa_*(M+A\sqrt2+B\sqrt3),\quad
H\le4\cdot3^{n+1}H_1.
\]
当右端足够小时p自动是最近整数。此时h不能为零；若h=0则左边是整数，而足够小迫使p=0，继而原非零(A,B)矛盾。

因此每个固定n下有报告给出的比较：
\[
\frac{\kappa_*}{49\cdot54^{n+1}}\lambda_d(\sqrt2,\sqrt3)
\le \lambda_d(\alpha_*)
\le 16\cdot9^{n+1}\kappa_*\lambda_d(\sqrt2,\sqrt3).
\]
可导出两者同时为正或同时为零。这是归约，尚未判定哪个分支成立。物理族的无epsilon上界推论仍要接回已写出的谱端点判据及A2候选稿验收。

## 三、A1薄层需要保留的精度

对固定实例
\[
p_k=e^{-2}I_{k_1}(1)I_{k_2}(1)
\]
且两坐标均大，固定参数的Bessel首项与Stirling给
\[
\log(1/p_k)
=k_1\log k_1+k_2\log k_2
+(\log2-1)(k_1+k_2)
+\tfrac12\log(k_1k_2)+O(1).
\]
固定倍数质量窗口对应log质量宽度O(1)。因此在法向梯度约log X时，目标几何宽度约1/log X。被省去的线性项却有O(X)，产生约X/log X的位置变化。研究联合指数和之前，应先用完整质量函数或足够精细的渐近式定义f_N。这是修复路线的具体第一步。

## 四、本轮外部文献证据

- Briggs, Some explicit badly approximable pairs, 原文PDF：https://arxiv.org/pdf/math/0211143 。已核页2–3常数定义、页5例G及“initial transient”说明。web ref turn143273204view0。
- Evertse, On sums of S-units and linear recurrences, 原文PDF：https://www.numdam.org/item/CM_1984__53_2_225_0.pdf 。已核Theorem2的固定S及常数依赖；未声称全面验证全部变S文献。ref turn143273204view1。
- Bennett, Simultaneous rational approximation to binomial functions：https://personal.math.ubc.ca/~bennett/B-Binom.pdf 。已核摘要及引言的1.79155、有效阈值。ref turn262451760view0。
- Chow–Yang：https://arxiv.org/pdf/1902.06081 。已核引言(1.1)固定根式未决说明及几乎处处量词。ref turn262451760view2。
- Bugeaud–Harrap–Kristensen–Velani：https://irma.math.unistra.fr/~bugeaud/travaux/BHKV.pdf 。已核Theorems1–2的Hausdorff维数陈述，不能用报告的STP概括代替。ref turn372821726view2。
- Dolgopyat–Fayad, Limit theorems for toral translations：https://arxiv.org/pdf/2006.11748 。已核§6.1 Theorems20–22及STP/MSTP定义，ref turn943521535view1。
- Adiceam–Shirandami：https://arxiv.org/pdf/2411.01247 。已核p2 Theorem1.1及缺乏有效性的讨论，ref turn943521535view0。
- Matala-aho 2026：https://arxiv.org/abs/2608.20028 。检索核实元数据和摘要，PDF及HTML读取失败；本轮未核全文。ref turn262451760academia9。
- Dhanda–Flynn–Haynes 2026：https://arxiv.org/abs/2609.29469 。检索核实元数据、摘要及作者发表列表，PDF/HTML读取失败；本轮未核Theorem3原文。ref turn262451760academia10，作者列表 https://www.math.uh.edu/~haynes/publications.html 。


