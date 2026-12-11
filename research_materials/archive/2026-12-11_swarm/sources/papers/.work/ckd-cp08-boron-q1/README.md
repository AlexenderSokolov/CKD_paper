# 固定立方系统第一物理输出的奇数总频率

本检查对应 B3.6 的 Q-FINE-RATE，原题哈希为 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。研究基线为 `6004e0199e28be877ad0c91f58640f66c2473783`，继承组合实验提交 `a9b37f5931e4e4dc6a4c6d2086527eba78b8091f` 的实际立方系统、混合度量和物理读出。此前正弦及余弦试验均用总频率 $\pm1$。本轮在同一个词长半径 $R=5$ 或 $7$ 下，分别比较只用总频率 $\pm1$ 与允许全部奇数总频率的真实对偶最优值。

令 $K$ 为未归一化的指数核积分，$b=e^{4-\|w\|^2}$，$d=Kb$。这个常数缩放保持 $A=K(b\,\cdot)/d$ 不变。若 $Af=y_1$，对任意选定空间内的真实三角多项式 $v$，在 $L^2(bd\,m)$ 以 $v/b$ 测试得

$$
 |\langle dy_1,v\rangle_m|\le \|f\|_{L^2(bd\,m)}\|Kv\|_{L^2((b/d)m)}.
$$

实相位联合反射保持 $K,b,d$，第一坐标的 $y_1=\cos(\alpha_1)\cos\theta_1-\sin(\alpha_1)\sin\theta_1$ 可在余弦与正弦子空间分别测试。以系数为 1 的 $\cos\theta_1,\sin\theta_1$ 作为两项计算的分子输出。两空间在 $\|Kv\|_{L^2(m)}$ 下正交，所以真实第一输出的平方对偶比最优值是两项各乘物理系数平方后的和。由 Jensen 有 $d\ge1$，且 $b\le e^{3/2}<9/2$，其和的认证下端乘 $2/9$ 给同一归一化下的平方逆范数下界。

频率 $n=(n_1,n_2)$ 取 $|n_1|+|n_2|\le R$、$n_1+n_2$ 为正奇数。负频率由实正余弦表示。对 $R=5$，总频率 $\pm1$ 的空间维数为 6，全奇数总频率的空间维数为 18。对 $R=7$，分别为 8 和 32。$K$ 与交换两相平面在实际 Haar 空间上交换，故对每组交换对 $v,v_{\rm sw}$ 使用 $v+v_{\rm sw}$、$v-v_{\rm sw}$。两块在 $K$-Gram 内积下正交，分别求逆后把平方对偶最优值相加。每块的核近似误差取原单列误差的两倍。

每个源角的指数核写成 $\exp(P e^{-i\varphi}+\overline P e^{i\varphi})$。第一轴的 $P=e^{i\theta_1}+e^{i\theta_2}/4+e^{-i\theta_2}/8$，第二轴交换坐标。截断到每轴总阶 34，余项用保持目标频率的幂级数首漏项与递减相邻项比控制。实际权重系数沿用旧谱管证书 `Bspectral_edge/certify_tube_v01.py`（SHA-256 为 `7b8963c4b6ed61bf8692fdd970e78eb783ab20d5b77bca31e6b6124bf13e5144`）的有理 Bessel 区间。

记 $p_a$ 为 $K v_a$ 的截断多项式，$\|Kv_a-p_a\|_{L^2(m)}\le\delta_a$。令 $G$ 为 $p_a$ 的 Parseval Gram 矩阵，$s_0$ 为 $\langle d\sin\theta_1,v_a\rangle_m$ 各区间的中点，半宽为 $\omega_a$。由 $|z_a|\le\sqrt{(G^{-1})_{aa}}\,\|\sum_b z_b p_b\|_{L^2(m)}$，用有理数向上估计
$$
\epsilon=\sum_a\delta_a\sqrt{(G^{-1})_{aa}},\qquad
\eta=\sum_a\omega_a\sqrt{(G^{-1})_{aa}}.
$$
若 $\epsilon<1$，真实空间的对偶比最优值位于
$$
\left[\frac{(\sqrt{s_0^{\mathsf T}G^{-1}s_0}-\eta)_+}{1+\epsilon},
\frac{\sqrt{s_0^{\mathsf T}G^{-1}s_0}+\eta}{1-\epsilon}\right].
$$
日志记录上述区间的平方、向外舍入的 $\epsilon,\eta$ 和条件性的物理逆范数平方下界。$\epsilon\ge1$ 时保留下界；上端缺失。原始数值区间以有理算术计算，界面曲线使用浮点显示值。

从仓库根运行 `python -B .work/ckd-cp08-boron-q1/check_q1_fourier.py`，或通过 `bash` 执行同目录的 `run_q1_fourier.sh`。四组日志比较按同词长半径给出平方最优值和增加量的区间。若高阶总频率使下界抬升，升量只在该有限截断内有效。二阶端点仍取决于无界词长的控制。
