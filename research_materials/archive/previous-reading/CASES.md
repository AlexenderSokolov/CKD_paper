
\[返回首页\](<mention url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f">CKD 研究总纲｜问题树、理论依赖与实验证据</mention>) · \[理论主线\](<mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜动力学与表示：二阶、升维与四种保证</mention>) · \[实现与深度\](<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>) · \[实验与证据\](<mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>) · \[状态与勘误\](<mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>) · \[来源\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>)

本页给每个例子一个稳定身份。<b>同一轨迹换核、同一核换轨迹、同一固定点换行归一化，都要登记为不同变体。</b> 目的不是把所有例子统一成一个算法，而是让每个数字保有自己的核、目标、时间、范数和证明边界。档案中的“counterexample”标题也不自动意味着该条全部数值已有严格误差认证。

<table-of-contents />

## CASE-INDEX｜共同约定与身份速查

本页若未另写，$p_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$，参数从 $W_0=0$ 开始。两种在线表达分别为：

$$
\text{raw: }v_t^*=\frac{W_{t-1}\phi_t}{\kappa_t},\quad r_t=y_t-v_t^*,\quad W_t=W_{t-1}+r_t\phi_t^*;
$$

$$
\text{source: }v_t^*=W_{t-1}\phi_t,\quad r_t=y_t-v_t^*,\quad W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*.
$$

这里 $r_t$ 一律是<b>更新前</b>预测残差。更新后 raw 有 $W_t\phi_t=\kappa_ty_t$，source 有 $W_t\phi_t=y_t$；两式都是当前更新的代数结果，不能替代预测一致性证据。raw/source 的区别是投影目标，不是“一个正交、另一个非正交”。

有限前缀 CKD 的层数记 $\ell$，前缀长度记 $T$；沿在线投影走到第 $t$ 个样本是另一个指标。算子误差约定 $E_t=W_g-W_t$；若原文件用相反符号，引用范数不受影响，引用矩阵本身必须标注。$\lambda$ 表示 Fig12 的范数极限；$\Delta$ 表示平方 HS 误差的预算缺口，两者不得互换。

| 稳定 ID | 核与轨迹身份 | 核心作用 |
| --- | --- | --- |
| CASE-LIN3 | 三周期 AR(2) + homogeneous-linear | raw 残差 $9/7$ |
| CASE-AFF3 | 同一三周期 + affine | 变自核但 raw 周期残差零 |
| CASE-AFF6 | 六周期 AR(2) + affine | 同核 raw $\pm4/5$ 与 source 修复 |
| CASE-GAP12 | 非周期 AR(2) + source linear | 更新前残差趋零，算子范数趋正值 |
| CASE-SHARED / CASE-G-METRIC | 共享 $G_\tau$ 族 / 原图 metric control | 几何修复和 $Q$ 独立构造的条件 |
| CASE-A5 | 共享族中的常值轨迹 | 固定深度精确终止边界 |
| CASE-EXP-PER | 有限相异周期点 + 指数核 | 满行秩/可实现性正面控制 |
| CASE-PE-SLOW / LONG / CONST | 抽象慢转、长驻留、常值 AR | 区分平均覆盖、窗口 PE 与恢复 |
| CASE-GAP-CE03 / CE04 | 指数核收敛输入 / 有限维慢旋转 | 非周期预算缺口公式的边界 |

## CASE-LIN3｜原稿的三周期 $9/7$ 反例

| 字段 | 登记内容 |
| --- | --- |
| 生成与初态 | $x_{t+1}=-x_t-x_{t-1}$，$A_1=A_2=-1$；$(x_0,x_1)=(1,2)$；$W_0=0$ |
| 核与规范 | $K(p,q)=p^\top q$，$\phi=p\in\mathbb R^2$；raw，未做 row-normalization；source 是另列控制 |
| 输入、目标、自核 | 一周期 $p=(2,1),(-3,2),(1,-3)$；$y=(-3,1,2)$；$\kappa=(5,13,10)$；raw 的约束目标 $h=(-15,13,20)$ |
| 残差与范数 | raw 更新前 $r_t=y_t-W_{t-1}p_t/\kappa_t$，标量绝对值；真实动力学行向量 $W_g=(-1,-1)$ |
| 深度/上下文 | 原稿固定前缀深度步长 $\eta=1/13$；每个固定 $T$ 随 $\ell\to\infty$ 收敛；Fig.1 记录 400 个固定点预测位置 |
| 结果 | $4r_{3m+2}+10r_{3m+3}=18$，$r_t\to9/7$；R04 周期初态参数为 $(-310/49,-430/49)$ |

三个输入之和为零，而 raw 缩放目标之和为 18，因此同一个线性泛函不可能拟合这些缩放目标。周期映射为仿射压缩；周期稳态净更新为零使三相残差相等，再由结构式得到 $9/7$。这是低秩线性特征的具体不相容例子，不是“任意自核变化都失败”的定理。

source 控制使用同一线性核，把目标恢复为 $y$；原图另有 CASE-G-METRIC。它们共享轨迹，但学习目标与参数含义不同。固定点深度收敛也不能改名为一步正确预测，因为这里固定点本身就是错的。

<b>来源</b>：[原稿 Proposition 2 与附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；\[实验页 EXP-01\](<mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>)；\[T3 档案\](<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention>) <code>T3/results.json</code> 的 <code>A_9_7_linear</code>。

## CASE-AFF3｜同三周期换 affine：自核变化仍可成功

| 字段 | 登记内容 |
| --- | --- |
| 生成与初态 | 与 CASE-LIN3 完全相同：$A_1=A_2=-1$，$(x_0,x_1)=(1,2)$；$W_0=0$ |
| 核与规范 | $K(p,q)=1+p^\top q$，$\phi=(1,p_1,p_2)\in\mathbb R^3$；raw，无 row-normalization |
| 目标、自核、算子 | $y=(-3,1,2)$；$\kappa=(6,14,11)$；$h=(-18,14,22)$；真实 $W_g=(0,-1,-1)$ |
| 对象与尺度 | 3 相周期稳态的更新前预测残差；finite-prefix 层数不是此结论的对象 |
| 结果 | $\operatorname{rank}\Phi_P=3=P$；缩放目标可实现；周期残差 $(0,0,0)$；raw 稳态算子 $(6,-8,-8)$ |

这条控制只增加常数特征，足以使三个 affine 特征行满秩。它反驳“$\kappa_t$ 非常数足以导致非零周期预测残差”。raw 学到的目标仍是 $h$，所以预测残差零也不表示 raw 参数等于真实 $W_g$；其预测器还要除以当前 $\kappa_t$。

<b>CASE-AFF3-ERR｜保留源误写。</b> R04 <code>T3_REPORT.md</code> §7 等位置把真实行写成 <code>W_g=(0,1,-1)</code>。按其同页轨迹，真实目标是 $-p_1-p_2$，因此应为 $(0,-1,-1)$；原写法在输入 $(2,1)$ 上给 1，而真实目标为 $-3$。本页用由定义确定的正确行，保留这条冲突，不改写原档案。$h$、Gram、rank、raw 稳态行和零残差结果不因该文字纠正而改变。

<b>来源</b>：\[T3 档案\](<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention>) <code>T3/{results.json,counterexamples.json,T3_REPORT.md}</code>，条目 <code>A_prime_9_7_affine</code> / CE-02；与 \[CASE-LIN3\](<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>) 成对阅读。

## CASE-AFF6｜六周期 affine：raw 的 $\pm4/5$ 与 source 修复

| 字段 | 登记内容 |
| --- | --- |
| 生成与初态 | $x_{t+1}=x_t-x_{t-1}$，$A_1=1,A_2=-1$；$(x_0,x_1)=(2,1)$；$W_0=0$ |
| 输入与标签 | $p=(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1),(2,1)$；$y=(-1,-2,-1,1,2,1)$ |
| 核与规范 | $K=1+p^\top q$，$\phi=(1,p)$；$\kappa=(6,3,6,6,3,6)$；raw/source 分开运行，均无 row-normalization |
| 真实与缩放目标 | $W_g=(0,1,-1)$；raw $h=(-6,-6,-6,6,6,6)$，source 目标为原 $y$ |
| 误差对象 | 更新前标量残差；source 预算为 $\sum r_t^2/\kappa_t$，不与 raw 残差能量互换 |
| 深度/上下文 | 在线轨迹 CSV 为 $T=600$；有限层网格另用 raw $\eta=.25$、source $\eta=1$，含 $T=24,\ell\le512$ |
| 结果 | raw 周期残差 $(-4/5,4/5,-4/5,4/5,-4/5,4/5)$；source 残差趋零；归档 source 加权预算为 2 |

affine 特征 rank 为 3，小于周期 6。六步映射的精确线性部分满足 $\lVert M\rVert_\infty=359/972<1$，周期初态是 $(2/5,64/15,-44/15)$；对应残差有精确有理数证书。浮点 600 步只是附加一致性检查。AFFINE\_DEEP 显示：深度误差趋零时，目标预测误差仍停在该前缀的固定点残差。

<b>CASE-AFF6-LIN 变体。</b> 若仅去掉常数特征，保留同一轨迹，则 $\kappa=(5,2,5,5,2,5)$，R04 精确结果是残差 $(-1,1,-1,1,-1,1)$，周期初态 $(10/3,-5/3)$。R03 边注的“$\pm2/3$”与此冲突，不能沿用。此变体没有改称为 affine 的新结果。

<b>支持/限制</b>：支持同核 raw/source 对照和周期可实现性机制；不支持所有有界 AR(2) 在 affine 核下失败，也不支持所有固定深度模型必然失败。

<b>来源</b>：[R03 脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/matched_affine_counterexample.py)；\[实验档案\](<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention>) <code>R03/D_experiments/outputs/affine_counterexample.{csv,json}</code>；\[T3 档案\](<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention>) <code>B_pm4_5_affine</code> 与 <code>B_prime_pm4_5_linear</code>。

## CASE-GAP12｜满秩的 source AR(2)：预测残差趋零而算子不恢复

| 字段 | 登记内容 |
| --- | --- |
| 生成与初态 | $x_{t+1}=\frac65x_t-\frac15x_{t-1}$；$(x_0,x_1)=(3/10,1)$；$x_t=47/40-(7/8)5^{-t}$；$W_0=0$ |
| 核与规范 | $K=p^\top q$，$\phi=p\in\mathbb R^2$；source-only，无 row-normalization；在线投影步长 1 |
| 真实目标与残差 | $W_*=(6/5,-1/5)$，$y_t=x_{t+1}$；$r_t=y_t-W_{t-1}p_t$ 为更新前残差 |
| 算子与范数 | $E_t=W_*-W_t\in\mathbb R^{1\times2}$；本例 Euclidean 行范数、谱范数、Frobenius 范数相同；全 pair span 为 $\mathbb R^2$ |
| 深度/上下文 | 旧公开 $T=400$；R02 高精度 CSV 120 行；R03 B1 有有限层/row 变体与固定点 $T$-sweep；各自区分 |
| 结果 | $r_t\to0$，$\lVert E_t\rVert_2\downarrow\lambda\approx0.4871488244649378679$；$\lambda>364/(545\sqrt2)$ |

前两个输入的行列式为 $329/500\ne0$，所以真实线性系数从数据上可辨识；但当前单遍投影算法不等于利用全部旧约束重新求解。方向渐近共线，使非零误差保留。设 $w=(1,-1)^\top/\sqrt2$，则

$$
E_t\longrightarrow\lambda w^\top,
\qquad W_t\longrightarrow(0.8555337627738,0.1444662372262).
$$

截至位置 $t$ 的预算为 $\sum_{s=1}^{t}r_s^2/\kappa_s=\lVert W_*\rVert^2-\lVert E_t\rVert^2$；$\lVert W_*\rVert^2=37/25$。公开终值预算约 1.242686，与正误差兼容。这里 $\lambda$ 是范数，不是平方缺口；$\lambda ww^\top$ 是 $2\times2$，也不是本例的 $1\times2$ 误差行。

<b>CASE-GAP12-ERR。</b> 旧句“更新后 $W_tp_t=y_t$，所以预测一致”须弃用；更新后插值恒等对任何合法投影样本都成立。可用论据是更新前残差与账本。$364/(545\sqrt2)$ 对某一误差坐标有首步等号，对整个范数的极限不是锐界。该实例支持预测与恢复分离，不支持把任何预算缺口都解释成未观察子空间的投影。

<b>来源</b>：[公开诊断](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/residual_operator_summary.json)；\[T1C 档案\](<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention>) <code>T1C/{statement.md,proof.md,ERRATA.md,results.json}</code>；\[实验页 EXP-04/05\](<mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>)。

## CASE-SHARED｜共享 $G_\tau$ 族与两个不同的尺度

| 字段 | 登记内容 |
| --- | --- |
| 系数与初态 | $Q\in O(d)$，$A_2=Q,A_1=\tau(Q-I)$；$\lvert\tau\rvert<1$；$p_1\ne0$，$s_\tau^2=p_1^\top G_\tau p_1$ |
| 共享几何 | $G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}$，$C^\top G_\tau C=G_\tau$；只由 $d,\tau$ 决定 |
| 实现核与规范 | $K_G(p,q)=e^{p^\top G_\tau q}$；Cor2 使用 source-only 指数头、$\eta=1$；row-softmax 为另一个有限层变体 |
| 目标与算子 | $B_Q=[\tau(Q-I)\ Q]$；$W_g=B_QR^{-1}\pi_1$；目标是归一化后下一状态 $\bar x_{t+1}$，或明确另列的原尺度 $x_{t+1}$ |
| 范数与层数 | $\lVert W_g\rVert_{\mathrm{HS}}^2=d/(1-\tau^2)$；每个 $T$ 使用深度 $T$ 网络；参数不依赖 $Q$，深度依赖 $T$ |
| 结果 | 单位能量轨迹自核 $e$，残差平方和上界 $ed/(1-\tau^2)$；原尺度自核 $e^{s_\tau^2}$，对应上界为 $e^{s_\tau^2}d/(1-\tau^2)$ |

两种尺度使用的核矩阵不同：先把输入除以 $s_\tau$ 再跑指数核，不等于原尺度运行后仅把输出除以 $s_\tau$。若把单位能量预测再乘回 $s_\tau$，其输出误差界还有尺度因子；必须登记实际运行哪种协议。

Table1 用 $d=4$、三个 $\tau$、每个 16 个 $Q$/初态做有限恒等检查。它不等于高维预测性能、不等于训练识别 $Q$，也不证明算子恢复。$Q=I$ 或 $\tau=0$ 时第一 lag 系数为零；只有避免这些退化情形才是在展示两个 lag 同时起作用。原 Cor2 选择 $0<\lvert\tau\rvert<1$，与更宽的几何范围应分栏保留。

<b>CASE-G-METRIC｜原 Fig.1 的变体。</b> $d=1,\tau=1/2,Q=-1$，原三周期初态 $(1,2)$，用<b>线性度量核</b> $p^\top G_{1/2}q$ 或特征 $Rp$，不归一化输入能量；自核恒为 7，执行 raw 规则。原图“metric”曲线属于此变体，不能标成上述指数核 $e^7$，也不能写成单位能量自核 $e$。其 raw 约束目标是 $7y$，常比例目标可实现。

<b>来源</b>：[原稿共享几何与协议](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；\[Cor2 档案\](<mention url="https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf">R02 B｜双头实现与Corollary 2：完整材料</mention>)；\[来源目录\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>) <code>R02/C_budget_scale/</code>；\[实现页 IMP-05\](<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>)。

## CASE-A5｜常值共享族的固定深度精确终止边界

| 字段 | 登记内容 |
| --- | --- |
| 系数与初态 | $d=1,Q=1,A_1=0,A_2=1$；$x_0=x_1=a$，$a=[2(1+\tau)]^{-1/2}$，$\lvert\tau\rvert<1$ |
| 核与规范 | 度量指数核；source-corrected 分数全零，$L_{ts}=\mathbf1_{s\le t}$；source-only，$\eta=1$，$v^0=0$ |
| 目标与读出 | 真下一状态恒为 $a$；三角右端使用 $\widehat y_s=a$（$s<T$）；$\widehat y_T$ 不用；读出对齐另见下文 |
| 对象与范数 | $v^{(\ell)}-v^*$ 的坐标/最大范数；不是算子恢复量，也不是一般模型类误差 |
| 结果与规模 | $v^*=a(0,1,\ldots,1)^\top$；$[v^{(\ell)}-v^*]_t=(-1)^{\ell+1}a\binom{t-2}{\ell}$；R03 117 项精确核对 |

每个固定 $\ell$ 都可取 $T=\ell+2$，得到末位固定点误差绝对值 $a$；本族 $T-1$ 层已精确终止。完整矩阵幂计数证明见\[IMP-06\](<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>)。其适用范围是常值轨迹、全 1 下三角矩阵、零初值和步长 1，不能扩大到整个共享几何族。

<b>CASE-A5-ALIGN｜条件化读出。</b> R04 的 D2 定义比较前 $T-1$ 位与固定点是否相等。$T=6,\ell=4$ 的偏差为 $(0,0,0,0,0,-a)$，所以按该定义 D2 成立、全向量终止 D1 失败。但固定点计算给 $v_t^*=\widehat y_{t-1}$；若采用不同标签对齐，末位也可对应一个已观察标签。常值轨迹无法区分这两种语义。R04 因此把分离标 <code>conditional</code>。本页不把“与固定点一致”重命名为“已预测对真实下一状态”。

<b>来源</b>：\[T1C 档案\](<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention>) <code>T1C/proof.md</code> §8–9、<code>ERRATA.md</code>；\[实验档案\](<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention>) <code>R03/D_experiments/outputs/a5_exact_check.csv</code>。

## CASE-EXP-PER｜严格正定指数核的周期正面控制

这是一类有限周期特征输入，不是一条统一指定系数的 AR(2)。给定有限个两两相异的点 $p^{(1)},\ldots,p^{(P)}$，按固定顺序从头周期重复，$K_G(p,q)=e^{p^\top Gq}$、$G\succ0$，$W_0=0$；目标满足 $y_t=W_g\phi_t$。登记规则是 raw、无额外 row-normalization，预测残差为 $y_t-W_{t-1}\phi_t/\kappa_t$。

严格正定性使有限 Gram 阵可逆，评价矩阵满行秩，所以任何周期缩放标签 $h_t=\kappa_ty_t$ 都可插值；结合周期投影结论得到<b>周期稳态</b> raw 残差为零。R04 CK-05 对 $P=3,5$ 做浮点满秩/零残差核对，报告残差在 $10^{-16}$ 量级。

本卡的对象是周期稳态残差，范数为有限周期残差向量的坐标最大值等；没有规定有限网络层数，也没有提供一般非周期结论。对重复点要按相异点与一致标签处理，不能把“周期长度”直接当作特征秩。它限制 CASE-LIN3/AFF6 的推广：低秩线性/affine 反例不能直接宣称指数核的有限周期预测失败。

<b>来源</b>：\[T3 档案\](<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention>) <code>T3/results.json</code> CK-05、<code>proof.md</code>、<code>limitations.md</code>。与 \[EXP-06\](<mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>) 联动；尚未核实的普遍推广留在\[状态页\](<mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>)。

## CASE-PE-SLOW｜长期平均覆盖与固定窗口覆盖不是一回事

这里是抽象二维特征方向序列，<b>没有声称来自某个同质 AR(2) 的相邻 pair</b>。取 $u_t\in\mathbb R^2$ 单位、线性核、$\kappa_t=1$，source 正交投影 $P_t=I-u_tu_t^\top$。登记行误差递推 $E_t=E_{t-1}P_t$，范数为谱/行 Euclidean 范数；无 row-normalization、无网络深度，时间是累计访问次数。

<b>SLOW4：分离 PE-2 与 PE-3/5。</b> 第 $k$ 个块长 $N_k=4^k$，依次访问角度 $2\pi j/N_k$，$j=0,\ldots,N_k-1$。每整块 Gram 等于 $(N_k/2)I$，长期前缀平均最小特征值有正下界；但对任意固定窗口长度 $L$，晚期块内有任意接近共线的 $L$ 个方向，所以一致滑动窗口 Gram 下界失败。该变体用于条件分离，不在此声称恢复失败；第一块存在正交相邻方向。

<b>SLOW8：平均覆盖仍不足以恢复。</b> 改取 $N_k=8^k$，避免相邻投影因子正交归零。为形成一个具体恢复反例，取首方向 $u_1=e_1$、初误差 $E_0=e_2^\top$。此时按正确行乘序，误差范数保留余弦乘积；各转角平方和有限，乘积有正下界。可把它嵌入 $W_0=0,W_g=e_2^\top,y_t=W_gu_t$ 的线性可实现 source 问题，但这只是该抽象序列的解释，不是额外运行。

<b>CASE-PE-SLOW-ERR。</b> R04 <code>T1A/proof.md</code> §4.3 先规定行递推，却在一处用反向积直接右乘，又写“任意 $E_0\ne0$”都不能恢复。后一句过强：若 $E_0$ 平行首方向，首步即归零。当前卡只登记存在性的非恢复例，固定 $E_0=e_2^\top$；原乘序和全称措辞仍保留在勘误账本，不用有限 PASS 掩盖。

<b>来源</b>：\[来源目录\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>) <code>R04/T1A/{statement.md,proof.md}</code> §4.3；实际反例的参数、零因子和误差初值必须一并引用。

## CASE-PE-LONG｜没有一致窗口 PE，也能恢复

| 字段 | 登记内容 |
| --- | --- |
| 输入与初始化 | 抽象单位方向；第 $k\ge2$ 块先重复 $k$ 次 $e_1$，再重复 $k$ 次 $u_k=((k-1)/k,\sqrt{2k-1}/k)$；可取 $E_0=e_2^\top$ |
| 核、目标、规范 | 线性核、$\kappa=1$、source 投影；可实现目标 $y_t=W_gu_t$，$W_0=0,W_g=E_0$；无 row、无 AR 系数声明 |
| 误差与时间 | $E_t=E_{t-1}P_t$；以块编号 $K$ 表示已完成的块；不是网络层数 |
| 结果 | 任意固定 $L$ 都遇到全 $e_1$ 窗口，PE-3/5 失败；块乘子范数为 $(k-1)/k$，故 $\lVert E\rVert\le\lVert E_0\rVert/K\to0$ |

这个上界来自乘积范数次乘性与望远镜，不应把档案摘要里的 <code>$\lVert E_K\rVert=1/K$</code> 当作每条实际轨迹的精确等式。支持“PE-3/PE-5 是充分而非必要条件”，并不说明任意弱覆盖都足够。没有逐块原始预测数据时，本卡只引用构造与候选证明，不编造训练或前缀误差曲线。

<b>来源</b>：\[来源目录\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>) <code>R04/T1A/proof.md</code> §4.4、<code>statement.md</code> R6；与 CASE-PE-SLOW 分别对应“非必要”和“不充分”，不可合并。

## CASE-PE-CONST｜精确常值 AR：预测正确不代表识别真实系数

系数 $A_1=3/2,A_2=-1/2$，$x_0=x_1=1$，故 $x_t\equiv1$、$p_t=(1,1)$、$y_t=1$。线性核、source、$\kappa=2$、$W_0=0$、无 row-normalization。一步得到 $W_1=(1/2,1/2)$，此后更新前残差 $r_t=0$（$t\ge2$），但真实 $W_*=(3/2,-1/2)$。

若统一使用 $E=W_*-W$，则 $E_t=(1,-1)$，$\lVert E_t\rVert_2=\sqrt2$；原 T1A 文本写 <code>(-1,1)</code> 是相反差值，范数不变，行向量符号不能原样移入当前约定。窗口 Gram 始终秩 1；没有全空间 PE。这里数据本身不能区分两组系数，因此它与前两步已经满秩的 CASE-GAP12 不同。

对象是更新前逐样本预测与真实系数范数，未讨论有限层网络，也未给前缀学习模型的性能。它支持将“真实轨道满足 PE”单列为恢复条件；不能被用作“数据已可辨识但算法仍失败”的例子。

<b>来源</b>：\[来源目录\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>) <code>R04/T1A/statement.md</code> §7（X3）与相关精确检查。

## CASE-GAP-CE03｜指数核非周期输入：解析投影量与截断数值分开

| 字段 | 登记内容 |
| --- | --- |
| 输入身份 | $p_t=(1,2^{-t})$，$t\ge1$；非周期收敛输入，$p_1=(1,1/2)$；不是同一标量 AR(2) 的相邻 pair |
| 核与目标 | $G=I_2$，$K(p,q)=e^{p^\top q}$；$W_g$ 为一次块首坐标泛函，$y_t=1$；$\lVert W_g\rVert_{\mathrm{HS}}^2=1$ |
| 规范与残差 | source，$W_0=0$，无 row-normalization；$r_t=1-W_{t-1}\phi(p_t)$；$\kappa_t=e^{1+4^{-t}}$ |
| 空间与范数 | $V=\overline{\operatorname{span}}\{\phi(p_t)\}$；$\Delta=\lim\lVert W_g-W_t\rVert_{\mathrm{HS}}^2$；比较的是平方范数 |
| 数值协议 | 多项式特征截断总次数 $M=10,12,14,16$；每次 $T=400$；没有网络层数或 AR 训练 |

<b>解析部分。</b> $\kappa_t$ 有界且目标有限范数可实现，故 source 预算给 $r_t\to0$。令 $p_\infty=(1,0)$、$\nu_\infty=\phi(p_\infty)/\sqrt e$，一次块首坐标向量 $e_1$ 满足 $e_1-e^{-1/2}\nu_\infty\in V^\perp$，且 $\nu_\infty\in V$，从而

$$
\lVert W_g(I-P_V)\rVert_{\mathrm{HS}}^2=1-e^{-1}\approx0.6321205588.
$$

<b>数值部分。</b> $M=14,16$ 的 400 步截断结果都给 $\Delta_N\approx0.7071718039$，彼此在报告精度内稳定，尾残差接近浮点零。脚本截断特征但仍以完整自核 $e^{p_t^\top p_t}$ 作分母，因此每个有限 $M$ 的运行也不是按截断特征自身范数计算的精确正交投影；预算两侧只做浮点容差比对。这是比解析投影距离更大的缺口观测；没有无限维截断尾项的严格误差证书，不能把 $0.7071718$ 标为已证明的精确极限，也不能仅因标题叫反例就取消其数值标签。

<b>范围。</b> 该输入不满足 $p_t=(x_t,x_{t-1})$ 的跨时一致性，$G=I$ 时首坐标目标也不是 shared companion 族的 $B_Q$。它用于一般指数核 source 投影的非周期边界，不能称为“已经在论文 AR(2) 族内找到指数核失败”。

<b>CASE-GAP-CE03-ERR。</b> 原文称投影积在某个 $w\in V^\perp$ 上偏离，或误差在轨迹张成之外继续改变。实际上每个 $P_t$ 在 $V^\perp$ 上恒等，$W_t$ 在 $V^\perp$ 上恒为零。若严格确认总缺口超过 $\lVert W_gP_{V^\perp}\rVert^2$，多出的误差属于 $V$ 内尚未恢复部分。这里保留原数值，不沿用那句机制解释。

<b>来源</b>：\[来源目录\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>) <code>R04/T1B/{counterexamples.py,counterexamples.log,limitations.md,proof.md}</code> 的 CE-03；\[状态页\](<mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>)。

## CASE-GAP-CE04｜有限维慢旋转：无条件缺口判据的严格反例

| 字段 | 登记内容 |
| --- | --- |
| 输入与初值 | $\mathcal H=\mathbb R^2$，$\nu_t=(\cos\theta_t,\sin\theta_t)$，$\theta_1=0$，$\theta_{t+1}-\theta_t=2^{-(t+1)}$；$W_0=0$ |
| 核、目标、规范 | 线性核，$\phi_t=\nu_t$，$\kappa=1$；$W_g=e_2^\top$，$y_t=\sin\theta_t$；source 投影，raw 在 $\kappa=1$ 时同式；无 row |
| 对象与尺度 | 更新前 $r_t=y_t-W_{t-1}\nu_t$；$E_t\in\mathbb R^{1\times2}$；$\Delta$ 为平方范数极限；没有 AR 系数或网络深度 |
| 结果 | 前两个方向已线性无关，$V=\mathbb R^2$；但 $\Delta=\prod_{j\ge2}\cos^2(2^{-j})\approx0.9193953883>0$ |
| 数据与证明 | 归档模拟 $N=200$；正性与乘积形式由二维投影代数及可和转角给出，数值只补充一致性 |

因 $V=\mathbb R^2$，有 $\operatorname{ran}(W_g^*)\subseteq V$、$\lVert W_g(I-P_V)\rVert=0$。但相邻投影方向的转角衰减过快，余弦乘积保留正值。这严格反驳去掉投影积收敛前提的 <code>$\Delta=0\iff\operatorname{ran}(W_g^*)\subseteq V$</code>。它不是指数核案例，也不是 raw 缩放目标不相容的案例。

源文末有“极限秩一压缩，非 $I$”的比较；本例需要比较的是 $P_{V^\perp}=0$，不是 $I$。正确限制是投影积没有趋向零。不能把 $\Delta=0.9194$ 当作 CASE-GAP12 的 $\lambda=0.4871$：前者平方范数且初始目标范数为 1，后者是另一轨迹的范数极限。

<b>来源</b>：\[来源目录\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>) <code>R04/T1B/counterexamples.py</code> 的 <code>ce04()</code>、<code>counterexamples.log</code>、<code>proof.md</code> CE-04。

## CASE-AUDIT｜跨例引用前的最后检查

| 容易混淆的内容 | 当前登记规则 |
| --- | --- |
| Fig.1 / Fig12 | Fig.1 是 normalization 三曲线；Fig12 是残差与算子分离 |
| raw / 无分母指数头 | 前者是隐含目标规则；后者只是没有 row 分母，仍可实现 source |
| $9/7$ / $\pm4/5$ / $\pm1$ | 分别保留轨迹与核；不能只看 AR(2) 名字 |
| self-kernel 7 / $e$ / $e^7$ | 线性 metric control、单位能量指数、原尺度指数是不同协议 |
| 当前点更新后精确 / 更新前预测正确 | 只有后者能用于预测一致性陈述 |
| $\lambda$ / $\Delta$ / projection gap | 范数极限、平方误差极限、特定投影距离分别登记 |
| 数据 rank / 窗口 PE / 算子恢复 | 不从一个指标自动推出另两个 |
| 有限检查 / 解析证明 / 截断数值 | 每一项单独标证据级别；保留未证前提 |

后续新增实例应复用本页字段，生成新稳定 ID，并回链\[理论页面\](<mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜动力学与表示：二阶、升维与四种保证</mention>)、\[实验\](<mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>)和\[勘误\](<mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>)。修改核、初态、标签读出或归一化时保留旧卡，不覆盖原始结果。
