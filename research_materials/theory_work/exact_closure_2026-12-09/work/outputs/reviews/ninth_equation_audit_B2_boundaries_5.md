# B2.5 独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。本会话未参与受审命题推导。
- 判定：NEEDS_REVISION
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- B2.5 · `4cee8fcfc4bc22a282263256fe0e20ec12156a6b306df1ada37b027c945dfb75`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/theory/B_METRIC_ORBIT.md` | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| `outputs/theory/B_CONSERVING_MULTIFREQUENCY.md` | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| `outputs/theory/B_RESONANT_HAAR_MERGE.md` | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| `outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md` | `f74e8b69e278affc53b7fb931b9deebb32c3da35ad8c7a187ef416fd61247496` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/results/B_exact_depth/B0_canonical_corrections.md` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |

## 原题范围与判定

冻结 B2.5 和任务卡 §5.5 要求在同一实际核、同一物理读出、同一历史访问协议下覆盖直流、零幅、重频、共振、正负一、读出和实际度量退化。§1 首行需要明确排除仍有活动负一分量的轨道。下述其余结论通过逐式复核。

## 独立复推

- 核指数为 $(z_t-z_s)^\top Gz_s$。写 $z_t=c+v_t$，立即得到 $(v_t-v_s)^\top Gv_s+(v_t-v_s)^\top Gc$。若实际度量在轨道张成上守恒，$+1$ 空间与其余活动空间正交，公共静态指数消掉，物理 $Bc$ 保留。一般 $G$ 下第二项恰在 $v^\top Gc$ 沿轨道为常量时消掉。即便该项消掉，仍须检验活动空间上的等距性。正查询因子由 $q_G(\theta,\theta)=1$ 强制为常量。对差核，将正反向对数相减再取查询相位的 Haar 平均得自能量恒定，由双线性延拓得轨道张成上的等距性。反向由等距性和生成轨道稠密得到。
- 实际残差初值是 $y$。把预测层 $v'=(I-A)v+(A-D_A)y$ 改写得 $r'=(I-A)r+D_Ay$，适用于匹配的 $A=DQ,D_A=D$ 与原 source 的 $A=Q,D_A=I$。两固定点同为 $Q^{-1}y$。常值轨道上 $Q$ 为下三角全 1，$r^*=be_1$。对 $T\ge2$，$(I-Q)^L$ 在 $2,\dots,T-1$ 上选出 $L$ 个降序索引，恰给 $(-1)^L\binom{T-2}{L}b$，覆盖 $L=0$ 和终止边界。matched row 中 $C_{\rm av}\mathbf1=\mathbf1$，故 $L\ge1$ 时 $r_T^{(L)}=-b[(I-C_{\rm av})^Le_1]_T$，一层为 $b/T$；固定 $T$ 的三角谱均小于 1。两算法的首槽恒为 $y_1$，全零目标各层恒零。
- 零幅以 $I_n(0)=\mathbf1_{n=0}$ 从核展开删除，并同时删除相位和物理系数。重频、正负及共振在实际闭包上按 $\mathbb Z^m/\Lambda$ 合并，Bessel 绝对和使质量求和合法，物理系数按实际初相位相加。反号角色等于其逆，孤立或与其余闭包因子独立的符号块由两点核和差给 $\tanh x$。相关因子采用完整类质量之比。伴随特征向量 $(a,b)$ 满足 $a=\lambda b$、$B(a,b)=\lambda a$，故单位模特征角色的完整物理读出为零蕴含合并状态为零，部分坐标仍可抵消。卷积时零系数删去该输入模式的强迫贡献；一般非卷积可从其他实际输入模式生成该输出角色。
- 由 Bessel 正级数 $I_1/I_0=x/2+O(x^3)$，同时 $\|u_{\pm e_i}\|\le r_i\|BG^{-1/2}\|/\sqrt2$。有共同能量、频数和算术常数时，加权系数和由阶乘尾一致控制。B2.4 的近共振核反例保留各原单位物理系数并随频率更新实际 $A_2,B$，足以排除核平均的一致性。度量族 $G_s=s^2I,z_1=(b_0/s,b_0/s)$ 的白化轨道不变，非零物理标签的幅值随 $s^{-1}$ 增大。该反例量化的是允许初态变化且仅共享白化半径的族。

## 首个需修正的分支

§1 第一行若按 B2.1 把「旋转」理解为非实旋转块，纯负一轨道满足全部旋转振幅为零，但其状态和标签均交替。取标量 $A_1=0,A_2=1,z_1=(1,-1),G=I_2$。这时 $z_2=-z_1$，$Q_{21}=\exp(-4)$，$y_1=-1,y_2=1$。原 source 的 $r_2^{(1)}=1+e^{-4}>0$，常值公式却在 $T=2,L=1$ 给零。将表首行及其公式域统一为 $z_t=z_1$，即全部非实活动分量与 $c_-$ 都为零。纯负一轨道继续沿符号角色行处理。此修订只需明确分支条件，无需改写常值或符号公式。
