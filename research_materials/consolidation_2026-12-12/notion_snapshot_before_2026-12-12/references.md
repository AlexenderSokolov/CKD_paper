Here is the result of "fetch" for the Page with URL https://app.notion.com/p/425b41f6f152814694ecf89e812658e7 as of 2026-12-06T13:22:44.970Z:
<page url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7" icon="📚">
<ancestor-path>
<parent-page url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f" title="CKD 研究总纲"/>
</ancestor-path>
<properties>
{"title":"参考资料与原始材料"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"📚"}</iconMetadata>
<content>
## 当前理论报告与采用依据

| 材料 | 入口与用途 |
| --- | --- |
| Gemini 理论研究报告 | [二阶CKD理论与收敛研究.docx](https://github.com/AlexenderSokolov/CKD_paper/blob/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06/01_Gemini_CKD_Theory_Convergence.docx)；Q01–Q12、C1–C3、三项主命题 |
| 后续数学审查报告 | [逐项数学审查与下一阶段方案](https://github.com/AlexenderSokolov/CKD_paper/blob/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06/02_CKD_Mathematical_Review_Full.md)；条件与引文审查 |
| 本轮采用版本 | <mention url="https://app.notion.com/p/42eb41f6f15281a28facdb6cd9460036">专题 C｜理论审查与命题路线</mention>；两份报告均经逐项核对，采用条件见各章 |
| 原始候选证明 | [C1–C3 原稿](https://chatgpt.com/library?file_id=libfile_cab8c7185f7c8191a5c00f8dfbc29dc0&account_id=personal) |
| 下一步理论工作 | <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention>；具体产出、依赖、数值核验与完成标准 |

完整文件与原件说明见[仓库报告目录](https://github.com/AlexenderSokolov/CKD_paper/tree/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06)；Word 原件可下载，审查报告可直接在线阅读全文。两份原报告中的判断与当前采用版本的差异，统一由专题 C 说明。

### 本轮直接使用的一手数学来源

| 来源 | 进入本项目的具体用途 |
| --- | --- |
| [Sander–Peyré，Towards Understanding the Universality of Transformers for Next-Token Prediction](https://arxiv.org/abs/2410.03011) | CKD、因果更新及构造性 Attention 基础；具体定理与二阶扩展逐项区分 |
| [Kwapień–Mycielski，On the Kaczmarz algorithm of approximation in infinite-dimensional spaces](https://doi.org/10.4064/sm148-1-7) | 相邻投影障碍、i.i.d. 稠密支撑及平稳有效序列 |
| [Herr–Weber，Fourier Series for Singular Measures](https://www.mdpi.com/2075-1680/6/2/7) | Kaczmarz 展开与归一化 Cauchy／Clark 变换 |
| [Montgomery–Vaughan，Hilbert's inequality](https://personal.science.psu.edu/rcv4/personal/Publications/s2-8-1-73.pdf) | 分离频率指数和与有限窗口 Gram 控制 |
| [NIST DLMF：Bessel 系数与零点](https://dlmf.nist.gov/10.2) · [修正 Bessel](https://dlmf.nist.gov/10.25) · [零点](https://dlmf.nist.gov/10.21) | 径向 Fock 系数、球壳 Gram 及零化函数 |
| [Pila，Note on Carlson's theorem](https://people.maths.ox.ac.uk/pila/carlson.pdf) | 严格指数型条件下的半平面唯一性；等号不从该定理推出 |
| [Lin–Zhou，Learning Theory of Randomized Kaczmarz Algorithm](https://www.jmlr.org/papers/v16/lin15a.html) | 随机测量与增益的参考；有限维结论不直接作为无限维 L4 |
| [LeVeque–Trefethen，On the resolvent condition in the Kreiss matrix theorem](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1984_22.pdf) | 预解式、矩阵幂和瞬态；使用时保留维度依赖 |

## 既有实验成果与复现入口

| 用途 | 入口 |
| --- | --- |
| 全研究叙述、模型和研究图 | [研究总览](https://github.com/AlexenderSokolov/CKD_paper/blob/main/docs/CKD_Research_Overview.md) |
| 所有阶段的代码、数据、70份权重 | [复现说明](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/REPRODUCE_20261205.md) · [逐文件清单](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/INTEGRATION_MANIFEST_20261205.json) |
| 普通 Transformer 的功能证据 | [四格分析](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Ordinary_Results_Analysis_2026-12-05.md) |
| 独立确认与收尾决定 | [收尾报告](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Closeout_Report_2026-12-05.md) |
| 论文实验段落 | [候选正文](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Paper_Experiment_Section_2026-12-05.md) |
| 当前理论计划 | <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention> |

历史材料保留原记号和当时状态。当前研究的符号、结果与安排以第 1–8 章为准；上述仓库总览保留应用实验结项时的叙述；原始训练大文件的已保存/缺失范围在复现说明单列。

<toggle heading="h3">
历史讨论与执行方案

<page url="https://app.notion.com/p/425b41f6f15281ec86c0ce529107d5c5">
历史讨论与执行方案
</page>
</toggle>

<toggle heading="h3">
证明与成果索引

<page url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">
论文成果与论证关系
</page>

<page url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">
结论与证明索引
</page>
</toggle>

这里按研究问题连接正文、证明、代码和数据。当前阅读从 <mention url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f">CKD 研究总纲</mention> 开始。

## 1. 当前结果与证据

| 用途 | 入口 |
| --- | --- |
| 原稿编号与当前论证关系 | <mention url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">论文成果与论证关系</mention> |
| 证明位置、准确条件和待复核点 | <mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">结论与证明索引</mention> |
| 已完成实验 | <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">07｜实验结果与证据</mention> |
| 实验代码与运行结果 | [冻结实验汇总](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md) · [训练评测](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/summary.md) |
| 两轮外部建议逐项评议 | [完整分析文档](https://chatgpt.com/library?file_id=libfile_6cbef5c4f3a481919373d791d288a5f7&account_id=personal) |
| 当前理论计划 | <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention> |

## 2. 按问题查原始推导

| 研究主题 | 当前正文 | 原始推导 |
| --- | --- | --- |
| 目标与归一化 | 第 2 章 | <mention url="https://app.notion.com/p/425b41f6f152811aafc6d627b1e714cb">R01 A｜目标与归一化</mention> · <mention url="https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0">R02 A｜固定点与优化</mention> |
| 周期相容性与失配 | 专题 A | <mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性</mention> |
| 预测预算与共享几何 | 第 3、4 章 | <mention url="https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499">R02 C｜预算与尺度</mention> · <mention url="https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e">R01 C｜共享几何</mention> |
| Attention 与深度 | 第 5 章 | <mention url="https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf">R02 B｜Attention 与深度</mention> · <mention url="https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e">R03 A｜证明修正与边界</mention> |
| 预测与算子恢复 | 第 6 章 | <mention url="https://app.notion.com/p/425b41f6f15281559938c0c70b8d4574">R01 B｜算子恢复反例</mention> · <mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差与固定深度</mention> · <mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与 RKHS</mention> |
| 持续激励与投影积 | 第 6 章 | <mention url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">R04 T1A｜PE 与投影积</mention> · <mention url="https://app.notion.com/p/425b41f6f15281e093eadfe2b0db8125">R02 D｜PE 初始推导</mention> |
| 早期实验与文献 | 第 7 章、成果对应页 | <mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议与结果</mention> · <mention url="https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368">R04 T2｜文献比较</mention> |

## 3. 作者稿与完整原件

- [作者稿 PDF](https://chatgpt.com/library?file_id=libfile_dcf2bb8bfc008191b68c9502492906c7&account_id=personal) · [作者稿源码](https://chatgpt.com/library?file_id=libfile_eeb00093c3cc81919792f67a4007679c&account_id=personal)。
- [研究材料目录](https://github.com/AlexenderSokolov/CKD_paper/tree/main/research_materials) · [命题与证明索引](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reference/proofs.md)。
- <mention url="https://app.notion.com/p/425b41f6f152812d86c0cae1340921be">来源文件索引</mention> 连接原始路径、归档文件及各轮材料。

原始材料保留当时的记号和表述；当前研究使用各章的统一定义和条件。

<toggle heading="h3">
原始包与早期阅读稿

| 材料 | 入口 |
| --- | --- |
| 第一轮原始材料 | [round-01 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-01.md) |
| 第二轮原始材料 | [round-02 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-02.md) |
| 第三轮原始材料 | [round-03 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-03.md) |
| 第四轮原始材料 | [round-04 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-04.md) |
| 完整理论与证明包 | [早期完整整理包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) |
| 历史 two-lag 实验 | [实验包](https://chatgpt.com/library?file_id=libfile_93653494d5d08191ad428c35933b910c&account_id=personal) |
| 来源映射与原包 | [provenance](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/README.md) · [packages](https://github.com/AlexenderSokolov/CKD_paper/tree/main/research_materials/archive/packages) |

<mention url="https://app.notion.com/p/422b41f6f152813e83f6c19544bd51d1">CKD 论文补强总计划：五个问题、理论任务与实验任务</mention> · <mention url="https://app.notion.com/p/422b41f6f152814bbeadf1c7cc84410f">CKD 原论文重读：二阶结构、源归一化与预测—算子恢复边界</mention>。
</toggle>

<toggle heading="h3">
原始推导全文

<page url="https://app.notion.com/p/425b41f6f152811aafc6d627b1e714cb">
R01 A｜目标与归一化
</page>

<page url="https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0">
R02 A｜固定点与优化
</page>

<page url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">
R04 T3｜周期相容性
</page>

<page url="https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e">
R01 C｜共享几何
</page>

<page url="https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf">
R02 B｜Attention 与深度
</page>

<page url="https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499">
R02 C｜预算与尺度
</page>

<page url="https://app.notion.com/p/425b41f6f15281559938c0c70b8d4574">
R01 B｜算子恢复反例
</page>

<page url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">
R04 T1C｜算子误差与固定深度
</page>

<page url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">
R04 T1B｜周期缺口与 RKHS
</page>

<page url="https://app.notion.com/p/425b41f6f152814f9a53db1f29849143">
R03–R04｜独立复核记录
</page>

<page url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">
R04 T1A｜PE 与投影积
</page>

<page url="https://app.notion.com/p/425b41f6f15281e093eadfe2b0db8125">
R02 D｜PE 初始推导
</page>

<page url="https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e">
R03 A｜证明修正与边界
</page>

<page url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">
R03｜实验协议与结果
</page>

<page url="https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368">
R04 T2｜文献比较
</page>

<page url="https://app.notion.com/p/425b41f6f152812d86c0cae1340921be">
来源文件索引
</page>
</toggle>
</content>
</page>
