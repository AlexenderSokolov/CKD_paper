# B3.4 常值物理轨道的必要深度

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`（GPT‑6.2 Sol）。本文给出冻结 B3.4 常值子域的完整作者证明，独立复核针对本文版本另行登记。该子域及其真实标签与旧 DEP-01/02 相符，本文从冻结契约重新推导，并补出 matched row 的全层谱式、有限层非消失和固定前缀的物理下界。

## 1. 冻结对象与结论

固定一个任意的标量 $b\in\mathbb R\setminus\{0\}$。取 $x_{t+1}=x_{t-1}$，$x_0=x_1=b$，$G=I_2$。增广系统为交换两个坐标的矩阵 $C_{\rm sys}$，它保持 $G$。实际状态和物理标签为

$$
z_t=(x_t,x_{t-1})=(b,b),\qquad B=(0,1),\qquad
y_t=Bz_t=x_{t+1}=b .
$$

指数 Fock 核的一阶坐标满足 $\pi_1\phi(z_t)=G^{1/2}z_t$，所以冻结读出 $W_g=BG^{-1/2}\pi_1$ 确实给出该标签。固定整数 $T\ge1$，从 $v^{(0)}=0$ 起按单位步长计算同一前缀。位置 $t$ 的标签头只读 $s<t$，末槽只有 $N=T-1$ 个已揭晓标签。取物理残差 $r_t^{(L)}=y_t-v_t^{(L)}$，标量绝对值即其物理范数。

- 两种算法在 $T=1$ 的所有层输出零，残差恒为 $b$。每个前缀在 $L=0$ 的末槽残差都是 $b$。
- 对 $T\ge2$，原 source 的残差为 $(-1)^L\binom{T-2}{L}b$，约定 $L>T-2$ 时二项式系数为零。达到任意 $0\le\varepsilon<|b|$ 的最少层数恰为 $T-1$。
- 对 $T\ge2,L\ge1$，matched row 的残差为 $b\sum_{j=2}^T(-1)^j\binom{T-1}{j-1}(1-1/j)^L$。有限层残差始终非零，第 1 层为 $b/T$，固定 $T$ 增加 $L$ 时渐近于 $(-1)^T b(1-1/T)^L$。

## 2. 两头、归一化和共同固定点

由于 $z_t=z_s=(b,b)$，$K_G(z_t,z_s)=K_G(z_s,z_s)=e^{2b^2}$。故因果 source 矩阵 $Q_{ts}=\mathbf1_{s\le t}$。matched row 的共享分母 $Z_t=\sum_{s\le t}Q_{ts}=t$，含对角的预测头矩阵为 $A_{ts}=\mathbf1_{s\le t}/t$。标签头的当前权重对应零占位，前 $t-1$ 个物理标签仍为 $b$。对每种算法写出实际更新

$$
\begin{aligned}
v_{t,\mathrm{src}}^{(\ell+1)}
  &=v_{t,\mathrm{src}}^{(\ell)}
     +\sum_{s<t}y_s-\sum_{s\le t}v_{s,\mathrm{src}}^{(\ell)}
    =\sum_{s<t}(y_s-v_{s,\mathrm{src}}^{(\ell)}),\\
v_{t,\mathrm{row}}^{(\ell+1)}
  &=v_{t,\mathrm{row}}^{(\ell)}
     +\frac1t\left(\sum_{s<t}y_s-\sum_{s\le t}v_{s,\mathrm{row}}^{(\ell)}\right).
\end{aligned}
$$

预测用到的旧层预测由相同的因果更新产生，因此按层归纳，第 $t$ 槽全程只用严格过去标签。两个更新在第 1 槽均给 $v_1^{(\ell+1)}=0$，故真实物理残差 $r_1^{(\ell)}=b$。$L=0$ 时，各槽残差皆为 $b$。

两个不动点方程逐行同为 $\sum_{s\le t}v_s^*=(t-1)b$，因为 matched row 的方程可乘回 $t$。首行给出 $v_1^*=0$，相邻行相减给出 $v_t^*=b$（$t\ge2$）。记 $\mathbf 1=(1,\ldots,1)^\top$，$e_1=(1,0,\ldots,0)^\top$。全前缀的物理标签与不动点残差分别为 $y=b\mathbf 1$ 与 $r^*=b e_1$，不动点预测 $v^*=b(\mathbf1-e_1)$。设某算法的传播矩阵为 $M$。从零初值的层差递推得到

$$
v^{(L)}-v^*=-M^L v^*,\qquad r^{(L)}=r^*+M^L v^*,\qquad M^0=I.
\tag{1}
$$

## 3. Source 组合计数与尖锐物理下界

记严格下三角矩阵 $H=Q-I$，则 $M=-H$。对 $T\ge2$，式 (1) 的末槽固定点残差为零。$L\ge1$ 时，$(H^L v^*)_T$ 展开成路径 $T>i_1>\cdots>i_L$ 上的终点值 $v_{i_L}^*$ 之和。每条路径的矩阵权重均为 1。终点 1 的路径贡献零。其余路径与从 $\{2,\ldots,T-1\}$ 任选 $L$ 个互异索引一一对应，降序唯一，每条贡献 $b$。$L=0$ 的空路径贡献 $v_T^*=b$。因此

$$
r_{T,\mathrm{src}}^{(L)}=
\begin{cases}
b, & T=1,\ L\ge0,\\
(-1)^L\binom{T-2}{L}b, & T\ge2,\ 0\le L\le T-2,\\
0, & T\ge2,\ L\ge T-1.
\end{cases}
\tag{2}
$$

也可由实际行递推 $r_t^{(\ell+1)}=b-\sum_{s<t}r_s^{(\ell)}=-\sum_{2\le s<t}r_s^{(\ell)}$ 按层复得 (2)。其中 $r_1^{(\ell)}=b$，且 $\sum_{s=2}^{t-1}\binom{s-2}{\ell}=\binom{t-2}{\ell+1}$，可按所选集合的最大元素计数。

$0\le L\le T-2$ 时二项式系数至少为 1，故 $|r_{T,\mathrm{src}}^{(L)}|\ge |b|$。$T-2$ 层的幅值恰为 $|b|$，$T-1$ 层首次得到正确的真实末槽预测。固定这一个系统，即可在所有 $T\ge2$ 同时见证 $T-1$ 的最坏物理必要性。这里的充分性来自该系统的 $r_T^*=0$。在一般系统中，B0 的 $T-1$ 层结论给的是精确同前缀解，物理精度仍取决于 $r_T^*$。若容差为 $\varepsilon\ge|b|$，本例两算法在零层已满足。若 $T=1,\,0\le\varepsilon<|b|$，两算法在任何层都无法达到容差。

## 4. Matched row 的全层物理误差

记 $M=I-A$。行和为一给出 $M\mathbf1=0$。式 (1) 对 $L\ge1$ 化为 $r^{(L)}=b(e_1-M^L e_1)$。这个 $e_1$ 项由严格过去的物理首槽产生。也可以从残差更新 $r^{(\ell+1)}=Mr^{(\ell)}+b\operatorname{diag}(A)\mathbf1$ 看出同一边界。因为初态 $r^{(0)}=b\mathbf1$，第 1 层 $r_t^{(1)}=b/t$，首槽仍为 $b$。

对 $1\le j\le T$ 定义 $u^{[j]}_t=\binom{t-1}{j-1}$，当 $t<j$ 时取零。按最大元素计数有 $\sum_{s\le t}\binom{s-1}{j-1}=\binom tj$，所以

$$
(Au^{[j]})_t=\frac1t\binom tj=\frac1j u^{[j]}_t .
$$

矩阵的这些列组成单位下三角矩阵，故构成基。再由 $\sum_{j=1}^t (-1)^{j-1}\binom{t-1}{j-1}=(1-1)^{t-1}$，其中 $t=1$ 的和为 1，有 $e_1=\sum_{j=1}^T(-1)^{j-1}u^{[j]}$。于是 $T\ge2,L\ge1$ 时

$$
r_{T,\mathrm{row}}^{(L)}
=-b(M^L e_1)_T
=b\sum_{j=2}^T(-1)^j\binom{T-1}{j-1}\lambda_j^L,
\qquad \lambda_j=1-\frac1j .
\tag{3}
$$

$j=1$ 的 $\lambda_1=0$，故它在正层数的幂中消失。$L=0$ 必须使用 (1) 或直接用零初值。$T=1$ 时 $A=(1)$，$M=(0)$，物理残差对所有层均为 $b$。$T=2$ 时 (3) 为 $b2^{-L}$，而 source 自第 1 层起已精确。一般 $T\ge2$ 时，单层误差 $b/T$ 随 $T$ 趋于零，固定容差 $\varepsilon>0$ 下只需 $T\ge\max(2,\lceil |b|/\varepsilon\rceil)$ 即可在一层达到精度。

**有限层非消失。** 对 $L\ge2$ 设 $D=\operatorname{lcm}(1,\ldots,T)$，$m=2^k$ 为不超过 $T$ 的最大二次幂。利用 $\binom{T-1}{j-1}=(j/T)\binom Tj$，将 (3) 除以 $b$ 后乘以 $TD^{L-1}$，得整数

$$
\sum_{j=2}^T (-1)^j\binom Tj (j-1)^L (D/j)^{L-1}.
$$

$D$ 中 2 的幂次为 $k$，且 $m$ 是 $1,\ldots,T$ 中唯一能被 $2^k$ 整除的整数。$j\ne m$ 各项因此为偶数。模 2 有 $(1+X)^T=(1+X^m)(1+X)^{T-m}$，且 $T-m<m$，故 $\binom Tm$ 为奇数。$m-1$ 和 $D/m$ 也为奇数，故全和为奇数。配合第 0 层和第 1 层的显式值，得到 $r_{T,\mathrm{row}}^{(L)}\ne0$ 对所有有限 $L$ 成立。

**固定前缀的物理慢模态。** $T\ge2$ 时，实际 $v^*/b=\mathbf1-e_1$ 在 $u^{[T]}$ 上的系数为 $(-1)^T$，且 $u^{[T]}_T=1$、$r_T^*=0$，故最大特征值的贡献在物理末槽可见。由 (3) 得

$$
\left|r_{T,\mathrm{row}}^{(L)}/b-(-1)^T\lambda_T^L\right|
\le (2^{T-1}-2)\lambda_{T-1}^L \qquad(L\ge1).
$$

$T=2$ 时右侧为零。对 $T\ge3$，只要 $(2^{T-1}-2)(\lambda_{T-1}/\lambda_T)^L\le1/2$，就有

$$
\tfrac12 |b|\lambda_T^L\ \le\ |r_{T,\mathrm{row}}^{(L)}|\ \le\ \tfrac32 |b|\lambda_T^L.
$$

因此固定 $T\ge2$、$\varepsilon\downarrow0$ 时，最少层数为 $\log(|b|/\varepsilon)/\log(1/\lambda_T)+O_T(1)$。先取达到上述双边界的有限层阈值，该阈值前的有限残差都非零，足够小的容差只能由阈值后的层达到。该渐近式以 $T$ 固定为前提。随 $T$ 变化时，慢模态余项可与主项发生相消，第 1 层的 $b/T$ 已展示这种量词差别。

## 5. 非常值分支的首个待证引理

设一般冻结轨道的 $H=Q-I$。式 (1) 仍给出真实物理误差 $r_{T,\mathrm{src}}^{(L)}=r_T^*+(-1)^L(H^L v^*)_T$。对 $T\ge2,L=T-2$，$v_1^*=0$ 去掉终点 1 的所有路径。剩余路径必须依次经过每个索引 $T-1,\ldots,2$，包括 $T=2$ 的空路径。用 $v_2^*=Q_{21}y_1$ 得到

$$
r_{T,\mathrm{src}}^{(T-2)}
=r_T^*+(-1)^{T-2}y_1\prod_{j=2}^T Q_{j,j-1}.
\tag{4}
$$

令 $a_j=z_j^\top Gz_j$，则乘积为 $\exp[(a_T-a_1-\sum_{j=2}^T\|z_j-z_{j-1}\|_G^2)/2]$，由展开每个指数后望远镜相消得到。在守恒的真实非零单频圆上，角步长 $\omega\notin 2\pi\mathbb Z$、实际旋转能量 $x>0$，每步平方弦长为 $2x(1-\cos\omega)$。式 (4) 中的瞬态幅值为 $|y_1|e^{-x(1-\cos\omega)(T-1)}$。若 $r_T^*$ 也趋于零，则这条终止前一层路径已趋于物理精确，因而不能沿用常值子域的正下界。

**首个未知式。** 在同一个非退化、有实际物理读出的系统上，给定冻结的 $L(T)$，须对

$$
r_T^*+(-1)^{L(T)}
 \sum_{T>i_1>\cdots>i_{L(T)}\ge2}
 Q_{T i_1}Q_{i_1 i_2}\cdots Q_{i_{L(T)-1}i_{L(T)}}\,v_{i_{L(T)}}^*
\tag{5}
$$

给出带符号的物理估计。$L(T)=0$ 的和定义为 $v_T^*$。最小接续工作是在固定非零单频系统的目标路径上，先证明一个主项及可控余项分解，再在明确的相位访问子序列上控制主项与 $r_T^*$ 的相消，给出与同轨道充分界可比的下界，或证明相消导致更浅层数可达。式 (4) 提供终止边缘的精确检验。多频和一般实际 $G$ 还需保留同一实际读出、跨角色相消及核的列自归一化。

matched row 对应的首个待证量为实际向量 $v^*$ 的末槽慢模态系数。在 $A_{TT}<\min_{t<T}A_{tt}$ 的固定前缀上，可写成 $e_T^\top P_{1-A_{TT}}v^*$，其中 $P_{1-A_{TT}}$ 是 $I-A$ 对该简单特征值的谱投影。物理下界还需用 (1) 控制 $r_T^*$ 和其它谱项的相消。一般前缀如有并列的最慢模态，须改为相应广义特征子空间的贡献。本文的常值计算利用 $Q_{ts}=1$，故也适用于同一常值轨道的任意固定 $G\succ0$。非常值的非退化、共振、多频及一般 $G$ 的匹配边界仍待证明。

## 6. 版本、证据与复算

工作树实读 `HEAD` 为 `da55a1387b638aecd6501b41c5520513ee90014c`。包根运行 `python -B scripts/verify_package.py`，核验 268 项、20 项必备文件，零失败。下表为实际文件的 SHA‑256。交接消息中的注册表摘要在 `cd` 后漏了 `ac`，实际 64 位摘要与已核验的冻结清单一致。

| 冻结文件 | SHA‑256 |
| --- | --- |
| [包清单](../../PACKAGE_MANIFEST.json) | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [注册表 B3.4](../../plan/04_QUESTION_REGISTER.json) | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| [B 任务卡 §2、§7.4](../../tasks/B_DEPTH_ALL_REMAINING.md) | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| [B0，E01–E02、E08](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| [DEP-FIXED §§1–2、4–5，修订稿](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md) | `6289460f918b477bc05a8d33d410f93be1d9c957a7b5abeaac7b85bf166f8a08` |
| [T3，DEP-01/02](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/2026-11-30/04_depth_and_length.md) | `20c9185d0c33541a642e93306a055b43193cb302f40aa4dd2550c4e8c6fe2b00` |
| [DEP-FIXED 精确检查脚本](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/checks/check_dep_fixed.py) | `3bda8c0050b6f2c9e8dfa1b45c08e6c126d66b21e0ada98943e9f6afce60c5b6` |

B0 正文标注其整理基线为 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`，当时输入清单摘要为 `cdc8116dd2ef7568cb5a4e8697265e24ff8db0134f6eb90a2b9a01ebce16f23a`。本文使用上表所列冻结 B0 正文，采用其 E08 表述。旧 DEP-FIXED 的来源基线是 `750cd0f4eb2560881828513a13d74d93779d0516`，所用修订稿与 `230975ba2fbe5d0adf8b30befa6977687f576e7f` 中的 Git blob `466bfc2921c7d49547ae95b61b36e18edee90fa9` 相同。早一版 `db8da8c2666b0276eec1b548802eda8f044b924d` 的包内副本 SHA‑256 为 `640c76b61b2410642b32546ad32b837a3641615d5cde7a4b8d0258b450bac90c`，只用于区分版本。T3 的实际 Git blob `8ead254f4a51183f840ccc8421a456efc70c8a6e` 与本轮工作树基线中的对应文件一致。

在工作树根运行 `git rev-parse HEAD`。在共享包根运行以下命令核对清单、注册表和旧稿代数。旧脚本在 Windows 用 UTF-8 输出，实跑 58/58。

```powershell
python -B scripts/verify_package.py
Get-FileHash -Algorithm SHA256 -LiteralPath 'PACKAGE_MANIFEST.json','plan/04_QUESTION_REGISTER.json'
python -X utf8 -B inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/checks/check_dep_fixed.py
```

下列命令直接逐行执行两个头的预测更新，使用首 $T-1$ 个已揭晓标签，再代入真实 $y_T=b$ 评估。覆盖 $1\le T\le24,0\le L\le48$ 和两个异号有理数 $b$，实际输出 `PASS: 9408 exact assertions`。全整数范围由上面的解析证明覆盖。

```powershell
@'
from fractions import Fraction as F
from math import comb

checks = 0
for b in (F(3, 2), F(-5, 3)):
    for T in range(1, 25):
        labels = [b] * (T - 1)
        source = [F(0)] * T
        row = [F(0)] * T
        for L in range(49):
            src_expected = (
                b if T == 1 else (-1)**L * comb(T - 2, L) * b
            )
            row_expected = b
            if T >= 2 and L >= 1:
                row_expected = b * sum(
                    (-1)**j * comb(T - 1, j - 1) * F(j - 1, j)**L
                    for j in range(2, T + 1)
                )
            assert b - source[-1] == src_expected, (b, T, L, "source")
            assert b - row[-1] == row_expected, (b, T, L, "row")
            assert source[0] == row[0] == 0, (b, T, L, "first slot")
            assert b - row[-1] != 0, (b, T, L, "row zero")
            checks += 4
            source = [
                source[i] + sum(labels[:i]) - sum(source[:i+1])
                for i in range(T)
            ]
            row = [
                row[i] + (sum(labels[:i]) - sum(row[:i+1])) / (i + 1)
                for i in range(T)
            ]
print(f"PASS: {checks} exact assertions")
'@ | python -B -
```
