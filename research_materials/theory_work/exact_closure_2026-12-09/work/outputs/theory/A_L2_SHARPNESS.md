# A-L2.3｜两频平方 HS 上界的改进与匹配尺度

作者 @quartz。原问题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。上界作者稿待复核。点态与固定算术类的匹配下界待续做。

## 同域结论

沿用 [A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) 的真实守恒实值 AR(2)、相邻拼接、实际 \(G\)、两个非零白化旋转分量及可选常值分量。保持物理 \(W_g=BG^{-1/2}\pi_1\)、同一指数 Fock 核，零初值、单位 source 增益、先预测再揭晓标签、单轨单遍。\(N\) 为标签数兼更新数，\(V=\|W_g\Pi_S\|_{\rm HS}\)，\(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\)。频率满足冻结参数 \(\|h\cdot\alpha\|\ge\kappa\|h\|_\infty^{-\sigma}\) 对每个非零整数 \(h\) 成立。若 \(V=0\)，所有 \(D_N=0\)。

对任意固定且非空的卡片参数组 \(\mathcal P\)，以下给出显式全 \(N\) 包络及
$$
\mathcal R_{\mathcal P}(N)=\sup_{V>0}\frac{D_N^2}{V^2}
=O_{\mathcal P}\!\left(\left(\frac{\log N}{\log\log N}\right)^{4\sigma+1}\frac{\log N}{N}\right).
\tag{1}
$$
固定同一轨道时把右端乘 \(V^2\)，即为原单位平方 HS 界。在相同对象上，这严格改进 A1 的 \(N^{-1/2+\eta}\) 包络，也排除同域的 \(N^{-1/2}\) 匹配下界。式 (1) 保留对数因子。

供后续做同类下界的非空参数组固定为 \(d=2,\ g_-=1/8,\ g_+=2,\ r_-=1/2,\ r_+=2,\ c_+=1,\ L_{\rm read}=10,\ \kappa=7^{-3},\ \sigma=3\)。A1 §5 的实例两频都在 \([1/4,5/12]\)，故实际度量块的谱在 \([1-\sqrt3/2,1+\sqrt3/2]\subset[1/8,2]\)。两个幅度均为 1，常值分量为零， \(\|BG^{-1/2}\|_{\rm HS}^2\le8\|B\|_{\rm HS}^2\le80\)。A1 的二次根式范数给同一 \(\kappa,\sigma\)。这个参数组用于比较，主上界对所有上述合法 \(\mathcal P\) 成立。

## 按质量保留原子

记 \(s_i=r_i^2/2\)，原谱质量 \(p_k=\pi_1(k_1)\pi_2(k_2)\)，其中 \(\pi_i(j)=e^{-2s_i}I_{|j|}(2s_i)\) 且 \(\sum_j\pi_i(j)=1\)。频率无重合。固定有理 \(S_+\ge\max(1,r_+^2/2)\)、\(0<s_-\le r_-^2/2\)、\(0<\kappa_0\le\kappa\)，取 \(J_0=\lceil2S_+\rceil\)。所有物理支撑原子 \(0,\pm e_1,\pm e_2\)（含可能为零的系数）的质量有统一正下界
$$
p_{\rm sup}=2^{-\lceil8S_+\rceil}\min(1,s_-).
$$
这是原 Bessel 级数首项与 \(e^{4S_+}\le2^{8S_+}\) 的直接结果。A1 的 \(H=\sum\|v_k\|/p_k\) 满足 \(H/V\le\sqrt{5/p_{\rm sup}}\)（Cauchy–Schwarz）。若保留集含物理支撑和零原子，其保留总质量至少 \(p_{\rm sup}\)。

令 \(n=\lceil\log_2 N\rceil\)、\(h=\lfloor\log_2 n\rfloor\)、\(L=2\lceil2n/h\rceil\)。按 [已审阶乘反演](../checks/A2_factorial_inversion.md)，取 \(h\ge h_0\)，其中 \(h_0\ge3\) 使 \(S_+^4 h_0^2\le2^{h_0+2}\)，则 \(S_+^L/L!\le2^{-n}\)，且 \(L/2\ge S_+\)。取
$$
C_u=\max(144\kappa_0^{-2},2^{\lceil2S_+^2\rceil}),\qquad
u_N=C_u(2L)^{2\sigma}n/N,\qquad \Lambda=\{k:p_k\ge u_N\}.
$$
若 \(|k_i|>L\)，则 \(\pi_i(k_i)\le e^{S_+^2}2^{-n}<u_N\)，其中使用 \(S_+^j/j!\) 在 \(j\ge L\) 递减、\(2^{-n}\le1/N\)、\(n\ge8\)。另一边缘概率至多 1，故 \(\Lambda\subseteq[-L,L]^2\)。\(\Lambda\) 有限且其最小保留质量至少为 \(u_N\)。

**逐行尾界。** 把未保留点分为 \(|k_1|>L\) 和其余各行。前者总质量至多 \(4\pi_1(L+1)\le4u_N\)。这是因为 \(I_{j+1}(2s_i)\le[s_i/(j+1)]I_j(2s_i)\)（逐项比较 Bessel 级数），从 \(j\ge J_0\) 起相邻比至多 \(1/2\)。在固定的 \(|k_1|\le L\) 行中，\(|k_2|<J_0\) 的删项至多 \(2J_0-1\) 个，各质量小于 \(u_N\)；对 \(k_2\ge J_0\) 与 \(k_2\le-J_0\)，分别从首个低于阈值的点起，后续以比值至多 \(1/2\) 下降，两个尾加起来至多 \(4u_N\)。因此令 \(A_L=4+(2L+1)(2J_0+3)\)，有
$$
\tau_\Lambda\le A_L u_N .
\tag{2}
$$
若要避免在可计算实数上判定精确相等，可在盒内逐点认证 \(p_k>u_N\) 或 \(p_k<2u_N\)，遇到先成功的比较即保留或删除。两种比较至少一种严格成立。所得集合的质量下界仍为 \(u_N\)，被删除总质量至多 \(2A_L u_N\)。要求 \(2u_N\le p_{\rm sup}\) 保证目标支撑完整保留。以下包络采用这一有理认证版本的尾界。

## 窗长、生效点与容差

固定 \(d_N=\kappa_0(2L)^{-\sigma}\)。从频率假设得到任意保留原子的模 1 间距至少为 \(d_N\)。[窗口附页](../checks/A_L2_window_constants.md) 证明取 \(m=\lceil2/d_N\rceil\) 时，有限谱模型范数项至多 \(V p_{\rm sup}^{-1/2}\exp[-Nu_N/(16m^2)]\)（\(N\ge2m\)）。而 \(m\le3/d_N\)，所以由 \(C_u\ge144\kappa_0^{-2}\)，该项至多 \(V p_{\rm sup}^{-1/2}e^{-n}\le V p_{\rm sup}^{-1/2}/N\)。

保持 A1 的真实 Hardy 误差接口。完整保留目标时，截断前后差等于 \(-F_\Lambda V_\mu\mathbf1_{\Lambda^c}\)。奇异测度等距与盘内乘子估计给范数差至多 \(H(1+d_N^{-1})\sqrt\tau\)。乘子只用保留谱分离、\(\operatorname{Re}C_{\mu|_\Lambda}1\ge P_\Lambda/2\) 以及近原子单独取出一项的估计，见 [A1 §3](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)。从而全部 \(N\ge N_0\) 有
$$
\frac{D_N^2}{V^2}
\le\min\!\left\{1,\ \frac{2}{p_{\rm sup}N^2}
+\frac{80\,C_u A_L}{p_{\rm sup}\kappa_0^{2}}\,(2L)^{4\sigma}\frac{n}{N}\right\}.
\tag{3}
$$
这里使用 \((a+b)^2\le2a^2+2b^2\)、\((1+d_N^{-1})^2\le4d_N^{-2}\) 和 \(H^2/V^2\le5/p_{\rm sup}\)。未达生效点用 \(D_N\le V\)。阶乘反演给 \(L\le20\log N/\log\log N\)，\(n\le2\log N/\log 2\)，且 \(A_L=O_{\mathcal P}(L)\)。代入即得 (1)。

给定整数 \(J\ge\sigma\)，搜一个 \(n_0\ge\max(2^{h_0},2(2J+1))\) 满足
$$
2C_u(8n_0)^{2J}n_0\le p_{\rm sup}\,2^{n_0-1},\qquad
6\kappa_0^{-1}(8n_0)^J\le2^{n_0-1}.
$$
这些是有理比较。各左端除以 \(2^{n-1}\) 在该范围随 \(n\) 递减并趋零，因为 \((1+1/n)^p/2\le e^{1/2}/2<1\) 当 \(n\ge2p\)。因此从该下界加倍搜索终止，以上两式在全部 \(n\ge n_0\) 上继续成立。设 \(N_0=2^{n_0-1}+1\)，则 \(L\le4n\) 和 \(N>2^{n-1}\) 给 \(2u_N\le p_{\rm sup}\)、\(N\ge2m\)。这构造的是实际可核对的生效整数。

若已认证 \(\varepsilon\ge V\)，取 \(N=0\)。否则用任一有理 \(\overline V\ge V\) 和 \(J\ge\sigma\)，在二次幂 \(N=2^n\) 上比较 (3) 的粗有理右端与 \(\varepsilon^2/\overline V^2\)。具体可用 \(A_L\le4+(8n+1)(2J_0+3)\)、\((2L)^{4\sigma}\le(8n)^{4J}\)，并通过任一正有理容差下界执行严格比较。右端趋零，所以搜索必停并证得 \(D_N\le\varepsilon\)，实际投影误差非增。该数是包络给出的充分标签数。

## 比较与下界任务

| 范围 | 旧上界 | 新上界 | 点态下界 | 固定算术类下界 | 最优性 |
| --- | --- | --- | --- | --- | --- |
| 真实两频固定轨道、同一 \(D_N^2\) | \(O_\eta(N^{-1/2+\eta})\) | 阈值式 (3) 乘 \(V^2\) | 匹配尺度待证 | 见下一行 | 开放 |
| 固定 \(\mathcal P\)、\(D_N^2/V^2\) | 盒法 \(O_{\mathcal P,\eta}(N^{-1/2+\eta})\) | (1) | 可从同族固定实例尝试下界 | 匹配对数阶及纯 \(N^{-1}\) 仍待判定 | 开放 |

[截断比较附页](../checks/A_L2_truncation_comparison.md) 认证旧盒法常数与总阶数截断，解释质量阈值如何保住阶乘跳跃。关于近共振，若 \(k\) 是目标原子、\(l\) 在目标支撑外，单位两点差方向的目标投影平方与 \(k\) 的目标能量之比恰是 \(p_l/(p_k+p_l)\)。若两原子都在目标支撑外，则该投影为零。固定 A1 实例的 6 个盒中有 3 个盒的最近差没有接触任何目标原子（运行 4a9dae55-4072-44f3-b1bc-c9c5fef387cb）。这只是有限两点方向的诊断。下一缺口是将完整 Hardy 尾在足够多的近共振频带上做有效的下侧控制，或继续压低 (1) 的对数因子。

## 版本

原始清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。上界使用 A1 正文 SHA-256 f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a、已审 A2.1 阶乘反演 SHA-256 b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6，以及 [C-L2-RATE 基线](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) SHA-256 475f4f5126cf0bcc735f214014c093dc0ccba4f7d4fd5cf7870cac0b53a15c2。窗口的一手来源见窗口附页。
