# 启动前基线复算

以下脚本均在 Git 基线 `750cd0f4eb2560881828513a13d74d93779d0516` 已存在。从仓库根目录逐个运行，读取脚本直接打印的 JSON。

~~~powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
python -B research_materials/theory_work/2026-11-30/verification/check_t3.py
python -B research_materials/theory_work/2026-11-30/verification/check_t4.py
~~~

本机使用 Python 3.14.4 和 NumPy 2.4.6。T3 的 5 例全部通过，覆盖常值 A5 的 source 与 matched row、指定交替轨道的固定 $T$、固定 $L$ 和联合路径。T4 的 5 例全部通过，覆盖投影顺序、线性共享系统、R1 前缀、Fock 壳见证与指定轨道的有限谱矩。

这些是已有测试的复算。B 的联合界、C 的单频可见率及 D 的完整均方率仍按[研究契约](../00_scope.md)验收。
