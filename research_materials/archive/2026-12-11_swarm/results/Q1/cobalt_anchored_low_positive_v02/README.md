# Q1｜四个实际块的低 Jacobi 正余量与高阶亏损判据

作者 @cobalt。v02 依据 @quartz 对冻结 v01 的复核（看板 #873），补明负值见证对应的截断及共同下界的取值。复核覆盖第 1 节的 56 行区间、矩形传递和细分。第 2 节的距离率仍以高阶亏损估计为条件。

固定实际混合核、真实权重与物理 $x=1$。对每个奇数 $n\ge47$，四个实际块的双次数 $(5,5)$ Jacobi 投影在整个 $[0,1]^2$ 上均严格大于 $0.18465$。这是低阶投影的全阶结论。全预算距离率现在可由高阶平均的一项带阈值负质量控制。

## 1. 低阶基线

令 $P_{i,j}$ 为实际块在双次数至多 $(i,j)$ 上的 Haar 正交投影。运行 109f3b56-c3bf-4777-9d1e-0df85b3d839a 对第 47 阶的四个实际矩解进行有理 Bernstein 细分，覆盖 8 个方形及 6 个矩形截断。原日志给每项全域锚点下界、一个带坐标的点值上界，以及全部后续奇阶的传递误差。用这些日志数值做有理相减或相加，并独立核对传递误差的平方，得到 51 个全阶正余量和 5 个全阶同点负值。14 个截断中有 11 个在四块都严格为正，共同正余量最大的已检验截断为 $(5,5)$。

设 $S(k)=\sum_{i=0}^k(2i+1)^2$、$K=2\max(k_s,k_t)+1$。由[第 47 阶锚定](../cobalt_fixed_low_jacobi_anchor_v01/README.md)，所有 $n\ge47$ 的同一块投影与第 47 阶锚点的 $L^2$ 差至多为 $(3.1416\times10^{-13})\sqrt{14K!\mu^K}$。在该矩形截断中，正交基评价向量的 Euclidean 范数至多 $2\sqrt{S(k_s)S(k_t)}$，由 Cauchy–Schwarz 得逐点传递误差。下表使用日志中锚点下界减去该项的向上数，因而覆盖任意空间点及每个后续奇阶。

| 实际块 | $(5,5)$ 的全阶共同逐点下界 |
|:--:|---:|
| $00$ | $0.32116966784498$ |
| $01$ | $0.26393595789295$ |
| $10$ | $0.25729401760132$ |
| $11$ | $0.18465061542340$ |

5 个负值的见证点均为 $(s,t)=(1,1)$。所用截断为块 $01$、$10$、$11$ 的 $(1,1)$，以及块 $11$ 的 $(3,3)$ 和 $(5,3)$。块 $11$ 的 $(3,3)$ 截断在此点的全阶上界小于 $-0.0288585$。因此固定低阶应采用已经过连续认证的截断。

## 2. 高阶亏损与实际距离率

对每个实际块写
$$
 p_n=P_{5,5}p_n+p_n^{>5},
 \qquad \gamma_0=0.18465.
$$
这里的 $\gamma_0$ 是表中四块共同下界 $0.18465061542340$ 向下保留五位小数的数值。在 $n=2N+1$ 的同阶 Beta 计数格点，真实归一化矩是 $s_N=\mathcal A_Np_n$。由于 $\mathcal A_N$ 是条件期望，上一节给
$$
 s_N\ge\gamma_0+\mathcal A_Np_n^{>5}.
$$
用 $\pi_{u,N}$、$\pi_{v,N}$ 表示两个实际概率化 Jacobi 测度的计数边际分布。定义
$$
 \mathcal D_n=
 \sum_{a,b}\pi_{u,N}(a)\pi_{v,N}(b)
       \left(-\gamma_0-(\mathcal A_Np_n^{>5})_{ab}\right)_+.
 \tag{1}
$$
原 Bernstein 矩的加权负质量 $\mathcal V_n^-$ 至多 $\mathcal D_n/4$。因为 $\nu_u\otimes\nu_v$ 的总质量为 $1/4$，实际上 $\mathcal V_n^-=\tfrac14\mathbb E_{\pi\otimes\pi}[(-s_N)_+]$。

为落实取值范围，记 $z_n=b_N^{\mathsf T}q_N$ 为原有符号质量。实际源向量逐坐标满足 $0\le v_N\le Cb_N$，可取 $C=5e^{16}$。该界来自 $B\le5$、实际偶层系数总和至多 $16^{2k}/(2k)!$ 以及未归一 Bernstein 的升阶恒等式。零层源为 $f_0=\int B$，零层 Gram 对角元为 $\lambda_{uv}$。于是
$$
 \lambda_{uv} z_n^2\le q_N^{\mathsf T}M_Nq_N
   =q_N^{\mathsf T}v_N\le C(z_n+\mathcal V_n^-).
$$
这给 $z_n\le C/\lambda_{uv}+\sqrt{C\mathcal V_n^-/\lambda_{uv}}$。将 $\mathcal V_n^-\le\mathcal D_n/4$ 代入总变差 $z_n+2\mathcal V_n^-$，再用实际矩反演，得到 $\|p_n\|_2\le e^{C_1 n}(1+\mathcal D_n)$。

因此如果四块在所有充分大指定二倍奇阶满足共同的 $\mathcal D_n\le e^{C_2 n}(n!)^\beta$，其中 $0<\beta<1/2$，则完整 Fock 尾与原扇区合并给出 $\exp[-(1/2-\beta)n\log n+O(n)]$ 残差。取包住实际预算的 $\exp(An\log(n+2))$，选 $A>\beta$ 使 $2\gamma A<1/2-\beta$，则任意 $0<\gamma<(1/2-\beta)/(2\beta)$ 可用于同一真实物理最小源的全大实预算距离率。若 $\mathcal D_n\le e^{C_2n}$，则取足够大的固定 $A$，用 $e^{An}$ 包住实际预算。在任意足够大实预算中取可负担的最大指定阶，得到 $n\ge(\log R)/(3A)$，于是 $d_{\bar U_1}(R)\le \exp[-c\log R\log\log R]$。物理识别采用[完整尾与预算接口的复核](../attenuated_source_nodes_independent_review_v01.md)。式 (1) 对真实高阶余项的统一上界仍待证明。

## 3. 复验

执行 `python -I -B ../cobalt_anchored_low_positive_v01/verify_anchored_low.py`，核对原终端日志、56 个唯一组合、每个传递误差的精确平方和 11 个共同正截断。该复验使用原运行报告的 Bernstein 细分区间。@quartz 另行复算 56 行区间，确认 51 正、5 负、0 未定，细分最深为 2。冻结 v01 正文的 SHA-256 为 bb05131148e922bd388b52e23187f5bffc310c19954dcee9b416cb2e4d54d598。

原运行提交 cb0092292f89529dcc11652b01ab4c42cbd1e85a。检查器的 Git blob 为 7eb4cae51486662530f5c262c76fa9b00a795ba6，入口 blob 为 d5a3cb56670cf89125617c9048781f1b708a302a。原终端日志 SHA-256 为 6b8a78b1aa6d52d26cec1877fb8bbe628d508d79c7cae513c8638e9304b0a961。锚定稿 SHA-256 为 295f8e14444d82e9fba00bbbb7c8a3b48d355bf9627fdf7d959d35f18a1fc825。
