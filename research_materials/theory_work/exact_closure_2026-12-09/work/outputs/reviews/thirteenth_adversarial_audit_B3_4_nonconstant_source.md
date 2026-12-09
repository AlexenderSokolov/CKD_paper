# B3.4 非恒定 source 深度边界对抗审查

**子稿 PASS。冻结原题仍为 NEEDS_REVISION，保持 PARTIAL。** 本次通过的范围是非恒定有限频轨道在任意固定实际正定 $G$ 下的近终止充分界、含真实常值标签坐标且 $R<\log 2$ 时的正次线性路径发散，以及该子域在实际守恒时固定斜率整数路径的唯一临界边界。临界等号的双边 $T^{-1/2}$ 估计针对瞬态，实际物理残差在该等号处趋于零。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。新稿作者 Director chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，现行账本的既有父题作者为 chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5。项目工作树 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c。冻结包清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d。注册合同 B3.4 SHA-256 为 e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B3_source_nonconstant_depth_threshold.md](../theory/B3_source_nonconstant_depth_threshold.md) | e67385a786359d778e08286f166dfa078181e836a803ea039bc2718c2f61a5a5 |
| [outputs/theory/B3.md](../theory/B3.md) | a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac |
| [outputs/theory/B_SOURCE_MATCHEDROW.md](../theory/B_SOURCE_MATCHEDROW.md) | 0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b |
| [outputs/checks/B3_source_necessity.md](../checks/B3_source_necessity.md) | 76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e |
| [outputs/reviews/second_adversarial_audit_B3.json](../reviews/second_adversarial_audit_B3.json) | 638dd6ad2721b598a98449c3a2c3e6441bc203d401c5fe7d0a9159cc4b2476c0 |
| [plan/04_QUESTION_REGISTER.json](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [tasks/B_DEPTH_ALL_REMAINING.md](../../tasks/B_DEPTH_ALL_REMAINING.md) | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |

## 真实末槽与任意实际度量

零初值 source 迭代由严格历史标签头 $(Q-I)y$ 和含对角的预测头 $Qv$ 给出。$v_1^*=0$，因此末槽瞬态 $(-1)^L(H_0^L v^*)_T$ 的所有非零路径终点在 $\{2,\ldots,T-1\}$ 中，$L=0$ 时为空路径。恰有 $\binom{T-2}{L}$ 条候选路径，$L\ge T-1$ 时瞬态消失。逐标签投影使用实际 $K_{tt}$，损失恰为 $\|r_t^*\|^2/K_{tt}$，故固定有界轨道有 $r_T^*\to0$。有限前缀终止直接给同前缀固定点，实际物理精度还取决于这项固定点残差。

对每条边，$\log Q_{ij}=(a_i-a_j-\|z_i-z_j\|_G^2)/2$，中间的 $a_i$ 确实抵消。令 $n=T-2$、$s=n-L$。大于 1 的跳步各占一个不同漏槽，所以至少 $(n-2s)_+$ 条边相邻。有限频活动块的参考范数下，一步差平方的非负项中至少有一项严格正。范数等价给出固定实际 $G$ 下的 $d_*>0$，频率共振不改变这个论证。代入 $\binom ns\le e^{nH(s/n)}$ 即得 (1)。整数条件 $L\ge\lceil(1-\eta)n\rceil$ 保证 $s\le\eta n$。在有限频轨道上，式 (1) 的指数界适用于与固定点的差，实际残差的收敛还用上 $r_T^*\to0$。

独立有理小例采用固定 $x_t=(b,a\cos((t-1)\pi/2))$、$a=b=1/4$，$A_1=0$、$A_2=\operatorname{diag}(1,-1)$，按 $(x_t,x_{t-1})$ 排序取 $G=\operatorname{diag}(1,2,1,1)$。四相位精确计算得 $R=1/4<\log 2$、$d_*^2=3/16$、$\log Q_{21}=-1/8$、$\log Q_{32}=-1/16$。相同滞后产生不同权重，式 (4) 仍精确成立。这个例子也有实际非零常值标签坐标，适用式 (5)–(6)。幅值与 $G$ 在全 $T,L$ 过程中固定。

## 同标签能量比较与正次线性路径

实际某坐标始终为 $b>0$ 时，$b e_0$ 给该坐标的同标签插值。固定点在线算法及其零初值因此逐步相同，比较采用另一条表示同一标签的读出。首步后的比较能量是 $b^2(1-e^{-a_1})$，因为 $\langle e_0,\phi_1\rangle=1$。随后能量非增，再乘 $\|\phi_t\|=e^{a_t/2}$，得到 $|r_{t,\mathrm{dc}}^*|\le b\sqrt{e^R-1}$。$R<\log 2$ 给严格正的 $b_-$，所有实际路径在该坐标同号。端点能量差至多损失 $R/2$，每边距离平方贡献至多损失 $2R$，得到 (6)。当 $1\le L=o(T)$，下界至少为 $b_-e^{-R/2}[(T-2)e^{-2R}/L]^L\to\infty$。有界的 $r_T^*$ 无法抵消这个发散。$L=0$ 的实际该坐标残差是 $b$。作者实例先确定固定 $G$ 和固定正幅值，之后量词遍历 $T,L$。

## 守恒分支的固定斜率与等号

实际守恒使 $q_g=e^{-\|z_t-z_{t-g}\|_G^2/2}$ 只依赖滞后，$q_g$ 有正下界，非恒定使命题使用的 $q_1<1$。路径和对真实瞬态的下界来自同一实际直流坐标，上界来自有界的固定点预测。倾斜分布的均值对 $\log s$ 的导数是严格正方差，支撑含 1 和 2，具有整数跨度 1。$\Lambda$ 两端分别趋于 $0$ 与 $\log q_1<0$，且在足够小的正 $c$ 时由熵下界严格为正。$s_c$ 随 $c$ 下降，故 $\Lambda'(c)=\log F(s_c)$ 严格下降，得到唯一内根与两侧符号。

令 $L=\max(1,\lfloor cT\rfloor)$。固定 $0<c<1$ 时，最终 $L=\lfloor cT\rfloor$，$n-L/c=\{cT\}/c-2$ 有界。逐项指数倾斜把路径和化为式 (7)，$d=0$ 的中心格点概率有 $L^{-1/2}$ 下界。全格点概率上界乘 $\sum_{d\ge0}s_c^d$ 给同阶上界。有限指数矩给小角傅里叶支配，整数跨度 1 使补弧指数衰减。取整只乘有界正因子，故 \(c=c_*\) 时瞬态为 $\Theta(T^{-1/2})$。这足以加回 $r_T^*\to0$ 得到物理收敛，双方的双边速率界未作相加。$c\ge1$ 由因果终止处理。

纯常值轨道全部 $q_g=1$，$F(s)=s/(1-s)$ 给 $\Lambda(c)=H(c)>0$ 对 $0<c<1$ 成立。精确路径和为 $\binom{T-2}{L}$。当 $T\ge2$、非零常值标签及容差 $\varepsilon<|b|$ 时，$T-1$ 是首个充分层数。此端点与非恒定轨道的内根论证相容。

**父题首个开放接口。** 对无真实常值标签坐标的非恒定轨道，式 (5) 的同号下界无从使用，尚需证明实际带符号路径和及其与 $r_T^*$ 的相消界。一般非守恒实际 $G$ 的线性临界分类也不能由滞后卷积给出。matched row 的必要边界须由其自身传播和真实末槽误差独立证明。

