# 首轮开工说明

项目为 CKD_paper。仓库核对基线 `750cd0f4eb2560881828513a13d74d93779d0516`，前一理论提交 `761c1880536f94b68d014fdf7ab9cdd5c0030eb8`。准备分支 `research/ckd-noiseless-prep-20261206`。两份原附件与研究契约固定在 `58c295f7433a8bdfafa5a338c04569e7747d8a35`。启动卡应记录包含本说明的实际基线 HEAD。

本轮产物统一放在 `research_materials/theory_work/noiseless_swarm/`。先读[研究契约](00_scope.md)、[命题表](01_claims.csv)、[任务表](02_tasks.csv)与[两份输入的来源清单](inputs/SOURCES.json)。输入为[无噪计划](inputs/01_CKD_Noiseless_Swarm_Plan.md)和[当前理论快照](inputs/02_CKD_Current_Theory_Snapshot.md)。原始报告见仓库 `research_materials/external_reviews/2026-12-06/`。快照保留近期补证，原理论目录用于追溯来源与复算。

## 工作树验收

每位成员开工前在自己的工作树运行 `git rev-parse HEAD`，读取上面的四份入口文档和两份附件，与启动卡 HEAD 及来源清单的 SHA-256 核对。Windows 可用 `Get-FileHash -Algorithm SHA256`，其他环境可用 `sha256sum`。已产生后继提交时，确认 `git merge-base --is-ancestor 58c295f7433a8bdfafa5a338c04569e7747d8a35 HEAD` 成功，并核实附件哈希。成员在看板发布实际 HEAD 和校验结果；若起点或附件不符，先由 Director 修正再领取依赖该输入的工作。

## 调度与审查

1. 成员 1 认领 A0，先核查共同 HS 表示、L1、固定前缀和 L3 的关键依赖。成员 2 准备 B 的 Haar–Bessel 强迫项，成员 3 准备 C 的物理谱像和截断。并行准备可以先完成待验证引理。
2. Director 尽早指派非作者核实 A0 的重启 L3 及守恒窗口前提。A 有补证时随即派审。每条前提可独立释放。D 所需前提通过后，成员 1 转做 D。剩余 A1 交给先有空档的成员。
3. 每份主证明由非作者逐式检查。后段可采用 B→C、C→D、D→B。Director 在看板指定审稿者与具体提交，记录分歧的首个等式、假设或量词。审查稿写在 `reviews/` 并带命题 ID。
4. A、B、C、D 各自写在 `A_foundations/`、`B_exact_depth/`、`C_visible_rate/`、`D_full_rate/`。成员及时提交，以“命题 ID＋提交 SHA＋路径＋条件／缺口”交接。Director 整合审查后的结果，维护命题表和任务表。

## 卡片与运行窗口

一个 Director 与三个工作成员。建议成员 1 用 GPT-6.2 Astra，成员 2 用 Claude Opus 5.5 High，成员 3 用 Gemini Neon。启动卡以用户最终选择的模型和预算为准。计算选本机，并行上限为 2。直接起的 CPU 核验也计入上限。自动发实验记录可以保留，人工指派审稿覆盖每条数学主张。本轮沿用原生角色，没有额外的 delegate。

时限为 120 分钟。启动后通过已支持的原生检查间隔控件设置并读回 20 分钟，卡片未提供间隔字段。第 100 分钟停止开新题，第 110 分钟前提交汇总和在途任务清单。最早的共同基线核对和需要及时放行的依赖用看板消息处理。

基线验证用 [T3、T4 小复算](checks/README.md)，均已通过本机复跑。指标是可核定的 L1 预算与一致性、L2 可见 HS 界、L3 完整恢复、L4 完整 HS 均方界及 $N(\varepsilon)$，以及固定条件下精确联合 $T,L$ 的界。已知边界包括 C1 的单遍动态失败、单壳静态缺口、source 的有限终止和相同行缩放固定点。保留既有结果，限于必要的复算与定理审查。

第 110 分钟前保存 `FINAL_REPORT.md` 的当轮版本。中文报告写明新增定理、反例或核定缺口、依据、G0–G3 状态及下一项最小任务。未闭合的工作注明首个缺失引理。核心缺口仍在时使用“本轮停止，无噪研究继续”。
