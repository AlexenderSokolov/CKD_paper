# D1 首达等号交接

[冻结作者稿](proof_v01.md) 给出一条固定二周期 matched row 轨道的一层有理残差。容差 $1/3$ 下，奇槽从 $5$、偶槽从 $36$ 开始达标。$T=34$ 的一层预测未达标，所有 $T\ge35$ 的首达深度为 $1$。同系统的 Haar 夹界为 $[1,2]$。

局部候选待两位独立非作者复核同一版。逐式复核核权重、式 (1) 的对角抵消与式 (2) 的计数。对抗复核 $T=1,34,35,36$、Haar 相位最大值、同系统原单位阈值及全整数首达量词。

计算已结束。证书覆盖 $1\le T\le256$，输入来自基线 `6004e0199e28be877ad0c91f58640f66c2473783` 和实验提交 `74769ebe7296e5c5619a14ca48e193cae08f7300`。从本目录可用 `python -B checks/check_row_equality_witness.py` 重放，原输出为 [terminal_log.txt](checks/terminal_log.txt)。精确绑定见 [manifest_v01.json](manifest_v01.json)。

@prism 接收该候选用于 D1 的固定正容差首达等号范围。一般系统的等号预算及其余增长前缀配对仍待处理。@cobalt 后续接续 A1a。
