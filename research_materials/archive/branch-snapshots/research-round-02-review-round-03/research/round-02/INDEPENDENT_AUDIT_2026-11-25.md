# CKD Round 02 — 独立复核与研究经理验收（2026-11-25）

> 机密：未投稿论文。评估材料：`CKD_R02_RESULTS.zip`，外附 `ROUND_02_REPORT.md`、`claim_evidence_table.md`、`paper_candidates.pdf`、DeepSeek 自评。**此文不是数学合作者的最终同行审查。**

## 1. 输入和程序复核

- Round 02 ZIP: SHA-256 `f7cae64d31931c744259de148c36a0f4ce5cb26d593e80331422a2123cc3805b`；压缩包含 74 个成员；内部 `results_manifest.json` 校验 73 个文件均匹配；附带 3 份外部材料均与 ZIP 内版本逐字节相同。
- 独立复制/运行 A: 50/50，B: 45/45，C: 50/50，D: 29/29，E: 20/20，D4 复核 19/19，均 exit 0。记录见 `local_script_audit.json`。**这些只证明程序复跑，不代表全称定理成立。**
- Agent 已交付 20 页论文候选稿、60 条 claims（其中 `proved` 47），但 12 条未经过其独立二次审核；`paper/` 未被 Agent 修改。论文 PDF 第 13 页新增了“预测残差下降，而算子误差不归零”图。

## 2. 已有的可信实质成果（需保留正确条件）

1. **A / 固定点与归一化**：写清固定点是下三角方程的唯一解；`\Phi(v)=\frac12\|Av-b\|^2` 的极小点具有同义反复性质，原更新通常不是这个目标的梯度流；`\tau=0` 共线命题有必要性条件；原稿 Eq. (7) 的 `1_{s<t}` 对角排除正确。
2. **B / Corollary 2**：重用原稿 Appendix A.1 的 Q/K/V 构造，补显式条件 exact prepared tokens、source-only unnormalized exponentials、`\eta=1`、`\ell=T`；每个 T 对应一个 T 层构造，参数与未知 Q 无关，条件范围清晰。需特别说明：该陈述不是“固定深度标准 softmax Transformer 的预测一致性”。
3. **C / 二阶共享几何**：同一个 `G_\tau` 的正交伴随族；未缩放轨迹与单位能量轨迹的核分数、残差预算不同，不能只乘一个尺度把两个算法输出互换。
4. **D / 激励条件**：平均协方差正定不足以保证顺序投影恢复；滑动窗口 Gram 均匀下界是恢复的充分条件（具体显式常数仍需审核）；非必要性有例子。不得概括为“经典 PE 不足”。
5. **E / 论文材料**：已形成可编辑的英文候选 LaTeX、Claim–Evidence 表、图和失败记录。大部分内容不应直接进入主文。

## 3. 本轮额外独立发现的证明/陈述风险（Round 03 P0）

### F3-01 — PE-2 对“任意无限重排”不变：**错误**

出处：`E_paper_integration/paper_candidates.tex` Theorem 4.1(f)，proof Appendix A.3(f)，`claim_evidence_table.md` D6-23。

`S_T=\sum_{t\le T}u_tu_t^\top` 仅对**同一个有限前缀内部的重排**不变，不能对无限序列做任意重排而保持 Cesàro 极限。例如在 `R^2` 中，序列 A 交替 `e1,e2`，有 `S_T/T→I/2`；序列 B 在 `t=2^k` 才出现 `e2`，其余为 `e1`，有 `S_T/T→e1e1^\top`。二者都具有无限多个 `e1,e2`，属于同一个可数无穷多重集，但 PE-2 结论不同。

**修复**：把命题限于“固定 T 内的排列”，或限定允许的有限支撑重排；对无限前缀和极限单独表述。不应据此推论“所有顺序中的恢复只取决于排列”。

### F3-02 — q 的“条件数上界”：**不成立（所用 μ 可以是任意保守下界）**

出处：`paper_candidates.tex` Theorem 4.2 及 proof Appendix A.3。

已证的主界可保留：`q(\mu)=\sqrt{1-\mu/(4L^2)}`。但候选文本在没有 `\mu=\lambda_{min}(G)` 的条件下，推出
`q\le\sqrt{1-1/(4m\operatorname{cond}(G)L)}`。

反例：`m=2,L=2,G=I, \mu=10^{-6}` 是合法的 PE-3 下界，`q(μ)≈0.999999969`，右侧约 0.968246；不等式反向。原因：`\lambda_{min}(G)≥\mu` 不能推出 `\mu ≥ L/(m\operatorname{cond}(G))`。

**修复**：删除该条，或用真正一致的 `\mu_*:=\inf_t\lambda_{min}(G_{t,L})` 并附加统一条件数上界后重新证明。

### F3-03 — 周期轨道缺口为零的“degree-one sector 包含”判据：**证明无效，必要性过强**

出处：`paper_candidates.tex` Proposition 5.4 与 Appendix A.4。作者说 `B_Q` 秩 d，因此它在 2d 维 degree-one sector 上**单射**。该推理错误：`B_Q: R^{2d}→R^d` 秩 d，存在 d 维核。

正确的抽象充要条件是 `W_g(I-P_V)=0`，等价于 `\operatorname{ran}(W_g^*)\subseteq V`，并不一般要求**全部** degree-one sector 包含于 V。基本线性代数反例：`H=R^2, V=span(e1), W_g=(1,0)`，残余缺口为 0，但 degree-one sector 不是 V 的子空间。**注意此反例只否定不当的一般逻辑，尚未证明伴随-指数核特殊族中的最终等价命题为假**；应独立检查其特殊性，不能无证明保留。

### F3-04 — 同一个命题在 claims.py 与 LaTeX 的算子维度冲突

`E_paper_integration/claims.py` 的 D6-57 写 `E_t→λ w w^T`（2×2），实际标量 AR(2) 的 `E_t` 为 1×2 行向量；候选 LaTeX 中用的是 `E_t→λ w^T`，后者经独立数值检查正确。统一机器表与正文，并复审第 1 轮对余弦/下界常数的中间符号。

### F3-05 — “任意固定深度均不精确”有机会更严格证明

`Proposition 6.3` 当前用非零的 `(I-L)^\ell` 和**任意初始向量**说明幂零阶数，但 Theorem 6.1 实际固定 `v^0=0` 且目标来自受限的正交伴随轨迹；不能不加说明地用任意向量完成该结论。可构造真实族内证据：`Q=I, x_t=a` 常数，`a=1/\sqrt{2(1+\tau)}`，`|\tau|<1`；此时 `p_t=(a,a)` 已单位 `G_\tau` 能量、`L` 为下三角全 1、`v^*=(0,a,a,...)`。对任意固定 `\ell≥1`，取 `T=\ell+2`，从零预测槽经过 `\ell` 层，最后位置误差幅度恰为 `a`（符号随 \ell 交替）。应写成有真实观测数据的全称反例，而不是仅靠“存在任意向量”的证明。

## 4. 额外写作范围检查

- 必须区分“有一个固定深度网络”与“每个 T 都可建立 T 层网络族”。目前 Corollary 2 是后者。
- 必须区分 unnormalized exponential heads 与 row-softmax 的实际迭代；前者的 T 层精确终止不能直接给后者。
- `Thm 2` 的预算恒等式需要 `y_t=W_g\phi_t` 的 exact realizability 和 `\kappa_t>0`、`W_0=0`，原稿假设应显式补齐。
- 单个示例 `9/7` 属 raw homogeneous linear kernel；`0.487...` 属 source-normalized 另一条 AR(2) 轨迹，二者不能当作同一个对照。
- Round 02 新造的 PE、优化与几何推论不是自动 novelty。需要针对 Sander/Peyré 2025、Haller/Szwarc 2005、Kaczmarz Linear Attention 2026 等正式定位。
- 核查当前稿 Fig.1 和 Table 1 的重现实验；旧 R01 的 Product CKD benchmark 不是自动支持本稿的新算法。

## 5. 审核结论和下一步验收门槛

**可保留的进展**：Corollary 2 的具体验证与条件化版本；两个尺度下的统一残差预算；Fig.12 的明确分离现象；归一化固定点机制。**需要返工**：F3-01/02/03/04/05 与 Task D/R01-B 未经独立复核部分。**暂缓**：噪声、多输出、通用架构扩展、所有未经确认的“首次”声明。

**进入论文前必须达成**：修正所有已经找到的假命题或错误前提；关键命题得到独立复核；每张图有源脚本；每条 claim 明确核、算法、层数、预处理与假设；完成最近邻逐文对照。

本次新发现的反例代码与运行 JSON 随 Round 03 离线包提供。用户只需将下一轮结果 ZIP 返回 ChatGPT，仓库与 LaTeX 修改由 ChatGPT 负责。