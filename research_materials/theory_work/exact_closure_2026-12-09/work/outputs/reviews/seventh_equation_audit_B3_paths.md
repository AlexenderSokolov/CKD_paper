# B3.3-paths 的指定路径覆盖

**局部 PASS，完整原题为 PARTIAL。** 在整个冻结域，原 source 的全系统路径保证边界为最终 $L\ge T-1$。Matched row 的固定层极限、固定前缀深度极限、固定点精度门槛后的充分深度，以及逐固定周期或守恒系统的对数和幂路径通过。一般非守恒非周期的对数及中间幂路径仍缺同域判定。

原题 SHA-256 `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4`。作者 `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`，审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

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

## 固定层、固定前缀与两类增长路径

完整 resolvent 积分、守恒子域的全层 Duhamel 估计和非周期稿的逐式证据，见[同批 B3.3-universal 审稿正文](seventh_equation_audit_B3_universal.md)。固定有限 $T$ 时，matched row 的特征值为 $1-1/Z_t$，严格小于 1，故 $L\to\infty$ 到达真实物理 $r_T^*$。$T=1$ 时预测恒零。BP.3 的有限前缀证书以真正的 $r_T^*$ 达标门槛作输入，配合层误差余量给充分整数尾。非周期稿中尾块吸收的 $D\ge\|u\|_w^2/(c_1T)$、再加头块几何卷积，给 $C\sqrt T e^{-cL/T}$ 的联合求解误差界。

固定 $L$ 时，每个所用 Haar 前缀差随 $t$ 趋零。归一化更新的行元素 $O(1/t)$，因果平均把 $c_0$ 映入 $c_0$，因此有限和 Duhamel 仍趋零。真实归一化源残差趋零，乘回有界的 $\sqrt{\kappa(\theta_t)}$ 后，连续理想相位残差的上极限等于闭包上的最大值，轨道无界复访保证下侧。该式允许直流完全消失和真实相位零点。

在固定周期系统或实际 $G$ 在活动轨道上守恒的固定系统，联合包络 $Cq^L+\varepsilon_T$ 覆盖固定任意 $c>0$ 的对数层，以及任意固定 $c>0,0<\beta\le1$ 的幂层，包含 $\beta=1/2$、$\beta=1$。守恒系统的覆盖含 Liouville 和共振。常数逐系统确定。此前非周期稿的 $0<\beta<1/2$ 来源是累加 $L$ 次行平滑控制；新证据中的固定点传播已去除此限制。

## Source 路径及精确终止

法定零预测初始化的固定点预测首槽为零，$I-Q$ 严格下三角，所以在 $L\ge T-1$ 时整个相关残差末槽精确到达 $r_T^*$。真实在线能量和紧致性给 $r_T^*\to0$。对固定合法常值见证 $x_t=b\ne0$，从槽 $T$ 向前的 $L$ 次严格选择只可在 $2,\ldots,T-1$ 中做出有效贡献。故 $T\ge2$、$L\le T-2$ 时 $r_T^{(L)}=(-1)^L\binom{T-2}{L}b$，其模至少 $|b|$。同一个系统沿任何无界未达边界子序列均失效。这给的是全系统路径保证的充要时序边界。

| 指定路径 | Source 全系统保证 | Matched row 已通过范围 |
| --- | --- | --- |
| 固定 $T$，$L\to\infty$ | 到 $r_T^*$，$L\ge T-1$ 精确 | 全域到 $r_T^*$，初始槽残差可非零 |
| 固定 $L$，$T\to\infty$ | 固定常值系统违例 | 全域真实相位最大值的上极限公式 |
| $L=\max(1,\lfloor c\log T\rfloor)$ | 任意固定 $c>0$ 均有同一反例 | 固定周期或固定守恒系统对所有 $c>0$ 收敛 |
| $L=\max(1,\lfloor cT^\beta\rfloor)$ | $\beta=1,c\ge1$ 成立，含 $c=1$。其余用同一例否定 | 固定周期或固定守恒系统全部成立，含两项边界 |
| 真固定点精度门槛后的大深度全尾 | $L\ge T-1$ 保留门槛 | BP.3 整数尾及收缩余量可接物理门槛 |

一般非守恒非周期系统的对数及中间幂路径仍需有限前缀与 Haar 层的 Duhamel 和在相应 $L(T)$ 上统一控制，或给固定系统的物理非零下界。已证全域的真实 $r^*$ 传播已从这项缺口中移除。
