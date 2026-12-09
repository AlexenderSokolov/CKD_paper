# B3.3｜真实非保角交叉的总次数耦合

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。本文分析同时有保角和反保角交叉的固定真实系统。给出原核的全电荷带精确式、实际奇电荷簇的归一化退化，以及高频 resolvent 的首个未证估计。另证一般实际 $G$ 上全部联合路径的物理前缀均方恢复，保留末槽全称为独立未决问题。

| 冻结入口或依赖 | 实读版本 |
| --- | --- |
| 工作树 HEAD | `da55a1387b638aecd6501b41c5520513ee90014c` |
| [冻结清单](../../PACKAGE_MANIFEST.json) | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [冻结注册表](../../plan/04_QUESTION_REGISTER.json) | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| B3.3-universal，[冻结模板](../../templates/CLOSURE_LEDGER.json) | `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1` |
| B3.3-paths，同一模板 | `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` |
| [B3 主入口](B3.md) | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| [已送审保角跨块稿](B3_general_metric_cross_block.md) | `60df4a5eedbe4f8eb36b5b0c058c573679d41484832292f23ba8017ca80d3740` |
| [高频稿](B3_general_metric_resolvent_high_frequency.md) | `b073434c30a6fa31bc51d573bfb19a17f68f1914e5164054ead409774fd088c3` |
| [一般度量强迫](B3_matchedrow_general_metric_forcing.md) | `9c500ed74c3003530221df244bd90d98528c7541b91af312d45d18e686750f3f` |
| [非周期稿](B3_matchedrow_aperiodic.md) | `8d089930a7aee836d114ac5f713009b11334c52c573ec8eece980e220c1c1861` |

## 1. 真实非保角核与全次数带

用两条固定旋转生成真实 $d=2$ 系统。取 $x_{j,t}=\cos((t-1)\omega_j)$，$A_1=\operatorname{diag}(2\cos\omega_1,2\cos\omega_2)$，$A_2=-I$，初态由此序列给出。例如取 $\omega_1/(2\pi)=\sqrt2-1$、$\omega_2/(2\pi)=\sqrt3-1$。在两平面坐标 $(\cos\theta_1,\sin\theta_1,\cos\theta_2,\sin\theta_2)$ 取实际度量
$$
G_*=\begin{pmatrix}
aI_2 & \operatorname{diag}(c+d,c-d)\\
\operatorname{diag}(c+d,c-d) & a I_2
\end{pmatrix},\qquad c>0,\ d>0,\ c+d<a.
$$
例如 $a=1,c=0.35,d=0.19$。把 $G_*$ 由相邻状态和两平面坐标的实际线性变换拉回，得到那个固定的 $G\succ0$。两个平面各自等距，交叉块同时有保角和反保角部分。物理标签是 $(\cos(\theta_1+\omega_1),\cos(\theta_2+\omega_2))$。后续不更换系统、核或标签。

实际原核写成 $K=K_{\rm c}K_{\rm a}$，其中
$$
\begin{aligned}
K_{\rm c}
&=\exp\big[a(\cos(\theta_1-\varphi_1)+\cos(\theta_2-\varphi_2))
   +c(\cos(\theta_1-\varphi_2)+\cos(\theta_2-\varphi_1))\big],\\
K_{\rm a}
&=\exp\big[d(\cos(\theta_1+\varphi_2)+\cos(\theta_2+\varphi_1))\big].
\end{aligned}
$$
$K_{\rm c}$ 是度量 $d=0$ 的核，保持总次数 $q=h_1+h_2$。$K_{\rm a}$ 的指数只有共转总次数 $\pm2$，完整指数展开则是
$$
K_{\rm a}=\sum_{u,v\in\mathbb Z} I_u(d)I_v(d)
  e^{i(u\theta_1+v\theta_2)} e^{i(v\varphi_1+u\varphi_2)}.
$$
所以，若 $P_q$ 是总次数 $q$ 的正交投影，$M_h$ 表示乘角色 $\chi_h$，则
$$
P_{q+2r}K P_q
=\sum_{u+v=r} I_u(d)I_v(d)
 P_{q+2r}M_{(u,v)} K_{\rm c}M_{(v,u)}P_q ,
\quad
\|P_{q+2r}K P_q\|\le\|K_{\rm c}\| I_r(2d).
\tag{1}
$$
这里的核也表示 Haar 积分算子。异奇偶块为零，但同一奇偶类没有有限带宽。式 (1) 是原核的阶乘级带界。按物理 detailed balance 共轭，理想 matched-row 算子是 $\widehat{\mathcal A}=VKV$，$V=\xi/\sqrt{d_G}$，其中 $\xi=K(\theta,\theta)^{-1/2}$，$d_G(\theta)=\int K(\theta,\varphi)\xi_\varphi^2dm(\varphi)$。这两个乘子在共同转半周时不变，并有固定条带解析性，故奇偶仍保持，但归一化只直接给出指数级跨块控制。

令 $W_\eta$ 在总次数 $q$ 上乘 $e^{\eta q}$。由 (1) 和乘子条带界，$\|\widehat{\mathcal A}_\eta-\widehat{\mathcal A}\|\le C|\eta|$，其中 $\widehat{\mathcal A}_\eta=W_\eta\widehat{\mathcal A} W_\eta^{-1}$ 先在有限角色试向量上定义再延拓。$\widehat{\mathcal A}$ 自伴且谱在 $[0,1]$。当 $\operatorname{Re}p\ge-1/2$，$\|(I+p\widehat{\mathcal A})^{-1}\|\le2$。由 Neumann 扰动，对 $|\eta|\le c_1/(1+|p|)$ 有 $\|(I+p\widehat{\mathcal A}_\eta)^{-1}\|\le4$。可用先截角角色、再由算子范数收敛确认其为同一加权逆。因此有
$$
\|P_j (I+p\widehat{\mathcal A})^{-1}P_k\|
\le4\exp\left[-c_1|j-k|/(1+|p|)\right].
\tag{2}
$$
这个长度随 $|p|$ 增长的估计无法提供高层频率积分；所需的是在小谱上控制**相对**非对角作用或真实初值谱尾。把 (1) 的阶乘尾直接传给逆会遗漏这一步。

## 2. 可达的高奇次数簇退化

取无静态分量，首个物理角色为 $k=(1,0)$。当 $n$ 为偶数，$K_{(n+1,n),k}>0$。证明是在原核 Laurent 展开选 $x_1s_1$ 一次、$x_1s_2$ 与 $x_1s_2^{-1}$ 各 $n/2$ 次、$x_2s_1$ 与 $x_2s_1^{-1}$ 各 $n/2$ 次，记 $x_i=e^{i\theta_i},s_i=e^{-i\varphi_i}$。查询幂为 $(n+1,n)$，来源幂为 $(1,0)$，所有系数正。这个耦合事实用于原核。它不等于归一化和实际标签各项合成后的高频残差下界。

令 $h_n=(n+1,n)$、$k_n=(n,n+1)$。对同一固定非保角度量，
$$
\frac{K_{h_n k_n}}{\sqrt{K_{h_n h_n}K_{k_n k_n}}}\longrightarrow1 .
\tag{3}
$$
可用带正系数 Laurent 展开的 Poisson 倾斜严格证明。把四个变量的模同时置为 $R=\sqrt{2n/(a+c)}$。指数中每个单项的系数乘该模次幂作为独立 Poisson 强度。若 $X$ 为所有单项角色向量按这些计数相加，则
$$
K_{h k}=\exp(\textstyle\sum \text{强度})\,
  R^{-(h_1+h_2+k_1+k_2)}\,\Pr(X=(h,k)).
$$
四个正向保角单项 $x_i s_j$ 的强度分别为 $na/(a+c)$ 或 $nc/(a+c)$。贡献的随机向量 $X_+$ 是两个查询边际与两个来源边际，四者具有一条总和关系。前三个独立坐标（查询 1、查询 2、来源 1）的均值为 $(n,n,n)$。其步向量整数张成 $\mathbb Z^3$，因为 $(1,0,0),(0,1,0),(1,0,1)$ 已给整数基。其有限个 Poisson 变量对特征函数在零处的二阶协方差正定。在 Fourier 反演中对零处用 $n^{-1/2}$ 缩放和高斯支配，零处邻域之外由整数张成得到指数小界。因此每个固定的可达偏移的概率为 $(\gamma+o(1))n^{-3/2}$，$\gamma>0$ 与偏移无关。对所有点的概率有统一的 $O(n^{-3/2})$ 上界，也可通过固定第四个 Poisson 计数后取其余三个最大原子概率得到。

其余单项贡献独立的 $Y$。保角逆向项的强度为 $O(n^{-1})$，反保角项的强度与 $n$ 无关。对 $h_n,k_n$ 的任一组合作为终点，只需 $Y$ 的查询/来源总和差为零，且通过 $X_+$ 的概率得到同一首项。后者的概率严格正，因为四个反保角计数都为零的事件有固定正概率。用上面的统一局部上界和 $Y$ 的紧尾，三个终点概率均渐近同一正数乘 $n^{-3/2}$。倾斜系数中三个终点的总次数也一致，故得到 (3)。

于是，即使改用实际 Fourier 对角质量，两个同奇电荷可达角色的归一化主块也趋于秩一。这个结论比只在保角模型的不可达高总次数块上检验更贴近真实问题。它证明逐角色对角归一化后的统一正下界失效，尚未排除先对白化簇的内部方向作有效分解。


### 局部角簇的尺度和二点对比

同一 Poisson 反演还给出主簇宽度。令
$
h_n(x)=(n+1+\lfloor x\sqrt n\rfloor,n-\lfloor x\sqrt n\rfloor)
$
（保持总次数 $2n+1$），并令 $\rho=(a-c)/(a+c)\in(0,1)$。对任意固定有界的 $x,y$，有
$
\frac{K_{h_n(x),h_n(y)}}{\sqrt{K_{h_n(x),h_n(x)}K_{h_n(y),h_n(y)}}}
 \longrightarrow
 \exp\!\left[-\frac{\rho}{1-\rho^2}(x-y)^2\right].
\tag{3a}
$
计算使用三个边际坐标的线性组合 $N=R_1+R_2$、$U=R_1-R_2$、$V=C_1-C_2$。正向保角 Poisson 块的协方差除以 $n$ 后为
$
2\begin{pmatrix}1&0&0\\0&1&\rho\\0&\rho&1\end{pmatrix}.
$
局部 Fourier 反演在有界的 $x,y$ 上一致，因为相应平移的振荡因子模恒为 1，高斯支配与相位无关。$N-2n=1$，$U/\sqrt n\to2x$、$V/\sqrt n\to2y$。原核的二阶 Gaussian 因子为 $\exp[-(x^2-2\rho xy+y^2)/(1-\rho^2)]$。除以两个对角因子的几何均数，得到 (3a)。加在正向块上的有限异常计数只贡献同一个允许总次数的概率常数。

还能给相邻角色的第一阶对比。对 $\rho_n$ 记 (3) 左端，则
$
n(1-\rho_n)\longrightarrow \frac{\rho}{1-\rho^2}.
\tag{3b}
$
两个对角系数由交换两个平面对称而相等。在 $(R_1,R_2,C_1)$ 三坐标中，两个对角偏移为 $(1,0,1),(0,1,0)$，两个交叉偏移为 $(1,0,0),(0,1,1)$。中心相同。利用交换与转置对称，将 Fourier 反演中的两对分别平均。两个余弦的差在零点消掉常数项和一次项，乘 $n$ 再缩放只剩两个二次型之差。其大小以固定多项式乘同一个高斯界支配。Gaussian 积分的比值为 $-\tfrac12$ 乘两个中心偏移的逆协方差二次型差。在 $(N,U,V)$ 坐标，这两个偏移分别是 $(0,1,1)$ 和 $(0,1,-1)$，由上面的协方差得系数 $\rho/(1-\rho^2)$。异常 Poisson 的允许总次数常数在除法时仍相消。

由 (3a)–(3b)，真实 Gram 中的近共线角簇在相邻角色上有 $1/n$ 阶的二点分辨代价，在横向 $\sqrt n$ 尺度上可见 Gaussian 形状。有限二点可用和、差方向分别归一化，下一步要控制的是增长宽度簇的逆和物理初值投影。二点对比不能给整簇逆下界。

## 3. 阶乘比较和带状性本身不给高频源尾

以下辅助矩阵用于区分需要补上的论证。它具有严格的 $q\mapsto q\pm2$ 带和阶乘 Loewner 夹逼，低角色的目标为有限支撑；其半阶源向量却没有任何正阶对数谱矩。它是算子反例，未被用作 CKD 系统或物理失败见证。

在 $n\ge1$ 的 $\ell^2$ 上，取 $z_n=1/(\sqrt n\log(n+1))$、$b_n=1/\log(n+1)$，并令
$$
J_n=\sum_{k>n}z_k^2 b_k,\qquad c_n=J_n/(b_n-b_{n+1}).
$$
积分比较给 $J_n\asymp(\log(n+1))^{-2}$、$c_n\asymp n$。先在有限支撑上定义正形式
$$
\mathfrak t(x)=\sum_n |x_n|^2+
 \sum_n c_n\left|\frac{x_{n+1}}{z_{n+1}}-\frac{x_n}{z_n}\right|^2
$$
并取闭包，相关自伴算子为 $T\ge I$。$u_n=z_n b_n$ 属于闭形式域。可乘在 $[N,2N]$ 线性降至零的截断，截断额外能量 $O((\log N)^{-2})$，其余为收敛尾。逐项求和（有限支撑测试）给 $Tu=g=(\sum_n z_n^2 b_n)e_1/z_1$，因为第 $n>1$ 槽有 $J_{n-1}-J_n=z_n^2b_n$。连续延拓到形式域使以上为真实算子方程。

令 $D_{nn}=1/n!$，$B=T^{1/2}D^{1/2}$，$\mathsf K=B^*B$。估计形式上界时，各相邻项的平方至多两端平方的两倍，故 $T$ 由对角 $C n^2\log^2(n+1)$ 支配。因此 $B$ 有界，$\mathsf K$ 为紧的正三对角矩阵，且
$$
D\preceq \mathsf K\preceq C\operatorname{diag}(4^n/n!).
$$
它对应奇电荷 $2n-1$，可以用 $(-1)^n$ 的对角共轭把非对角符号改为正。$B$ 无核且稠密值域：$T^{1/2}$ 作用于有限支撑的像在 $\ell^2$ 稠密，因为有限支撑是形式核且 $T\ge I$。该像包含在 $B$ 的值域中。因此 $B=U\mathsf K^{1/2}$ 的极分解中 $U$ 酉。对有限支撑物理类比目标 $f=D^{1/2}g$，其半阶源为
$$
\mathsf K^{-1/2}f=U^*T^{-1/2}g.
$$
令 $z_{\ge N}$ 为 $z$ 的尾部截断，$v_N=T^{-1/2}z_{\ge N}/\|z_{\ge N}\|$。则 $\|v_N\|\le1$，且 $\|B^*v_N\|\le\sqrt{D_{NN}}$，而
$$
\langle T^{-1/2}g,v_N\rangle
=\frac{\sum_{n\ge N}z_n^2 b_n}{\|z_{\ge N}\|}
\asymp (\log N)^{-3/2}.
$$
令 $\epsilon_N=\sqrt{D_{NN}}$。对谱算子 $BB^*$，$v_N$ 在 $(\epsilon_N,\infty)$ 上的投影范数至多 $D_{NN}^{1/4}$。把上式的内积按低谱和高谱拆分，后者小于常数乘 $D_{NN}^{1/4}$。极分解遂给
$$
\left\|E_{\mathsf K}([0,\epsilon_N])\mathsf K^{-1/2}f\right\|
 \gtrsim(\log N)^{-3/2}.
\tag{4}
$$
因为 $\log(1/\epsilon_N)\asymp N\log N$，任何正阶对数平方矩在该半阶源上都发散。等价地，在把 $\mathsf K$ 按常数缩成收缩后，对任意 $k>0$，
$$
\int_1^\infty(\log v)^k
 \|(I+(-1/2+iv)\mathsf K)^{-1} f\|^2\,dv=\infty.
$$
对每个小特征值 $\lambda$，谱积分内在 $v\in[1/\lambda,2/\lambda]$ 给出常数乘 $(\log(1/\lambda))^k$ 的低谱贡献，由 (4) 即发散。故更强的真带状假设和更平滑的低角色目标，仍不能代替实际核的加权簇控制。

## 4. 非周期一般度量的物理前缀均方恢复

沿用[非周期稿](B3_matchedrow_aperiodic.md)式 (3) 的全前缀幂界，取固定 $0<\delta<1$、$w_t=Z_t t^{-1-\delta}\asymp t^{-\delta}$。以 $\widetilde r_t^{(L)}$ 记单位特征归一化的真实残差。对任意固定紧致有限频系统、任意实际 $G$ 和任意 $T,L\to\infty$，有
$$
\frac{\sum_{t\le T}w_t\|\widetilde r_t^{(L)}\|^2}{\sum_{t\le T}w_t}\longrightarrow0 .
\tag{5}
$$
证明用任意固定 $J$。当 $L\ge J$，式 (1) 的相关固定点分解给
$$
\|\widetilde r^{(L)}_{1:T}\|_w
 \le C\big(\|\widetilde r^*_{1:T}\|_w
             +\|(\widetilde M^J\widetilde y)_{1:T}\|_w\big).
$$
第一项有界，因为真实源残差平方可和。对固定 $J$，前稿的有限层结论给 $\widetilde M^J\widetilde y - J_{\rm ev} h_J\in c_0$，其中 $J_{\rm ev}$ 是沿轨采样，$h_J$ 是归一化物理理想层。直接由固定层递推与 $O(1/t)$ 的核行上界也可证明此 $c_0$ 性质。将上式除以 $(\sum_{t\le T}w_t)^{1/2}$，先送 $T\to\infty$，上极限至多 $C\sup_\theta\|h_J(\theta)\|$。再送 $J\to\infty$，由真实理想层一致收敛给 (5)。

实际 $\kappa_t$ 有界，且固定比例尾区间 $[\eta T,T]$ 的每槽权重与 $T^{-\delta}$ 同阶。由 (5)，任意固定 $0<\eta<1$ 和容差下，该区间中的坏槽比例趋零。有效小除数域还可用一般度量稿式 (7)，取 $J(T)=\lfloor e^{b\log T/\log\log T}\rfloor$ 的充分小固定 $b$，在 $t\ge\sqrt T$ 上同时控制其同层误差与理想层。在 $t<\sqrt T$ 用幂界和前缀质量比例。因此在 $L\ge J(T)$ 时，(5) 的平方根有 $O(e^{-c\log T/\log\log T})$ 上界。该结果适用于本文真实非保角模型及任意实际 $G$。它允许极稀疏的坏槽，仍需末槽估计。

## 5. 固定强 Liouville 检查的可行条件

保留 §1 的同一非保角度量模式，以固定相位定义真实状态和真实标签。可选 $\alpha_1=1/9+\sum b_j^{-1}$、$\alpha_2=1/5+\sum p_j b_j^{-1}$，其中 $b_j$ 为递增的 10 的幂与 9 的乘积，$b_j\mid b_{j+1}$，$p_j$ 在 1、2 间交替，$b_{j+1}$ 可任意加速。任一非零整系数线性组合的首个非零尾项在无穷多个截断处支配其余尾项，故由有理分母下界知 $1,\alpha_1,\alpha_2$ 线性无关。每个截断同时逼近两频率。

在一个固定非退化的紧频率邻域内，用相位坐标上的固定 $G_*$ 拉回实际 $G(\alpha)$，同时依真实方程重算 $y(\alpha)$。对两个候选频率向量 $\alpha,\alpha'$，逐槽的状态与标签变化为 $O(T\|\alpha-\alpha'\|)$，核的行归一化变化在 $\ell^\infty$ 矩阵范数同阶，因每项的 log 核比有该界且两行均归一。$M=I-A$ 有 $\ell^\infty$ 范数至多 2，比较两个真实 Duhamel 递推可得
$$
\|r_T^{(L)}(\alpha)-r_T^{(L)}(\alpha')\|
 \le C(L+1)2^L T\|\alpha-\alpha'\|.
\tag{6}
$$
因此若在实际嵌套有理截断上可找到 $T_j,L_j\to\infty$ 且同一 $\varepsilon>0$ 满足 $|r_{T_j}^{(L_j)}(\alpha^{(j)})|\ge2\varepsilon$，只需让后续频率尾小于 $\varepsilon/[C(L_j+1)2^{L_j}T_j]$，就能把违例保留给同一个固定 Liouville 系统及其固定实际 $G$。式 (6) 保留真实完整合成残差。目前缺这样的有理截断下界，单有极小除数或原核簇退化不满足前提。

## 6. 状态与核验

非保角域中有了 (1)–(3) 的实际跨块结构和 (5) 的物理均方联合结果。父题的首个待证仍是**在物理真实余差上控制高谱**：对实际归一化 $d_Gy$ 初值证明足以压过共轭势损失的低谱尾，或直接证明完整 Duhamel 的带符号高频积分趋零。断言相对加权逆时，须同时处理 (3) 的簇，而 (4) 说明原核阶乘夹逼和原指数的带状性不足以推出所需结论。B3.3 的已证子域保留，source 的独立 $T-1$ 边界和常值反例沿用[主入口](B3.md)与[残差稳定稿](B3_matchedrow_residual_stability.md)。本文没有匹配行末槽的无界物理违例。

共享包根运行 `python -B scripts/verify_package.py`，核验 268 项通过。以下检查在同一固定非保角核上，用独立四维 FFT 核对实际电荷转移，并复算奇次高角色重叠及相邻角色第一阶对比。在 $n=20,100,400$ 时重叠约为 $0.969444,0.993763,0.998435$。复算仅校核有限系数，渐近与均方结论由解析证明给出。本稿待独立复核。

```powershell
@'
import numpy as np
from scipy.special import gammaln, logsumexp
def logB(n,x):
    n=np.abs(np.asarray(n))
    return n*np.log(x/2)-gammaln(n+1)+logsumexp(
        np.stack([j*np.log(x*x/4)-gammaln(j+1)+gammaln(n+1)-gammaln(n+j+1)
                  for j in range(24)]),axis=0)
a,c,d=1.,.35,.19
def conform(q,j,k):
    r=np.arange(-20,max(q,0)+21)
    return logsumexp(logB(j-r,a)+logB(q-k-r,a)+logB(r,c)+logB(k-j+r,c))
def equal_charge(n,i,j):
    u=np.arange(-18,19)
    return logsumexp([2*logB(r,d)+conform(2*n+1,n+i-r,n+j-r) for r in u])
overlap=[]
for n in (20,100,400):
    overlap.append(np.exp(equal_charge(n,0,1)-.5*(equal_charge(n,0,0)+equal_charge(n,1,1))))
assert 0.94<overlap[0]<overlap[1]<overlap[2]<1
assert overlap[-1]>.997
print("PASS: nonconformal odd-charge overlaps",*(format(x,'.9f') for x in overlap))

# Independently recover finite charge mixing on four angular axes via FFT.
N=18
t=2*np.pi*np.arange(N)/N
x,y,s,r=np.ix_(t,t,t,t)
K=np.exp(a*(np.cos(x-s)+np.cos(y-r))
    +c*(np.cos(x-r)+np.cos(y-s))+d*(np.cos(x+r)+np.cos(y+s)))
fourier=np.fft.fftn(K)/(N**4)
# Low physical charge 1 -> charge 3, and parity forbids 1 -> 2.
assert fourier[3,0,-1,0].real>1e-4
assert abs(fourier[2,0,-1,0])<1e-14
u=np.arange(-14,15)
v=1-u
source_sum=[logB(u0,d)+logB(v0,d)+conform(2,3-u0,1+v0) for u0,v0 in zip(u,v)]
assert abs(fourier[3,0,-1,0]-np.exp(logsumexp(source_sum)))<2e-10
print("PASS: exact charge-shift formula against independent 4D quadrature")

# Compare the fixed-neighbor contrast to its local Poisson coefficient.
rho=(a-c)/(a+c)
n=400
est=n*(1-overlap[-1])
assert abs(est-rho/(1-rho*rho))<.005
print("PASS: first-order fixed-neighbor contrast; estimated",format(est,".8f"))
'@ | python -B -
```
