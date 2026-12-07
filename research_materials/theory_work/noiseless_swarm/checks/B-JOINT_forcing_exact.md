# B-JOINT 非周期轨道的强迫项核验

取实际二阶系统 $x_{t+1}=(6/5)x_t-x_{t-1}$、$Z_1=(1,0)^\top$、$G=\begin{pmatrix}1&-3/5\\-3/5&1\end{pmatrix}$。白化伴随矩阵为旋转，初态在对应平面内的幅度为一，旋转角满足 $\cos\theta=3/5$。若 $e^{i\theta}$ 是单位根，则 $2\cos\theta=6/5$ 是有理代数整数，理应为整数。故此算例的轨道闭包是整个圆。其 Haar 归一化卷积在一次模式上的特征值为 $\lambda=I_1(1)/I_0(1)$。

令 $A$ 为 matched row(source) 含对角的下三角归一化矩阵，$A_<$ 为其严格下三角部分。守恒使各列的 source 自核校正因子相同，因此 $A$ 可直接对正的核权重逐行归一化。对零初值、单位层步长，直接计算 $v^{(\ell+1)}=v^{(\ell)}+A_<y-Av^{(\ell)}$。另从 $R^{(0)}=0$ 递推

$$
R^{(\ell+1)}=(I-A)R^{(\ell)}+\operatorname{diag}(A)y+q^\ell(\lambda I-A)y,
\qquad q=1-\lambda.
$$

两边在每个位置比较 $y-v^{(\ell)}$ 与 $q^\ell y+R^{(\ell)}$。第一位置有 $A_{11}=1$ 且没有历史标签，直接层更新保留物理残差 $y_1=6/5$。删除强迫式的对角项会在第一次比较时给出零残差，用作符号及首槽的对照。

计算中，$G$ 内积全为有理数且在 $[-1,1]$ 内。指数用 16 阶 Taylor 多项式及误差上界 $3/17!$ 包络。$I_0(1)$ 和 $I_1(1)$ 各取八项，以首个省略项乘几何尾常数 $4/3$ 界定剩余项。区间端点以整数运算向外取整到 $10^{-12}$ 网格。脚本比较八个位置、四层的差值区间，要求它们包含零且宽度小于 $10^{-7}$，并检查删去首槽自项时的差额大于 $1$。这些检验覆盖一个有限前缀上的强迫式，未使用该频率的全局丢番图常数。

从仓库根目录运行 [run_matched_row_forcing.sh](run_matched_row_forcing.sh)，Windows 可直接执行

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_matched_row_forcing.py
```
