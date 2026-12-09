# 本轮运行记录

## 启动前核验 · 2026-12-07

- 输入附件：`CKD_EXACT_REFINEMENT_TASK_PACKAGE_2026-12-07.zip`。ZIP SHA-256：`8de899fcc1cf4af48cd7cf400fd78966c5744050f15f226bceabef128866d656`。
- 解压根运行 `python scripts/verify_inputs.py`：退出码 0，清单列出的 186 项全部匹配，共 8,690,862 字节。`INPUT_MANIFEST.json` SHA-256：`cdc8116dd2ef7568cb5a4e8697265e24ff8db0134f6eb90a2b9a01ebce16f23a`。Git 提交归档内按同一清单重新核对了全部 186 项。
- 开始准备时，本会话工作树为分离 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，与项目默认分支 `research/ckd-noiseless-prep-20261206` 一致；两处工作树均干净。两处均无根 `AGENTS.md`。旧轮各分线和移交分支保留。`PUBLICATION.json` 的 `414f251e8c4e2284f0b2080075104b34bb6b0c46` 不在本地对象库，本轮以离线包字节为准。
- 私有准备分支：`research/ckd-exact-refinement-prep-20261207`，提交 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`，其中完整任务包位于 `ckd-exact/`；本机运行交接见同目录 `LOCAL_SWARM.md`。成员的实际 HEAD 和哈希待 G0 回填。
- 本机版本 0.2.32，默认 `local`，项目未设固定实验命令。原生 Swarm 上一轮状态 `stopped`，实际硬时限 1,440 分钟。新卡按 120 分钟、三个订阅 worker、本地登记并发 2 设置；直接 CPU 核验也计入两名额，由 Director 管理。上一轮没有保存数字费用上限；采用本机卡的默认非订阅 token 上限 \$25，本地 CPU 无按量计算费。新卡的实际启动和截止时间、预算、成员、检查间隔从本轮回执回填。

### 本地定向复算（Python 3.14.4）

以下命令从解压根依次执行，均退出 0。采用的脚本哈希、实际命令、日志哈希和退出状态见对应 JSON 回执。

- `python scripts/run_selected_check.py check_visible_rate_exact.py`：四周期物理轨道 16 个前缀、每模型 4 个窗口；可见平方 HS 误差从 \(4/3\) 到 \(439493/402653184\)。[日志](checks/check_visible_rate_exact.log) · [回执](checks/check_visible_rate_exact.json)。
- `python scripts/run_selected_check.py check_matched_row_forcing.py`：一条非周期轨道 8 位置 × 4 层的区间递推，首槽残差 \(6/5\)；遗漏首槽对角项的偏差大于 1。[日志](checks/check_matched_row_forcing.log) · [回执](checks/check_matched_row_forcing.json)。
- `python scripts/run_selected_check.py check_restart_moments_exact.py`：单位盘前两步的完整均方 HS 误差分别落在 \([0.86787944,0.86787945]\)、\([0.71356242,0.71356243]\)。[日志](checks/check_restart_moments_exact.log) · [回执](checks/check_restart_moments_exact.json)。

这些复算只覆盖所列问题及范围。它们没有推进 A0/B0/C0 规范稿、确认新证明或改变输入账本中的数学状态。

## 执行记录

本轮原生 ID：`swarm_c387b76a-24f7-41d4-9b68-04be48bd0672`。以下为北京时间（UTC+8）：

- `14:07:27.006`：收到原生启动回执。保存的准备卡为 `7,200,000 ms`（120 分钟）、Gemini Neon／Claude Opus 5.5 High／GPT‑6.2 Astra、非订阅 token 上限 \$25。启动记录的目标和开工说明与该卡一致，但实际硬时限为 `21,600,000 ms`（360 分钟），原生截止时间为 `20:07:27.006`；实际成员为 @quartz (`claude-code/opus`)、@prism (`claude-code/fable`)、@cobalt (`codex/gpt-6.2-sol`)；非订阅 token 上限为空，Director 检查间隔 60 分钟。`local_job` 和并发上限 2 相符。记录未确定配置差异的来源。
- `14:12:07`：@cobalt 在看板 #130 报告 G0 配置不符并等待停止；该成员已报告实际 HEAD 与清单哈希。P0/P1 未放行。
- `14:13:10.841`：Director 对本轮发出停止命令，原生响应和独立读回均为 `stopped`，看板 #131 留有停止原因。启动至停止共 343.835 秒（5 分 43.835 秒）。停止后的名单显示 @quartz、@prism、@cobalt 均为 `idle`，各 0 个在途作业；本轮登记作业为 0，未见本轮启动的直接研究核验回执。
- `14:15:27`：保存[卡面与实际启动／停止回执](checks/swarm_g0_receipt.json)。此时应用读回非订阅 token \$0.329857、按量计算 \$0；为读回时点的估算，非最终账单。
- 停止后，Director 逐一只读核对三个成员工作树：均干净、实际 HEAD 均为 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`，各自运行包内 `verify_inputs.py` 都通过 186/186，清单 SHA-256 与启动前一致。该核对属于止后交接，未回记为运行时已放行。
- 启动尝试因 G0 阻塞结束。A0/B0/C0 与 A1/B1/C1 的任务均为 `pending`；三项新命题继续为 `open`。未产生本轮规范稿、新证明或交叉审稿。

首次停止状态为 `stopped`。当时 Director 只做交付整理，记录已封存在 `outputs/CKD_EXACT_REFINEMENT_RESULTS_20261207T061610787149Z.zip`。

`14:15:42.911` 生成检查点 `outputs/CKD_EXACT_REFINEMENT_CHECKPOINT_20261207T061542911098Z.zip`（启动后约 8 分 16 秒）。已读回 ZIP、两个账本、三份交付文档及其本地引用，核对 `pending`、`open` 和 `stopped` 与记录一致。

## 用户授权恢复 · 2026-12-07

- 用户消息 `msg_e53fd577` 批准放宽时限、取消费用上限，并要求开工。看板 #132 已对现有三名成员改派 A＝@quartz、B＝@prism、C＝@cobalt，先做 A0/B0/C0。首次准备卡的 120 分钟、费用预设和原成员映射由本次授权覆盖。
- `14:20:31.488`：同一原生 Swarm 恢复（#133），读回 `running`。以此次恢复为研究计时起点，硬截止 `20:20:31.488`，非订阅 token、按量计算均无费用上限。仍使用本机 CPU，登记作业与直接核验合计最多两项并行。
- 原生 Director 检查间隔已读回 15 分钟，首次预定 `14:35:31.509`。三名成员本轮进入工作状态。恢复后第 110 分钟为 `16:10:31.488`，在此之前打当轮检查点；先释放已核前提，再推进三项 P1，最终实证和独立审核齐备即可提前收尾。
- E12 起始核对：账本中 19 条既有 `checked`／`refuted` 记录的证明源文件及审稿文件 SHA-256 均与账本匹配。A0/B0/C0 的执行状态更新为 `running`，新命题的数学状态待本轮证据。
- 第一次定时检查：C0 提交 `9d32bd7`，共享正文与提交一致（#134）。Director 独立重推均匀白化球的低谱质量、真实二阶矩和倒幂递推，在 [依赖核对](reviews/C0_L4_dependency_review.md) 记录实际受审版本。#137 放行 C1 使用该部分和同一单位盘短步上界；C0 全稿仍走非作者审查。
- `14:49` 检查：C1 正在推导并已在成员工作树写出有理区间脚本和证书草稿，待正式提交及非作者复核。A、B 的首次恢复回合分别有 27.7、27.5 分钟无可见更新，两工作树仍干净且无规范稿，B 的记录有反复工具参数截断。#138 已缩短 A0/B0 交接并要求直接交稿；仅中断这两个停滞回合，原生回执为 `interrupted`。#138 已触发两位的新回合并读回 `running`。C1 的回合未中断，项目登记作业仍 0。
- 后续检查：C1 实际提交 `379004a`（#139），正文、脚本和证书三份共享文件均与提交一致；Director 在共享根运行 `python -B results/C_L3_L4/check_c1_envelope.py --check results/C_L3_L4/c1_certificate.json`，成功重算出完全相同的证书。状态 `proved_candidate`，待跨模型独立审查。A 仍无稿时，Director 补位提交 A0 `424b7df`，共享正文 SHA-256 `fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547`；#141 指派 C 对该版本审查，并放行 A 用既有审核前提做 A1。
- `15:05:55.962`（恢复后约 45 分 24 秒）运行 `python scripts/pack_results.py --checkpoint`，生成 `outputs/CKD_EXACT_REFINEMENT_CHECKPOINT_20261207T070555962384Z.zip`。已读回 ZIP、A0、C1 证书与账本，当前研究仍在运行。
- #142：@cobalt 对 `424b7df` 的 E05、E06、E10 和物理扩张见证给出独立逐式通过；审查提交 `b213f1a`。正文、审查与各自提交字节一致。A0 执行状态 `done`；成稿时按审查意见明确相对误差沿整个非零标签集合取极限、REC-10 的实窗口记号。
- 约 `15:18`，B 尚无稿，Director 补位交 B0 替换稿和 B1 解析候选，提交 `5d9d6ca`、B0 正文 SHA-256 `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c`、B1 正文 SHA-256 `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a`。B1 对同一单频圆给出全前缀严格更小的传播常数，#143 指派未参与本轮推导的 @cobalt 验证。B 的旧 B0 会话逾 24 分钟无更新且工作树干净，已中断该回合以交接 C0/C1 审查。
- #144：@cobalt 对 B1 `5d9d6ca` 的全前缀严格传播界、适用范围和整数调度逐式通过，复核提交 `2d624e9`，共享正文和审稿均与各自提交字节一致。B1 记 `checked`；同一审查对 B0 仅独立通过 E08 一般步长和谱半径余量，其余按实际参与范围另审。
- 后续检查：A 工作树无 A1 产物，Director 补位提交两频完整证明 `606bd20`，正文 SHA-256 `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`。得到全 N 可见 HS 界、充分整数和给定小除数下的平方 HS 率，记 `proved_candidate`。#145 指派 @cobalt 独立审查两频新增部分、@quartz 核对 B0 非本人参与的勘误；A 旧回合逾 28 分钟无更新且工作树干净，已中断以交接审核。
- `15:32:27.745`（恢复后约 72 分钟）生成更新检查点 `outputs/CKD_EXACT_REFINEMENT_CHECKPOINT_20261207T073227744956Z.zip`。212 个条目、A1 候选与 B1 签核的账本和哈希已读回。Swarm 当时继续运行，停止状态仍待实际回执。
- #146：@cobalt 按提交 `606bd20` 核对 A1 的两频新增证明并通过，审稿提交 `3980c80`。正文与审稿的共享文件均与提交一致，A1 更新为 `checked`。
- Director 回合中断时，原生 Swarm 仍在运行。`16:18:10` 补完 C1 独立验算，0.697 秒退出 0，有理幂比较与前一整数检查覆盖 56 条分支。C0/C1 的同版本非作者审查提交 `682b338`，见[审查](reviews/C0_C1_review_director.md)与[核验回执](checks/c1_independent_certificate_check.json)。B 预定的跨模型审查未收到；分开记录实际非作者核对与计划安排。#147 指派剩余 B0 写回对应核查。
- `16:23:43.344` 生成更新检查点 `outputs/CKD_EXACT_REFINEMENT_CHECKPOINT_20261207T082343343812Z.zip`。已读回 216 个条目，并核对 A1/B1/C1 的证明和审查哈希及 C1 独立整数回执。

## 中断后的正式交付核对

- 看板 #148–150 补齐 B0 同版本证据。@quartz 对 E01、E02、系数重排、E04 提供独立意见，参与过的传播常数和锐性沿用输入中独立的 A.3–A.4 补证；@cobalt 核对整稿写回、直流与大容差分支，E08 独立意见见 B1 审稿末节。B0 已验收。[审查版本索引](reviews/README.md)
- 16:38:40 按共享解压根重新运行输入校验，186/186 项匹配，哈希与准备提交一致。逐字节对照了 16 份 Git 保存的正文、审稿、脚本和回执，以及另两份离线审稿；读回两个账本、报告、后续任务及其本地引用。22 条 checked／refuted 记录的证明与审稿 SHA-256 核对通过，六项首轮任务为 done，八项后续命题保持 open。
- 原定 C0/C1 跨模型审查的回合在应用重启时中断。恢复后继续原指派，并由已交 B0 审查的 @quartz 备查。Director 的非作者解析复核和独立整数核验已保存，见[审查](reviews/C0_C1_review_director.md)与[数字回执](checks/c1_independent_certificate_check.json)。
- director_finalizing。正式结果包须在本轮停止状态读回后生成。
- 停止前读回 C 线审查目录和成员交接。@prism 未交审查回执，@quartz 的备查回合因工具参数未能解析而未交审查。正式交付采用已入账的 Director 非作者复核和独立整数验算。
- 北京时间 16:41:31.387，本轮停止。距用户授权恢复约 141.00 分钟。控制响应和独立读回均为 stopped，三位工作成员均空闲，各 0 个在途作业，项目登记运行和排队均为 0，项目没有运行或暂停中的 Swarm。Director 随后保存回执、复核文件并打包。[停止回执](checks/swarm_stop_receipt.json)

## 停止后的跨模型补审

- 用户明确要求补齐 C0/C1 跨模型签核后再作正式交付。17:01:33 记录审查交接。把两份完整固定版本的正文直接交给 Gemini Neon，审稿会话 chat_2b5192be-72dc-99bb-b55a-08403a9bdcfd，逐式复核并返回通过条件或首个缺口。此次只读审稿沿用已经停止的研究轮次及原结果。
- 将生成于补审之前的 CKD_EXACT_REFINEMENT_RESULTS_20261207T085430719804Z.zip 重新标为 CKD_EXACT_REFINEMENT_PRE_CROSS_REVIEW_20261207T085430719804Z.zip，SHA-256 e5b9b83a6937721a5149677a931859d6723176ce429e2fdf88e4649a88069bac。摘要、账本和正式包待签核后一起更新。
- 17:31:53 归档现有成员 @quartz 的 C0/C1 跨模型回执 msg_b4221e7c。两份原稿均获得 PASS 意见。Director 核实实际受审字节，订正回执中的壳范数阶乘化简、投影次序、C1 曲线常数和比较口径。四项订正已发回原审稿人确认。[跨模型审查](reviews/C0_C1_review_quartz.md)
- 17:40:38 收到同一 Opus 审稿人的订正确认 msg_2b321ff8。C0 的投影次序和球壳范数、C1 的曲线起点常数和同域比较均以订正后的论据归档。C0 与 C1 的 PASS 判定保留。两份受审原稿、作者证书及脚本的哈希重新核对一致。已更新六项首轮任务的验收状态，并登记跨模型回执及独立数值证据。[审查及订正](reviews/C0_C1_review_quartz.md)
- 17:42:02 项目研究组读回 stopped，登记核验 0 在跑、0 排队。@quartz 的签核回合已结束。备用审稿会话仍显示进行中，已发送结束当前回合的通知，名下为零项登记作业。

stop_status: stopped
