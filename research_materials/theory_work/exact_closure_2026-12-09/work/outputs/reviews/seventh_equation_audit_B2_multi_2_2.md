# B2.2 固定有限频守恒分支的独立公式审查

审查者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，角色 equation_audit。作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab），审查者未参与受审命题的推导。实际 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c。冻结注册表实际 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。

**PASS。** 原题 SHA-256 为 fc8a615eadcea7d7bdb8761cd7b7401299c3c69fdedb6a62ab98f00b8f058509。受审正文为 outputs/theory/B_CONSERVING_MULTIFREQUENCY.md，实测 SHA-256 为 ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c。全整数界、有效常数、单频退回和固定频率的充分整数均成立。

## 实际模式与核归一化

固定真实相邻拼接、实际 $G$ 和物理 $y=Bz$。在声明的守恒轨道上，$w=G^{1/2}z$ 的静态分量与各旋转平面正交。因而 $w_t^\top w_s=\|c\|^2+\sum_i x_i\cos(2\pi\delta_i)$，自核指数为 $\|c\|^2+X$。先除来源自核得到 $e^{-X}k(\delta)$，行归一再消去 $e^{-X}$，得到原 $A$、$A_{tt}=e^X/Z_t$ 和 $Z_t\ge te^{-X}$。 物理标签未乘特征归一化。余弦、正弦逐项展开后，正负模式分别为 $u_{e_i}=r_i D(a_i-i b_i)/2$ 与其共轭。静态标签 $u_0=Dc$ 仍保留。

逐坐标 Laurent 展开给 $c_h=\prod_i I_{|h_i|}(x_i)>0$，在零相差求和得 $e^X$。非共振使稳定入口的闭包为全环面，Haar 下角色乘法留下 $c_{-j}=c_j$。因此 $\lambda_0=1$、$\lambda_{\pm e_i}=I_1(x_i)/I_0(x_i)$。$I_1$ 的级数为正，$I_0-I_1$ 的积分是正核乘 $1-\cos$，所以每个活动旋转角色都有 $0<1-\lambda_j<1$，且 $\lambda_j$ 随各自 $x_i$ 计算。直流角色在理想第一层后消失，物理对角强迫仍在。

## 从实际更新重推强迫及全尾

严格过去标签头给预测递推 $p^{(\ell+1)}=(I-A)p^{(\ell)}+(A-D_A)y$。用 $r=y-p$ 逐项相减得 $r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay$。写 $q_j=1-\lambda_j$，在某个模式上减去 $f_{\ell+1}$ 后，除去共同物理向量及查询相位，强迫就是
$$
\frac{e^X+q_j^\ell\sum_{s\le t}k(\theta_s-\theta_t)
          [\,\lambda_j-e^{2\pi i j\cdot(\theta_s-\theta_t)}\,]}{Z_t}.
$$
对角的 $e^X$ 独立于理想深度。傅里叶系数为 $\lambda_j c_h-c_{h-j}$，零项为 $\lambda_j c_0-c_{-j}=0$。负频按同一式保留。对直流，括号恒为零；按 $0^0=1$ 保持起始标签。首槽 $A_{11}=1$，预测始终为零；$L=0$ 时末槽残差恰为该槽全部真实标签。

非零 $h$ 的有限几何和模至多 $\beta_h(t)=\min(t,|\sin(\pi h\cdot\alpha)|^{-1})$。用 $Z_t\ge te^{-X}$ 与 $0\le q_j^\ell\le1$ 得受审式 (2)。在约定的小除数条件下，$\sin(\pi u)\ge2u$ 给 $\beta_h(t)\le\|h\|_\infty^\sigma/(2\kappa)$。独立核对尾界如下：$I_n(x_i)\le e^{s_i^2}s_i^n/n!$ 给双边指数矩 $E_\rho=e^{\sum_i s_i^2}\prod_i(2e^{s_i e^\rho}-1)$；盒外 $|h|_1\ge P+1$，与 $\sup_{v\ge0}v^\sigma e^{-v}=(\sigma/e)^\sigma$ 合用得 $e^{-P-1}e^{2|h|_1}$ 的因子；对 $c_{h-j}$ 平移一次产生 $e^{2|j|_1}$。这给式 (3) 的完整双边余项。无小除数常数时用 $t$ 乘未加权尾。固定非零频率的有限项可直接以有限几何和或正弦区间认证。Bessel 单项的后继比给独立正几何尾，所以认证精度可以有效提高。

## 传播常数和同系统回退

中心化核的任意前缀用同一几何和得 $C_\alpha$，正权 Abel 的总系数为 1，故带 $s^{-1/2}$ 的和也至多 $C_\alpha$。当 $t c_0\ge2C_\alpha$，
$$
W_t\le \frac{2t c_0+\sqrt t C_\alpha}{t c_0-C_\alpha}
\le 2+6C_\alpha/(c_0\sqrt t).
$$
取作者 $t_*$ 后大行 $W_t\le2+g/2$。全行的盒界用 $a_s\in[1,e^{2X}]$ 与递减函数 $u^{-1/2}-r+(e^{2X}-1)(u^{-1/2}-r)_+$，其中 $r=1+e^X$。右端 Riemann 和不超过积分 $2-r+(e^{2X}-1)/r=0$，所以 $W_t\le r$。小行另有 $A_{tt}\ge1/t$，结合精确绝对行和 $1+W_t-2A_{tt}$ 得 $K_m=2+e^X-\min(g/2,2/t_*)$。因 $X>0$，$3<K_m<2+e^X$。逐层按权范数迭代再除以 $\sqrt T$，得到式 (4)。

有序改进使用真实 $M=I-A$ 的绝对值上界 $I+e^{2X}J$，$J_{ts}=\mathbf1_{s<t}/t$。常数强迫包络为 $Fv$，$v_s=1/s$。严格下降索引直接给
$$
(J^kv)_T=T^{-1}\!\!\sum_{T>s_1>\cdots>s_k\ge1}(s_1\cdots s_k)^{-1}
\le T^{-1}\mathcal H_T^k/k!.
$$
展开矩阵幂后再对层数求和，二项系数合成 $\binom L{k+1}$，且 $k\ge T$ 时该项消失，复得式 (5)。这是已写入当前证明的 BP.2 有序接口，足以检查本题所用高阶传播分支。

在 $m=1,c=0$、$y=\operatorname{Re}(\widetilde Ue^{2\pi i\theta})$ 时，$X=x,c_0=I_0(x),u_1=\widetilde U/2$ 且 $u_{-1}$ 共轭。把负频和的索引反射，两个加权绝对差和相同，故其和乘物理系数正好给 B0.2 的 $\|\widetilde U\|(e^{2x}+e^x\sum_{h\ne0}|I_{|h-1|}-\lambda I_{|h|}||h|^\sigma/(2\kappa))$。盒界直接给 B0.3 的 $K=2+e^x$。中心化常数 $C_\alpha=A_x$，大、小行的 $t_*,K_m$ 退回 B1.1 的 $t_*,K_{\rm orb}$，理想物理项为 $q^L y$，式 (4) 即 B1.3。输入与单位始终一致。

冻结两个频率例的各坐标伴随块是 $C_i=\bigl(\begin{smallmatrix}2c_i&-1\\1&0\end{smallmatrix}\bigr)$，$G_i=\bigl(\begin{smallmatrix}1&-c_i\\-c_i&1\end{smallmatrix}\bigr)$，$c_i=\cos(2\pi\alpha_i)$。直接相乘给 $C_i^\top G_iC_i=G_i$ 则每块初态 $(1,0)$ 的能量为 1，故 $x_1=x_2=1$。最近整数差为 $a+h_1\sqrt2-h_2\sqrt3$，四个共轭均非零，范数为非零整数。另三个模小于 $(1/2+2\sqrt2+2\sqrt3)\|h\|_\infty<7\|h\|_\infty$，给 $7^{-3},3$，且证明全非共振。

## 可认证整数

固定非共振、无多项式小除数时，$F_t$ 非增趋零，因为每个 $\beta_h(t)/t$ 有此性质且绝对系数可和。对非负非增且趋零的向量取前缀平均，结果仍非增且趋零。由 $U^{(0)}=0$ 归纳，受审保守递推在每个固定层数 $L$ 上保持这两点，并逐槽支配真实差值。取固定 $L$ 使 $Uq_*^L\le\varepsilon/2$；$q_*=0$ 可取 $L=1$，$U\le\varepsilon$ 可取 $T=1,L=0$。有小除数证书按式 (4) 反解 $T$。无证书时对各有限 $T$ 用外向级数评价，逐步细化或交错搜索严格上界低于 $\varepsilon/2$ 的前缀，存在性由趋零给出。遇到取整等号可用较大的已认证整数；可直接对全部有限模式取严格小于 1 的 $q_*$ 上界，无需判定物理系数恰为零。历史标签数为 $T-1$，层数为 $L$。

