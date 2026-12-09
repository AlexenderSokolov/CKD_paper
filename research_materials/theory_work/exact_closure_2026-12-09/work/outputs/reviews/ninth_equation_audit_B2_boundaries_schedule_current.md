# B2.5 与 B2.6 修订版独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。本会话未参与受审命题推导。
- 判定：PASS
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- B2.5 · `4cee8fcfc4bc22a282263256fe0e20ec12156a6b306df1ada37b027c945dfb75`
- B2.6 · `d76e3bfaadea711ba70436572cf285faedc8de5210e6ba70e2d203346b328b39`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/theory/B_METRIC_ORBIT.md` | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| `outputs/theory/B_CONSERVING_MULTIFREQUENCY.md` | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| `outputs/theory/B_RESONANT_HAAR_MERGE.md` | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| `outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md` | `bbd1bedf9a95b94144db42cfc748ecbe12c20dd28372bd69868cc5b7c9c09099` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/results/B_exact_depth/B0_canonical_corrections.md` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |

## 原题范围与最终判定

B2.5 的直流、零幅、共振、重频、正负一、物理读出及实际度量退化，以及 B2.6 的常数、可执行充分整数和完整适用域均通过。数学结论针对同一固定真实紧致有限频系统、原单位误差、任意实际 $G\succ0$。算法性结论的输入含认证数值表示及独立精确关系判定。当前附稿给出完整三列域表，稳定 B2 入口和 当前 附稿在审稿中分别锁定，并由逐题账本的 primary_artifact 与 required_artifacts 字段串联。

## B2.5 边界完整性

从 $q_G=\exp((z_t-z_s)^\top Gz_s)$ 和 $v'=(I-A)v+(A-D_A)y$ 得 $r'=(I-A)r+D_Ay$。原 source 取 $A=Q$、$D_A=I$，匹配版本取 $A=\operatorname{diag}(1/Z_t)Q$ 和 $D_A=\operatorname{diag}(1/Z_t)$。固定点均为 $Q^{-1}y$。首槽没有标签头输入，故任意层误差均为 $y_1$。

新版将常值分支限定为所有非实活动旋转分量及 $c_-$ 均为零，等价于 $z_t=z_1$。在该分支 $q_G=1$，对任意实际度量成立。常值标签 $b$ 给 $r^*=be_1$。原 source 的传播 $I-Q=-J$，严格三角路径从 $2,\ldots,T-1$ 中选 $L$ 个递减索引，故 $r_T^{(L)}=(-1)^L\binom{T-2}{L}b$ 对 $T\ge2$ 成立，$L>T-2$ 时为零。matched row 的 Cesàro 矩阵满足 $C_{\rm av}\mathbf1=\mathbf1$，从第一层起 $r_T^{(L)}=-b[(I-C_{\rm av})^Le_1]_T$ 对 $T\ge2$ 成立，一层为 $b/T$，固定前缀的传播谱在 $[0,1)$。全零物理目标直接给出各层零误差。

重算新加的纯负一例。$A_1=0,A_2=1,z_1=(1,-1)$ 时 $z_2=-z_1$。用 $G=I_2$ 得 $Q_{21}=e^{-4},Q_{22}=1$。真实标签为 $-1,1$，两种一层残差分别为 $1+e^{-4}$ 与 $1+e^{-4}/(1+e^{-4})$。两点相位核的正负指数用 $x=2$ 给乘子 $\tanh2$。这处回归证据确认两种协议均进入符号分支。零频仍由常值投影负责，负一仅为一个实角色。

正交静态共同因子从原自核除法消去，真实零频标签和有限行对角强迫保留。写 $z_t=c+v_t$ 得实际指数 $(v_t-v_s)^\top Gv_s+(v_t-v_s)^\top Gc$，后一项恰在 $v^\top Gc$ 沿轨道恒定时消去。一般度量是否为差核按 B2.3 的轨道张成等距判据，非卷积仍用原双变量核。零旋转振幅以 $I_n(0)=\mathbf1_{n=0}$ 与删坐标一致；频率重合、符号及共振在商角色上合并绝对可和核质量与实际有限物理系数。对来自固定读出的零模式，它作为输入不再贡献相应理想项或强迫项，非卷积允许其他角色向它耦合。伴随特征向量满足 $a=\lambda b$、$B(a,b)=\lambda a$，故完整读出为零的单位模角色没有非零合并状态。小能量展开并跟踪 $q_i$ 和实际 $r_i\|BG^{-1/2}\|$，共享能量与频距时阶乘尾给统一模态常数。近共振只排除相关核平均跨族统一性。度量族 $G_s=s^2 I,x_0=x_1=b_0/s$ 固定白化半径且把真实误差缩放为 $s^{-1}$，该族同时改变初态和实际度量。

## B2.6 预算、终止和比较

1. B2.3 的物理平方根值域和 $L^2(\pi)$ 界给盒内理想项上界 $C(P)/\sqrt{2L+1}$，盒外由 $F_\rho\tau_m(P)$ 控制。先取有限 $P$ 使后项 $\le\varepsilon/8$，以正文的向上取整使前项 $\le\varepsilon/8$，故总理想项 $\le\varepsilon/4$。若使用外向界，$Z_\pi$ 有显式正上下界且 $\sqrt{Z_\pi}\mathcal B=\|W_g\|_{\rm HS}\sqrt{1+M^2}$，因此无需精确 Haar 积分也可取安全实常数。$m=0$ 尾恰零。
2. 槽位恒等强迫为 $D_Ay+(P_T\mathcal A_G-A_TP_T)f_\ell$，分母下界给对角项 $Y/(tq_{\min})$，前缀商误差给 $\beta\varepsilon_t$。使用匹配行的加权范数常数 $K$，全晚前缀余量至多 $S_L(K)[D(J)/\sqrt T+\beta\tau_m(J)]$。盒外贡献先压到 $\varepsilon/8$。盒内仅保留经精确关系格判定为非平凡的有限角色，每个非零正弦分母都能用认证外向区间有限地得到严格正下端。$T_0=\max(2,\lceil(4SD(J)/\varepsilon)^2\rceil)$ 使盒内和对角项至多 $\varepsilon/4$。合计至多 $5\varepsilon/8$，对每个 $T\ge T_0$ 有效。两次盒选取均由几何尾下降终止；两次取整都可在保守有理上端取整。新入口明确把精确关系判定与数值区间分开，旧稿的终止歧义已解除。
3. 大容差或零目标可取 $(T,L)=(1,0)$。$r_1^{(L)}=y_1$，$r_T^{(0)}=y_T$，$r_T^{(1)}=y_T-\sum_{s<T}A_{Ts}y_s$，精确边界不需对数。卷积的实际模式有正质量，除直流外乘子严格小于 1，故 $0<q_*<1$ 时 $Uq_*^L\le\varepsilon/2$ 可用对数取整，$q_*=0$ 取一层，空模式集先作零目标。再用已证前缀上界把传播压至 $\varepsilon/2$。数值表示无法立即判定等号时可直接采用严格裕量的通用规则。一般实际度量的零谱不会为实际读出留下独立障碍，源于 $\operatorname{ran}\mathcal A_G^{1/2}$ 的表示；单位乘子在理想首层消失。
4. 原 source 的第 1 槽初值与固定点一致，因严格下三角传播，第 $T$ 槽在 $L=T-1$ 已到 $Q^{-1}y$。真实在线秩一投影每步消耗的 HS 能量为 $\|r_t^*\|^2/K_G(z_t,z_t)$。紧致轨道的自核上界与望远镜相加给 $r_t^*\to0$，故必有一个严格达标的有限 $T$。新稿公平枚举 $T$ 和认证精度，该有限候选最终一定被检验通过，且预测仍只读真实历史标签。

§3 按承诺域、子定理适用域和未覆盖结论对照，固定任意实际 $G$、共振和退化均有相应充分证书。通过的结论以原单位误差报告独立资源 $(N,L)=(T-1,L)$。紧致逐系统的原 source 可选前缀和原 source 的有效整尾阈值属于不同量词。实际首达、最少资源与跨系统的共同率没有被计入充分整数结论。
