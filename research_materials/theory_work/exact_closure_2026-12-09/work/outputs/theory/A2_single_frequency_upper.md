# A2.1｜固定单频轨道的可见平方 HS 改进率

作者 @quartz（chat_0d5643c9-f354-4eee-b085-c30986c72233）。原问题 SHA-256 为 7062f1ed3fd2d0d560fa58ca131964d51a793198010d309815a420af46bac4f8。作者证明稿，待逐式与对抗复核。

## 命题

沿用已审 [C-L2-RATE](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 的真实实值 AR(2)、相邻拼接、固定实际度量 \(G\)、初态和物理目标 \(W_g=BG^{-1/2}\pi_1\)。设实际 \(G\) 为守恒度量，白化轨道只有一对旋转频率，可带常值分量，旋转半径 \(r>0\)。令 \(s=r^2/2\)，固定 \(\alpha\) 及有效常数 \(\varkappa>0,\sigma\ge1\)，满足 \(\|j\alpha\|_{\mathbb R/\mathbb Z}\ge\varkappa j^{-\sigma}\) 对每个整数 \(j\ge1\) 成立。

在原 source 单轨单遍协议中，\(W_0=0\)，每次先用旧算子预测，再揭晓当前真实标签，单位增益更新一次。\(N\) 同时是标签数和更新数。\(S\) 为完整轨道 Fock 特征闭张成，\(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\)，\(V=\|W_g\Pi_S\|_{\rm HS}\)。存在下文可计算的常数 \(C,N_0\)，对全部整数 \(N\ge N_0\)，
$$
D_N^2\le C\left(\frac{\log N}{\log\log N}\right)^{4\sigma}\frac{\log N}{N}.
\tag{A2-U}
$$
对所有 \(N\ge0\)，\(D_N\le V\)，且 \(D_0=V\)。以下给出显式包络和任意正 HS 容差的充分整数。结论针对固定参数与可见目标。基线的静态目标覆盖另由 \(W_g\Pi_{S^\perp}\) 给出。

## 有限窗接口

设实际白化初态为 \(c+ra\)，\(a,b\) 是旋转平面的正交单位基，\(c\) 是固定分量，\(D=BG^{-1/2}\)，\(R^2=\|c\|^2+r^2\)。在基线的复化约定下，
$$
p_j=e^{-2s}I_{|j|}(2s),\quad
v_0=e^{-R^2/2}Dc,\quad
v_{\pm1}=e^{-R^2/2}(r/2)(Da\pm iDb).
$$
其余 \(v_j=0\)。\(f(\zeta_j)=v_j/p_j\) 是目标的谱像，\(\zeta_j=e^{2\pi i j\alpha}\)。令 \(H=\sum_{|j|\le1}\|v_j\|/p_j\)，\(V^2=\sum_{|j|\le1}\|v_j\|^2/p_j\)。\(v_j\) 中的归一化系数来自单位特征 \(e^{-R^2/2}\phi(Z_t)\)。原预测标签仍为 \(BZ_t\)。

| 接口 | 本文采用的量与范围 |
| --- | --- |
| 投影乘序与全 \(N\) 界 | 若 \(h_j=\Pi_SW_g^*e_j\)，\(E_i=E_{i-1}P_i^{\rm proj}\)，则 \(D_N^2=\sum_j\|P_N^{\rm proj}\cdots P_1^{\rm proj}h_j\|^2\)。正交投影给出 \(D_N\le V\) 和关于 \(N\) 的单调性。 |
| 有限模型 | 对整数 \(K\ge1\) 保留 \(|j|\le K\)。\(P_K=\sum_{|j|\le K}p_j\)，\(\tau_K=1-P_K\)，\(p_{*,K}=\min_{|j|\le K}p_j\)。目标支撑完整保留，有限测度除以 \(P_K\)。 |
| 间距与窗 | \(\delta_K=\min_{1\le j\le2K}\|j\alpha\|\)，\(\rho_K=2\sin(\pi\delta_K)\)，\(m_K=\lceil2/\delta_K\rceil\)。令 \(\gamma_K=(m_K-\delta_K^{-1})p_{*,K}/P_K\)，\(c_m=\sum_{j=0}^{m-1}(1+\sqrt j)^2\)，\(q_K=\sqrt{1-\gamma_K/c_{m_K}}\)。 |
| 有限窗与无限尾合并 | 已审 §1 式 (1) 及 §§3–5 给出 \(D_N\le V P_K^{-1/2}q_K^{\lfloor N/m_K\rfloor}+H(1+4/\rho_K)\sqrt{\tau_K}\)。两项采用加号。归一化 Cauchy 变换的有限模型乘子界作用于开单位盘，尾质量取自完整谱。 |

Bessel 级数首项与 \(j!/(j+\ell)!\le1\) 给 \(e^{-2s}b_j\le p_j\le e^{-2s+s^2}b_j\)（\(j\ge0\)，\(b_j=s^j/j!\)）。因相邻比 \(s/(j+1)\) 递降，\(b_0,\ldots,b_K\) 先增后减，最小值为 \(\min(1,b_K)\)。故 \(p_{*,K}\ge e^{-2s}\min(1,b_K)\)。若 \(K+2\ge2s\)，双侧尾自 \(b_{K+1}\) 起，相邻比至多 \(1/2\)，于是 \(\tau_K\le4e^{-2s+s^2}b_{K+1}\)。

## 阶乘选阶与窗长

取正有理数 \(s_-\le s\le s_+\)、\(0<\varkappa_0\le\varkappa\) 与整数 \(J\ge\sigma\)。令
$$
K_0=\lceil6s_+\rceil+1,\qquad
C_u=144\,2^{\lceil4s_+\rceil}\varkappa_0^{-2}.
$$
对 \(N\ge N_0\) 令 \(n=\lceil\log_2N\rceil\)、\(h=\lfloor\log_2 n\rfloor\)、\(L=2\lceil2n/h\rceil\)，并取
$$
u_N=C_u(2L)^{2\sigma}\frac{n}{N},\qquad
K=K_N=\max\{k\ge K_0:b_k\ge u_N\}.
$$
[阶乘反演附页](../checks/A2_factorial_inversion.md) 构造了显式生效整数 \(N_0\)，证明对所有 \(N\ge N_0\) 同时有
$$
K_0\le K<L,\qquad b_K\ge u_N>b_{K+1},\qquad
b_K\le1,\qquad N\ge6\varkappa_0^{-1}(2L)^\sigma .
\tag{1}
$$

由间距假设，\(\delta_K\ge\varkappa_0(2L)^{-\sigma}\)。\(\delta_K\le1/2\) 保证 \(m_K\le3/\delta_K\le3\varkappa_0^{-1}(2L)^\sigma\)，因此 \(N\ge2m_K\)。记 \(m=m_K\)。因 \((1+\sqrt j)^2\le2(1+j)\)，有 \(c_m\le2m^2\)。又有 \(\gamma_K\ge mp_{*,K}/(2P_K)\)、\(P_K\le1\) 和 \(\lfloor N/m\rfloor\ge N/(2m)\)。利用 \(\sqrt{1-x}\le e^{-x/2}\) 得
$$
q_K^{\lfloor N/m\rfloor}
\le\exp\left(-\frac{Np_{*,K}}{16m^2}\right).
$$
\(q_K=0\) 时同一不等式成立，因为至少有一个整窗。由 (1)，\(p_{*,K}\ge e^{-2s} u_N\)。代入 \(u_N,m\) 的界，指数的绝对值至少为 \(e^{-2s}2^{\lceil4s_+\rceil}n\ge n\ge\log N\)，其中 \(e<4\)。所以有限窗项至多 \(V/(\sqrt{p_0}N)\)。

尾质量至多 \(4e^{-2s+s^2}u_N\)，其中使用严格的 \(b_{K+1}<u_N\)。由正弦凹性，\(\rho_K\ge4\delta_K\)，因此 \(1+4/\rho_K\le2\varkappa_0^{-1}(2L)^\sigma\)。带入基线的加号界并用 \((x+y)^2\le2x^2+2y^2\)，得到
$$
D_N^2\le
\min\left\{V^2,\ \frac{C_0}{N^2}
    +C_1(2L)^{4\sigma}\frac{n}{N}\right\},\quad
C_0=\frac{2V^2}{p_0},\quad
C_1=32H^2e^{-2s+s^2}C_u\varkappa_0^{-2}.
\tag{2}
$$
对 \(0\le N<N_0\)，使用 \(V^2\) 即得全整数包络。由附页 \(L\le20\log N/\log\log N\) 及 \(n\le2\log N/\log 2\)，可取 \(C=C_0+(2/\log 2)\,40^{4\sigma}C_1\)。式 (2) 保留原来的实指数 \(\sigma\)。整数 \(J\) 用于构造生效点和有理容差证书。与旧平方上界比较，在相同系统和算术常数下，改进因子为 \((\log\log N)^{-4\sigma}\)。HS 范数界取平方根。

[整数证书附页](../checks/A2_integer_certificate.md) 对任意 \(\varepsilon>0\) 给出 \(D_N\le\varepsilon\) 的整数，并为所用有理包络验证首达整数及其前一个整数。对于 \(V=0\) 或 \(\varepsilon\ge V\)，由 \(D_0=V\) 可直接取 \(N=0\)。

## 来源与版本

引用 [单频基线的逐式审查](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/reviews/C-L2-RATE-review-prism.md) §§1–6。以下是论证采用的版本，冻结包校验已通过 268 个文件。作者工作树实际 HEAD 为 1e347235c01e5a5aac985aec87667922d1870943，项目基线为 da55a1387b638aecd6501b41c5520513ee90014c。

| 来源 | SHA-256 |
| --- | --- |
| [冻结清单](../../PACKAGE_MANIFEST.json) | e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d |
| [注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [C-L2-RATE 受审正文](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | 475f4f5126cf0bcc735f214014c093dc0ccba4f7d4fd5cf7870cac0b53a15c2 |
| [A0 E05/E06](../../inputs/round2/results/A_L1_L2/A0_errata.md) | fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547 |
| [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [R0.3](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
