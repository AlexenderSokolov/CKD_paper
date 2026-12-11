# Q1 固定立方系统的窗口指数与谱端点

## 冻结范围

原题 B3.6 的合同 SHA-256 为 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`，本席负责 Q-FINE-RATE。启动提交为 `6004e0199e28be877ad0c91f58640f66c2473783`，首份运行检查点为 `ff180b74a34feca0583660110cc757e6a40fea56`。原题要求在冻结系统和同一物理目标上配对充分与必要结果。

令 $\rho=\sqrt[3]{2}$，$\alpha_i=2\pi(\rho^i-1)$，$\theta_t=(t-1)\alpha$，$x_{t,i}=\cos\theta_{t,i}$。使用相邻状态、相平面对角块 $2I_2$ 和交叉块 $\operatorname{diag}(3/4,1/4)$ 给出的实际正定 $G$，标签为 $y_i(\theta)=\cos(\theta_i+\alpha_i)$。每个前缀零预测重置，单位增益，matched row 使用含对角的行和及真实对角驱动，末槽只用 $T-1$ 个过去标签。对每个固定 $c>0$，$E_{c,1}(T)$ 和 $E_{c,\mathrm{vec}}(T)$ 分别表示 $L(t)=\max(1,\lfloor c\log t\rfloor)$ 时，真实半窗口 $\lceil T/2\rceil\le t\le T$ 上第一分量的绝对误差最大值和双输出的欧氏误差最大值。

[检查点八接受索引](../../../continuation_20261209/run08/integration/accepted_results.json)继承 $q_*=1$ 和[对数包络稿](../../../continuation_20261209/run08/spectral/log_envelope_v01.md)的式 (1)–(3)。写 $M(z)=\log z/\log\log z$ 和 $H_T=M(\log T)$。对两个窗口目标，所有充分大整数 $T$ 满足
$$
E_c(T)\le C_c(\log T)^{-1/2}e^{-b_0\sqrt{H_T}},
$$
而每个 $a>\tfrac12\log(9/2)$ 都有无界窗口子列使 $(\log T)e^{aH_T}E_c(T)$ 无界。相应的下极限指数仍在 $[1/2,1]$。以 $A$ 表示实际 Haar 可逆行算子，$\nu_i(B)=\|E_A(B)y_i\|_{L^2(\pi)}^2$。第一输出的 $\int\lambda^{-2-2\epsilon}\,d\nu_1=\infty$ 已覆盖每个 $\epsilon>0$，二阶逆矩与原题要求的匹配包络仍待判。

## 13 个有限傅里叶见证

设 $K$ 是未归一化的实际 Haar 指数核积分算子，$b=e^{4-\|w\|^2}$，$d=Kb$。常数缩放保持 $A=K(b\,\cdot)/d$。有限核验比较
$$
R_k^2=\frac{|\langle d\sin\theta_1,v_k\rangle_m|^2}{\|Kv_k\|_{L^2(m)}^2},\qquad
v_k(\theta)=\sin((k+1)\theta_1-k\theta_2),\quad 0\le k\le12,
$$
其中 $m$ 为 Haar 概率。因为 $d$ 在联合反射下不变，真实第一输出在这一组比值上只差固定因子 $|\sin\alpha_1|^2$。若 $Af=y_1$，取 $\pi'=bd\,m$，以 $v_k/b$ 测试可得
$$
\|f\|_{L^2(\pi')}^2\ \ge\ \frac{(99/100)^2}{9/2}R_k^2.
$$
这里 $d\ge1$ 由 Jensen 给出，$b\le e^{3/2}<9/2$，且 $5/4<\rho<63/50$ 给出 $|\sin\alpha_1|>99/100$。

[终态原日志](checks/fourier_dual_run.log)逐项记录有理外向区间。前 11 对相邻区间严格下降，最后一对重叠。$R_0^2$ 落在 $[0.8541874837999662,0.8541874837999663]$，$R_{11}^2$ 不超过 $5.609914465\times10^{-7}$，$R_{12}^2$ 的区间为 $[0,9.758956951\times10^{-7}]$。因此已有频点排除了该区间内单个高频正弦比值递增的候选。范围止于这 13 个测试函数，二阶逆矩与频率尾仍需解析论证。

组合核验在维数 $2,6,10,14,18$ 的嵌套空间取平方对偶比的最优值。各空间同时包含 $v_k$ 与交换两相平面得到的正弦。四次提升均由不重叠的外向区间证实，最优值由 $[1.0349630308784595,1.0349630308784596]$ 增至 $[2.0839946741918236,2.0839946741919722]$。最后一次提升在 $[1.482456705,1.482458193]\times10^{-7}$ 内。这个结果验证了有限线性组合能提高单频见证的下界，组合空间的无限极限仍待判。[组合核验原日志](checks/fourier_subspace_run.log)

## 从逆谱矩到真实半窗口的归约

令
$$
\sigma_i=\sup\{s\ge0:\ \int_{(0,1]}\lambda^{-2s}\,d\nu_i(\lambda)<\infty\},\qquad
F_{j,i}=(I-A)^j y_i .
$$
归约已另行冻结为待复核的[证明 v01](proof_v01.md)。对每个 $c>0$，
$$
\liminf_{T\to\infty}\frac{-\log E_{c,1}(T)}{\log\log T}
=\sigma_1=\sigma_2
=\liminf_{T\to\infty}\frac{-\log E_{c,\mathrm{vec}}(T)}{\log\log T}.
\tag{1}
$$

**谱到 Haar。** 对 $0<s<\sigma_i$，谱演算给出 $\|F_{j,i}\|_{L^2(\pi)}=O_s(j^{-s})$。反过来，若 $\|F_{j,i}\|_{L^2(\pi)}=O(j^{-r})$，在 $j=2^n$ 用 $(1-\lambda)^{2^n}\ge1/4$（$2^{-n-1}<\lambda\le2^{-n}$，$n\ge1$）得到该带的谱质量平方根为 $O(2^{-nr})$。乘 $\lambda^{-2s}$ 后按带求和，对每个 $0<s<r$ 得有限逆矩。

**全窗口上界。** 使用[已审对数包络稿](../../../continuation_20261209/run08/spectral/log_envelope_v01.md)第 2 节中的 $F_{j,i}=P(I-P^*P)^j\bar U_i$。源向量范数一致有界。去掉行除子后，第 $n$ 层 Fock 特征的 Fourier 绝对系数和至多 $C^n/\sqrt{n!}$，且频率字长至多 $n$。这是因为 $w(\theta)$ 只含字长一的模式，张量乘积的系数 $\ell^1$ 范数逐层次乘。于是 $dF_{j,i}$ 在字长 $m$ 之外的 Fourier 尾一致为 $O(\exp(-\tfrac12 m\log m+C'm))$。保留的 $O((m+1)^2)$ 个模式用 Parseval 和 Cauchy–Schwarz，实相位的 $d$ 有正下界，得到
$$
\|F_{j,i}\|_\infty\le C M(j)\|F_{j,i}\|_{L^2(\pi)}+O(j^{-2})
$$
（取 $m=\lceil6M(j)\rceil$）。[短对数窗稿](../../../continuation_20261209/Bwindow/short_log_half_window_v01.md)式 (8) 把实际残差和 $F_{j,i}(\theta_t)$ 的逐槽差控制在 $C(j/t+j^2/\sqrt t)$，其中已计入原对角驱动。对充分大的全部 $T$，半窗口内 $j=L(t)=c\log T+O_c(1)$，故每个 $s<\sigma_i$ 都给出 $E_{c,i}(T)=O_s(H_T(\log T)^{-s})$。

**真实窗口子列。** 对每个充分大的整数 $j$，取 $T_j=\lfloor e^{(j+1/2)/c}\rfloor$，$I_j=[\lceil e^{-b_c}T_j\rceil,T_j]\cap\mathbb Z$，$b_c=\min\{\log2,1/(4c)\}$。$I_j$ 属于原半窗口，每个槽的规定深度恰为 $j$，长度与 $T_j$ 同阶。式 (10) 使 $|F_{j,i}|^2$ 的 $I_j$ 样本均值与 Haar 均值之差为 $O_c(T_j^{-1})$。结合式 (8)、样本均方根的三角不等式以及 $m,\pi$ 的范数等价，有
$$
E_{c,i}(T_j)\ge a_c\|F_{j,i}\|_{L^2(\pi)}
                  -C_c(j+1)^2 e^{-j/(2c)}.
$$
若原窗口的下极限指数大于 $\sigma_i$，任选夹在二者之间的 $r$，则 $E_{c,i}(T)=O((\log T)^{-r})$ 对全部晚窗口成立。这给出 $\|F_{j,i}\|=O(j^{-r})$，迫使所有 $s<r$ 的逆矩有限，矛盾。

**两个真实输出。** 短对数窗稿第 6 节的坐标交换与联合反射均与 $A$ 的谱投影交换。令 $\nu_{\cos}$ 和 $\nu_{\sin}$ 分别对应 $\cos\theta_1,\sin\theta_1$，则 $\nu_i=\cos^2\alpha_i\,\nu_{\cos}+\sin^2\alpha_i\,\nu_{\sin}$。两系数都严格正，故二者有相同逆矩临界阶。向量窗口量介于 $E_{c,1}$ 与 $E_{c,1}+E_{c,2}$ 之间，得式 (1)。

**二阶端点的物理含义。** 谱演算与非负求和给出
$$
\sum_{j\ge0}(j+1)\|F_{j,i}\|_{L^2(\pi)}^2
=\int_{(0,1]}\frac{d\nu_i(\lambda)}{\lambda^2(2-\lambda)^2}.
$$
令 $S_{j,i}$ 为上面 $I_j$ 对应的真实残差均方根。式 (8)、(10) 给出 $|S_{j,i}-\|F_{j,i}\|_{L^2(m)}|\le C_c(j+1)^2e^{-j/(2c)}$。因此二阶逆矩有限恰对应 $\sum_j(j+1)S_{j,i}^2<\infty$。若端点有限，由支配收敛还有 $j\|F_{j,i}\|\to0$，从而两个真实窗口最大值均为 $o(H_T/\log T)$，式 (1) 的指数为 1。若端点发散，实际窗口的指数还取决于阶数低于二的逆矩。

## 下一项解析缺口

先判 $\sigma_1$ 能否达到 1。一个足够的谱带命题是，对每个 $\delta\in(0,1/2)$，所有充分大的 $n$ 满足
$$
\|E_A((2^{-n-1},2^{-n}])y_1\|_{L^2(\pi)}
\le C_\delta 2^{-(1-\delta)n}.
\tag{2}
$$
已有每个 $s>1$ 的发散结果与式 (1) 可把式 (2) 转成准确指数 1。之后仍需同量词的匹配包络。

二阶端点可从 $Af=y_1$ 等价的 $K(bf)=dy_1$ 入手。$b$ 与 $d$ 在实环面上有统一正上下界。每个 Haar 字符都是白化状态坐标的多项式，因此 $K$ 的 Fock 表示给出单射。对逐级增加且并集稠密的实三角多项式空间 $V_\ell$ 取基 $v_a$，令 $G_\ell=(\langle Kv_a,Kv_b\rangle_m)_{a,b}$，$s_\ell=(\langle dy_1,v_a\rangle_m)_a$。有限空间上的对偶范数平方为 $s_\ell^{\mathsf T}G_\ell^{-1}s_\ell$。这些量一致有界时，线性泛函 $Kv\mapsto\langle dy_1,v\rangle_m$ 连续延拓到 $L^2(m)$，其 Riesz 代表元即 $bf$。反向由 Cauchy–Schwarz 给出。下一项要分析同奇偶频带内的线性组合及其 $K$-Gram 矩阵，并先找能区分候选抵消估计的测试。
