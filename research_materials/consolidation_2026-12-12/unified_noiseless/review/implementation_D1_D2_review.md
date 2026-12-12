# D1/D2 审读记录

审读对象：work/implementation_experiments.md 的 D1、D2。审读日期：2026-12-12。D3 以后的实验数字与归档口径不在本次审读范围。

## 结论

在已写明的 exact prepared token 条件下，D1 的两个无分母指数头逐层等于 source CKD；零分数、零值边界使两个 softmax 分母一致，得到 row(source)。D2 的共享几何、目标范数、source L1 预算、随前缀增长的零初值 \(T-1\) 层构造相容。无需补充新假设或研究任务才能合并。

## 核对项目

| 项目 | 核对结果 |
| --- | --- |
| token 宽度 | \(2d+2d+d+1+1+1+d=6d+3\)，与 D.1 一致 |
| 因果时间移位 | 正头位置 \(s>1\) 的状态键为 \(z_{s-1}\)，值为 \(x_s=y_{s-1}\)，换指标后正好使用 \(j<t\) |
| 负头 | 当前与过去均读取旧预测槽，产生 \(-\eta\sum_{s\le t}q_{ts}v_s^\ell\) |
| 边界 | \(s=1\) 的移位字段直接为零，无需未定义的 \(z_0\)；指数质量为 \(1\)、值为零 |
| source softmax | 负头自项质量 \(q_{tt}=1\) 与正头边界质量匹配，分母均为 \(1+\sum_{j<t}q_{tj}\) |
| raw 边界 | 原稿已正确指出自质量 \(\kappa_t\) 与边界质量 \(1\) 一般不同，不从 source 构造直接推出 raw 双头 |
| 目标范数 | 实际 \(G_\tau\)、\(B_Q=[\tau(Q-I),Q]\) 给 \(\|W_g\|_{\rm HS}^2=d/(1-\tau^2)\) |
| 轨迹缩放 | 输入与标签共同除以 \(s_\tau\)，物理 \(B_Q\) 不变，归一化自核为 \(e\) |
| 学习预算 | 在线零先验下原单位归一化误差平方和不超过 \(ed/(1-\tau^2)\) |
| 层数 | source 无分母、\(\eta=1,V^{(0)}=0\) 时 \(L\ge T-1\) 精确；row(source) 的同固定点不产生相同有限终止结论 |
| 参数量词 | 参数共享于未知 \(Q\)，深度允许随 \(T\) 增长；不声称固定深度处理所有长度 |
| 退化初态 | \(s_\tau=0\) 等价零轨迹，单独处理而不除零 |

## 已直接作出的修正

1. 全部对数自核改成 \(\lambda_s^{\rm self}\)，与精度章下溢符号分开。
2. 将带 \(b_s\) 的边界项解释为直接准备的字段，避免 \(0\cdot z_0\) 的形式掩盖不存在的状态。
3. 在 D2 明确定义 \(\bar z_t,\bar y_t\)，声明该节的特征、自核和输出属于归一化运行。
4. 区分在线零先验 \(W_0=0\) 与层零初值 \(V^{(0)}=0\)。
5. 将 \(T-1\) 层准确限定为 source 无分母指数层，并保留 row(source) 另行分析有限层传播的说明。

没有修改 D3 及其后内容。跨章 C6/C7/C8、NUM-08 的名称由主任务最终组装时统一。

## 可追溯来源

- 同一固定提交 fcf87735d7104f99476d8081290d318a2044ff94 的 theory/07_realization.md，blob 1a7fcd9b8fcc93119245c3d937322fa779b3c198。
- 同一提交 paper/sections/appendix_core.tex，blob 43d03e69b2aa107305f88df20084075220accea3。
- 同一提交 theory/05_geometry.md，blob 027ee13fbff453d7f0a719e5306ecfcc916366b1。
- 同一提交 theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md，blob 466bfc2921c7d49547ae95b61b36e18edee90fa9；对 \(T/T-1\) 与谱余量沿用 B0 E08 修正。
- 上述原字节和完整哈希见 work/foundations_sources/manifest.json；统一证明见 work/foundations_chapters.md 的 F.4、F.7、F.8。
