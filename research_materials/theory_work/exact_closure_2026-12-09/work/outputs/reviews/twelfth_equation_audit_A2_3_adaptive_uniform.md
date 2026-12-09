# A2.3-uniform 算术类上包络独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab, chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。本会话未参与受审命题推导。
- 判定：PASS
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- A2.3-uniform · `563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/A2.md` | `a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20` |
| `outputs/checks/A2_fixed_frequency_lower_bound.md` | `dfc303d7e051373d0b6c9a45ff3c57d069578bedb956e18e4edf0ddea8bb7141` |
| `outputs/theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md` | `6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1` |
| `outputs/theory/A_LOCAL_HARDY_ENDPOINT.md` | `5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536` |
| `outputs/theory/A2_single_frequency_endpoint_upper.md` | `fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4` |
| `outputs/theory/A2_single_frequency_upper.md` | `c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6` |
| `outputs/theory/A2_arithmetic_adaptive_peak_envelope.md` | `ddb291807d30164e13ec351d3f4dff27b4f64e83320bf82bccb84c96d02c1691` |
| `outputs/theory/A2_arithmetic_class_rate_boundaries.md` | `4ffb0d344a1d8736e4a51982cea178d0a329d1d51a0f4759b047ad7a049f5009` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/A_L1_L2_ALL_REMAINING.md` | `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md` | `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2` |

## 原题与判定

冻结合同先固定 $\kappa,\sigma$ 和非空单频算术类，要求同一物理圆、同一单遍 source 的族最坏平方 HS 有匹配上下阶，允许下界沿明确的无界整数子序列。新稿给出 $E_\mathcal A(N)\le C S(J_N+b+1)^2/N$ 对全部正整数成立，并在每个固定非空类内构造一列 $N_i$，使其下界至少为相同包络的正常数倍。极限算术常数处仍成立。本次通过整个 A2.3-uniform，固定频率的全大整数最优性仍为独立问题。

## 实际物理误差与算术数据

对 $x_t=R_{2\pi t\alpha}e_1$，$A_1=0,\ A_2=R_{4\pi\alpha}$，实际 $G=I_4$。拼接状态的平方范数为 2，实际 $B=[0\ A_2]$ 给 $Bz_t=x_{t+1}$。预测后更新一次，与 $N$ 次历史标签更新一一对应。以 $n=t-1$，归一化真实标签的两坐标合成 $e^{-1}\zeta_1^{n+2}$，$\zeta_j=e^{2\pi ij\alpha}$。Gram 的绝对可和展开为 $\sum_j p_j\zeta_j^{n-m}$，$p_j=e^{-2}I_{|j|}(2)$、$\sum_jp_j=1$。实部与虚部是两条实际实输出的同一因果递推。物理分子在 $e=-1$ 的原子处，$B_{\rm phys}(z)=e^{-1}\zeta_1^2/(1-z\bar\zeta_e)$。

冻结 Hardy 接口把原正交投影的真实逐步能量损失识别为两实输出系数平方和。无理角的概率谱为纯原子、因而奇异，冻结的指数有效性与 Parseval 等式给完整损失和等于初始可见目标能量。故 $D_N^2=\|\mathcal T_N(B_{\rm phys}/A)\|_{H^2}^2$，其中 $\mathcal T_N$ 保留 $n\ge N$ 的系数。实输出合成为一个复数仅把两坐标平方和写为模平方。$D_0=V\le\|W_g\|_{\rm HS}=\sqrt2$。

算术类是在 $[0,1/2]$ 上闭约束的交，$q=1,2$ 排除两个端点，$\kappa>0$ 排除所有有理点。故每个有限 $q$ 的实际最小距离取到且正。以圆周上的 $q+1$ 个点作相邻间距比较，某一间距至多 $1/(q+1)$ 且相应差的整数系数不超过 $q$。因此 $q+1\le S(q)\le\kappa^{-1}q^\sigma$。这些量由算术类决定，未使用要估计的真实误差。任意实类的数学结论与是否给出精确距离数据的认证接口分开。

## 全整数上界和两端余项

由 $p_j=e^{-2}\sum_{m\ge0}1/[m!(m+j)!]$，首项与 $(m+j)!\ge j!$ 依次给 $e^{-2}/j!$ 和 $e^{-1}/j!$，逐项比较相邻分母给 $e^{-1}/(j+1)\le p_{j+1}/p_j\le1/(j+1)$。因此 $J_N$ 的首阈值确有 $p_{J_N}\le1/N<p_{J_N-1}$（大 $N$），再以 $\log j!=j\log j+O(j)$ 得 $J_N\asymp\log N/\log\log N$。

对保留 $[-K,K]$ 的有限分母 $A_K$，不同原子间距至少 $c_\kappa K^{-\sigma}$。避开极点时 $\Re A_K=P_K/2\ge p_0/2$；在保留原子处，分式乘回该简单极点可延拓。各原子取互不交的同阶小弧。物理极点处从 $F_K$ 减常数 $b_e/p_e$ 后分子也无该弧的奇性。去掉该弧原子的背景模、角导数分别为 $O(K^\sigma),O(K^{2\sigma})$。若 $A_K=P_K/2+iY$，质量为 $p_l$ 的原子贡献 $-Y'_l=p_l/4+(Y-Y_{\mathrm{bg}})^2/p_l$。以单调 $Y$ 替换两侧角积分，分母导数项的平方积分不超过 $CK^{2\sigma}p_l^{-1}\int (K^{2\sigma}+y^2)/((P_K/2)^2+y^2)^2\,dy\le CK^{4\sigma}/p_l$。其余导数项在小弧合计 $O(K^{4\sigma})$、补弧 $O(K^{6\sigma})$。逆质量和至多 $C/p_K$，且 $p_KK^{2\sigma}$ 有界，故 Parseval 给式 (3)。

旧分母 $A_I$ 在新原子 $\xi$ 的值为 $A_*$，$Q=A_* /(A_*+p)$。冻结背景后，真实一次增量的有理模型系数为 $-B_*p/[A_*(A_*+p)]$ 乘 $Q^n\bar\xi^n$。利用
$$
1-|Q|^2=\frac{p(2\Re A_*+p)}{|A_*+p|^2}
$$
求几何尾，得配套式 (7) 的精确平方系数范数，并用 $u(1-u)^N\le1/(N+1)$ 得 $C |B_*|\min(\sqrt p,N^{-1/2})$ 的范数界。小弧 $|\theta|\le\sqrt p$ 上，旧背景及分子各变化 $O(j^{2\sigma}|\theta|)$，两个分母均有共同正实部，$|B_*|\le Cj^\sigma$，故差为 $O(j^{3\sigma}|\theta|)$。在补弧，旧比值有 $O(j^\sigma)$ 的一致界，包括在物理极点附近消掉同极点后。再将实际差写为该旧比值乘新增的 $p/(1-z\bar\xi)$ 并除以新分母，得 $O(j^\sigma p/|\theta|)$。冻结模型在补弧也满足此界，因为 $|Q-1|=O(p)$。两侧平方积分给 $O(j^{6\sigma}p^{3/2})$。所有增量的 $H^2$ 范数可和，紧子盘上同时由质量可和得到完整分母的极限，两者确定同一完整 $F$。

写 $J=J_N$、$K=J-b$，取 $J>2b+2$。由上相邻比及 $p_{J-1}>1/N$，
$$
p_K\ge p_{J-1}\prod_{i=K+1}^{J-1}i\ge c J^{b-1}/N.
$$
故有限项的范数至多 $CN^{-1/2}J^{2\sigma-(b-1)/2}=O(N^{-1/2})$。中间 $K<j\le J+b$ 共 $4b$ 个带符号原子，离物理角色的索引差至多 $J+b+1$，因此该段合计 $CS(J+b+1)/\sqrt N$。远端 $j\ge J+b+1$ 可用 $p_{J+b+1}\le J^{-b-1}/N$ 和几何比，范数至多 $C J^{\sigma-(b+1)/2}/\sqrt N$。全段模型余项由下相邻比 $p_{K+1}\le C J^{b-1}p_J$ 给
$$
\sum_{j>K}j^{3\sigma}p_j^{3/4}
 \le C J^{3\sigma+3(b-1)/4}N^{-3/4}=o(N^{-1/2}).
$$
取平方并统一于同一个类即得上界。有限小 $J$ 对应有限个 $N$，以 $D_N\le V$ 吸收。HS 范数要对平方包络开方。

## 纪录位置、真实局部下界与配对

$S$ 的严格纪录有无界多次。若充分大的每个纪录 $q$ 均有 $S(q+a+b)>2S(q)$，选择该范围内第一个越过两倍的索引。首次越过自身是严格纪录，反复迭代使位置线性至多增长、值指数至少增长，与 $\kappa^{-1}q^\sigma$ 矛盾。因此有无界纪录满足式 (5)。严格纪录意味着当时实现最大逆距离的分母就是 $q$，类的紧性给实际达到的合法 $\alpha_q$。对 $\ell=q-1$，$d=|\zeta_\ell-\zeta_{-1}|$ 与 $\|q\alpha_q\|=1/S(q)$ 同阶，因此 $c_\kappa q^{-\sigma}\le d\le C/q$。该选角在原类内，未修改 $\kappa,\sigma$。

在有限背景 $H$ 中，抽出唯一物理原子 $e=-1$。对 $|j|\le\lfloor\log q\rfloor$、$j\ne e$，当 $d=O(1/q)$ 时三角不等式保留 $\zeta_e$ 到该原子的算术距离的一半。高索引余项用 $Cq^\sigma$ 乘阶乘尾。故 $H=p_e/(1-\xi\bar\zeta_e)+O(1)$，$p_0/2\le\Re H\le1/2$，$|H|\asymp |B_*|\asymp d^{-1}$。$h=p/H$ 的实部为 $p\Re H/|H|^2$，$|h|\asymp pd$。把 $\Delta=|1+h|-1$ 用 $(2\Re h+|h|^2)/(|1+h|+1)$ 写出，得 $\Delta\asymp pd^2$，且 $v-1=O(pd)$。令 $r=1-\Delta,\ \lambda=r/(1+\Delta)$。在 $r\xi vw$ 上冻结背景及分子，从 $(B_*/H)(1-rvw)/(1+h-rvw)$ 得稿件模型，只有一个非恒模态，$\lambda$ 为实正。

$|\theta|\le\sqrt\Delta$ 时真实点离 $\xi$ 至多 $C\sqrt\Delta$。除本原子外盒内分母保留 $cq^{-\sigma}$ 的间距，故背景和分子变化均为 $O(q^{2\sigma}\sqrt\Delta)$。盒外尾由 $1-r=\Delta$ 给 $O(\tau_{2q}/\Delta)$，且 $\tau_{2q}/p_{q-1}$ 小于任意负幂次。比较比值的两分母有共同正实部，故式 (8) 的误差为 $O(q^{3\sigma}\sqrt\Delta+q^\sigma\tau_{2q}/\Delta)=o(1)$。全圆 $F_r$ 有 Hardy 范数 $\le\sqrt2$，冻结模态系数 $O(pd)$、$1-\lambda^2\asymp\Delta$，所以 $R$ 也一致有界。

$\Psi(w)=w^N(\Delta/(1-rw))^2$ 的 $L^1$ 范数是 $\Delta^2/(1-r^2)\le\Delta$，$H^2$ 范数平方是 $\Delta^4(1+r^2)/(1-r^2)^3\le2\Delta$。小弧外平方积分 $O(\Delta^4 \int_{\sqrt\Delta}^{\pi}t^{-4}dt)=O(\Delta^{5/2})$。故真实误差与检验的配对为 $o(\Delta)$。$N\ge1$ 时常数项正交；对 $N\Delta\le1$，模型配对模为
$$
\left|\frac{B_*p}{H^2(1+h)}\right|
        \frac{\Delta^2\lambda^N}{(1-r\lambda)^2}\ge cpd .
$$
其中 $1-r\lambda\asymp\Delta$、$\lambda^N$ 一致有正下界。因 $\Delta/(pd)=O(d)\to0$，真实配对保留该下界。$\Psi$ 仅有 $n\ge N$ 系数，且复半径限制不增加这些系数的模，故 $D_N^2\ge c p^2d^2/\Delta\ge cp$。

取 $N_q=\lfloor1/\Delta\rfloor$，晚处 $N_q\Delta\ge1/2$，得 $N_q E_{\mathcal A}(N_q)\ge c S(q)^2$。$a=\lceil2\sigma\rceil+1$ 保证 $p_{q-1+a}\le p q^{-a}\le\Delta\le1/N_q$，故 $J_{N_q}+b+1\le q+a+b$。这与纪录的位置界合给精确所需的同尺度下端。$N_q\to\infty$，可以抽取严格递增列。此处见证角可随纪录位置改变；由配套稿的连续分数构造才在有余量的某些类中得到固定角见证。

## 配套算术边界与量词

- $K_\sigma=\inf_q q^\sigma\|q\alpha\|$ 上半连续，在闭半区间可取最大且边界为零。$\sigma=1$ 时按 $K+1\le S(K)\le \kappa^{-1}K$ 直接得峰值尺度 $M_N^2/N$。任取固定合法角的收敛分母还给 $\|q_i\alpha\|<1/q_i$，可用同一局部 Hardy 下界。
- $\sigma>1$ 且 $\kappa<\kappa_*(\sigma)$ 时，选严格满足 $\kappa'>\kappa$ 的基准角并冻结有限连分数前缀。对较大的已保留分母，$q_{i+1}+q_i\le q_i^\sigma/\kappa$ 由严格余量与 $\sigma>1$ 给出；有限个小分母由前缀区间收缩保留严格约束。从切换处用 $a_{i+1}=\lfloor q_i^{\sigma-1}/(4\kappa)\rfloor$，保持 $q_{i+1}+q_i\le q_i^\sigma/\kappa$ 且 $q_{i+1}\gtrsim q_i^\sigma$。相邻收敛分数基的行列式为一、两误差异号，使中间整数的误差至少前一收敛分母的误差。故所有正整数共同合法，且这个固定角有无穷多次 $q_i^\sigma\|q_i\alpha\|$ 有界。
- 固定类若 $\liminf_q\inf_{\alpha\in\mathcal A}q^\sigma\|q\alpha\|$ 有限，按这些近共振分母用局部下界 给出 $N_q E(N_q)\gtrsim q^{2\sigma}$，且 $M_{N_q}\asymp q$。若该下极限无穷，从有限首项与任意大的统一饱和常数分割得 $S(K)=o(K^\sigma)$，自适应上界即给 $o(M_N^{2\sigma}/N)$，与配套稿用细分母界的直接推导一致。极限单点例 $\alpha_0=\sqrt2-1,\ \sigma_*=\log(1+\sqrt2)/\log2$，$q=1,2$ 两项均为 $\alpha_0$，这两项在两侧分别严格降低。$q\ge3$ 由非零整范数给 $q^{\sigma_*}\|q\alpha_0\|\ge q^{\sigma_*-1}/(2\sqrt2+1/(2q))>5/12>\alpha_0$。故这一极限类是单点，真实峰值尺度是 $M_N^2/N$。其他极限类统一使用新的 $S$ 尺度。
- 在谷点检验中，若新原子离物理原子至少 $c(1+\log j)^{-\sigma}$，则 $|B_*/A_*|\lesssim(1+\log j)^\sigma$。否则抽取物理原子，使用至 $\lfloor\log j\rfloor$ 的合法距离及阶乘尾得 $A_*=p_e/(1-\xi\bar\zeta_e)+O(1)$，比值一致有界。以 $n_K=\lfloor K^{2\sigma+1/2}/p_K\rfloor$ 时，有限项归一化贡献 $O(K^{-1/2})$，增量贡献由 $p_{K+1}/p_K\le1/(K+1)$ 给 $O((1+\log K)^{2\sigma}/\sqrt K)$，模型余项更小。故粗尺度 $M_N^{2\sigma}/N$ 可能在无界谷点失配。对于 $\sigma=1$，粗尺度与自适应尺度等价，这特别排除全大整数的同阶下界。

冻结原题允许上述明确的无界匹配序列。整个证明使用先固定的同一算术类及同一物理读出规则。原较粗候选在新全整数上界下失效，而自适应包络给出了各类自己的正确峰值尺度。后续的点态最优率、一般类的逐 $N$ 双边精度或通用可计算判别不在本回执的通过结论内。
