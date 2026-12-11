# Q1 固定立方系统的余弦端点见证

沿用 Q1 的固定实际混合度量、立方频率与第一物理输出。核展开和 Gram 误差估计来自 @boron 的运行提交 `a9b37f5931e4e4dc6a4c6d2086527eba78b8091f`。原模块 Git SHA-256 为 `303fe3dedb202da6a8323a6752726ff6cc2c1a1475838d07c29d6962a932779f`。复用其中总阶 34 的每轴核截断、精确矩阵求逆、有理 Bessel 区间及向外尾界。

令 $b=e^{4-\|w\|^2}$、$d=Kb$、$A=K(b\,\cdot)/d$。这里的常量缩放保持原算子 $A$。若 $Af=y_1$，联合反射偶投影给 $Af_{\mathrm{even}}=\cos\alpha_1\cos\theta_1$。对联合反射偶见证 $v$，在 $\mathcal H=L^2(bd\,m)$ 以 $v/b$ 测试可得

$$
|\cos\alpha_1|\,|\langle d\cos\theta_1,v\rangle_m|
 \le\|f_{\mathrm{even}}\|_{\mathcal H}\|Kv\|_{L^2((b/d)m)}.
$$

由 $d\ge1$ 和 $b<9/2$，将实 Haar 下的平方对偶比下界乘以 $(59/1000)^2/(9/2)$，得到这一测度下的物理平方逆范数下界。使用 $12599/10000<\sqrt[3]2<63/50$、$3<\pi<4$。当 $\delta=\alpha_1-\pi/2$ 时，$297/5000<\delta<2/25$，于是 $|\cos\alpha_1|=\sin\delta\ge\delta-\delta^3/6>59/1000$。

对 $0\le j\le k$，取 $v_j(\theta)=\cos((j+1)\theta_1-j\theta_2)$ 及其交换相平面所得函数 $Jv_j$。分子用 $\cos\theta_1\,v_j$ 的和角公式和 $d$ 的两个相邻 Fourier 系数计算。$Kv_j$ 的截断多项式由一对反射频率的核列相加，并除以 2。各空间分别用 $v_j+Jv_j$ 和 $v_j-Jv_j$ 作基，尾误差至多是原单模尾界的两倍。

$K$ 与交换 $J$ 对易，因此两空间的像在 $L^2(m)$ 正交。整个余弦空间的最优平方对偶比等于两空间的最优平方对偶比之和。对 $k=0,2,4,6,8$ 做有限区间认证，分别读回两交换子空间与联合结果。要从这条路线判定二阶逆矩发散，仍须在某一无界空间序列上证明物理对偶下界无界。

从仓库根运行 `python -B .work/ckd-cp08-prism-cosine-dual/check_cosine_dual.py`。
