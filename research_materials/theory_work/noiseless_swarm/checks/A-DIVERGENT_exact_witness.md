# A-DIVERGENT 四则运算可核的发散轨道

固定 $x_{t+1}=3x_t-2x_{t-1}$、$Z_1=(2,1)^\top$、$B=(3,-2)$ 和 $G=(2\log 2/5)I_2$。取 $W_g=BG^{-1/2}\pi_1$，从零初值执行无噪单位增益 source 更新。令 $S$ 为整条轨道的特征闭张成。对所有 $N\ge2$，

$$
\|W_N-W_g\Pi_S\|_{\rm HS}>\frac{23}{100}.
$$

## 首两次更新

实际状态和标签满足 $Z_i=a_iZ_1$、$Y_i=4a_i$，其中 $a_i=2^{i-1}$。因此 $K_G(Z_i,Z_j)=2^{2a_ia_j}$，单位特征 $\nu_i=\phi(Z_i)/\sqrt{\kappa_i}$ 的 Gram 元素及归一化标签分别为

$$
\langle\nu_i,\nu_j\rangle=2^{-(a_i-a_j)^2},\qquad
b_i=Y_i/\sqrt{\kappa_i}=4a_i 2^{-a_i^2}.
$$

令 $h_i=(W_g-W_i)^*1$、$d_i=\langle h_{i-1},\nu_i\rangle$，其中 $1$ 是标量输出的标准基向量。投影更新给出 $h_i=h_{i-1}-d_i\nu_i$。第一次更新消去首特征上的残差。第二次更新中，

$$
d_2=b_2-b_1\langle\nu_1,\nu_2\rangle=\frac12-2\cdot\frac12=-\frac12,\qquad
\langle h_2,\nu_1\rangle=-d_2\langle\nu_2,\nu_1\rangle=\frac14.
$$

## 全部后续更新的影响

投影能量差逐步求和给 $\sum_{i=3}^N |d_i|^2\le\|W_g\|_{\rm HS}^2=65/(2\log 2)<65$。末式使用 $\log 2=\int_1^2 x^{-1}\,dx>1/2$。对于 $i\ge3$，整数 $(a_i-1)^2$ 从 $9$ 开始逐步至少增加 $1$，故

$$
\sum_{i=3}^{\infty}|\langle\nu_i,\nu_1\rangle|^2
\le\frac{4^{-9}}{1-1/4}=\frac1{196608}.
$$

对后续更新在 $\nu_1$ 上的总改变量使用 Cauchy–Schwarz，其平方至多为 $65/196608<1/2500$。所以对每个 $N\ge2$，$|\langle h_N,\nu_1\rangle|>1/4-1/50=23/100$。因为 $\nu_1\in S$ 且范数为一，同一个量给出可见 HS 误差的下界。

## 复算

从仓库根目录运行 [run_divergent_exact.sh](run_divergent_exact.sh)。Windows 可用以下等价命令。

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_divergent_exact.py
```

[脚本](check_divergent_exact.py)用 Python 标准库分数对照前六次真实核权重更新和归一化投影更新，核查 $1/4$ 的两步残差与尾界所用的有理数不等式。无限尾项由上面的解析估计控制。运行日志末行记录参数、通过的前缀数及各个确切分数。
