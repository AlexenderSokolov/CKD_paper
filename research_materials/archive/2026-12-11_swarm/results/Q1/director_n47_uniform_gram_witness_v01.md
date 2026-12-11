# Q1 第 47 阶证书对全部后续 Gram 方程的推论

固定原实际混合核、真实 $x=1$、两个物理读出扇区和四个反射块。设 $M=23$，对应已独立复核的匹配阶 $2M+1=47$。记 $p_M^{uv}$ 为这四块的实际精确密度。对每个 $N\ge M$，用同一密度定义 $N$ 阶试验矩
$$
 (r_N^{uv})_{ij}=\int p_M^{uv}(s,t)B_{N,i}(s)B_{N,j}(t)
                        \,d(\nu_u\otimes\nu_v).
$$
令 $q_N^{uv}$ 为该阶实际精确矩。则对全部整数 $N\ge23$，有
$$
 \max_{uv}\sum_{i,j}\binom Ni\binom Nj |(r_N^{uv})_{ij}|<1,
 \qquad
 \max_{uv}\|r_N^{uv}-q_N^{uv}\|_{M_N^{uv}}<3.15\times10^{-13}.
 \tag{1}
$$
同一两个扇区的物理预算均小于 $0.740145$。

进一步，对每个 $k\le N$、任意实际块及任意格点，
$$
 \left|
 (E_{N,k}^{\mathsf T}q_N^{uv})_{ab}
 -\int p_M^{uv}B_{k,a}B_{k,b}\,d(\nu_u\otimes\nu_v)
 \right|
 \le3.15\times10^{-13}
      \frac{\sqrt{(2k+1)!}}{(5/2)^{(2k+1)/2}} .
 \tag{2}
$$
特别地，$k=4$ 的右侧小于 $3.1\times10^{-12}$。式 (1) 给所有更高匹配阶的固定容差证书；全大预算的正幂率仍需要随阶减小的误差包络。

## 证明

[第 47 阶真实证书](cobalt_quartz_attenuation_47_review_v01/README.md)对余弦、正弦分别给实际匹配密度范数不超过 $H=1.9944405880389$，物理预算小于 $0.740145$。每一扇区的两个反射块均正交，且系数为 $1$ 或 $-1$。因此每个 $p_M^{uv}$ 的原加权范数至多 $H$。由于块权重的总质量为 $1/4$，Bernstein 单位分解给
$$
 \sum_{i,j}\binom Ni\binom Nj |(r_N^{uv})_{ij}|
 \le\int |p_M^{uv}|\,d(\nu_u\otimes\nu_v)
 \le H/2<1 .
$$

在任一扇区中，分别记 $U'$ 为其实际导数源，$H_M$、$H_N$ 为两个准确匹配阶的组合密度，$E$ 为实际 Fock 合成。原低阶精确 Gram 方程给
$Z_M=(U'-EH_M)_{\le47}\perp\mathcal F$。如果 $\mathcal W_n$ 是 $E_{\le n}$ 在该原奇 Fourier 球上的值域，$n=2N+1\ge47$，则 $Z_M$ 也与 $\mathcal W_n$ 正交。事实上对任意 $E_{\le n}v$，有 $\langle Z_M,E_{\le n}v\rangle=\langle Z_M,E v\rangle=0$，因为 $Z_M$ 位于 $47$ 阶以下。又由 $N$ 阶准确方程，$E_{\le n}H_N$ 是 $U'_{\le n}$ 在 $\mathcal W_n$ 的正交投影。$H_M$ 属于该更大的 Fourier 球，因此
$$
 E_{\le n}(H_M-H_N)
 =\Pi_{\mathcal W_n}(EH_M-U')_{47<d\le n}.
$$
第 47 阶证书中的两条完整奇尾级数给的是投影前尾范数的上界：对每一扇区，
$e^{-4}\|(EH_M-U')_{>47}\|<5.712\times10^{-15}$。
原两反射块在 Fock 层也正交；其平方能量正是各自
$\|r_N^{uv}-q_N^{uv}\|_{M_N^{uv}}^2$，按[实际 Bernstein 分层](director_four_parity_gram_v02.md)逐层相加得出。于是每块误差不超过 $e^4$ 乘原证书的物理缩放后上界，利用 $e^4<55$ 即得 (1)。

最后，对于 $r_N^{uv}-q_N^{uv}$，实际 Gram 矩阵的第 $k$ 层为 $E_{N,k}D_kE_{N,k}^{\mathsf T}$。任一允许的两组边际次数至少有一种四格单项式分配，实际四个核系数均不小于 $5/2$，故该层对角元至少 $(5/2)^{2k+1}/(2k+1)!$。丢掉其余正半定层后，式 (1) 给逐分量的 (2)。$E_{N,k}^{\mathsf T}r_N^{uv}$ 正是同一个 $p_M^{uv}$ 的低阶矩，因而中心可由固定阶证书的同一密度计算。

| 固定输入 | SHA-256 |
|---|---|
| [第 47 阶实际两扇区的预算与完整奇尾](cobalt_quartz_attenuation_47_review_v01/README.md) | 78c4ce057c3eb1958f5859b2dae06d804f460c0e47560938b467661e1e339a45 |
| [实际四反射块和 Bernstein Gram 层](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [实际头部匹配与 Fock 合成](cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |

作者推导完成，待同版非作者短审。
