# B3 物理常值和 source 联合路径独立对抗审查

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。作者 chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5。审稿人未参与上述推导。冻结清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，实际校验 268 个冻结文件通过。

| 冻结问题 | 原合同 SHA-256 |
| --- | --- |
| B3.4 | e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d |
| B3.3-universal | 3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1 |

**B3.4 常值子域 PASS。B3.3-universal 的 source 反例 PASS。** 两个完整登记合同仍为 PARTIAL。B3.4 尚需非常值冻结域的匹配判据，B3.3-universal 的 matched row 尚未在此受审证据中判定。

取固定真实 $x_{t+1}=x_{t-1}$、$x_1=x_0=b\ne0$、$G=I_2$。实际 $z_t=(b,b)$，$y_t=Bz_t=b$，$B=(0,1)$，常值轨道属于冻结紧致有限频域的直流分支。原列自核比值恒为 1，故 source 的 $Q$ 是含对角的全一下三角矩阵。matched row 的预测头用同一因果窗口，分母为 $t$，含当前预测项。标签头只把严格过去 $s<t$ 的真标签列入，当前槽零占位。由真实两头的更新，首槽全层预测恒零、物理残差恒 $b$，不动点从第二槽才为 $b$。任意 $T$ 在第零层的物理残差为 $b$。

对 source，写 $H=Q-I$，末槽的真实残差等于 $(-1)^L(H^L v^*)_T$，因 $r_T^*=0$ 对 $T\ge2$。往前走 $L$ 条严格降序边，终点 1 的预测为零，其余路径恰为从 $\{2,\dots,T-1\}$ 取 $L$ 项，贡献 $b$。空路径也给 $b$。因此绝对残差在 $0\le L\le T-2$ 至少 $|b|$，首个精确层为 $T-1$。特别 $L(T)=T-2$ 和 $T$ 都无界，固定系统上的真实末槽幅值始终是 $|b|$，合法推翻 source 的任意联合路径收敛。它不控制非零旋转时的相邻核积。

对 matched row，$A$ 在 Pascal 列 $u_t^{(j)}=\binom{t-1}{j-1}$ 上的特征值为 $1/j$，因为列前缀和是 $\binom tj$。从实际固定点 $v^*/b=\mathbf1-e_1$ 展开，最高索引 $u^{(T)}$ 的系数为 $(-1)^T$，且末坐标为 1。由于物理 $r_T^*=0$，固定 $T\ge2$ 的慢项确在真实末槽出现，其他项指数比严格小于一。查验 $T=2$ 的差别，source 一层精确，matched row 为 $b2^{-L}$。在 $T=3$，matched row 从 $L=2$ 的 $b/18$ 跳到 $L=3$ 的 $-5b/108$，确有相消，不能用固定符号或全 $T$ 统一的慢项作下界。作者的有限层非零证明合法。以 $D=\operatorname{lcm}(1,\dots,T)$ 清分母后，最大二次幂下标是唯一能留下奇数项的下标，且 $\binom Tm$ 按模二展开为奇数。固定 $T$ 的首达对数阶由慢项双边界和有限前缀非零性共同给出。单层 $b/T$ 又验证固定 $T$ 的精度结论不能直接转到联合路径。

独立累加前缀而非调用作者程序，实测 $1\le T\le28$、$0\le L\le46$ 的 1316 组两头、首末槽、闭式和 matched row 非消失。全整数结论由上述代数给出。[独立检查器](second_adversarial_check.py)

原合同的首个缺式是非常值真实轨道上 $r_T^*+(-1)^L(H^L v^*)_T$ 的同域带符号估计，及 matched row 联合路径的统一尾控制或固定系统反例。固定 $T$ 的慢模态结论和 source 反例均不补足这些分支。B3.3-universal 的注册总稿目前没有用于本次子审的完整证据入口，局部判定绑定实际受审的两份文件。

## 实际受审版本与复算

| 路径 | SHA-256 |
| --- | --- |
| [outputs/theory/B_SOURCE_MATCHEDROW.md](../theory/B_SOURCE_MATCHEDROW.md) | 0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b |
| [outputs/checks/B3_source_necessity.md](../checks/B3_source_necessity.md) | 76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e |
| [outputs/reviews/second_adversarial_check.py](second_adversarial_check.py) | 7a0a6a3d135c2e2b25f044c47737628b9c4d2a8adab5bd768be587a090c458b2 |
