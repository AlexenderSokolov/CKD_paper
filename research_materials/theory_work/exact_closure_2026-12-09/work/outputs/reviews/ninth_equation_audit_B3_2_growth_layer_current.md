# B3.2 增长层下界独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。本会话未参与受审命题推导。
- 判定：PASS
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- B3.2 · `f315a7e47d942d6a695a0d4f36790910dbed31e7ca9458390f4a3b27b69951b0`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B3.md` | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| `outputs/theory/B_CONSERVING_MULTIFREQUENCY.md` | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| `outputs/theory/B_METRIC_ORBIT.md` | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/theory/B_RESONANT_HAAR_MERGE.md` | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| `outputs/theory/B_PROPAGATION_FORCING.md` | `bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/results/B_exact_depth/B0_canonical_corrections.md` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| `inputs/round2/results/B_exact_depth/B1_orbit_propagation.md` | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |

## 原题与适用域

核对固定一条真实轨道的增长层物理下界、相消控制和同系统 B1 比较。主稿新字节已明确声明 (4)–(7) 的单频比较域是有有效小除数且无物理直流的实际守恒圆。固定见证的真实 AR(2)、读出和算术参数均与 B3.1 相同。

## 强迫与有限多项式

记 $v_t=1/t$，$J_{ts}=\mathbf1_{s<t}/t$。原残差减去 $q^\ell y$ 的 $t$ 槽强迫为
$$
\frac{e^xy_t+q^\ell\sum_{s\le t}k(\theta_s-\theta_t)(\lambda y_t-y_s)}{\sum_{s\le t}k(\theta_s-\theta_t)} .
$$
严格历史造成首项，$k=e^{x\cos}$。非零物理 Fourier 模式的零角色在第二项恰消去。用双边 Bessel 差的绝对和、$\|h\alpha\|\ge\kappa |h|^{-\sigma}$ 和分母 $te^{-x}$，得同一物理 $F/t$，其有尾证书。因 $A_{ts}\le e^{2x}/t$ 与 $0\le1-A_{tt}\le1$，取绝对值后传播矩阵由 $I+C_0J$ 逐项主宰，$C_0=e^{2x}$。

$(J^kv)_T=e_k(1,1/2,\ldots,1/(T-1))/T$，其中 $e_k$ 为初等对称多项式，$e_0=1$。因此完整层和在第 $T$ 槽的第 $k$ 项为 $FC_0^k e_k\binom L{k+1}/T$，取正项主宰后得到正文的有限多项式。$e_k\le \mathcal H_T^k/k!$。例如 $L=1$ 得 $F/T$，$L=2$ 得 $F(2+C_0\mathcal H_T)/T$，一般固定 $L\ge1$ 给 $O_{F,C_0,L}((1+\log T)^{L-1}/T)$。$L=0$ 的真实理想差为零，$T=1$ 的 $e_k$ 对 $k>0$ 全零。再用 $\binom L{k+1}s^{k+1}\le(1+s)^L$ 和指数生成级数求和，得 (4) 的 $F/(sT)$ 因子及指数 $C_0\mathcal H_T/s$。该式也可用于增长 $L$，无隐藏固定层常数。

## 路径、阈值及 B1 比较

除以 $q^L$ 后，(4) 给
$$
R/q^L\le (F/s)e^{C_0/s}\,T^{-1+C_0/s}\exp\{L(a+\log(1+s))\}.
$$
取固定 $s,c$ 满足 $\delta>0$ 即得 (6)，在每个满足 $0\le L\le c\log T$ 的整数点同时有效。对常模 $b$ 的真实见证，$\big|\|r_T^{(L)}\|/q^L-b\big|\le ET^{-\delta}$，故 (7) 的阈值为 $\max(2,\lceil(2E/b)^{1/\delta}\rceil)$。对一般同域谐波，只在证得 $\|y_T\|\ge m>0$ 的相位访问上把 $b$ 换为 $m$ 作下界。$L_c=\max(1,\lfloor c\log T\rfloor)$ 从 $T\ge\lceil e^{1/c}\rceil$ 起落在比较区间，并有 $T^{-ac}\le q^{L_c}\le q^{-1}T^{-ac}$。$\delta=0$ 仅给相对余量有界，不确定该端点的实际主项。

由旧 B1 的 $S_L(K_{\rm orb})\le K_{\rm orb}^L/(K_{\rm orb}-1)$ 得 $R/q^L\le [F/(K_{\rm orb}-1)]T^{-1/2}e^{(a+\log K_{\rm orb})L}$。对任意 $0<\eta<1/[2(a+\log K_{\rm orb})]$，取不超过 $\lfloor(1/[2(a+\log K_{\rm orb})]-\eta)\log T\rfloor$ 的整数层，幂指数至多 $-\eta(a+\log K_{\rm orb})<0$。取正层的起点由斜率的倒数给出，与上面的 $T_0$ 同法控制相消。该比较只涉及 B1 的充分证明区间。

独立有理复算如下。$\log3>25/23$ 的前三项下界尚有余量 $49/5520$。$\exp(7/5)>4$ 的前六项下界有余量 $1979/46875$。给定 $x=1/100$，$C_0\le50/49$，且由 $I_0\ge1$ 与 $I_1\le (1/200)e^{1/40000}$ 得 $a<1/189$。对 $s=3,c=93/200$，正文 $\delta$ 有理下界为 $353/55125$，超过 $1/200$ 的余量为 $619/441000$。旧 B1 的斜率端点小于 $23/50$，新见证 $93/200$ 严格越过。参数 $b=\sqrt{1/200}$、频率、真实权重、读出和误差单位全程相同。

## 最终范围

当前 B3.2 的固定系统和增长层合同通过。区间之外由 B3.3、BP.2–.3 的各自结果办理，证明中的充分区间端点没有被用作算法失败边界。
