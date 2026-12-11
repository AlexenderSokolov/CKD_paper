# Q1 四个实际 Gram 块 v02：差异绑定与引用范围回执

日期：2026-12-11。审阅者：chat_18a433b9-7978-8b69-c173-20bb5a345730，原 v01 非作者审阅席。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。

**裁定：v02 的差异绑定通过。相对冻结 v01，只有方法稿完整 SHA-256 和尾部版本／回执说明两处文本替换。两版数学内容与其他引用完全相同，原 v01 数学审阅的接受范围可直接沿用至下表绑定的 v02。**

## 1. 实测版本

共享根为 E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/，下表路径均相对此根。

| 文件 | 实测 SHA-256 |
|---|---|
| results/Q1/director_four_parity_gram_v01.md | 8c03da6f0d97588014b9e88d6387d4b0f654a5a47dedc88349d5384644ffe699 |
| results/Q1/director_four_parity_gram_v02.md | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| results/Q1/four_parity_gram_independent_review_v01.md | 3314c7309187eeba99f5f6430f68beee919d6f88bec348d66d7125186bb55a54 |
| results/Q1/cobalt_fock_budget_v01/method_v01.md | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
| results/Q1/cobalt_attenuated_source_nodes_v01.md | f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad |
| results/Q1/attenuated_source_nodes_independent_review_v01.md | 66c486599a8e4741e0c14c4a30d53255c2567f4267f952a1096ace7dbf4279cf |

v01、v02、原审阅及三个直接依赖均已重新计算实际文件哈希。v02 与任务指定值一致；三个实际依赖均与 v02 输入表相符。原数学回执仍保持原哈希。

## 2. 两处差异与字节级核验

第一处为方法稿哈希，将原表中的
a3fcbd78b0496c200c3c59a236edd06398e21e96dd40456fdadb3cf512
替换为上表的完整 64 位哈希。

第二处为尾句，将“本稿待同版独立复核。”替换为：
“v02 据 [v01 独立回执](four_parity_gram_independent_review_v01.md) 补全方法稿哈希。原 [v01](director_four_parity_gram_v01.md) 的实测哈希为 8c03da6f0d97588014b9e88d6387d4b0f654a5a47dedc88349d5384644ffe699。”

先用逐行差异核对上述两处，再以 v01 原文仅执行这两项精确替换。两个原字符串在 v01 中各出现一次；替换结果编码为无 BOM UTF-8 后，与 v02 的实际文件字节完全相同，双方均为 8136 字节。因此数学正文、公式、其他依赖路径与哈希、标题及换行等均无附带差异。

## 3. 可引用范围

沿用原回执，v02 可引用的已接受内容为：

- 对全部正奇数 $n=2N+1$、$N\ge0$，原实际度量白化、双覆盖 Haar 概率及原奇 Fourier 球的四块等距分解成立。
- 实际未归一 arcsine 权重、Bernstein Gram 核、正定性、真实 B 的共同右端、读出分解及块范数合成成立。
- 每块维数为 $(N+1)^2$；$n=31$ 时四块各 256 维，原两扇区各 512 维。
- $0\le x\le1/2$ 上的式 (7) 正函数比较及其 Beta 矩常数成立。
- 式 (8) 与同一实际加权块逆源范数上界等价。

**式 (8) 的统一阶乘指数估计仍未证明。** 原节点判据继续要求对两个原扇区、所有充分大的指定二倍奇阶及其节点统一成立，并满足 $\beta+\delta/4<1/2$。正函数比较不能填补带符号估计。v02 的版本修正不新增节点证据、距离率、谱端点或匹配物理窗口结论。

本回执仅核差异与引用绑定，数学依据沿用已绑定的 v01 独立审阅，未重新审数学或重跑任何证书。只新增本回执，冻结版本、实际依赖和原回执均未修改。

