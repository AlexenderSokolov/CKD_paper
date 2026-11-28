# contract

Notion snapshot 2026-11-28T08:15:03.511Z · https://app.notion.com/p/426b41f6f1528195a081f61f5789a5a3

<b>状态：待执行协议。</b> 请先读 <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜论文评价与可执行实验计划</mention>。

版本 protocol-v1，2026-11-28。本文件把详细协议中的建议收束为默认配置。<code>experiment_spec.json</code> 是相同约定的机器入口。当前包仅附小规模验收脚本，完整实验代码由执行者实现；下文未来 CLI 不能冒充已经存在的程序。

## 1. 研究问题、执行范围与顺序

| 阶段 | 要回答的问题 | 必须交付 | 启动条件 |
| --- | --- | --- | --- |
| E0 | 定义、因果边界、代数参照是否实现正确？ | 六组附带检查；独立矩阵/在线/两头检查；未来标签不变性 | 先读数学上下文 |
| M1 | raw 的长期误差能否由缩放目标失配解释？source 是否修正目标？ | 两个精确锚点、64 初态、288 周期族；四种归一化与强基线 | E0 通过 |
| M3 | 指定 Attention 是否逐层等于公式？深度是否足够？ | 三个独立实现、深度热图、A5 与错边界控制 | E0 通过 |
| R1 | 同一历史预测已准，冻结模型是否真正恢复系数/其他方向？ | 两个历史例、秩一控制、20 个退化族点；冻结查询、OLS/replay | E0 通过 |
| M2 | 一个公共度量能否跨未知系统复用，实际预测有什么代价/收益？ | 6 组维度/参数、384 条轨迹、不变量与同核/线性强基线 | M1/M3 基础正确 |
| PILOT | 可用硬件能在预算内完成什么？ | 实测速度/内存/稳定性、预注册配置及预算清单 | CPU 核心通过 |
| T\_CONST | 固定单位能量任务上，构造、初始化和准备输入有何作用？ | 未见系统测试、5 seed、误差/成本、初始化和输入对照 | prereg 冻结 |
| T\_VAR | 训练见过变化自核后，是否出现可区分的校正行为？ | 独立训练臂、变量尺度测试、功能干预；允许机制未决 | prereg 冻结 |

M1/M2/M3 对应 <code>02_MECHANISM_PROTOCOL.md</code> 的第 1/2/3 节，R1 与两个训练臂对应 <code>03_RECOVERY_TRAINING_PROTOCOL.md</code>。详细协议中的 P0/P1 是优先级，S1/S2/S3 是数据或方法分组，不另加重复任务。

默认执行全部 CPU 核心、GPU pilot，以及通过预算门槛的两个训练臂。无 GPU 时完成 CPU 与可复现实验代码、报告未运行的训练项。可选项默认关闭：历史四任务完整重训、未知 tau 学习、换维度重训、真实数据、FlashAttention 内核、独立 query 接口的普通 Transformer 训练。不要为了覆盖这些扩展推迟核心交付。

## 2. 共同信息与不可混淆的定义

预测位置 t 从 1 开始，输入 p\_t=(x\_t,x\_\{t−1\})，目标 y\_t=x\_\{t+1\}。预测时只知 x\_0,…,x\_t 和 s\<t 的标签。数据先生成到 x\_\{T+1\} 仅供评测；预测器接口绝不接收当前/未来真标签。线上估计先预测、后更新；冻结 N 次更新后的模型只能使用已观察到 x\_\{N+1\} 的历史。每个 prompt 重新初始化。

固定点误差、有限层求解误差、实际预测误差分别保存，验证 r\^ell=r\^\*+d\^ell。平方误差不能省去交叉项。算子误差只在显式定义了线性算子及比较域时使用；不得从两条查询或普通网络注意力图推断完整 RKHS 范数。

默认原单位输入输出，不使用额外逐 prompt 归一化。M2 与 T\_CONST 的初始 G 能量为 1 是公开的数据生成条件，已被所有方法共同看到；T\_VAR 禁止再归一化来消除幅度。主训练使用 FP32，TF32 关闭，不用 AMP。确定性开关、BLAS/CUDA/PyTorch 和 RNG 状态写入 manifest。GPU 实现须与短条件良好样本的 FP64 参照核对；FP32 容差初定 2e−5×(1+参考坐标最大值)，若不满足先查精度/实现，不静默改阈值。理论检查仍使用 FP64 或有理数。

## 3. CPU 数据与基线的冻结设置

M1 完全沿详细协议：两个整数周期，256 圈；64 个 G 单位能量初态；288 条 A/P/phase 周期扫描。四格是 raw、source、row(raw)、row(source)。正值仿射核使四格同时合法；线性带符号核不能假装为标准 softmax。P=3、P=4、有限互异点指数核等 raw 成功控制全部保留。相容性与闭式极限独立计算，256 圈未达极限记作瞬态。

M2 使用 d∈\{2,8\}、tau∈\{−.6,0,.6\}，每格开发 8 Q、测试 24 Q、每 Q 两初态，总开发 96/测试 288 条。T∈\{4,8,16,32,64,128,256\}。共享、欧氏、首自核匹配欧氏三核逐个跑 source/raw 固定点，另有零、持续性、lag-2、因果 OLS、结构 Procrustes、同核 KRR。M2 KRR 正则网格单独为 \{1e−8,1e−5,1e−2,1\}；按开发任务规则选择，不改成训练协议的网格。测试按 Q 聚类，2000 次配对 bootstrap，独立于训练主检验。

M3 T∈\{4,8,16,32,64\}，eta∈\{.25,1\}，深度取非负且去重的 \{0,1,2,4,8,16,T−2,T−1,T,2T,4T\}。矩阵实现与 token 两头实现不可共用已算出的注意力矩阵。source-only 的 T 层终止、零初值 T−1 层充分，以及 row 不必终止分别检查。若中间量很大，用高精度复算，保留浮点失败。

R1 按协议保存 N∈\{2,4,8,16,32,64,120,256,399\}。历史两条轨迹、秩一常值、rho×a/b 的 20 点扫描。额外单位圆查询固定为 64 个等距方向 theta\_j=2pi j/64，无随机挑选；与 e1、e2、两条对角及 p1/p2 查询去重并保留标签。RLS 默认 alpha∈\{1e−8,1e−3\}，分别与相同 alpha 的批 ridge 对齐；它不是精确 OLS。replay 使用原顺序共 1/2/8/32 遍，从同一个零初值独立开始，记录完整更新成本。固定例不做伪重复显著性检验。

所有新增随机流采用 JSON 中命名 SeedSequence；既有详细协议明确给定的整数种子优先保留。文件中保存实际 Q、初态、状态及其 SHA256，不能只存种子。高精度复核用同一输入或明确记载的精确生成方式。

## 4. 训练数据：两臂独立，按系统划分

共同 d=4、tau=.4；Q∈O(4) 用高斯 QR 和 R 对角符号校正。完全独立的 train/validation/test Q 数为 256/64/128。训练、验证、测试所有 Q 和方向在训练前生成并哈希；测试由独立 evaluator 保存，不可供调参进程访问。两个训练臂共享 Q 划分以便配对，但各自重新训练和选模，不把样本数相加当成独立系统数。

- <b>T\_CONST：</b> A1=tau(Q−I)，A2=Q；每个训练 Q 的 32 个初态方向、每个验证/测试 Q 的 8 个方向，p1=G\^\{-1/2\}b/\|\|b\|\|。另对训练 Q 留 8 个新方向作“见过系统、新轨迹”。
- <b>T\_VAR：</b> A1'=a tau(Q−I)，A2'=a²Q，a∈\{.98,.995,1\}；p1=u G\^\{-1/2\}b/\|\|b\|\|，u∈\{.5,1,2\}。每个训练 Q 用 4 个方向×9 个(a,u)组合，即 36 条；验证/测试每 Q 用 8 个方向×9 组合，即 72 条。相同方向跨组合配对。a,u 只由生成器持有，模型不额外得到任务的真实 a。无每步重标度。seen-Q/new-state 面板同样每 Q 新 8 方向×9 组合。
- <b>长度：</b> 每条基础轨迹生成到支持 T=128 的 x\_129。每个 epoch 对每个训练 prompt，从 \{16,32,64\} 独立均匀抽一个长度；长度选择用独立、可恢复的 sampler RNG。验证选模只用 T=32 的最后八位置。最终测试 T=\{16,32,64,128\}；主面板始终 T=32 tail-8。
- <b>训练损失：</b> 每 prompt 在 t=1,…,T 的所有坐标取 MSE，然后对 prompt 等权平均。padding 不进注意力分母或损失。不用 tail-8 测试误差训练；所有模型共享可评分位置，raw 模型可见的额外 x0 不是额外标签。

低成本次要面板：T\_VAR 在同一未见 Q 的新方向上测 a=.97,u=1.5；T\_CONST 的冻结模型在过程/观测噪声 sigma=\{.01,.05\}×训练 clean 坐标 RMS 下评估，使用配对预生成噪声，不再训练。噪声机制及评分对象按详细协议分别标注；主检验仍是无噪。T=128、参数 OOD、噪声均为预定次要/探索性结果，不通过它们追加调参。

## 5. 模型与输入接口的精确定义

### 5.1 六个主训练模型

每个训练臂各运行：tied\_exact、tied\_perturbed、tied\_xavier、transformer\_raw、transformer\_pair、transformer\_prepared。后三者共用普通 Transformer 配置，前二组问题分别是初始化与输入准备，不能混成单一算法优势。

<b>普通 Transformer 默认：</b> 4 个 causal pre-LN block，d\_model=64、4 头、FFN=256、GELU、dropout=0，LayerNorm eps=1e−5；固定正弦位置编码；线性输入嵌入和线性 d 维输出，线性层带 bias，Xavier uniform 权重、bias=0、LN 权重=1/bias=0。标准 attention 缩放 1/sqrt(d\_head)。最后 block 后有 LN，再读出。没有跨 prompt 可学习状态。

- raw 输入 x0,…,xT，位置 t 预测 x\_\{t+1\}，仅 t=1,…,T 计分。
- pair 输入 p1,…,pT。历史 y\_s 不能提前附在位置 s；后续 token 的已观察 x 本身可提供相同历史信息。
- prepared 输入静态 \[p\_s,b\_s p\_\{s−1\},b\_s x\_s,lambda\_s,b\_s lambda\_\{s−1\},1\]，lambda\_s=p\_s\^T G p\_s，b\_s=1\_\{s>1\}；s=1 的移位槽直接为零。该静态宽度 5d+3。普通模型读所有相同已准备信息，其自由隐状态不必对应理论预测槽。

<b>tied 默认：</b> Chapter 5 的 m=6d+3 token，额外 d 维动态 v 槽初值 0，只更新此槽，静态通道原样拷贝。4 个共享参数层，两头共用查询；每头 key/query 维度 2d+1，value d，无 FFN/LN/dropout，无位置编码，无内置 sqrt 缩放。采用各自完整可见行的 softmax。正头首 token 的 key/value 在映射后强制置零。连接与可训练块固定如下：

1. Q 从 \[p,1\] 线性映射到 R\^\{2d+1\}，两个头共用。
2. K\_minus 从 \[p,lambda,1\] 映射，K\_plus 从 \[shifted p,shifted lambda,1\] 映射，二者各自训练。
3. V\_minus 从动态 v 映射到 R\^d，V\_plus 从 b\_s x\_s 映射到 R\^d；两个输出直接相加到 v，无额外输出矩阵。
4. 以上矩阵均 bias=false（常数已是输入通道），全部允许训练，连接之外的通道禁止参与。精确初值设 Q=(Rp,1)、K=(Rp,−lambda)、V\_minus=−v、V\_plus=b\_s x\_s，即 eta=1。训练后各矩阵可偏离该构造，不能自动套用精确 CKD 定理。

perturbed 在拼接全部可训练矩阵的一个向量上采样 iid 标准正态 Delta，再缩放至 \|\|Delta\|\|\_2=.1\|\|theta\_exact\|\|\_2。不是每个零块单独加 10%。Xavier 用同一矩阵拓扑独立 Xavier uniform。三组可训练参数数量和 optimizer 更新数完全相同；保存 epoch 0 输出与实际参数、范数。

这是一种已经给定 lag、自核通道和更新拓扑的专用网络。Xavier 成功最多说明该专用结构内的可学习性。只有普通随机 Transformer 的留出与可区分干预一起支持，才可以进一步谈普通架构出现相似功能机制。

### 5.2 必需的非训练基线

全部采用相同可用历史：零、持续性、lag-2、OLS、linear ridge、同共享指数核 KRR、source-only 固定深度、matched row(source)、直接矩阵 row(raw)。核 beta=\{.5,1,2\}；KRR/ridge alpha=\{1e−8,1e−5,1e−3,.1,1\}；固定 CKD 深度=\{2,4,8,16\}、eta=1。各方法独立在 validation 主指标选取，平局按较小深度、较大正则、较小 beta 的顺序确定。理论 beta=1 和 source ell=T 的精确参照另列，不能把增长深度当成固定计算量。

raw/source 共轭、常自核步长重标度和恒自核下两种 row 必相等控制必须通过。一般自核下，仅各个 row 版本与自身未做 row 的固定点相同，row(raw) 不必等于 row(source)。无分母 raw 若做有限层比较，只能用当前/过去已知尺度选择可用步长；不得用整个测试轨迹的最大自核来“稳定”此前预测。常自核理论控制用 eta\_raw=eta\_source/kappa。一般变自核的 row(raw) 两头需 query-dependent BOS logit=lambda\_t，若专用架构不能表示，用直接矩阵做正式对照。删 source 偏置但仍保留零 BOS 是错配负控制。

结构 Procrustes 在 T\_CONST 使用已知 tau。T\_VAR 的 a 没有提供给任何可用方法，因此不能偷偷用真实 a 构造结构基线；可以另列 clearly labelled oracle-a Procrustes，或在历史上选 a 的新基线，但后者须另立预注册，不用真 a。OLS/KRR 不需要 a，始终保留。

六模型主表不是参数或成本匹配表。另做一个计算匹配的 transformer\_prepared\_small：在 d\_model=\{8,16,32,64\}、layers=\{1,2,4,8\}、heads=2、FFN=4d\_model 中，只根据 T=32 的实际 dense forward MAC 计数选择最接近 tied 深度 4 的一项，误差为 \|log(MAC\_ratio)\|；平局选参数较少、层较少、宽度较小。无需训练全部候选。将该单个模型作为优先次要训练项；若预算删去它，就只给各自成本，不能声称成本匹配。参数匹配模型另列可选，不与计算匹配合并。

## 6. 优化、选模、资源和冻结规则

AdamW：betas=(.9,.999)，eps=1e−8，weight\_decay=1e−4，对所有非 LN/bias 的权重应用衰减；LN/bias 不衰减。global grad norm clip=1。有效 batch=64；优先 microbatch64，OOM 时按 32/16/8 降低并累积到64，最后不足批按实际 prompt 数正确归一化。学习率 grid=\{1e−4,3e−4,1e−3\}；前总 optimizer step 的 5% 线性 warmup，之后 cosine 降至峰值的10%。FP32 为统一主精度。

每臂每架构用独立 tuning seeds 1001/1002，在 train 上各跑 10 epochs，按两 seed 的 validation T32 tail-8 NMSE 均值选学习率，平局选小值；调参 checkpoint 不进入正式结果。每个正式 run 从对应初值重新开始，seeds=2001…2005，100 epochs 上限，每 epoch 验证一次、按相同验证指标选 best，平局取更早 epoch。存 epoch 0/10/30/50/100 及 last/best；不存在的 epoch 不伪造。每种方法完整跑相同预算，不按测试表现早停。

GPU 总上限 96 GPU-hours，包括 pilot、调参、六模型×两臂×五 seed、所选 small model、评估及性能计时。它是资源上限，不是已实测耗时。CPU 单独记录 core-hours，默认首轮上限 24 core-hours；资源不足时先保留完整 E0、锚点、R1、短 M3，再报告剩余格子，不能删失败样本。

pilot 使用独立 Q 流，train 16Q×4基础方向、validation4Q×4基础方向；T\_VAR 再交叉9组合。每个拓扑做 200 optimizer steps，使用与正式训练相同的 \{16,32,64\} 长度 sampler 和 collator，默认同批 pad 到最长长度且不分桶；raw 额外一个 x0 token 也计费。batch64 在混合长度下经常 pad 到64，不能用纯T32步时估全程。另测两臂实际验证规模、T128评测、保存开销和显存，计算完整计划成本并留15%余量。若改为分桶须在 pilot 与 full 同步固定并记录。无需连接用户机器才写计划；实际执行时才记录可用 GPU。

预算不够时，解封测试前按顺序：关闭可选扩展与 small 对照；正式 epochs100→50（两臂所有主模型同步）；训练 Q256→128；T\_CONST 每 Q方向32→16，同时 T\_VAR 每 Q方向4→2（36→18条）。始终保留 5 个正式 seed、64 validation Q、128 test Q、强回归基线和六主模型。若仍无法完成两臂，完整完成 T\_CONST，T\_VAR 只可标未执行/后续；不声称学到了变量自核校正。禁止删 seed 来凑“完整”主表。

任何缩减必须在 test 解封前写 amendment、配置哈希和预算估计。主实验的合适结论随完成范围缩减。训练任务逐卡独立调度，一卡一进程；小模型默认不用 DDP。每个 run 自己写 checkpoint，包含模型、optimizer、scheduler、RNG、sampler顺序/位置、step/token计数、best-val 与累计 GPU 秒，原子 rename 完成。恢复必须校验配置、数据、代码和历史状态。

## 7. 指标、主比较和干预

主指标 NMSE=全部样本 SSE/相同样本 target energy，先在 Q 内对方向/组合等权，Q 间等权；训练 seed 是跨全体 Q 的因子。给出原单位 RMSE、MAE 和所有 seed。零目标能量时 NMSE=NA，不用任意 epsilon 遮住。全前缀、tail-8、末位、冻结查询分别命名。

每个训练臂预设四项配对差，均第一项减第二项，负值表示前者误差小：

1. 固定 source-only（验证选择深度/beta）−同核族独立选择 KRR：同核族下不同估计器的完整比较及对应成本。另加双方固定 beta=1 的配对，才用于隔离核选择之外的更新差异。
2. tied\_xavier−tied\_exact：相同专用架构的初始化效果。
3. transformer\_prepared−tied\_xavier：相同准备信息下的结构/容量差异，不能称纯更新效果。
4. transformer\_raw−transformer\_pair：显式给出 lag 的效果，报告 token 数与参数差。

每臂 10,000 次配对 bootstrap：先重抽 Q、在 Q 内重抽基础方向，T\_VAR 同方向所有(a,u)一起保留；全局再抽一次训练 seed 因子。保存抽样索引。报告点估计、95%边际区间、5 seed点值与leave-one-seed。这些边际区间用于估计每个差异，不据其中任一格宣布通过整体多重检验。推断对象和样本单位写进图注。默认不依靠 p 值；若补充预注册的符号翻转检验，必须说明簇级差的符号对称假设，并在两个训练臂四项合计8个主比较上做 Holm 校正。样本参数扫描不伪装随机任务总体。预定实用差阈值为 0.01 NMSE，同时完整报告小于该值的差异；不得以未显著证明等价。

T\_VAR 机制面板首先验证 raw/source 直接参照在该数据/深度下可测分离，再进行预定 lambda 通道置零/位置置换、移位槽置零、正确/错误 BOS 控制。每次被评查询 t 的置换仅在可见前缀 s≤t 内发生，同步重建 shifted-lambda 槽；只评分该查询，不用一条完整序列的置换结果给早期位置评分。保存置换映射，禁止读取 t 以后的 lambda。对精确 beta=1 分数 h\_ts−lambda'\_s，匹配分母的正头 BOS 分数应是 lambda\_t−lambda'\_t；仍用硬零 BOS 的分支是额外错配控制。训练模型使用自身实际头函数并记录实际分母；其参数已改变时不自动套用这个解析分数公式。

同一旧层 v 上的层更新比较只适用于有指定 v 槽的 tied 模型。普通 prepared Transformer 可对显式 lambda 通道作相同的因果干预并比较最终输出，但其自由隐藏层没有规范的 d 维 v 槽；没有额外验证的读出，就不直接对齐 CKD 层更新。没有显式通道的普通模型只做合法配对输入的行为比较，不能伪造可观察的隐含 lambda。记录所有改动、原模型和匹配解析参照的差异。若参照几乎重合、干预兼容多个机制、或模型没有这种接口，结论写“机制未决”。恒自核训练、接近解析初值恢复和注意力热图都不是普通模型学会校正的单独证据。

## 8. 文件、runner 接口与完成标准

建议执行者提供以下 CLI；具体实现可复用冻结仓库，但必须支持 dry-run 和 resume：

```bash
python -m ckd_experiments.run --config experiment_spec.json --stage e0
python -m ckd_experiments.run --config experiment_spec.json --stage cpu --resume
python -m ckd_experiments.run --config experiment_spec.json --stage pilot
python -m ckd_experiments.run --config prereg/locked_spec.json --stage train --resume
python -m ckd_experiments.run --config prereg/locked_spec.json --stage evaluate
python -m ckd_experiments.analyze --manifest runs/manifest.json --rebuild
```

数据、模型训练、评估和绘图模块分开。<code>--stage train</code> 不加载 test 标签；<code>evaluate</code> 校验所有预注册格已经完成或标失败后一次解封。<code>analyze --rebuild</code> 不训练，纯从不可改原始预测重建图表。

每条原始预测至少含 protocol、data\_hash、code\_sha、suite、split、Q\_id、direction\_id、a/u/noise条件、optimizer\_seed、method/input\_mode、checkpoint、T/t或query\_id、坐标、prediction、target、condition\_mean（若定义）、有效标志。另存 fixedpoint/depth误差、能量/秩/条件数、边界分母、时耗、精度、失败原因与首次失败位置。所有配置和失败项进入主 manifest，不能只有汇总 JSON。

交付：源代码与环境锁、frozen config/prereg/amendments、原始数据/预测、可恢复 checkpoint、四张核心图及训练/成本附图、含OLS/KRR的完整表、全部异常与NA解释、从空结果目录重跑E0和从原始预测重建图表的命令、逐条“支持/未支持/未运行”结论。所有正式图标清解析参照、历史结果或本轮测量。

最低论文机制包完成条件是 E0+M1+M2+M3+R1。训练部分只有五 seed 与独立测试任务完整后才能称完整实验。结论不要求 CKD 获胜，也不要求所有模型学会指定算法。若精确参照失败，停下相关分支修正并保存失败；其他独立分支可继续。不得因不利结果换主指标、删任务或把开放候选写成已证定理。

---

## 直接交给执行 GPT 的指令

请在 ICML-transformer 项目中，按所附 CKD 实验交接包 protocol-v1 实现并运行实验。不要只返回建议或伪代码；完成可用资源内已授权的实现、CPU 核心、pilot 和预算允许的正式训练，并保存可复现证据。当前包是研究计划，不是已完成的训练结果。

先读 <code>README.md</code>、<code>01_PAPER_ASSESSMENT.md</code>、<code>04_EXECUTION_CONTRACT.md</code>、<code>experiment_spec.json</code>，再读两份详细协议和 <code>context/</code> 数学正文。先列实际可用硬件和环境。用户历史上提过四张 RTX 3090，这不等于它们当前可连接；不要声称已经占用没有访问的设备。

1. 建立独立实验目录/分支，沿已有私有研究位置保存。记录代码、配置、数据、环境 SHA256/提交，保留原始证据和所有失败。完整 runner 尚未实现，须由你实现；附带 <code>protocol_checks.py</code> 只是六组小验收。运行它，然后按协议独立实现在线预测、三角固定点、矩阵层更新与实际 token 两头，验证因果性、边界和原单位误差。
2. 按 E0→M1/M3/R1→M2 执行 CPU 核心，不以 GPU 训练为前置条件。包括精确周期真值、64初态和288周期族、384共享几何轨迹、A5、20个恢复族点与冻结查询。必须含 raw 成功控制、因果 OLS、KRR、结构基线及 source 的坐标等价控制。验证“应该相等”的设置；不要把它们的数值误差写成方法收益。
3. 在独立 pilot 数据测速度、显存、数值精度，再按执行约定确定 96 GPU-hours 上限内的方案。保留5个正式种子、未见Q测试和强基线；必要时按既定顺序缩减。解封 test 前把默认值、实际预算、统计和所有修订锁成 prereg/locked\_spec.json。无 GPU 或预算不足时完成 CPU、代码和具体未运行清单，不伪造训练结果。
4. 分别运行 T\_CONST 和 T\_VAR：两臂独立训练、调参、主表，按 Q 划分；六主模型、两个调参 seed、五正式 seed；训练超参、输入格式、loss、checkpoint、长度、步长与噪声见合同。若只完成 T\_CONST，不得说学到了变化自核校正。训练过程不能读测试表现；最终完整一次盲测。
5. 原始输出保留逐prompt、逐位置、逐查询和逐seed数据。统计以 Q 为独立任务，seed 为交叉因子；T\_VAR相同方向的9组合一起重抽。使用预设主指标和配对比较，保留所有失败与未决项。对普通 Transformer 不从 attention 热图或低下一步误差推断算法/算子恢复。
6. 图表可从不可改的原始预测单独重建。交付运行代码、环境锁、配置/数据哈希、原始结果、checkpoint、完整基线表、四核心图和训练成本图、失败表、复现命令与逐项结论。区分解析参照、旧历史结果、本轮实际测量。不要用“计划运行”“代码能运行”替代已经执行的证据。

遇到可自行修复的工程问题继续处理，写明修改；数学定义冲突先用独立推导/小例定位，保留 amendment，不按文档优先级掩盖错误。若需要新访问权限或实际硬件才能继续，先完成其他独立任务，再明确指出阻塞动作及已完成结果。不要发布未发表材料，不给外部人员发送消息。

最重要的判断标准：实验能否分清目标失配、有限层误差、系统结构、数据覆盖与训练效果。CKD 输给 OLS/KRR、共享几何只改善理论常数、随机初始化没有学会校正，都应保留并用于收紧论文主张。
