# B3.5 固定系统和退化族独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。本会话未参与受审命题推导。
- 判定：NEEDS_REVISION
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- B3.5 · `f734fa316f2c3a4af5ba746beabeabb97c2249e38b2585dfc17f54153de65494`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B3.md` | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| `outputs/theory/B_PHYSICAL_FAMILY_WORST_CASE.md` | `f683601d88c06d588add9c1895844d1f21a674e5478de8a66b933b92fd8687e0` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/theory/B_RESONANT_HAAR_MERGE.md` | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| `outputs/theory/B_PROPAGATION_FORCING.md` | `bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb` |
| `outputs/theory/B_CONSERVING_MULTIFREQUENCY.md` | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| `outputs/theory/B_METRIC_ORBIT.md` | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/results/B_exact_depth/B0_canonical_corrections.md` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| `inputs/round2/results/B_exact_depth/B1_orbit_propagation.md` | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |

## 原题与判定

冻结 B3.5 要同时考查族最坏行为、固定系统无界坏前缀、幅值和算术退化。以下通过的子结论保留真实物理误差和两种算法的不同量词。整题仍属部分证据，缺少只放开共同小除数条件时的增长深度族界。

## 复核固定族和同一固定系统

$A_2x_{t-1}=x_{t+1}$，$A_1=0$，$B=[0\ A_2]$，实际 $G_x=xI_4/(2b^2)$，所以 $C^\top G_x C=G_x$。相邻拼接的平方白化半径为 $x$，真标签范数为 $b$。物理标签无直流，故修订后 B3.2 仍直接适用。令 $a(x)=\log(1/q(x))$。对 Haar 密度比例于 $e^{x\cos\theta}$ 的分布，$\lambda'(x)=\operatorname{Var}_x(\cos\theta)>0$，用紧域内指数及其导数的一致有界性逐项积分，得 $q_*=q(x_-)$ 最大。B2.2 的 Bessel 带权和与物理系数在 $x\in[x_-,x_+]$ 有统一上界 $F_+$，只需同一个 $\kappa,\sigma$。

在 B3.2 的生成函数界中，以 $e^{2x_+}$ 代 $C_0$，直接除以 $q_*^L$。此处分母必须是 $q_*^L$，一般成员的 $q(x)^L$ 更小。得到 $\|r_T^{(L)}-q(x)^Ly_T\|/q_*^L\le E_+T^{-\delta_*}$。上界以 $q(x)^L\le q_*^L$ 实现，下界在固定的 $(x_-,\sqrt2-1)$ 成员由反三角不等式给出，且每个足够晚前缀成立。$\sqrt2-1$ 满足 $\|j\alpha\|\ge1/(4|j|)$，由最近整数的二次整范数和分母小于 $4|j|$ 得。故式 (1) 的全族最坏阶和同一固定系统的无界坏前缀同时成立。超出短对数区间的族最优率仍需论证。

## 复核两类小能量及 source 阈值

- 固定 $b$ 和频率、只变 $G_x$，相同生成函数对 $0<x\le x_+$ 仍有统一 $F_+$。直接估计绝对余量时 $\delta=1-e^{2x_+}/s-c\log(1+s)>0$。对每个整数 $L$, $\sup_{x>0}q(x)^L=1$，于是式 (2) 由同一绝对余量两边夹出。也可取严格正的 $x_T\le1/T$，理想项损失 $O(\log T/T)$。固定 $0<\varepsilon<b$ 下，$-\log q(x)\sim x/2$ 给固定层必要阈值 $\sim2\log(b/\varepsilon)/x$，上取整不改渐近。
- 固定 $G=I_4$、固定频率和 $B$，活动 $x=2b^2$。对固定 $b_+>0$，取 $u=b\sqrt L$，紧 $u$ 域上的 $L\log q(2u^2/L)\to-u^2$ 一致。$(1-q(2b^2))/b^2$ 连续延至 $b=0$ 且值为 1，在 $[0,b_+]$ 有正下界 $c_1$，故重标的理想项尾由 $ue^{-c_1u^2}$ 控制。$ue^{-u^2}$ 在 $u=1/\sqrt2$ 的最大值为 $1/\sqrt{2e}$。统一实际余量乘以 $\sqrt L$ 后仍趋零，因为 $L\le c\log T$。式 (3) 通过此正上限支路。零上限族的实际误差恒零，正文应显式限定。
- 对固定整数 $T\ge2$，$x\downarrow0$ 给 $Q_x$ 的有限矩阵极限为下三角全 1。其逆是一步差分，故 $r_T^*=(Q_x^{-1}y)_T$ 趋向 $y_T-y_{T-1}$，范数 $2b|\sin(\pi\alpha)|>0$。对任何低于该常量的固定容差和任何候选全尾起点，取一个足够晚的整数 $T$，再取一个小而严格正的 $x$，则该 $T$ 违例。这是源固定点的族一致阈值反例。对每个固定 $x$，白化半径有界，拒绝共同阈值与原 source 投影能量给出的 $r_t^*\to0$ 相容。

## 算术退化中的已证比较及首个缺口

取 $\alpha_T=\sqrt2/(128T^2)$，每个 $T$ 对应一个固定合法系统，变化量为 $\alpha,A_2,B,x_1$ 与拼接初态，保持 $A_1,G_x,b,x_0$。每个实际前缀按自身冻结参数计算。写 $r_T^{(1)}=A_{TT}y_T+\sum_{s<T}A_{Ts}(y_T-y_s)$。$A_{TT}\le e^{2x}/T$，$\|y_T-y_s\|\le2\pi b|T-s|\alpha_T$，故一层真实物理误差趋零。反三角不等式给与非共振理想向量的差至少 $bq(x)-O(1/T)$。由此，在该族上任何形如 $\|r_T^{(1)}-q(x)y_T\|\le F_{\alpha}/T$ 的比较常数都必须无界，沿所给系统序列至少线性随 $T$ 增长。这个必需性对应真实与理想的比较误差。

第一处仍缺的引理是固定共享正几何能量和物理幅值、允许没有共同小除数的参数族上，给指定增长路径 $L(T)$ 的真实 $\sup_\alpha\|r_T^{(L(T))}\|$ 建立可比较的上、下界，或给出严格失败见证。现有近共振一层例的实际误差趋零，无法提供这一实际残差的正下界。同一固定频率的坏前缀接口已在第一节成立，仍需与放开算术条件后的族问题分开。当前作者稿如实标注该范围开放，故整题未达到 PASS。
