# ROUND 01 — 论文源码基线与核心数学审计

**状态**: assigned; **执行者**: 用户本地 DeepSeek agent; **审核者**: ChatGPT，必要时数学合作者。**时间定位**: 2026-11-24。  
**目标**: 保持已有论文内容不变，取得可检查、可复现的第一轮数学任务结果。此轮不做新模型结构探索、大规模训练或论文直接改写。

## 必需输入

- `paper/ckd_two_lag_revised.tex` 与 `paper/sections/`、`paper/references.bib`、`paper/data/`（由用户本地导入，见 README）
- 既有稿件重点：Lemma 1, Proposition 1, Theorem 2, Proposition 3, Theorem 3；引用原稿内部 label，不要凭记忆重命名。
- 旧 Fig.12 复核材料可由用户另附；**缺少原始脚本时禁止声称已复现**。

## Task A（P0）: Lemma 1 与归一化语义审计

证明并清晰区分：
```
A[t,s] = 1_{s<=t} d_t K(p_t,p_s) c_s
κ_t=K(p_t,p_t)>0, d_t>0, c_t>0
```
(a) 固定点的有效目标 `h_t=κ_t c_t y_t`；(b) raw / row(raw) / source / row(source) 的固定点及有限深度差异；(c) 当源校正进入指数 score 时，两头 softmax 分母如何由 diagonal=0 与匹配 BOS 保证一致；(d) 对具有负核值的线性核不能未经证明直接套 softmax。

**交付** `research/round-01/A_normalization/{statement.md,proof.md,checks.py,results.json,limitations.md}`。

**验收**: 精确写出 fixed point 方程；至少一个小型矩阵检验固定点不随正行缩放变化且有限深度可以不同；逐个核对原稿的记号与因果指标 `s<t`。

## Task B（P0）: Fig.12 的算子不恢复命题

考虑标量 AR(2)：
```
x0=3/10, x1=1
x_{t+1}=(6/5)x_t-(1/5)x_{t-1}
p_t=(x_t,x_{t-1}), y_t=x_{t+1}
W0=0, W_t=W_{t-1} + (y_t-W_{t-1}p_t)p_t^T/||p_t||²
W_*=(6/5,-1/5)
```
独立证明：(a) 轨迹有界及前两个输入满秩；(b) 逐次预测残差趋于零；(c) 累计加权残差预算有限；(d) 存在严格正的算子误差下界，候选式为 `364/(545 sqrt(2))`（必须独立验算，不能直接相信）；(e) 对冻结最终估计重新查询早期方向，解释为什么会有误差。

**交付** `research/round-01/B_operator_gap/{statement.md,proof.md,verify_exact.py,verify_numeric.py,results.json,limitations.md}`。

**验收**: 不能以有限图像代替无穷时间证明；用有理数或符号计算核对重要常数；区分历史数据可辨识与在线算法算子恢复；说明此例不在 Theorem 3 的正交族内。

## Task C（P1）: Theorem 3 几何结构与推论审计

验证：
```
C=[[A1,A2],[I,0]]
Gτ=[[I,τI],[τI,I]], |τ|<1
CᵀGτC=Gτ ⇔ A2=Q∈O(d), A1=τ(Q-I)
```
然后独立检查：
(a) (C^TC=I) 是否强迫 (A_1=0)；(b) 相同 (G_τ) 对所有 (Q) 的共享范围；(c) 初始能量归一化后的常 self-kernel；(d) 候选恒等式 (B_QG_τ^{-1}B_Q^T=I/(1-τ²))，其中 (B_Q=[τ(Q-I),Q])；(e) 由此导出的残差预算需要哪些初值尺度、核温度和特征表示假设；(f) 哪些可能只是经典正交结果的坐标变换，不可夸大 novelty。

**交付** `research/round-01/C_shared_geometry/{statement.md,proof.md,check_blocks.py,results.json,limitations.md}`。

**验收**: 每个推导注明维度、符号与适用条件；采样 d=1,2,4 和 τ 近边界做 sanity check；说明该族不是所有二阶系统。

## 禁止与边界

- 不改 `paper/`，不改原始 CSV，也不要用代理自动重写摘要和结论。
- 不把旧 Product CKD 的结果冒充新稿 source-normalized CKD 结果。
- 不把 `∑ ||r_t||²<∞` 偷换为算子恢复或尾部 (O(1/T))。
- 不把行归一化当作 source normalization。
- 缺乏实验数据时说明“未复现”，不可合成看似真实的表。
- 未经审查不提出“已解决/ICML 足够创新”的结论。

## 汇总交付

`research/round-01/ROUND_01_REPORT.md`：每个任务 status（proved / conditional / refuted / blocked）、所核验的原稿 label、结论一句话、文件路径、可复现命令、论文候选位置与需要数学合作者判断的事项。

成功标准是 **可信证据 + 清晰问题边界**，不是必须证明所有候选式。
