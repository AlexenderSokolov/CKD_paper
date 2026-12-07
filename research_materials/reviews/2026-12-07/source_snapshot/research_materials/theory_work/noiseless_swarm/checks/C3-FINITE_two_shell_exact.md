# C3-FINITE 两壳静态缺口复核

取 $x_{t+1}=x_{t-1}$、初态 $Z_1=(1,0)^\top$ 和 $G=\operatorname{diag}(1,2)$。实际轨道在 $(1,0)^\top$ 与 $(0,1)^\top$ 间交替，标签分别为 $0,1$。白化后的两壳平方半径是 $1,2$。目标算子为 $W_g=(0,1)G^{-1/2}\pi_1$，其 Hilbert–Schmidt 范数平方为 $1/2$。

完整双球壳使用[理论快照 §6.13](../inputs/02_CKD_Current_Theory_Snapshot.md) 的径向 Gram 公式。记其对称矩阵元素为 $a,b,d$，对应参数 $s=r_i^2r_j^2$ 为 $1,2,4$。每个元素的级数为 $\sum_{k\ge0}(s/4)^k/[k!(k+1)!]$。以此求得完整双球壳闭张成的静态平方缺口

$$
\frac12\left(1-\frac{a+d-2b}{ad-b^2}\right).
$$

实际轨道只有两个点，原核 Gram 为 $\begin{pmatrix} e&1\\1&e^2\end{pmatrix}$。代入标签 $(0,1)^\top$，实际采样跨度的静态平方缺口为 $1/2-e/(e^3-1)$。

径向零化多项式 $P(s)=(1-s)(1-s/2)$ 在两个半径上消失。乘以目标一次多项式后，范数平方相对目标增大到 $1+8(3/2)^2+192(1/2)^2=67$ 倍，首项系数保留，因此它给出静态平方缺口下界 $1/134$。

从仓库根目录运行 [run_two_shell_gap.sh](run_two_shell_gap.sh)，Windows 可用以下命令。

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_two_shell_gap.py
```

[脚本](check_two_shell_gap.py)保留指数和径向正项级数的前 16 项，以首个省略项及几何级数界定余项。所有比较使用分数。日志末行给出两种静态缺口的向外取整包络。
