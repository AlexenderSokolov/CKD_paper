# B3.3-universal 的真实残差传播与非周期子域

**局部 PASS，完整原题为 PARTIAL。** Source 的任意联合极限原命题由一个固定真实常值系统反驳。Matched row 的真实 $r^*$ 传播在整个冻结域对深度一致趋零。真实物理联合收敛通过的范围为每个固定有限周期系统（任意实际 $G$），以及每个实际 $G$ 在活动轨道上守恒的固定紧致有限频系统，含 Liouville、任意有限多频及共振。一般非守恒非周期 matched row 的 Duhamel 项仍开放。

原题 SHA-256 `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1`。作者 `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`，审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [B3_matchedrow_residual_stability.md](../theory/B3_matchedrow_residual_stability.md)，SHA-256 `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96`
- [B3_matchedrow_aperiodic.md](../theory/B3_matchedrow_aperiodic.md)，SHA-256 `8d089930a7aee836d114ac5f713009b11334c52c573ec8eece980e220c1c1861`
- [B3_matchedrow_joint.md](../theory/B3_matchedrow_joint.md)，SHA-256 `b3d8df9b168cb1acf08efd886c064847071b14e975c35bbdbe18125881c54443`
- [B_SOURCE_MATCHEDROW.md](../theory/B_SOURCE_MATCHEDROW.md)，SHA-256 `0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b`
- [B3_source_necessity.md](../checks/B3_source_necessity.md)，SHA-256 `76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e`
- [B_PROPAGATION_FORCING.md](../theory/B_PROPAGATION_FORCING.md)，SHA-256 `bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb`
- [B_PROPAGATION_LONG_DEPTH.md](../theory/B_PROPAGATION_LONG_DEPTH.md)，SHA-256 `6c6a70ba8d1a63c56878e34fa697fc27e945de853d686723250fdffecb6b115a`
- [PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md)，SHA-256 `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957`
- [SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md)，SHA-256 `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb`

冻结注册表指定的主入口 `outputs/theory/B3.md` 在本次核验时缺失，记录的是实际受审正文和附件。非周期稿证据表的 C-L2-RATE 摘要少了一位 `b`，实际 SHA-256 为 `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2`。这两项属于证据入口和转录结构。独立复核在冻结文件实际字节上完成。[单频依赖](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md)

## 真实因果方程及平均投影

两头的分母是原始 $Z_t=\sum_{s\le t}K_G(z_t,z_s)/\kappa_s$。由对角相似，归一化矩阵是单位特征因果 Gram $\widetilde Q$，分母仍用原来的 $Z_t$。标签头只读 $s<t$，从零预测出发得 $\widetilde r^{(L)}=\widetilde r^*+\widetilde M^L(\widetilde y-\widetilde r^*)$。$\widetilde Q\widetilde r^*=\widetilde y$ 恰是物理读出初始化的在线单位投影，故 $\sum_t|\widetilde r_t^*|^2\le\|W\|^2$。真实 $Z_t\ge1$，紧致性还给 $c_0 t\le Z_t\le c_1t$ 和归一化与物理槽之间的统一有界倍率。

在固定系统的轨道闭包上，有限角色几何和、连续函数一致逼近及查询角有限网给 $Z_t/t-d_t\to0$。同一论证对算子值 $P_t/d_t$ 先作有限向量值逼近，得固定窗口长度增长时对起点一致收敛。平均算子 $S=\int P_\theta/d(\theta)\,dm(\theta)$ 由加权 Schur 界满足 $0\preceq S\preceq I$。具体地，积分 Gram 核为 $k(\theta,\varphi)/\sqrt{d(\theta)d(\varphi)}$，其保持正函数 $\xi_\theta\sqrt{d(\theta)}$，其中 $\xi_\theta=\kappa_\theta^{-1/2}$。将该函数比值用于对称二次型即给范数至多 1，适用于非守恒 $G$。

## 直接 resolvent 和圆周积分

令 $h=w/(1-w)$，$p_t=h/(Z_t+h)$，$E_t(h)=(I-p_tP_t)E_{t-1}(h)$，$E_0=W$。下三角回代给 $g=(I+h\widetilde A)^{-1}D_Z^{-1}\widetilde y$ 的第 $t$ 项为 $\langle E_{t-1}(h),f_t\rangle/(Z_t+h)$。用 $(I+h\widetilde A)^{-1}\widetilde r^*=\widetilde r^*-h g$，再乘 $1+h$，将 $T$ 槽拆成原对角 resolvent 及 $(1+h)p_T\langle E_{T-1}^*-E_{T-1}(h),f_T\rangle$。固定前缀的全部对角特征值 $1-1/Z_t\in[0,1)$，因此闭单位圆可用于取系数，$w=1$ 的拆分用解析差式解释。

当 $w=e^{i\vartheta}$，$h=-1/2+iv$ 且 $v=\cot(\vartheta/2)/2$。精确 Jacobian 为 $|d\vartheta/dv|=(v^2+1/4)^{-1}$。$|h(1+h)|=v^2+1/4$ 抵消该因子，积分只剩分母 $\sqrt{(Z_T-1/2)^2+v^2}$ 与 Fourier 常数 $1/(2\pi)$。每层系数的模都控于同一积分。

- 低频区。$a_t=1-p_t=Z_t/(Z_t+h)$，沿 $f_t$ 的平方增量系数为 $\beta_t=(Z_t-|h|^2)/|Z_t+h|^2$。其正部为 $O(1/t)$；在 $t\le |h|^2/c_1$ 为零。到 $s=\lceil K(1+v^2)\rceil$ 的正增量谐和总和有统一常数。其后 $|p_t|=O(t^{-1/2})$，$\beta_t^+\le(1+\epsilon)/(td_t)$。对固定窗用窗前向量替代各步输入，范数平方的额外误差为 $O_n(a^{-3/2})$。由投影平均上界，选 $\epsilon$ 和 $K$ 后每窗平方因子至多 $1+3n/(2a)$。连乘开方得到 $\|E_t(h)\|\le C\|W\|\max(1,[t/(1+v^2)]^{3/4})$。对 $|v|\le K_0\sqrt T$，分母 $\gtrsim T$，$(1+v^2)^{-3/4}$ 可积，故低频积分 $O(T^{-1/4})$。
- 高频区。选 $K_0$ 使 $|h|^2\ge2 Z_t$ 对 $t\le T$ 成立。两轨迹收缩，差的范数至多 $2\|W\|$。差递推新增项为 $a_tP_t E^*_{t-1}$。沿 $f_t$ 配方所得能量上界为 $Z_t^2|\widetilde r_t^*|^2/(|h|^2-Z_t)$。对 $t<T$ 求和得差范数亦至多 $C U_T/|v|$，$U_T^2=\sum_{t<T}Z_t^2|\widetilde r_t^*|^2$。从 $K_0\sqrt T$ 到 $T$ 用 $v=T u$ 积分 $\min(2\|W\|,C\eta_T/u)$，$\eta_T=U_T/T$，得到 $O(\eta_T(1+\log_+(1/\eta_T)))$。从 $T$ 到无穷远，分母至少 $|v|$，积分为 $O(\eta_T)$。全积分绝对收敛。由真残差平方可和及 $(t/T)^2\le1$ 的支配，$\eta_T\to0$。

再计对角项 $\le|\widetilde r_T^*|$，即得任何实际 $G$ 的 $\sup_{L\ge0}|(\widetilde M^L\widetilde r^*)_T|\to0$。用 $Z_t\le c_1 t$ 可在任意 $n<T$ 把 $\eta_T$ 上界分成 $(n/T)\|\widetilde r^*\|_{\ell^2}$ 与真释能尾 $\mathcal E(n)$。两个作者有理程序分别通过 420 和 128 项。另用不同轴度量的真实四周期，在 $w=3/5+4i/5$、$h=-1/2+i$ 用复有理数直接核对 20 个归一化槽的 (2) 及 Jacobian 后的分母。无限层与无限积分的结论来自上述估计。

## 非周期 Duhamel 与守恒推广

加权平滑单位取 $w_t=Z_t t^{-1-\delta}$。局部尾块中，分部求和给实部下界 $D+(1+3\delta/4)E$，平均投影和块波动分部给范数平方上界 $(\delta/8)D+(1+\delta/4)E$。把余量吸收到收缩式，尾块幂有界且 $M_+^L A_+$ 的平方可和性及单调性给 $O((1+L)^{-1/2})$。头块谱半径小于 1，头尾卷积保留相同阶。用 $w_t\asymp t^{-\delta}$ 的行 Cauchy–Schwarz 与交换关系，得到 $\sup_L|(\widetilde M^L\widetilde A u)_T|\le C T^{-(1-\delta)/2}\|u_{1:T}\|_w$。

在守恒活动轨道上，实际 $Z_t$ 为核的单侧前缀和，$\widetilde Q$ 为因果 Toeplitz。对实际标签角色 $y_m(t)=\lambda_m^{t-1}$，$\mu_m=P_m/P_0$，$q_m=1-\mu_m$，直接重索引 $Z_t(\widetilde M-q_m I)y_m$ 得卷积系数 $\mu_m P_h-P_{m+h}$，零角色恰消去。因果逆与同一卷积交换，将预像写成实际源谱读出 $W_{m,t}$ 在移位原子上的加权和。各移位原子 $m+h$ 在 $h\ne0$ 时的目标值为零。故逆像通过 Cauchy–Schwarz 由源读出可见误差控制。闭包的正规角色合并保留核、源标签和所有原子质量。对每类用 Cauchy–Schwarz 得 $\sum_\gamma P_\gamma^2/P_{\gamma+m}\le\sum_h p_h^2/p_{h+\widehat m}$，后者由固定阶乘平移的多项式因子乘 Bessel 尾控制。活动负一分量给两个严格正的 Fourier 权，非活动分量直接略去。离散谱是奇异概率测度，有效指数序列给单角色读出强恢复，因此预像 $\zeta_m(t)\to0$。[Herr–Weber，Fourier Series for Singular Measures，定理 1](https://www.mdpi.com/2075-1680/6/2/7)

正的核使每个非平凡合并角色满足 $0<P_m<P_0$，零角色 $q_m=0$。在有限标签角色上用 $\sum_j q_m^j$ 与加权平滑，得完整 Duhamel 差在 $T\to\infty$ 时对所有 $L$ 一致趋零。由此和全域的 $r^*$ 传播得到固定守恒系统的 $Cq^L+\varepsilon_T$，其中 $\varepsilon_T\to0$ 且与 $L$ 无关。常数可依赖固定轨道，包括其频率、共振与实际度量。已审非周期稿的丢番图子域定量版仍成立，取 $s=1/8,\delta=1/16,n=\lfloor T^{1/3}\rfloor$ 时早段指数为 $-7/48$，晚段为 $-1/48$。固定 Liouville 构造的慢源尾与量纲相符，独立复核 $N_j^{3/2}|\lambda_{1+q_j}-\lambda_1|\to0$、$-\log(p_{1+q_j})=O(q_j\log q_j)=o(\log N_j)$。它刻画早晚分割所需的源幂率障碍。当前 resolvent 绕开此障碍。

## 原合同首个数学缺口

原 source 的严格下三角传播在固定常值 $x_t=b\ne0,G=I_2$ 上给 $r_T^{(T-2)}=(-1)^{T-2}b$，$T,L$ 同时无界。Matched row 在一般非周期非守恒实际 $G$ 下，因果单位 Gram 不具这里使用的 Toeplitz 卷积。当前首缺式为新版 (6) 的整段 Duhamel 和的真实末槽联合极限。固定点偏差、理想层点值和真实 $r^*$ 的全深度传播已各自控制。冻结父域的 matched row 全称仍待判定。
