# B3.1 固定层下界独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。本会话未参与受审命题推导。
- 判定：PASS
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- B3.1 · `dd685ad3a456599650e79e528cc8cadae724ae276ab8623be4ac32487b95b912`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B3.md` | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| `outputs/theory/B_CONSERVING_MULTIFREQUENCY.md` | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| `outputs/theory/B_METRIC_ORBIT.md` | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/theory/B_RESONANT_HAAR_MERGE.md` | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/results/B_exact_depth/B0_canonical_corrections.md` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| `inputs/round2/results/B_exact_depth/B1_orbit_propagation.md` | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |

## 原题与适用域

固定实际系统、实际度量和初态，使用原 matched row 与真实原单位末槽误差。对每个固定整数 $L$，复核一般实际 $G$ 与共振闭包上的精确 limsup，及纯单频的同一系统坏相位与整数必要层数。当前主稿已在物理直流支路分别处理 $L=0$ 与 $L\ge1$。

## 独立重推

1. 写 $P_T$ 为相位采样。由 $r^{(\ell+1)}=(I-A_T)r^{(\ell)}+D_Ay$ 及 $f_{\ell+1}=(I-\mathcal A_G)f_\ell$，物理余项为 $\sum_{\ell=0}^{L-1}(I-A_T)^{L-1-\ell}(D_Ay+(P_T\mathcal A_G-A_TP_T)f_\ell)$。B2.3 §§4–6 对实际 $y$ 给解析延拓和固定 $L$ 的残差界 $S_L(K)[Y/(q_{\min}\sqrt T)+\beta\widetilde\varepsilon_T]$。逐非平凡真实角色的几何和趋零，指数权可和，所以此界趋零，包括无共同小除数、非卷积、周期及混合闭包。每个后缀为原稠密半轨道的平移，故访问任一最大点附近相对开集有无界多次。由反三角不等式得到 (1)。$L=0$ 余项为零，$f_L\equiv0$ 时实际误差趋零。
2. 对 $0\le m<M_L$ 取 $\|f_L\|>(M_L+m)/2$ 的相对开集。可直接用 B2.3 §6 认证有限起点。对 $L>0$ 先选 $J$ 使 $S_L(K)\beta\tau_m(J)<(M_L-m)/4$，此处 $\tau$ 的下标是相位维数。盒内有限正频距可用精确关系成员资格与外向界。取整数 $T_0$ 使剩余的 $S_L(K)D(J)/\sqrt{T_0}<(M_L-m)/4$，则所有超过起点的开集访问有 $\|r_T^{(L)}\|>m$。$L=0$ 可取 $T_0=1$。证明只需访问无界性，无须选取任意相位族回归长度。
3. 卷积对完全合并后的角色对角化，理想系数为 $\bar u_j(1-\lambda_j)^L$。守恒纯单频无物理直流时 $M_L=q^LM_y$，最终全尾精度必有 $q^LM_y\le\varepsilon$，解此不等式得到 (2)。严格小于时用余量认证充分性。混合直流时 $\lambda_0=1$，故 $f_0=y_{\rm dc}+y_{\rm osc}$，从第一层起 $f_L=q^Ly_{\rm osc}$；纯直流 $M_L=0$ 于每个 $L\ge1$。一般实际非卷积支路始终用 $\mathcal A_G$ 的实际目标，允许模式耦合和相位零点。

## 等号的物理反例

令 $R$ 为二维旋转，$A_1=0,A_2=R_{4\pi\alpha}$，则 $A_2x_{t-1}=x_{t+1}$。实际 $G=I_4$ 守恒，$\|z_t\|^2=2b^2=1/100$，$\langle z_t,z_s\rangle=x\cos(2\pi(t-s)\alpha)$，真实 $y_t=x_{t+1}$ 始终范数 $b$。对 $j\ge1$ 令 $n$ 为最接近 $j\sqrt2$ 的整数。由 $|n^2-2j^2|\ge1$ 且 $n+j\sqrt2\le2\sqrt2 j+1/2<4j$，得到所用小除数。

用 $k=T-s$ 写一层，严格历史项在实际 $y_T/b$ 方向上的归一化投影是 $\sum_{k=1}^{T-1}e^{x\cos(2\pi k\alpha)}\cos(2\pi k\alpha)/Z_T$，分母 $Z_T$ 含 $k=0$。减去理想幅值 $q$ 后的分子恰为 $e^x+\sum_{k=0}^{T-1}g(k\alpha)$。注意首项符号为正。$g_0=0$ 来自 $\lambda I_0=I_1$。$g_h$ 偶实且 $|h|$ 加权绝对可和，故有限几何和可由一致收敛的 $H_g(T\alpha)$ 表示。投影分子对相位的均值等于 $e^x+\tfrac12\sum_{h\ne0}g_h=e^x+\tfrac12g(0)=(1+\lambda)e^x/2$。因此存在开弧上投影严格大于 $bq$，真实模长也严格大于 $bq$，并在同一系统上无界次发生。容差 $bq$ 的层数 0、1 均不能满足最终全尾要求，层数 2 由 $bq^2<bq$ 和余量可达。

## 最终范围

通过修订后字节的 B3.1 完整合同。固定整数层的 limsup、坏相位、有限误差起点、单频整数条件与等号反例均在原物理协议内。
