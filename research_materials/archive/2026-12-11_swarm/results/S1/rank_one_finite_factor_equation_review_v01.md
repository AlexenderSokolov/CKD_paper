# S1 秩一有限因子推广 v01：非作者逐式复核

日期：2026-12-11。审阅者：非作者 Codex 席，chat_18a433b9-7978-8b69-c173-20bb5a345730。作者：chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。

**裁定：接受冻结稿的有限因子推广。** 对每个固定 p、生成 $\mathbb Z/p$ 的 s、常数型无理 $\omega$，以及声明的同一真实系统、实际 SPD 度量和物理标记，混合字符的小除数、归一形式分支、全部实相位的正轴余项及切向比值接口均可扩张到 $X=\mathbb T\times\mathbb Z/p$。每个指定原相位及每个非恒零真实物理投影均有有限阶非零系数；据此，原 last-crossing 回接给每个分别固定的 $c>0,0<\beta<1$ 的范数上极限等于 1，包括半幂端点。未发现此声明域内的硬缺式，无需数学修正。

上游无有限因子切向圆盘接口已由指定记录确认同版两审。正文中的“待审接口”是提交时的状态措辞，不是当前缺失依赖。本回执核的是新增有限因子推广，未把上游仅 p=1 的接受范围自动当成 p>1 的结论。

## 1. 实测版本与实际依据

共享根 P：
E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/。

| 实际文件，路径相对 P | 实测 SHA-256 |
|---|---|
| results/S1/rank_one_finite_factor_extension_v01.md | 010119044e03c59bb2bb98b450143d2dd4dda351fbf06fc8a87859a86eace184 |
| results/S1/specified_phase_scoped_acceptance_v01.json | f6e4c40f996cb86eefc26f25d32aee32f302fc340c3658913bac4a97fe68a22f |
| results/S1/rank_one_formal_entrance_v01.md | f0d2041b32a6566fd8c3126ff9a990acd51b6b4910f8113d243ad7503f771dee |
| results/S1/rank_one_formal_entrance_independent_review_v01.md | 11896fcdb419ebd32c58484b76459eca5ad9cdcfaedcd325e2ec297475bb092c |
| results/S1/director_positive_axis_remainder_v01.md | c9d468997b45c46d84ec08eb75e3b25b8984065848a51f80720f5306cd821339 |
| results/S1/positive_axis_remainder_equation_review_v01.md | ac393e3a3236484006f325be5ab378a4cb4abcf58c802ecd51be8db4ea4c3869 |
| results/S1/positive_axis_remainder_adversarial_review_v01.md | 7b3ea4fc1e55f8692c07995c5f89480c920d129d14955e34152733228c01824f |
| results/S1/director_tangent_disk_specified_phase_v01.md | 68c02677bd400d020fe6326f28fedba31b5d97b261525824ae899889d106d516 |
| results/S1/tangent_disk_specified_phase_equation_review_v01.md | 67f926360345da0c7a599fd4b609f60f8ea020bb4476a475b2214a25a14d75ed |
| results/S1/tangent_disk_specified_phase_adversarial_review_v01.md | 4e1a0d731a960a0365ddbac6661be2bc33d1469802f57fa2fd7287fce6ca97cd |
| results/S1/background_input_digest_correction_v01.json | e2f7d04692f49f00ea1927442d5d9ba7ac30a2bb1d12320e26f0e38244d67be3 |
| sources/background/04_S1_HALF_POWER.txt | 48b2abd1f4cceeaa145c39ad2f0a7445ff3566c11012ec698e1f93826b3a112f |

正文与指定值相符；其表列八项依赖逐项重算全部匹配。指定接受记录绑定同一切向圆盘稿、两份同版独立回执及背景摘要纠正记录，本次已核对这些实际哈希。背景完整 64 位摘要采用上表值；旧稿少一个 a 的录入值由既有纠正记录处理，未覆盖旧文件。

本次实际审读推广全文、上游切向圆盘证明接口、接受记录及两审的范围，核对原形式与正轴接口，并读取冻结 S1-02 的物理声明、S1-03 指定相位非恒零性、S1-04 的整个闭包入口与首步公式。只新增本回执，不修改正文、依赖或其他活动，不复跑实验。

## 2. 混合字符与真一步小除数

用 Haar 概率 $m_X=d\theta\times p^{-1}\sum_l$，字符为
$$
\chi_{k,j}(\theta,l)=e^{2\pi i(k\theta+jl/p)}.
$$
真一步 $\Omega=(\omega,s)$ 的乘子为
$e^{2\pi i(k\omega+js/p)}$。对 k≠0，
$$
p\|k\omega+js/p\|_{\mathbb T}
\ge\|pk\omega+js\|_{\mathbb T}
=\|pk\omega\|_{\mathbb T}
\ge\tau_*/(p|k|).
$$
所以距离至少 $\tau_*/(p^2|k|)$，式 (2) 正确。对 k=0、j≠0，因 $\gcd(s,p)=1$，$js$ 非零模 p，距离至少 $1/p$。p=1 时这类模为空。

故非平凡字符均不固定，唯一移位不变模为 (0,0)。相邻有限分量由真步依次遍历；每个分量内 p 步的连续角转动仍无理，轨道在整个 X 稠密。这里没有将真一步替换为 p 步，也没有把有限分量分别看成互不相连的入口系统。

结合弦距下界，$\Delta^{-1}$ 的模乘子至多
$C_{p,\tau_*}(1+|k|)$。纯有限非零模虽没有连续频率，亦被这个含常数项的界涵盖。对条带差 $h=\rho'-\rho\le\rho_0$，
$$
\sup_k(1+|k|)e^{-h|k|}
\le C_{\rho_0}/h,
$$
故仍只损失一次连续相位条带宽度；不是每个有限分量各付一次小除数损失。

## 3. 有限和 Wiener 尺度、平均 Perron 逆与形式系数

归一化有限 Fourier 变换的逆为对 j 直接求和，乘法卷积的有限指标按模 p 相加，无额外 p 因子。$e^{\rho|k|}$ 对连续指标次乘，故正文的代数乘积、移位等距及相位平均收缩均成立。Dirac 族的强范数恰为
$$
p\sum_qe^{-(\eta-\rho)|q|},
$$
有限。测试双对偶范数是加权系数的上确界，由强范数控制；概率入口在弱范数至多 1。复共轭同时翻转连续和离散指标，不损失同一测试宽度。

每对有限分量上的核均由实际有限三角状态的指数给出解析 Wiener 函数。p 固定，取共同条带并作有限 Fourier 变换，得到正文的双变量绝对和及 $\mathcal D$ 界。允许常数依 p，不要求 p 变化时统一。

严格正核跨全部分量保持正性，因此整个 $L^2(m_X)$ 核算子的 Perron 特征值简单、与余谱隔离；不是每个分量产生一个独立顶特征值。起点为同一
$\Lambda_0=\phi m_X$、$D_0=\kappa\phi$，$m_X(\phi)=1$。这也排除了逐分量另归一的自由度。

零质量平均线性化
$$
\mathcal Tc=Q(\mathcal K^\star-\kappa I)c,\qquad
Qc=c-c(1)\Lambda_0
$$
的有界逆可在整个 X 短推。给 g(1)=0，令
$\widetilde g=g-g(\phi)\Lambda_0/\Lambda_0(\phi)$，则
$\widetilde g(\phi)=0$、$Q\widetilde g=g$。
$\mathcal K^\star\widetilde g$ 的密度 $g_s$ 属于 $L^2(m_X)$ 且正交于 $\phi$。解
$$
(\mathcal K-\kappa I)u=\kappa^{-1}g_s,\quad u\perp\phi,
$$
取 $a=-\kappa^{-1}\widetilde g+u\,m_X$，便有
$(\mathcal K^\star-\kappa I)a=\widetilde g$，所以 c=Qa 满足 $\mathcal Tc=g$。

核平滑到 L² 的界来自双 Wiener 和；反向密度嵌入的常数可取
$p\sum_qe^{-\eta|q|}$。若 $\mathcal Tc=0$，以 $\phi$ 测试得 $c(\mathcal K1)=0$，继而 c 是 Perron 特征泛函；平滑性、简单性与质量零给 c=0。因此逆唯一、有界且不消费连续相位宽度。

真一步只有一个零模，故形式递推的平均条件仍只确定一个常值泛函。逐阶质量零和平均线性化与原式同形。一次 $\Delta^{-1}$ 付 $C(j+1)$、有限卷积不增加导数阶数，归一化平均逆不损失宽度；原解析二次 majorant 因而给正文式 (6) 的 Gevrey-1 界。唯一性限于该 Wiener 拓扑的质量一 Perron 形式分支，不声称形式级数收敛。

## 4. 全部实相位的真实正轴余项

正轴稳定性只使用整个 X 的统一核下界 b、测试核上界 $K_\eta$、概率性和真一步。有限乘积仍满足
$$
bW_i\le B_i(d)\le W_i,\quad
W_{i+1}\ge(1+bx)W_i,\quad
\|B_i\|_{\mathcal A_\eta}\le(1+K_\eta)W_i.
$$
归一化查询在所有连续／有限分量中共同取同一个当前真实点 $a_i$ 的权重，至少 $b^2x/2$。因此振幅收缩跨全部 X 成立；真实入口的居中恒等式把该界变成绝对值界，再经核增量给解析测试范数衰减。没有在各有限分量分别选一个无法拼合的中心。

有符号近似泛函只需质量一、弱范数有界及全部核测试下界 b/2。分母乘积的比较和望远镜和沿原一步均成立，故缺陷 $\varepsilon$ 至多给 $C\varepsilon/x$ 的真实误差。常数对实起相的全部 p 个分量一致。

截断的形式消去、卷积 $\sum i!(u-i)!\le3u!$ 以及小阶区 $mA|x|\le q_0$ 的几何和不受有限因子改变，给式 (7)。在小正轴用稳定性，移去最后一项；在大阶区用概率界及阶乘粗界，得到式 (8) 对所有 M≥1 和同一 $0<x\le x_*$ 成立。x 门槛不随 M 缩小。实际 $D_x$ 余项由统一核测试得出。

因此正轴余项在整个 X 一致，不仅是在某个有限分量上或每 p 步的子轨道上。该实轴结论本身仍不排除全零形式系数；后一步确需切向圆盘论证。

## 5. 有限因子的实际共轭及切向圆盘比较

在全 X 的实际特征闭张成中，J 的解析测试有界性、P 的算子值 Wiener 绝对和来自每个分量上的同一 Fock 解析估计与有限 Fourier 和。$S=J^*J$ 紧、正，$JJ^*=\mathcal K$，故具有简单顶特征值 $\kappa$ 及全空间谱隙。$g=Je_0=\kappa\phi/\alpha$ 在全部分量严格为正。

以混合字符及上节真一步分母解
$$
\Gamma(a+\Omega)-\Gamma(a)=P_a-S.
$$
多项式增长的逆除数被固定条带差吸收，$\Gamma$ 对全部分量有共同算子界。$B_a=I+x\Gamma(a)$ 在小复 x 一致可逆。直接乘开验证式 (9)：
$$
B_{a+\Omega}^{-1}(I+xP_a)B_a
=I+xS+x^2B_{a+\Omega}^{-1}
\bigl(P_a\Gamma(a)-\Gamma(a+\Omega)S\bigr).
$$
中间 B 因子沿同一真实有序乘积消去，未换采样步长。

在 $\mathscr D_L$，$u=\Re x>L|x|^2$。余谱 $\lambda\le\kappa-\Delta$ 满足
$$
1-\frac{|1+\lambda x|^2}{|1+\kappa x|^2}
=\frac{2(\kappa-\lambda)u+(\kappa^2-\lambda^2)|x|^2}
{|1+\kappa x|^2}\ge c_1u.
$$
所以归一化主块收缩为 $1-cu$，扰动仍为 $C|x|^2$；增大固定 L 使 $\varepsilon\le cu/16$。正文的行归一化闭球不变性、分母 $1-3\varepsilon/2$ 下界和 Lipschitz 界
$$
\frac{1-cu+3\varepsilon/2}{1-3\varepsilon/2}
\le1-cu/2
$$
因而对所有实相位同时成立。有限分量只改变统一常数，不改变收缩形式。

真实正轴入口通过式 (8) 的 M=1 和 J 的有界性给
$\lambda_aJ=\alpha[e_0,\cdot]+O(x)$。其 B 共轭归一化行进入同一闭球；真实首步和交织使它满足相同更新，收缩唯一性完成识别。复域延拓的是有界比值
$F_v=R_h(v,x)/R_g(v,x)$，不是任意未归一化入口在整个圆盘的延拓。

式 (7) 的复绝对缺陷乘以 $JB_a$ 并归一化后仍为
$O(|x|t^m m!)$。两个行的 e_0 分量为 $\alpha+O(|x|)$，统一非零；除以收缩间隙 $cu/2$，再用 $u>L|x|^2$ 得式 (10) 的
$C|x|^{-1}t^m m!$。有限相位族的上确界可在同一步比较中取，不要求每个分量独立选择解析分支。

## 6. 全系数为零的排除与有限因子边界

若某指定 v、固定非恒零物理 h 的全部 $\Lambda_j(v)(h)$ 为零，近似分子严格为零。式 (10) 取 m=M+1，额外 $|x|^{-1}$ 由多截一阶支付：
$$
|x|^{-1}(A|x|)^{M+1}(M+1)!
=A(M+1)(A|x|)^MM!.
$$
用 $M+1\le2^M$ 吸收后，小阶区给同一全阶余项；$(M+1)t>q_0$ 时 $Mt>q_0/2$，圆盘内有界性和阶乘粗界支付其余区间。故整个切向圆盘、全部 M 的零级数界成立。

变量换成 z=1/x 后得到右半平面上的 $Ce^{-d|z|}$ 界；上游已审的竖线 Fourier–Laplace 唯一性使用固定指定 v 的这个标量函数，不含新的有限群分析步骤。于是全系数为零将迫使 F_v 恒零。

反证所用 S1-03 非恒零性原本即表述在真紧致相位闭包 X 和稠密真步上。其首个非零标记存在性只用连续性及全轨道稠密；核插入赔率和首标记支配只用全 X 的 b≤k≤1。有限因子不会破坏这些不等式，物理标记可在某些整分量上为零，轨道仍在同一指定起点下有限步到达首个非零标记。正轴解析延拓亦由相同全查询正性收缩提供。因此每个指定 v 的 F_v 确非恒零，矛盾排除了全阶零。

这里只能由一级方程保证一级系数在整个 X 非恒零，不能据此保证它在每个分量均非恒零，或各分量仅有有限例外。正文明确没有用该更强断言，而是使用上述全阶排除，故这一边界不形成缺口。

## 7. 实际 last-crossing 的回接范围

每个指定原相位和每个非恒零真实物理方向现有有限首非零阶 j。式 (8) 给
$$
R_h(v,x)=x^j\Lambda_j(v)(h)+O_v(x^{j+1}),
$$
所以正轴上有有限幂下界。S1-02 的平坦性蕴含已经覆盖每个指定初相、每个有限分量及全部 $0<\beta<1$：
若真实范数上极限小于一，则所有物理投影入口须满足
$Ce^{-a x^{-\beta/(1-\beta)}}$。任何有限幂下界均与之矛盾。有限路径绝对上界给上极限至多一。

因此接受每个固定合法系统、每个指定 v、分别固定的 $c>0,0<\beta<1$、$L_T=\max(1,\lfloor cT^\beta\rfloor)$ 的原范数上极限等于 1。特别含 $\beta=1/2$，不含 $\beta=1$。每前缀零初值、单位增益、真实顺序和 $T-1$ 个过去标签全程保持。相位和物理方向不随 T、c 或 $\beta$ 改选；首个非零阶及阈值允许依指定相位、方向和系统。

## 8. 验收结论

| 新增环节 | 裁定 |
|---|---|
| 混合字符与真一步除数 | 接受，含纯有限非平凡模 |
| 有限和 Wiener 预算和唯一零模 | 接受，p 固定、常数可依 p |
| 全闭包平均 Perron 逆及质量归一形式分支 | 接受 |
| 全部实相位 Gevrey-1 真实余项 | 接受，固定测试宽度 |
| 实际 Hilbert 共轭、行收缩与比值识别 | 接受有限因子扩张 |
| 排除每个指定相位全物理系数零 | 接受，使用已审唯一性及已核全 X 非恒零性 |
| 原 last-crossing 和全部固定 $0<\beta<1$ | 接受，保持真实协议 |

首个硬缺口：本稿声明域内未发现。无需数学修正。可采用范围为 $\mathbb T\times\mathbb Z/p$、s 生成有限因子、连续角常数型、固定实际 SPD 和非零物理目标的上述结论；不外推到较高连续秩、其他算术、随 T 增大的 p 或跨系统一致常数。零物理目标仍为零残差，不适用增长结论。

上游“待审”措辞可按本回执 §1 的当前双审接受记录解释；无需覆盖冻结正文。本次是有限因子扩张的独立逐式验收，不宣称原父题的其余域闭合。唯一新增文件为本回执，未修改任何输入或运行实验。

