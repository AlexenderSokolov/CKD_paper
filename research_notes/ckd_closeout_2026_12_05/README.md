# 普通 Transformer 的 CKD 补充分析：收尾包

## 先看三份材料

1. `reports/CKD_Closeout_Report_2026-12-05.md`：本轮结果、解释及收尾决定。
2. `reports/CKD_Paper_Experiment_Section_2026-12-05.md`：可并入论文的实验小节，含有限步命题及证明。
3. `reports/CKD_Closeout_Plan_2026-12-05.md`：计算前写定的范围、对照、判读与停止规则。该版本保持原样，完成状态见收尾报告。

决定已经作出：固定参数下的 row(raw) 对照在独立新面板上更差，保留现行 row(source)，本条补充实验线结束。无须为了拿到正结果继续调参或新增实验。

## 包内内容

- `reports/`：计划、收尾报告、实验正文、图的 PNG 和矢量 PDF，以及上一轮分析。
- `research_notes/ckd_closeout_2026_12_05/results/`：两面板原始输入与端点、汇总与逐种子指标、配对 bootstrap、判读结果。
- 同级的 `protocol.json` 与 `execution_lock.json`：固定设计、代码、参数和权重身份。
- `probe.py`、`test_probe.py`：两个 CKD 规则及五项契约检查。
- `run_closeout.py`：旧面板复用、新面板原生推理和不变量检查。
- `summarize.py`：固定统计口径；`render_results.py`：绘图。
- `review/independent_final_review.json`：独立复算与哈希核对结果。
- `theory_note.md`：完整有限步命题及其推论。
- `research_notes/ckd_ordinary_results_review_2026_12_05/extracted/`：上一轮的原始代码、参数和输出，保持原样，供本次追溯。

## 复算已有输出

在包根目录运行：

```bash
cd research_notes/ckd_closeout_2026_12_05
OPENBLAS_NUM_THREADS=1 python3 -m unittest -v test_probe.py
OPENBLAS_NUM_THREADS=1 python3 summarize.py
python3 render_results.py
```

只需要 NumPy、pandas 和 matplotlib。绘图脚本使用 Noto Sans CJK 字体，其他环境可替换字体路径。以上计算使用已有网络端点，不训练或推理网络。

## 从冻结权重重新推理

本轮已经完成全部推理。若为独立复现实验重新运行，需要原来的完整权重与冻结接口：

- [原始模型代码及70份权重](https://chatgpt.com/library?file_id=libfile_4b0d3b688d6881918c70cc9c5d9c6d50&account_id=personal)
- [冻结原生接口及依赖](https://chatgpt.com/library?file_id=libfile_6638bbfdf9308191bf9e3db630c5ff8e&account_id=personal)

按上一轮 `extracted/research_materials/ckd_ordinary_local_20261205/REPRODUCE.md` 保留两包的顶层目录结构，并用 `CKD_INPUTS` 指向解压后的父目录。

`run_closeout.py` 为防止覆盖存档，会拒绝在已存在 `execution_lock.json` 或端点文件的目录运行。独立复现请复制到一个新的工作目录，只在该副本移走 `results/` 和 `execution_lock.json`，保留协议、计划和所有源文件，再执行 `python3 run_closeout.py`、`python3 summarize.py`。这属于复现同一设计，不是增加研究样本或改变参数。

原始归档与本轮文件均有 SHA-256 清单。公开报告中的区间仅反映固定任务族、面板和五个训练种子的重抽结果；两种 CKD 的比较不定位普通 Transformer 内部的注意力规则。
