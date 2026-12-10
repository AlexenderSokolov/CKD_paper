# A1：固定根式端点与低谷指数

**原题：** A-L2.3。**原子项：** A-ENDPOINT、A-VALLEY。先读 `00_COMMON.md`。可分配 A1a、A1b 两位作者，分别写入独立子目录；结果都由主控汇入同一父题。

## A1a：普通端点常数的正负

固定原根式频率对 $\alpha=(\sqrt2-1,2-\sqrt3)$、原轨道和物理目标。令 $\beta=(\sqrt2,\sqrt3)$，
\[
\lambda_d=\liminf_{\|h\|_\infty\to\infty}
\|h\|_\infty^2\|h\cdot\beta\|_{\mathbb T},
\]
\[
\lambda_s=\liminf_{q\to\infty}
q\max(\|q\sqrt2\|,\|q\sqrt3\|)^2.
\]
已有
\[
\lambda_s^2/16\le\lambda_d\le2\sqrt{\lambda_s}.
\]
若 $p_q,r_q$ 为相应最近整数，
\[
\lambda_s=\liminf_{q\to\infty}
\max\left\{\frac{(p_q^2-2q^2)^2}{8q},
\frac{(r_q^2-3q^2)^2}{12q}\right\}.
\]

**第一处缺口：** 证明 $\lambda_d>0$ 或 $\lambda_d=0$，据原已审等价关系决定准确点态 CKD 端点 $D_N^2=O(M_N^4/N)$。端点失败等价于两常数为零；也等价于每个 $\epsilon>0$ 均有无穷整数三元组 $(p,r,q)$、$q>0$ 使 $|p^2-2q^2|<\epsilon\sqrt q$ 和 $|r^2-3q^2|<\epsilon\sqrt q$ 同时成立。

每个固定非零整数线性式的距离为正，因此本例全 infimum 与该 liminf 的正性等价，仍需保留有界高度部分的论证。已有高度至 $2^{1024}$ 的证书属于有限证据。

可以采用同时 Pell 余量、格点转移或其他同一频率对的方法。零端点推出该具体对的 Littlewood 结论为单向已审关系；不把额外乘法猜想另列为必须完成的原题。

**审查重点：** 普通最大范数与乘积、无穷序列与有限扫描、同时逼近与只逼近一个根式、固定频率与可变族见证。最终回到原物理端点等价。

起始原件：

- `C/Aarithmetic_run06/endpoint_pell_reduction_v01.md`，式 (1)–(4)。
- `C/integration/A_ENDPOINT_PELL_ACCEPTANCE_v01.json`。
- `W/outputs/theory/A_L2_A1_algebraic_endpoint.md`。
- `C/Asharp/radical_endpoint.md`。
- `C/integration/ASHARP_ENDPOINT_ACCEPTANCE.json`。

## A1b：准确下对数指数

对同一个固定根式轨道，设 $M_N=\log N/\log\log N$。已有
\[
ND_N^2/V^2\ge cM_N^{3/2}/(\log M_N)^2
\quad\text{对所有充分大整数 }N,
\]
\[
\frac32\le
\liminf_{N\to\infty}\frac{\log(ND_N^2/V^2)}{\log M_N}
\le2,\qquad
\limsup_{N\to\infty}\frac{\log(ND_N^2/V^2)}{\log M_N}=4.
\]

**第一处缺口：** 通过更强的全整数下界或更精确的上界子列，确定区间 $[3/2,2]$ 中的准确值，并给同量词的物理匹配行为。

一般固定非空族还已有下界，对所有成员 $V>0$ 和所有充分大整数 $N$，常数只依赖冻结元组。记 $X=M_N$：
\[
ND_N^2/V^2\ge c\begin{cases}
X^{3/2}(\log X)^{-2},&2\le\sigma<5,\\
X^{3/2}(\log X)^{-5/2},&\sigma=5,\\
X^{1+2/(\sigma-1)}(\log X)^{-1-2/(\sigma-1)},&\sigma>5.
\end{cases}
\]
它们按已证下界继承；匹配性另需证明。

**审查重点：** limsup 的 4 与 liminf、阶乘跳跃、Bessel 尾、完整无限谱、物理分子及 Gram 接口。固定轨道的半径等参数保持不变；族 minimax 不能代替本题点态结论。

起始原件：

- `C/Aarithmetic_run06/cone_valley_lower_v01.md`，式 (2)–(5)。
- `C/integration/A_CONE_VALLEY_ACCEPTANCE_v01.json`。
- `C/Asharp/curved_mass_band.md`。
- `W/outputs/theory/A_L2_fixed_orbit_log_time_valleys.md`。
- `W/outputs/theory/A_L2_two_frequency_target_tail_remainders.md`。

## 完成标准

A1a、A1b 分别提交原问题的完整答案与同版双审。进一步等价归约或改进单侧界可记子成果，但未决定的端点及准确指数继续开放。A-L2.3 还需 A2 的原参数族余域共同完成。
