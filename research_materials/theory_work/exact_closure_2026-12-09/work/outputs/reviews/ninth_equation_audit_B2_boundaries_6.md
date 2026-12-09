# B2.6 独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。本会话未参与受审命题推导。
- 判定：NEEDS_REVISION
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- B2.6 · `d76e3bfaadea711ba70436572cf285faedc8de5210e6ba70e2d203346b328b39`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/theory/B_METRIC_ORBIT.md` | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| `outputs/theory/B_CONSERVING_MULTIFREQUENCY.md` | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| `outputs/theory/B_RESONANT_HAAR_MERGE.md` | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| `outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md` | `f74e8b69e278affc53b7fb931b9deebb32c3da35ad8c7a187ef416fd61247496` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/results/B_exact_depth/B0_canonical_corrections.md` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |

## 原题范围与判定

B2.6 及任务卡 §5.6、§8 要求可执行的充分整数、各常数依赖和原紧致有限频／任意实际正定度量的完整适用域。所列取整与误差预算在精确关系接口下成立。开篇的区间终止表述和 §3 的域对账须修订。

## 独立复推

- 固定 $P$ 后，真实物理 $y\in\operatorname{ran}\mathcal A_G^{1/2}$，由 B2.3 的 $JJ^*$、物理读出方向导数表示和谱估计给 $L^2(\pi)$ 界 $\mathcal B/\sqrt{2L+1}$。盒内不同真实角色数至多 $(2P+1)^m$，$L^2(\pi)$ 到 $L^2(m_H)$ 的系数是 $\sqrt{Z_\pi e^{M^2}/q_{\min}}$。去掉盒内角色后只剩来自盒外的 Fourier 系数，尾由 $F_\rho\tau_m(P)$ 控制。因此先令尾 $\le\varepsilon/8$，再取正文的整数 $L$，有 $C(P)/\sqrt{2L+1}\le\varepsilon/8$。两者合成至多 $\varepsilon/4$。$m=0$ 时尾恰为零。
- 逐槽强迫由 $D_Ay+(P_T\mathcal A_G-A_TP_T)f_\ell$ 得到。归一化分子与分母各贡献一次 $Q_\rho F_\rho/q_{\min}$，另有对角 $Y/(tq_{\min})$。加权前缀范数把每项 $\sqrt{t/T}\min(1,c_h/t)$ 界为 $\min(1,\sqrt{c_h/T})$。因此固定 $J$ 后真实传播余量至多 $S_L(K)(D(J)/\sqrt T+\beta\tau_m(J))$。正文两个尾预算及 $T_0$ 给所有 $T\ge T_0$ 上总误差至多 $5\varepsilon/8$。关系格已知时，非零有限频距可由收缩区间认证，递减几何尾保证选盒终止。用保守有理上端取整免去判断实数恰落在整数上的问题。
- 谱乘子 1 的成分从首层理想项消失。零特征分量与物理读出的平方根值域正交，零幅和无目标角色也不纳入卷积 $q_*$。纯直流 matched row 一层为 $b/T$，可取 $T\ge\max(1,\lceil\|b\|/\varepsilon\rceil)$；原 source 的常值轨道在 $T=2,L=1$ 误差为零。一般协议 $T=1$、$L=0$、$L=1$ 的精确式均由标签头严格下三角得到。活动卷积模式 $\lambda_j>0$ 后，$Uq_*^L\le\varepsilon/2$ 和传播 $\le\varepsilon/2$ 即足够，$q_*=0$ 取一层。把两个算法分别记作 $(N,L)=(T-1,L)$。
- 原 source 的初值相对 $Q^{-1}y$ 在第 1 槽为零，故严格三角幂 $T-1$ 后残差到达固定点。设 $\phi_t=\Phi(G^{1/2}z_t)$，在线误差算子更新是右乘 $I-\phi_t\phi_t^*/\|\phi_t\|^2$。HS 范数平方的一次损失正是 $\|r_t^*\|^2/\|\phi_t\|^2$；望远镜相加和紧致自核上界给 $r_t^*\to0$。对全部候选 $T$ 与区间精度交错枚举，每个有限三角解均可认证，最终有严格小于正容差的候选，故终止。该构造给可选整数，最早达标以及全部晚前缀阈值需要各自证据。

## 首个缺口及最小修法

开头称有效参数仅有外向区间时严格裕量保证终止，但 §2 第二步在算术上依赖先分清 $h\in\Lambda$ 与 $h\notin\Lambda$。例如固定合法单频 $\alpha=1/3$ 时 $h=3$ 的分母为零，仅含该值的收缩区间与足够近非共振频率的相容性始终存在。对这一项使用通用上界 1 会留下固定正预算，不能据此保证任意小容差。最小修法是明确写出有限整关系判定为单独输入，或给足以精确生成格的表示；收缩区间与严格裕量只负责数值部分。B2.3 的逐系统全整数数学界不依赖算法能从任意实参数识别关系。

§3 的当前第三列是比较对象。按冻结 §5.6 在主入口通过可定位引用补全「承诺域／子定理适用域／未覆盖结论」映射，明确一般固定度量与共振已由充分证书覆盖、原 source 可选末槽与整尾有效阈值属于不同任务。主入口当前仍只有 B2.1 和 B2.3 的定位，尚未链接本稿。若作者更新已签主入口，应按新字节重新绑定受影响回执。
