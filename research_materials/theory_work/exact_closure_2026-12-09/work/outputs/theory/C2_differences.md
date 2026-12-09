# C2.1 归一化 Fock 特征的任意有限阶中心差分

作者 @cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）。原注册命题成立，作者稿待两位非作者复核。

| 冻结依据 | SHA-256 |
| --- | --- |
| [C2.1 原问题](../../plan/04_QUESTION_REGISTER.json)（问题条目） | 621be170ed7d6a8671786e964095dcefe8918cfe9c228bfc0c6ec61aa6b7d0cc |
| [C 任务卡](../../tasks/C_L3_L4_ALL_REMAINING.md) | e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3 |
| [C0 规范稿](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df |
| [R0.4 对齐稿](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |

## 命题

固定实 AR(2) 的 $B=[A_1\ A_2]$ 与实际 $G\succ0$，令 $p=2d$、$w=G^{1/2}z$，实对称 Fock 空间为 $\mathcal H=\bigoplus_{r\ge0}\operatorname{Sym}^r(\mathbb R^p)$。归一化特征与同一物理目标为
$$
\nu(w)=e^{-\|w\|^2/2}\bigoplus_{r\ge0}\frac{w^{\otimes r}}{\sqrt{r!}},
\qquad W_g=BG^{-1/2}\pi_1.
$$
$\pi_1$ 提取一次坐标，$\iota_1=\pi_1^*$ 将其嵌回 Fock 空间。$R_0>0$ 是均匀白化球的半径。差分节点用于近似目标行，实际更新仍使用原 source 的独立单行重启、真实标签、零初值和单位增益。

对每个整数 $k\ge2$，固定权重
$$
c_{k,j}=\frac{(-1)^{j-1}(k!)^2}{j(k-j)!(k+j)!}\quad(1\le j\le k),
\qquad c_{k,-j}=-c_{k,j},\qquad c_{k,0}=0.
$$
记 $L_k=\sum_{j=-k}^k |c_{k,j}|$、$M_k=\sum_{j=-k}^k |c_{k,j}|\,|j|^{2k+1}$。对每个实单位向量 $e$，令
$$
D_{k,t}(e)=\frac1t\sum_{j=-k}^k c_{k,j}\nu(jte).
$$
权重满足 $\sum_j c_{k,j}j^m=\mathbf 1_{\{m=1\}}$ 对所有整数 $0\le m\le 2k$ 成立，$m=0$ 项按常数多项式取值。取
$$
t_{\max,k}=\frac{\min(R_0,1/2)}{k},\qquad C_k=4M_k,
$$
则对每个 $0<t\le t_{\max,k}$，
$$
\|D_{k,t}(e)-\iota_1e\|_{\mathcal H}\le C_k t^{2k}.
$$
常数与 $p$ 和 $R_0$ 无关。令 $H_k=\sum_{j=1}^k1/j$，有 $L_k\le2H_k$ 及 $C_k\le4 k^{2k+1}L_k$。节点最大半径为 $kt\le\min(R_0,1/2)$，等号端点适用。

## 证明

### 1. 平方节点上的插值

令
$$
\ell_j(y)=\prod_{\substack{1\le m\le k\\m\ne j}}\frac{y-m^2}{j^2-m^2}
\quad(1\le j\le k).
$$
对任意次数至多 $k-1$ 的多项式 $q$，在互异的 $k$ 个节点上插值后于零取值，得到 $q(0)=\sum_{j=1}^k\ell_j(0)q(j^2)$。分子乘积为 $(-1)^{k-1}(k!)^2/j^2$。将分母拆成 $\prod_{m\ne j}(j-m)\prod_{m\ne j}(j+m)$，得 $(-1)^{k-j}(k-j)!(k+j)!/(2j^2)$。因此 $\ell_j(0)=2jc_{k,j}$。

反对称性抵消全部偶数矩，包括常数矩。对 $m=2q+1$、$0\le q<k$，两侧节点合并为 $\sum_{j=1}^k\ell_j(0)(j^2)^q$，由插值等于 $\mathbf 1_{\{q=0\}}$。取次数至多 $k-1$ 的多项式 $y^k-\prod_{j=1}^k(y-j^2)$，另得第一个保留的奇矩为
$$
\sum_{j=-k}^k c_{k,j} j^{2k+1}=(-1)^{k+1}(k!)^2 .
$$
由 $(k!)^2/[(k-j)!(k+j)!]=\prod_{m=1}^{j}(k-m+1)/(k+m)\le1$ 得 $L_k\le2H_k$。由 $|j|\le k$ 得 $M_k\le k^{2k+1}L_k$。

### 2. 复圆上控制整个 Fock 级数

在复化后的 Fock 空间，对实单位向量 $e$ 定义整函数
$$
F_e(z)=e^{-z^2/2}\bigoplus_{r\ge0}\frac{z^r e^{\otimes r}}{\sqrt{r!}} .
$$
固定任意有限圆盘，未归一化张量级数由 $\sum_{r\ge0}|z|^r/\sqrt{r!}$ 一致控制，因而可在复紧集上取范数极限。乘以整函数 $e^{-z^2/2}$ 后仍为 Hilbert 值整函数。实轴上 $F_e(x)=\nu(xe)$，故 $F_e'(0)=\iota_1e$。正交次数分块与 $\|e^{\otimes r}\|=1$ 给出精确恒等式
$$
\|F_e(z)\|^2
=e^{-\operatorname{Re}(z^2)}\sum_{r\ge0}\frac{|z|^{2r}}{r!}
=e^{2(\operatorname{Im}z)^2}.
$$
这一步把归一化因子与全部 Fock 次数同时纳入系数界。

取奇部 $U_e(z)=[F_e(z)-F_e(-z)]/2=\sum_{m\ {\rm odd}} A_m z^m$，其中 $A_1=\iota_1e$。在任意半径 $\rho>0$ 的复圆上，$\|U_e(z)\|\le e^{\rho^2}$。对每个范数至多 $1$ 的连续复线性泛函，先用标量 Cauchy 系数公式，再对泛函取上确界，得到 $\|A_m\|\le e^{\rho^2}\rho^{-m}$。标量公式见 [Cauchy 系数公式与估计](https://www.iitg.ac.in/rksri/MA746%20Fourier%20Analysis%20Lecture%20notes%202025.pdf#page=35)。

取 $|x|\le \rho/2$。奇部在 $2k$ 阶之后的余项满足
$$
\left\|U_e(x)-\sum_{q=0}^{k-1}A_{2q+1}x^{2q+1}\right\|
\le
e^{\rho^2}\frac{(|x|/\rho)^{2k+1}}{1-(|x|/\rho)^2}
\le \frac43 e^{\rho^2}\rho^{-(2k+1)}|x|^{2k+1}.
$$

### 3. 将余项代回真实归一化节点

反对称权重使原差分中 $\nu(jte)$ 可以替换为 $U_e(jt)$。第 1 节证明，替换后的 Taylor 多项式加权除以 $t$ 恰好为 $\iota_1e$。将第 2 节逐节点的无限余项相加，得到
$$
\|D_{k,t}(e)-\iota_1e\|
\le \widetilde C_k(\rho)t^{2k},\qquad
\widetilde C_k(\rho)=\frac43 e^{\rho^2}\rho^{-(2k+1)}M_k,\qquad
0<t\le \frac{\min(R_0,\rho/2)}{k}.
$$
可复算的有理常数采用 $\rho=1$ 和 $\exp(1)<3$。如果需要减小 Cauchy 常数，可固定 $\rho=\sqrt{(2k+1)/2}$，它使 $e^{\rho^2}\rho^{-(2k+1)}$ 最小，允许的物理节点仍满足 $kt\le R_0$。这是同一组固定权重。每个非零真实物理行是 $g=\|g\|\,\iota_1e$，近似误差乘以 $\|g\|$。零行直接取零。$t=0$ 处的差分可连续延拓成 $\iota_1e$。

## 证书与接续

从包根执行下面的命令，核对 [权重和余项常数证书](../checks/C2_weights_and_remainders.json)。[检查器](../checks/check_C2_weights_and_remainders.py) 用分数独立计算插值乘积与阶乘式，核对 $k=2,\ldots,8$ 的全部次数至 $2k$、首个高阶奇矩及常数。以上三节给出所有有限 $k$ 和整个 Fock 尾项的解析证明。

    python -B outputs/checks/check_C2_weights_and_remainders.py --check

C2.2 接口为 $\|D_{k,t}(e)-\iota_1e\|\le C_k t^{2k}$ 及 $\sum_j |c_{k,j}|=L_k$，一步可把节点的低谱界传给目标行。全 $\lambda$ 的步长分区及负矩在 C2.2 单独证明，C2.3 的端点仍按注册项分别验收。
