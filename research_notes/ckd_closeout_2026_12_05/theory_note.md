# 源能量校正只改变末槽权重分配：有限步 CKD 命题

本节固定输入、标签、核度量、参数 \((\beta,\eta)\) 与四步更新，仅比较两个 CKD 参照的分数规则。记

\[
z_j=[x_j,x_{j-1}]\in\mathbb R^8,\qquad
G=\begin{bmatrix}I_4&0.4I_4\\0.4I_4&I_4\end{bmatrix},\qquad
K_{ij}=z_i^\top Gz_j,\qquad E_j=K_{jj}.
\]

两种权重均作含对角的因果行 softmax：

\[
W^{\mathrm{src}}_{ij}
=\frac{\exp\{\beta(K_{ij}-E_j)\}}
{\sum_{\ell\le i}\exp\{\beta(K_{i\ell}-E_\ell)\}},\qquad
W^{\mathrm{raw}}_{ij}
=\frac{\exp(\beta K_{ij})}
{\sum_{\ell\le i}\exp(\beta K_{i\ell})},\quad j\le i,
\]

其余位置为零。这里 `row(source)` 与 `row(raw)` 的区别是是否扣除**源槽能量**，并非行 softmax 与列 softmax 的区别。两者使用相同的标签矩阵 \(Y\)，遵循

\[
V^{k+1}=V^k+\eta\{\operatorname{tril}(W,-1)Y-WV^k\},
\qquad V^0=0,\qquad k=0,1,2,3.
\]

## 命题：历史等价、末位 odds 与四步输出差异

设 \(T\ge2\)，所有分数与参数有限，且所有严格历史槽满足 \(E_j=1\)（\(j<T\)）。则有以下结论。

**（一）历史行完全相同，末行在给定历史来源后的条件权重相同。** 对所有 \(i<T\)，有 \(W^{\mathrm{src}}_{i,:}=W^{\mathrm{raw}}_{i,:}\)。定义

\[
S=\sum_{j<T}\exp(\beta K_{Tj}),\qquad
p_j=\frac{\exp(\beta K_{Tj})}{S}.
\]

末行分别可写为

\[
W^{\nu}_{T,:}=\big((1-a_\nu)p^\top,\ a_\nu\big),
\qquad \nu\in\{\mathrm{src},\mathrm{raw}\},
\]

其中

\[
a_{\mathrm{src}}=\frac{e^\beta}{S+e^\beta},\qquad
a_{\mathrm{raw}}=\frac{e^{\beta E_T}}{S+e^{\beta E_T}}.
\]

因此，两种规则保持历史槽之间的相对权重 \(p\) 不变，只改变末位自权重 \(a\) 与历史总权重 \(1-a\)。整个权重矩阵的差异为

\[
W^{\mathrm{raw}}-W^{\mathrm{src}}
=(a_{\mathrm{raw}}-a_{\mathrm{src}})
e_T\begin{bmatrix}-p^\top&1\end{bmatrix},
\]

这里 \(e_T\) 是第 \(T\) 个标准基向量，因而该差异至多为秩一，且仅末行非零。

**（二）自权重相对于历史总权重的 odds 满足精确关系。**

\[
\boxed{\quad
\frac{a_{\mathrm{raw}}/(1-a_{\mathrm{raw}})}
{a_{\mathrm{src}}/(1-a_{\mathrm{src}})}
=\exp\{\beta(E_T-1)\}.
\quad}
\]

等价地，令 \(q=\exp\{\beta(E_T-1)\}\)，则

\[
a_{\mathrm{raw}}
=\frac{q\,a_{\mathrm{src}}}{1+(q-1)a_{\mathrm{src}}},\qquad
\frac{1-a_{\mathrm{raw}}}{1-a_{\mathrm{src}}}
=\frac{1}{1+(q-1)a_{\mathrm{src}}}.
\]

特别地，当 \(\beta>0\) 且 \(E_T>1\) 时，raw 的自权重较大、历史总权重较小；当 \(E_T<1\) 时方向相反。若 \(\beta\ne0\)，末行权重不同当且仅当 \(E_T\ne1\)。这不保证最终输出一定不同，因为有限步读出仍可能抵消。

**（三）所有历史状态逐步相同，四步输出差异有精确的末位表达。** 令 \(V_H^k=V^k_{1:T-1,:}\)，\(Y_H=Y_{1:T-1,:}\)。两种规则的历史子矩阵相同，且因果性阻止末位状态反馈到历史位置，所以它们具有相同的 \(V_H^k\)。令

\[
b_k=p^\top(Y_H-V_H^k),\qquad \lambda(a)=1-\eta a.
\]

对任一规则，末位状态 \(u_k=V^k_{T,:}\) 满足

\[
u_{k+1}=\lambda(a)u_k+\eta(1-a)b_k,\qquad u_0=0.
\]

于是四步输出为

\[
\boxed{\quad
u_4(a)=\eta(1-a)\sum_{k=0}^{3}(1-\eta a)^{3-k}b_k.
\quad}
\]

两种参照的末位输出之差精确等于

\[
\boxed{\quad
u_4^{\mathrm{raw}}-u_4^{\mathrm{src}}
=\eta\sum_{k=0}^{3}
\left[
(1-a_{\mathrm{raw}})(1-\eta a_{\mathrm{raw}})^{3-k}
-(1-a_{\mathrm{src}})(1-\eta a_{\mathrm{src}})^{3-k}
\right]b_k.
\quad}
\]

其余位置的四步输出差为零。该表达同时包含历史读取总量的变化和末位自反馈系数的变化；它不是一般意义上的统一输出缩放，因为不同步的历史残差 \(b_k\) 可有不同方向。这个有限步恒等式无需收敛或稳定性假设。它也不推出输出范数、交互幅度或对 Transformer 的拟合误差具有单调变化。

**（四）所有槽能量相同时，两种 CKD 完全等价。** 若另外 \(E_T=1\)，每行 source 分数只比 raw 分数减去同一个常数 \(\beta\)。因此整张权重矩阵相同，使用同一 \(Y,\eta,V^0\) 的所有迭代状态都相同，特别是四步 CKD 输出相同。更一般地，所有槽能量均为同一常数时也成立。对本实验中所有槽能量为 1 的合法轨迹，两种规则无法产生不同的合法端点预测；即使输入是拼接所得，只要末槽仍满足 \(E_T=1\)，也同样等价。

### 证明

对任意 \(i<T\)，允许注意到的所有槽均有 \(E_j=1\)，source 逐行分数相对 raw 统一减少 \(\beta\)，被 softmax 的平移不变性消去。末行的 source 历史未归一化权重为 \(e^{-\beta}e^{\beta K_{Tj}}\)，自权重为 1；raw 的历史未归一化权重为 \(e^{\beta K_{Tj}}\)，自权重为 \(e^{\beta E_T}\)。直接归一化即得到（一）与（二）。将末行权重代入 CKD 递推，历史子矩阵的因果闭合给出公共 \(V_H^k\)，再将一阶递推展开四次即得（三）。（四）由逐行平移不变性和递推归纳得到。证毕。

作为全矩阵表达，任意固定 \(W\) 的四步输出亦精确满足

\[
V^4=
\left(4\eta I-6\eta^2W+4\eta^3W^2-\eta^4W^3\right)
\operatorname{tril}(W,-1)Y.
\]

## 四格诊断的直接推论

记 \(f^\nu_{ab}\) 是 CKD 在输入 \([H_a,c_b]\) 上的末位预测，其中 \(f_{00},f_{11}\) 为合法轨迹端点，\(f_{01},f_{10}\) 为交叉拼接端点；记规则差 \(\delta_{ab}=f^{\mathrm{raw}}_{ab}-f^{\mathrm{src}}_{ab}\)。在上述能量条件下，\(\delta_{00}=\delta_{11}=0\)。因此两种规则的四格响应差必然满足

\[
\Delta\bar H=\frac{\delta_{10}-\delta_{01}}2,\qquad
\Delta\bar P=-\Delta\bar H,\qquad
\Delta I=-\delta_{10}-\delta_{01}.
\]

这里 \(\Delta\) 始终表示 raw 减 source，且
\(I=f_{11}-f_{10}-f_{01}+f_{00}\)。所以两种规则对合法端点总变化 \(f_{11}-f_{00}=\bar H+\bar P\) 的预测完全相同；它们对历史、当前输入和交互响应的任何差异，均来自两个交叉拼接端点。历史和当前主效应的改变必然等大反向，但各自与网络的误差可以因原有误差方向不同而同时增大或减小。

## 解释边界与可用于论文的有限结论

这个命题隔离的是**两个 CKD 参照之间**的确定性差异。改变 source 能量校正，并没有改变已训练 Transformer，也不能恢复其真实注意力分数、头间组合、逐层归一化或内部计算机制。即使 raw 规则在拼接响应上更接近网络，也只能说明该 CKD 参照在这一诊断中的拟合更好；不能据此断言网络使用 raw 规则，或把 source 能量校正认定为网络行为的原因。

在本实验的能量条件下，这项变更只可能改变拼接诊断，不能改善合法轨迹上的 CKD 预测。因此，应把合法与拼接端点分别报告，并把已有数据上的这一比较定位为探索性的参照敏感性检查。末槽能量变化给出了一个精确、可核对的权重差异来源，但没有预先决定其对主效应或交互误差的影响方向。

**可用于论文的表述：**

> 当所有严格历史状态对的核能量均为 1 时，源能量校正与原始点积的因果行 softmax 在历史子矩阵及末位对历史来源的条件分布上完全相同。两者仅通过末位自权重与历史总权重的分配发生差异，其自／历史 odds 之比为 \(\exp\{\beta(E_T-1)\}\)。该差异在四步 CKD 中通过历史读取与自反馈的明确系数传播。对所有状态对能量均为 1 的合法轨迹，两种权重及有限步预测完全一致；因此，本对照只能检验人工拼接响应对 CKD 参照定义的敏感性，不能据此识别训练后 Transformer 的真实注意力归一化。

## 实现依据

- [ckd_family.py](sandbox:/workspace/scratch/5d57c90a1df7/research_notes/ckd_ordinary_results_review_2026_12_05/extracted/experiments/ckd_mechanism_fit_20261205/ckd_family.py)：`prepare` 按源列扣除能量；`weights_and_gradient` 使用含对角的因果行 softmax；`transition` 严格下三角读取标签，并以完整因果权重反馈状态。`query` 的末位 source 自分数固定为零，与上述定义一致。
- [CKD_Ordinary_Results_Analysis_2026-12-05.md](sandbox:/workspace/scratch/5d57c90a1df7/reports/CKD_Ordinary_Results_Analysis_2026-12-05.md)：本轮任务、四格响应定义与所有严格历史槽能量为 1 的实验条件。最新揭示标签包含在 \(Y_H\) 中；在比较两种归一化时，必须对每个输入使用同一份完整标签，不能因该标签依赖当前状态而将其冻结或遗漏。

上述等价性是精确算术中的命题；实现中的能量舍入误差会经 \(\beta\) 和有限步递推传播。因此应按固定参数下的数值容差检查等价，不能要求浮点结果逐位一致，也不能脱离参数规模给出统一的机器精度误差界。
