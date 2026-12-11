# Q1 跨阶 Gram 能量恒等式与实际增量的平方和

固定原立方双频实际混合核、真实源节点 $x=1$、四个反射块和两个真实读出扇区。以下先在任一块记号下进行。令 $N$ 为 Bernstein 阶，$n=2N+1$ 为奇 Fock 阶。实际层能量矩阵为 $D_k$，该层实际源右端为 $f_k$，令 $w_k=D_k^{-1}f_k$。升阶矩阵 $E_{N,k}$ 从第 $k$ 阶的系数送到第 $N$ 阶，故 $E_{N,k}^{\mathsf T}$ 降低实际矩的次数。由原 Gram 分层，
$$
 M_N=\sum_{k=0}^N E_{N,k}D_kE_{N,k}^{\mathsf T},\qquad
 v_N=\sum_{k=0}^N E_{N,k}f_k,\qquad
 q_N=M_N^{-1}v_N .
$$
各范数 $\|x\|_D^2=x^{\mathsf T}Dx$ 均使用原未缩放矩阵。令
$$
 \mathcal C_N=\min_r\sum_{k=0}^N
       \|E_{N,k}^{\mathsf T}r-w_k\|_{D_k}^2 ,
 \qquad
 \mathcal G_{N,M}(r)=
       \|E_{N,M}^{\mathsf T}r-q_M\|_{M_M}^2
       +\sum_{k=M+1}^N\|E_{N,k}^{\mathsf T}r-w_k\|_{D_k}^2 ,
 \quad M<N .
$$

## 1. 精确跨阶等式

任意整数 $0\le M<N$ 和实矩 $r$ 满足
$$
 \mathcal G_{N,M}(r)
   =(\mathcal C_N-\mathcal C_M)+\|r-q_N\|_{M_N}^2 .
 \tag{1}
$$
因此 $\mathcal C_N$ 单调。在 $M=N-1$、$r=q_N$ 时，
$$
 \|E_{N,N-1}^{\mathsf T}q_N-q_{N-1}\|_{M_{N-1}}^2+
       \|q_N-w_N\|_{D_N}^2
 =\mathcal C_N-\mathcal C_{N-1}.
 \tag{2}
$$

证明只需对 $r$ 展开二次式。$\sum_{k=0}^N$ 的二次矩阵为 $M_N$，线性项为 $-2v_N$。其唯一极小点是 $q_N$，故
$$
 \sum_{k=0}^N\|E_{N,k}^{\mathsf T}r-w_k\|_{D_k}^2
       =\mathcal C_N+\|r-q_N\|_{M_N}^2.
$$
另一方面，$E_{N,k}=E_{N,M}E_{M,k}$ 对 $k\le M$ 成立，所以同一和式的前 $M+1$ 项为
$\mathcal C_M+\|E_{N,M}^{\mathsf T}r-q_M\|_{M_M}^2$。相减即得 (1)。取 $r=q_N$ 及 $M=N-1$ 得 (2)。

## 2. 第 47 阶之后的实际平方和

令 $M_*=23$，记
$$
 \Delta_N^2=
   \sum_{u,v}
   \left(
     \|E_{N,N-1}^{\mathsf T}q_N^{uv}-q_{N-1}^{uv}\|_{M_{N-1}^{uv}}^2
      +\|q_N^{uv}-w_N^{uv}\|_{D_N^{uv}}^2
   \right) .
$$
对原真实系统有无条件数值界
$$
 \sum_{N=24}^{\infty}\Delta_N^2
    <2(3.1416\times10^{-13})^2
    <1.98\times10^{-25}.
 \tag{3}
$$

证明如下。用第 47 阶的同一精确块密度 $p_{M_*}^{uv}$ 构造任意较高阶试验矩 $r_N^{uv}$，即令其格点值为
$\int p_{M_*}^{uv} B_{N,i}B_{N,j}\,d(\nu_u\otimes\nu_v)$。由真实 Bernstein 恒等式有 $E_{N,M_*}^{\mathsf T}r_N^{uv}=q_{M_*}^{uv}$。所以式 (1) 给
$$
 \mathcal C_N^{uv}-\mathcal C_{M_*}^{uv}
 \le \sum_{k=M_*+1}^N
     \|E_{N,k}^{\mathsf T}r_N^{uv}-w_k^{uv}\|_{D_k^{uv}}^2.
 \tag{4}
$$
对固定 $k$，实际该块的 $2k+1$ 阶 Fock 坐标按原两边际指数分成互相正交的组。每个组的实际平方系数和为 $D_{k,ab}^{uv}$。密度的该组分量在单位方向下为 $\sqrt{D_{k,ab}^{uv}}(E_{N,k}^{\mathsf T}r_N^{uv})_{ab}$。源在同一方向的坐标为 $(D_{k,ab}^{uv})^{-1/2} f_{k,ab}^{uv}$，因为原第 $k$ 层右端是源对相应实际特征组的配对。因此 (4) 的右侧为真实高阶合成差在这些正交方向上的平方范数，不超过两个原扇区相应尾部范数平方之和。

[第 47 阶独立证书](cobalt_quartz_attenuation_47_review_v01/README.md)对每个扇区的物理缩放后、投影前完整奇尾给出 $5.712\times10^{-15}$。原两扇区中各自的两个反射块系数为 $\pm1$。去掉物理缩放时 $e^4<55$，故每扇区未缩放尾小于 $3.1416\times10^{-13}$，[已审全后续阶证书](n47_uniform_gram_witness_independent_review_v01.md)也核准了这个转换。把 (2) 从 $M_*+1$ 累加到任意有限 $N$，再用 (4) 和两扇区的尾范数平方，最后令 $N\to\infty$，便得 (3)。

对每个充分大二倍区间 $[L,2L)$，存在一个共同阶 $N_L$，使四块在该阶合计的 $\Delta_{N_L}\le\sqrt{1.98\times10^{-25}/L}$。由于 (3) 的和式尾趋零，同一选择还给 $\Delta_{N_L}=o(L^{-1/2})$。这控制的是准确矩的跨阶旧层能量漂移和新层局部失配。它不涉及候选矩的带权总变差。

## 3. 近似矩只须匹配一段旧阶

记任意四块试验矩的实际带权总变差最大值为 $T_N(r)$，同阶 Gram 误差为 $\eta_N(r)=\max_{u,v}\|r^{uv}-q_N^{uv}\|_{M_N^{uv}}$。令 $\ell=2M+1$。存在固定的实际系统常数 $C$，使任意 $M<N$ 满足
$$
 \eta_N(r)\le
 \eta_M(E_{N,M}^{\mathsf T}r)+
 C(1+T_N(r))\exp[-\tfrac12\ell\log\ell+C\ell].
 \tag{5}
$$
由 (1)，只需估计 $\mathcal G_{N,M}$ 中的尾和。逐分量升阶比值
$\binom{N-k}{i-a}/\binom Ni$ 在 $[0,1]$，故
$|(E_{N,k}^{\mathsf T}r)_{ab}|\le T_N(r)$。实际系数和给 $\operatorname{tr}D_k\le 16^{2k+1}/(2k+1)!$。又由真实偶层系数 $A^{\rm e}_{k,ab}$，
$$
 0\le (f_k)_{ab}\le 5A^{\rm e}_{k,ab},\qquad
 (D_k)_{ab,ab}\ge\frac{\lambda_{uv}}{2k+1}A^{\rm e}_{k,ab},
$$
故 $\|w_k\|_{D_k}^2\le (25/\lambda_{uv})(2k+1)16^{2k}/(2k)!$。前后两类尾级数均被 (5) 的阶乘尾包络控制。

作为已审[实际正幂可行性判据](approximate_moment_power_criterion_independent_review_v01.md)的较低阶验证方式，若沿有界相邻比的实际无界奇阶序列能取四块候选 $r$，使
$$
 T_N(r)\le e^{A n},\qquad
 \eta_M(E_{N,M}^{\mathsf T}r)\le e^{-\delta n},\qquad
 (2M+1)\ge (2A+2\delta+\varepsilon)\,n/\log n
 \tag{6}
$$
其中 $M<N$、$A,\delta,\varepsilon>0$ 固定，则 (5) 给 $\eta_N(r)\le 2e^{-\delta n}$ 对充分大阶成立。最后一项由
$\ell\log\ell\ge (2A+2\delta+\varepsilon+o(1))n$ 在给定下界处估计。函数 $-\tfrac12\ell\log\ell+C\ell$ 在充分大 $\ell$ 上递减，故该估计对全部更大允许 $\ell$ 也成立。这样得到真实全大预算的某个正幂率。式 (6) 可以只在阶数约 $n/\log n$ 处控制实际 Gram 误差；这一实质误差条件仍待构造。

| 冻结直接输入 | SHA-256 |
|---|---|
| [实际四块和系数](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [第 47 阶完整奇尾证书](cobalt_quartz_attenuation_47_review_v01/README.md) | 78c4ce057c3eb1958f5859b2dae06d804f460c0e47560938b467661e1e339a45 |
| [固定阶延拓的独立回执](n47_uniform_gram_witness_independent_review_v01.md) | b0fc0e76be5abf308c5e2e15e7273bd69ba999dd4ed4cfd30fc5f5adad9c901c |
| [近似矩幂率的独立回执](approximate_moment_power_criterion_independent_review_v01.md) | b350b6e0899492218bd6d413d0bd861d5d1f7c3d6958670db5edab3a4bf48dc4 |

作者推导完成，待同版非作者复核。
