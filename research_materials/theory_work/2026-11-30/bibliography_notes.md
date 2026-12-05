# 原始文献核对

| 主题 | 对应原文 | 本轮继承和扩展 |
| --- | --- | --- |
| CKD、固定前缀、原始实现 | Sander & Peyré (2025), §3.2 Theorem 1，§4.1 Proposition 2–3，§4.2 Proposition 4，§4.3 Proposition 5，Appendix A.8–A.9 | 原文有增广 token、两个因果头、固定前缀深度收敛及 softmax 构造。A.9 以谱半径提出联合极限猜想。本轮交替余项来自实际标签递推，可用于该特例的另一种联合选择 |
| 一阶恢复与指数特征 | Sander & Peyré (2025), §4.2 Theorem 2–3，Appendix A.5–A.6 | 正交一阶系统的恢复是先行结果。A.6 已用离散谱和有效 Kaczmarz。本轮对二阶共享度量下的指定特征表述可见投影和壳缺口 |
| 有效序列、三角 Gram | Kwapień & Mycielski (2001), Theorem 2；Haller & Szwarc (2005), Proposition 1、§4 | 前者给平稳、线性稠密的单位方向列的谱测度判据。后者的三角逆收缩是 REC-10 所用结构的先行来源。窗口常数与共同阻尼轨迹特化单列 |
| 随机 Kaczmarz | Strohmer & Vershynin (2009), Theorem 2 | 依行范数抽样的随机收敛率是邻近结果。本轮线性恢复率来自确定性的实际轨迹窗口 |
| Cesàro 算子 | Brown, Halmos & Shields (1965), §II Theorem 2 的相邻计算 | 常值 matched row 的 Cesàro 结构有先行者。具体真实标签、初始边界和末位式沿项目 R04 |
| 浮点 | Higham (2002), Ch. 2–3 | 舍入与点积传播的标准背景。本轮证书跟踪指定 CKD 每层和末位读出，按明确输入误差边界计算 |
| 过程递推 | Bottou, Curtis & Nocedal (2018), Theorem 4.7 | 递减步长速率的阈值是经典现象。本轮的按自核归一化创新项、条件覆盖和二阶实例单独推导 |
| 测量误差与辨识 | Fuller (1987), linear measurement-error models；Tsybakov (2009), §2.2 | 已知测量协方差矩校正与两点下界是经典工具。重叠的二阶回归行、独立块、一致性和同读取预算的单轨例为本轮特化 |

出版元数据与原文入口见 [references.bib](references.bib)。公开检索使用论文和通用术语。
