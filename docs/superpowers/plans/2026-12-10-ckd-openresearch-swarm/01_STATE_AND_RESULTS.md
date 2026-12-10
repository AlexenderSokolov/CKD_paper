# 对象、现有成果与准确余项

## 共同对象

固定真实二阶系统
\[
x_{t+1}=A_1x_t+A_2x_{t-1},\quad z_t=(x_t,x_{t-1}),\quad
y_t=Bz_t,\quad B=[A_1\ A_2].
\]
使用固定实际正定度量 $G$，令 $w=G^{1/2}z$、$\phi(z)=\bigoplus_{n\ge0}w^{\otimes n}/\sqrt{n!}$、$K_G(z,z')=e^{z^\top Gz'}$，物理目标为 $W_g=BG^{-1/2}\pi_1$。本轮延续精确无噪、零初始预测、单位增益、每个前缀重置的合同。A 族要求整个伴随矩阵的 $G$ 守恒，B 线允许任意固定实际正定 $G$；各域的其他假设以原题和原证明为准。

在线 source 每揭晓一个标签更新一次。长度为 $T$ 的固定前缀深度分析只向末槽提供 $T-1$ 个过去标签。source 权重为 $Q_{ts}=\mathbf1_{s\le t}K_{ts}/K_{ss}$。matched row 逐行除以含对角的行和，两条支路共用分母。原 B 线关心实际末槽预测误差。

| 层级 | 指标 | 规范位置 |
|---|---|---|
| L1 预测 | $y_t-W_{t-1}\phi_t$，原单位及所列相对误差 | `work/outputs/canonical/01_L1_PREDICTION.md` |
| L2 可见恢复 | $D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$ | `work/outputs/canonical/02_L2_VISIBLE_RECOVERY.md` |
| L3 完整恢复 | 读出是否趋于指定 $W_g$ | `work/outputs/canonical/04_L3_FULL_RECOVERY.md` |
| L4 率与复杂度 | 指定均方或 RMS 容差下的标签数 | `work/outputs/canonical/05_L4_RATES_AND_COMPLEXITY.md` |
| 长度与深度 | 固定 $T$、固定 $L$、规定 $L(T)$、联合尾和必要深度 | `work/outputs/canonical/03_DEPTH_AND_LENGTH.md` |

本套材料的 `work/` 均位于 `research_materials/theory_work/exact_closure_2026-12-09/`。先读规范对象卷 `00_OBJECTS_AND_PROTOCOLS.md`，新增结果由检查点八索引连接。原训练与有噪实验在完整仓库中追溯，当前精确理论任务不自动启动新训练。

## 当前计数与状态来源

| 组别 | 已验收 / 原题 | 剩余 |
|---|---:|---|
| R0 | 5/5 | 当前运行另作初检 |
| A | 16/17 | A-L2.3 |
| B | 11/16 | BP.2、B3.3-paths、B3.3-universal、B3.4、B3.6 |
| C | 21/21 | 最后统一整编时复用 |
| I0 | 0/3 | I0.1、I0.2、I0.3 |
| 总计 | 53/62 | 6 个数学父题与 3 个整合题 |

冻结原题在 `work/plan/04_QUESTION_REGISTER.json`，父题状态在 `work/outputs/CLOSURE_LEDGER.json`，准确余域在 `work/outputs/continuation_20261209/run08/integration/remaining.json` 与 `scope_audit.md`。旧账本短摘要可能早于第八轮，当前子结论按最新同版复核的范围继承。53/62 是验收计数，无法直接换算为剩余工作量。

## 第八轮八份已审成果

下表文件路径相对 `work/outputs/continuation_20261209/run08/`。每份正文在 `integration/accepted_results.json` 中绑定两份不同非作者复核。

| 正文 | 可复用结论 | 条件与边界 |
|---|---|---|
| `crossing/last_crossing_v01.md` | source 指定幂调度在 $1/2<\beta<1$ 的全初相对数比上极限为 1；$\Lambda<1$ 推出入口全区间指数平坦性 | 固定真实系统、非恒零输出；半幂边界尚未由高幂结论决定 |
| `source/clustered_plateaus_v01.md` | $\beta<\beta_r=[1+(r+1)(r+2)/2]^{-1}$ 时正下界；间隙条件扩展部分低幂域 | 下界为 $(1-2\beta)/(1-\beta)$；秩一旧 $\beta<1/3$ 保留 |
| `tail/finite_depth_v01.md` | 非恒定轨道的全尾最少层数由正鞍点测试定位到 $O(1)$，首阶 $c_*T$ | $|\log\varepsilon_T|=o(T)$ 且 $\|r_T^*\|=o(\varepsilon_T)$，含固定正容差 |
| `joint/finite_drive_v01.md` | 真实有序传播中段界，两类特殊度量的加强近似率 | 式 (9) 针对中段，其余部分接旧证明 |
| `frame/complex_orbit_v01.md` | 满环面任意实际混合度量下 $\eta_K\le Ce^{-b\sqrt K}$ | 特征空间合成误差，带明确系数预算 |
| `resonant/ideal_localization_v01.md` | 任意频率关系和实际正定度量下同一合成率 | 联合收敛仍使用算术充分条件 |
| `spectral/log_envelope_v01.md` | 固定立方系统窗口误差对数指数下极限在 $[1/2,1]$，第一输出大于二阶逆谱矩发散 | 上界对所有晚窗口，下界沿子列；二阶端点及准确指数未定 |
| `arithmetic/critical_primitive_v01.md` | $\sigma=2$ 指定小共同常数下族平方误差率 $M_N^4/N$，算术前几何分类 | 内域方块和小 $\kappa$ 条件，族成员可随 $N$ 改变 |

这里 $M_N=\log N/\log\log N$。$D(k)$ 按实际字符合并和最短词长定义为最大逆频差。一般度量下，$\log\log(e+D(k))=o(\sqrt k)$ 保证任意 $T,L\to\infty$ 的 matched row 联合收敛。对发散且至多多对数深度，三重对数条件足够。两类特殊度量可把右端放宽到 $o(k)$。判据之外保留其他已审充分域和未决状态。

## 应直接继承的旧成果

A3.4、BP.3、source 全正对数调度、source 正压力线性斜率、固定立方系统 $q_*=1$、实际等距和有限闭包的指定 source 全相位结论已完成相应范围。matched row 固定正容差首达的非等号情形、等号夹界和固定前缀分类也有专门证明。

source 临界线性斜率已有全部入口阶数的判据与已审反例。一般有限幂入口下界、全矩阵因子化两条候选路线已有反例。这些反例否定的准确量词以最新余项表为准。

## 后续任务对应

| 未解工作 | 工作流 |
|---|---|
| source 余下中间幂次和半幂边界的指定初相 | S1 |
| 算术判据外 matched row 的全联合和原规定路径 | M1 |
| 真实强迫有序传播与紧性接口 | P1 |
| 固定立方谱尾和匹配对数包络 | Q1 |
| 首达、全尾、固定点容差边界的剩余深度问题 | D1 |
| 固定根式普通端点和谷底指数 | A1 |
| 原固定参数族的未覆盖共同常数与边界 | A2 |
| 七卷统一与三个整合题 | I1 |

## 更正与采用

检查点八 `integration/erratum.md` 说明旧交叉块一个分支使用 $P-M\le P+M$，满环面稿中的系数平方和及模平方积分表示范数平方。相关上界保留。本次整理继承这些结论与更正，没有新数学签核。后续发现实质错误时，登记影响、保留版本、重新审查。论文采用状态单独记录。
