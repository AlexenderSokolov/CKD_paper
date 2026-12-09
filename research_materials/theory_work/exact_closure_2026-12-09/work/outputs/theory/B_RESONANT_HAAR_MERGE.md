# B2.4　共振闭包的合并、周期余数和全前缀误差

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结问题 B2.4 SHA-256 为 812f9b0f9f9fb114f0a27332e8c6c84aa25caf28866e87ba1a855deba4d7a923。依赖已双审的 [B2.1](B2.md)、[B2.3](B_METRIC_ORBIT.md)，并调用 [B2.2](B_CONSERVING_MULTIFREQUENCY.md) 中逐式写明的有限前缀公式。本文的活跃原子合并与周期余数独立推导，待双审。

固定真实实值 AR(2)、同一初态、真实相邻拼接、固定物理 \(B\) 与实际 \(G\succ0\)。动力学有守恒度量，实际 \(G\) 可以不守恒。令 \(H=\overline{\mathbb Z\alpha}\subset \mathbb T^m\)、\(\Lambda=\{h:h\cdot\alpha\in\mathbb Z\}\)、\(\Gamma=\mathbb Z^m/\Lambda\)。把实际初相位吸收入系数，此后在 \(H\) 上写 \(z_t=z(\theta_t)\)、\(\theta_t=t\alpha\)。固定系统的全部整数 \(T\ge1,L\ge0\)，始终用实际 matched row(source)、单位增益、零预测初值及末槽 \(T-1\) 条历史真实标签。误差为原单位末槽范数。有效输入需要实际关系格或其成员判定接口，周期分支另可直接给最小生成周期。

## 1. 角色合并与守恒核

实际 \(G\) 在轨道线性张成上守恒时，B2.2 的白化能量和 \(k(\delta)=\exp(\sum_i x_i\cos(2\pi\delta_i))\) 在 \(H\) 上适用。不激活的平面在建谱之前删去。负一特征分量可设一个步长 \(1/2\) 的实符号坐标，若白化振幅平方为 \(x_i\)，其内积只在 \(H\) 上取 \(x_i(-1)^{t-s}=x_i\cos(2\pi(\theta_t-\theta_s)_i)\)。初相位并入真实物理值系数。纯静态分量只消掉核的常因子，其真实零频读出仍参与实际标签。

角色在 \(H\) 上相同当且仅当原索引差在 \(\Lambda\)。实际 \(k\) 的 \(c_h=\prod_i I_{|h_i|}(x_i)\) 满足 \(\sum_h c_h=e^X\)（\(X=\sum_i x_i\)），故可按完整纤维合并。写 \(\bar c_g=\sum_{h\in g}c_h\)、\(\bar u_g=\sum_{h\in g}u_h\)；第二个和保留固定初相位，并且有限。前者收敛与排序无关。若计算时只总结有限盒，盒外总质量由 B2.2 式 (3) 的未加权界控制。仍应用 \(\bar c_0\) 作为真实 Haar 分母。对任一实际出现的角色 \(j\)，理想乘子为 \(\lambda_j=\bar c_j/\bar c_0\)。正系数保证活跃几何坐标上的所有商角色质量为正，由 \(k>0\) 及非平凡 \(\chi_j\) 在 \(H\) 上不同于 1 得 \(\bar c_j<\bar c_0\)（实部取积分，严格性由非零开集 Haar 质量推出）。一对正负索引可能合并为同一实角色。此时合成系数为实数，一次计算；相消后的零系数从实际目标支撑剔除。

式 (1) 的同一代数在 \(\Gamma\) 上成立。给 \(g\ne0\) 定义 \(d_g=\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}>0\) 及 \(\beta_g(t)=\min(t,|\sin(\pi d_g)|^{-1})\)，代表元选择不影响二者。对每层模式 \(j\)，强迫范数上界取
\[
F_{j,t}=\frac{\|\bar u_j\|}{t}
\left(e^{2X}+e^X\sum_{g\ne0}|\bar c_{g-j}-\lambda_j\bar c_g|\,\beta_g(t)\right).
\tag{1}
\]
乘积的零角色系数 \(\bar c_{-j}-\lambda_j\bar c_0=0\) 精确消失。几何和只对非零真实角色使用，小除数不会用于已碰撞的索引。无小除数证书时，固定 \(t\) 用 \(\beta_g(t)\le t\) 把有限盒之外的误差按全部输入 Fourier 尾控制。给 \(j\) 选一固定代表 \(b\)。误差绝对和由原和 \(c_{h-b}\) 与 \(c_h\) 的误差绝对和控制，可以直接对这两个原序列使用 B2.2 式 (3)。若有商角色小除数证书 \(d_g\ge\kappa\,\mathrm{ht}(g)^{-\sigma}\)，其中 \(\mathrm{ht}(g)=\min_{h\in g}\|h\|_\infty\)，则对每个原索引同样有 \(d_{[h]}\ge\kappa\|h\|_\infty^{-\sigma}\)，能用带权尾。已合并的 \(\Gamma\) 不随 \(T,L\) 变化。

实际余差界为
\[
\|r_T^{(L)}\|\le
\left\|\sum_j \bar u_j(1-\lambda_j)^L\chi_j(\theta_T)\right\|
+\left[\sum_{\ell=0}^{L-1}|I-A|^\ell F_\bullet\right]_T,
\qquad F_t=\sum_j F_{j,t}.
\tag{2}
\]
后项来自实际对角强迫及 B2.2 的同前缀误差恒等式。用核和真实有限前缀逐项认证。这两式覆盖任意固定频距，不安排两个冲突的物理读出。若 \(\beta_g\) 有小除数证书，B2.2 的按模式 \(F/t\) 及有序界按其常数照用，中心化前缀量用已合并的 \(\sum_{g\ne0}\bar c_g/(2d_g)\) 或其带权上界。在固定周期 \(p\ge2\) 上直接取 \(\beta_g(t)\le1/\sin(\pi/p)\)，周期一则非平凡和为空。

## 2. 任意实际度量与周期精确式

一般实际 \(G\) 用原核 \(q_G(\theta,\varphi)=\exp(z(\theta)^\top G z(\varphi)-z(\varphi)^\top Gz(\varphi))\)。B2.3 的双变量 Fourier 系数在有限条带上绝对可和。两个变量分别限制至 \(H\) 时各自按 \(\Gamma\) 的完整原像合并，初相位逐变量计入。若原系数是 \(b_{h,k}\)，限制后的系数为 \(\bar b_{g,g'}=\sum_{[h]=g,[k]=g'}b_{h,k}\)。一重或二重绝对误差都由 B2.3 的解析尾控制，且实际分母 \(d_G(\theta)=\int_Hq_G(\theta,\varphi)\,dm_H(\varphi)\) 统一正。按合并后的实际支持计算 \(y\)，用 \(f_L=(I-\mathcal A_G)^L y\)。没有卷积条件时完整保留两个角色索引及分母，理想项与全 \(T,L\) 余项均取 B2.3 §5–6 的显式界。该节的每个实际前缀 Fourier 因子对 \(h\notin\Lambda\) 使用 \(\min(t,1/|\sin(\pi h\cdot\alpha)|)\)，对 \(h\in\Lambda\) 由 Haar 均值精确抵消。由此覆盖连续和有限混合闭包，且可沿用前段的商角色小除数证书。

若固定系统的 \(H\) 为最小周期 \(p\) 的循环闭包，对任意固定查询 \(\theta\)、整数 \(t=ap+r,\ 0\le r<p\)，实际行分母和理想分子都有精确分解
\[
\sum_{s=1}^t q_G(\theta,\theta_s)
=ap\,d_G(\theta)+\sum_{s=1}^r q_G(\theta,\theta_s),\qquad
\sum_{s=1}^t q_G(\theta,\theta_s)f_\ell(\theta_s)
=ap\,d_G(\theta)(\mathcal A_G f_\ell)(\theta)+
\sum_{s=1}^r q_G(\theta,\theta_s)f_\ell(\theta_s).
\]
这是同一真实轨道的完整周期求和。对有限周期，\(\mathcal A_G\) 可用实际有限矩阵精确求，先前两个式子计算每个实际前缀的强迫。两变量分母下界仍由实际 \(G\) 计算。纯周期、低维连续和混合闭包都允许使用全 \(T,L\) 的 (2) 或 B2.3 界。谱上物理零系数只在卷积情形免去相应理想模式，非卷积时重新检查双变量耦合。

## 3. 真实实现和非统一的近共振极限

给两频 \(\alpha_1,\alpha_2\)，取 \(x_t=(R_{2\pi t\alpha_1}e_1,R_{2\pi t\alpha_2}e_1)\)、\(A_1=0\)、\(A_2=\operatorname{diag}(R_{4\pi\alpha_1},R_{4\pi\alpha_2})\)。原真实递推 \(x_{t+1}=A_2 x_{t-1}\) 和唯一真标签均成立。实际 \(G=I_8\) 时相邻拼接给每个 \(x_i=2\) 的核能量，标签为 \(x_{t+1}\)。\((\alpha_1,\alpha_2)=(1/3,1/4)\) 为最小周期 12 的实例。\((\omega,2\omega),\ \omega=\sqrt2-1\)，关系格为 \(\mathbb Z(2,-1)\)，给一维连续闭包。\((\omega,\omega+1/2)\) 的关系格为 \(\mathbb Z(2,-2)\)，商为一个自由圆角色和一个二元扭结角色。三种闭包的结论都使用各自全实物理目标。一般 \(G\) 仍可在这些相同轨道上用 §2。

在 \((\omega,2\omega)\) 处，\(\bar c_0>c_0\)，因为 \(c_{(2,-1)}\) 严格正。固定同一实际 \(G=I_8\) 与两几何能量，另一族取 \((\omega,2\omega+\sqrt3/n)\)。二次根的有理线性独立性给每个 \(n\) 无共振。对每个有限 \(t\)，实际核平均随 \(n\to\infty\) 连续趋于固定共振系统的有限平均。共振系统的平均又随 \(t\to\infty\) 趋于 \(\bar c_0\)，而整个无共振族的 Haar 分母皆为 \(c_0\)。于是对每个充分大 \(t\) 可选 \(n(t)\) 使该有限前缀对其自身 Haar 分母的偏差至少 \((\bar c_0-c_0)/2>0\)。这是实际核平均跨族收敛不统一的严格例子。物理末槽必要界还需要追踪实际标签与层传播。
