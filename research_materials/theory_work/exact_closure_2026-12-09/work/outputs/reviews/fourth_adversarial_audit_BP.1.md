# BP.1 对抗审查：圆轨道通过，任意实际度量的范围待补

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。已验证冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、问题注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，268 个冻结文件通过。

| 原问题 | 冻结合同 SHA-256 |
| --- | --- |
| BP.1 | 5328a50615fa6d61da95a3025c29edb3b0c5f4db544d6b4f7dc052525f713847 |

作者为 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。审稿人未参与推导。

**固定实际守恒圆轨道的范数算法及两个参数见证 PASS。完整合同 NEEDS_REVISION。** 冻结 B 卡 §5.3 明定 B2、BP、B3 的真实守恒动力学父域允许任意固定实际 $G\succ0$。BP.1 原子题限固定单频，现稿额外用了实际白化圆的 Toeplitz 行。首个越域公式为 $A_{ts}=c_{t-s}/D_t$ 和其后的公共 $I_0(x)$ 行平均。实际 $G$ 非守恒时，来源列自核及查询相位都会影响 $A_{ts}$。在 B2.1 的固定真实四相位例，$G=\operatorname{diag}(2,1)$，用源到下一查询的实际 $q_G$，相邻指数轮流为 $-2,-1$。同一滞后无法用一个 $c_1$ 表示。[冻结 B 卡 §5.3、§6.1](../../tasks/B_DEPTH_ALL_REMAINING.md) · [B2 物理例](../theory/B2.md)

圆轨道部分的监测结果成立。有限 Fourier 每段普通和由几何和控制，Abel 的权差望远镜给 $B_J$；其余全部频率用阶乘尾 $\tau_J$。分母 $D_t\ge te^{-x}$ 及 $S_t/\sqrt t\le2$ 给 $\left|R_t-3\right|\le(2+3e^x B_J+2e^{2x})/\sqrt t+4e^x\tau_J$。先选尾再选 $T$，上下端 $\max(3,L)$ 与 $\max(3+\epsilon,U)$ 的间宽至多 $\epsilon$。有理周期的中心化段和同样可认证。该算法按有效输入使用已知有理周期或无理性的声明。

小能量黄金比族的 $3e^xB\le9/16<1$ 给 $R_t<3$ 且 $R_t\to3$，所以 $K_*=3$。近 $1/35$ 的另一个固定无理角不依赖 $t$。独立有理复算相位漂移严格小于 $1/2000$，$2000(8/35^2-1/2000)>12$。保留末行首个非对角项得到 $R_{36}\ge1793741/514125>3$，反驳全族 $K_*=3$。共轭整数范数同样给该角的全 $j$ 小除数。两例的物理实现均由真实旋转和相邻拼接给出。$K_*$ 只是一步诱导范数的上确界，BP.2 与 B3 的真实强迫或物理必要界不由此获得。

最小补证可直接接 B2.3。对固定查询 $\theta_t$，把 $q_G(\theta_t,\theta_s)-d(\theta_t)$ 的源相位 Fourier 和按 $P$ 分成非恒定保留角色及统一尾。令 $B_P$ 为保留项的有限几何和上界，$\tau_P$ 为源相位系数绝对尾。由 B2.3 条带界两者可认证，分别得到普通前缀差 $B_P+t\tau_P$ 及带权差 $B_P+S_t\tau_P$。再用实际分母 $D_t\ge tq_{\min}$ 和 $q_G(\theta_t,\theta_t)=1$，即可推
$$
|R_t-3|\le \frac{2+3B_P/q_{\min}+2/q_{\min}}{\sqrt t}+\frac{4\tau_P}{q_{\min}}.
$$
这是审稿中的接续式。待作者稿接入实际 $q_G$、说明有效频率输入并把同一个有限段外向算法接到此尾界，即可重绑完整域。当前证书的两个参数见证本身无需改动。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/B_PROPAGATION_CONSTANT.md](../theory/B_PROPAGATION_CONSTANT.md) | f3dfce36005690b64b17dd6524e0619a164dbd9191c6efd12e79634b6f8969db |
| [outputs/checks/BP_Kstar_witnesses.json](../checks/BP_Kstar_witnesses.json) | 3618eb9f3417e2d7270d0ad87126a962bd80d591ca77d8deb73faefd5f6e638f |
| [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
