# 04｜预测误差预算

← [03｜可实现性与周期失配](03_compatibility.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [05｜二阶共享几何](05_geometry.md) →

source-normalized CKD 的预测预算来自一个简单的几何事实：每次更新都把当前算子投影到新标签所确定的约束上。精确可实现时，这次修正消耗的算子误差能量，恰好等于归一化预测残差的平方。

本页先建立这条恒等式，再说明它怎样给出预测一致性、有界 AR(p) 的具体预算，以及初始化和模型误差的影响。共享几何中的常数见 [05｜二阶共享几何](05_geometry.md)，恢复问题见 [06｜预测与算子恢复](06_recovery.md)。


## 预测预算的设定

设 $\mathcal H$ 为实 Hilbert 特征空间，输出空间为 $\mathbb R^d$。输入状态可以是二阶 pair state，也可以是更一般的有限阶状态。记

$$
\phi_t=\phi(p_t),\qquad
K(p_t,p_s)=\langle\phi_t,\phi_s\rangle_{\mathcal H},\qquad
\kappa_t=\lVert\phi_t\rVert_{\mathcal H}^2\in(0,\infty).
$$

source-normalized 权重按**来源位置**归一化：

$$
L_{t,s}=\mathbf 1_{\{s\le t\}}\frac{K(p_t,p_s)}{\kappa_s},
\qquad L_{t,t}=1.
$$

其固定点满足因果三角方程

$$
v_t^*=\sum_{s<t}L_{t,s}(y_s-v_s^*).
$$

本页统一使用**更新前**预测残差

$$
r_t:=y_t-v_t^*=y_t-W_{t-1}\phi_t,
$$

以及在线算子递推

$$
W_0=0,\qquad
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*,
\qquad
\phi_t^*(h)=\langle\phi_t,h\rangle.
$$

$W_t$ 是从 $\mathcal H$ 到 $\mathbb R^d$ 的算子。有限维时它是矩阵，Hilbert–Schmidt 范数就是 Frobenius 范数。初始化的两种作用在 PRED-05 中说明。

本页采用精确可实现性假设：

$$
\exists W_g\in\mathrm{HS}(\mathcal H,\mathbb R^d)
\quad\text{使得}\quad
y_t=W_g\phi_t\quad\text{对每个 }t\ge1\text{ 成立}.
$$

它把标签、特征和比较算子连接起来；含模型误差的情形由 PRED-06 给出相应恒等式。


<a name="pred-01"></a>

## PRED-01｜每一步残差都对应一份能量下降

在上述设定下，对每个有限 $N$，

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2
\le \lVert W_g\rVert_{\mathrm{HS}}^2.
$$

因而

$$
\sum_{t\ge1}\frac{\lVert r_t\rVert^2}{\kappa_t}<\infty,
\qquad
\frac{\lVert r_t\rVert}{\sqrt{\kappa_t}}\longrightarrow0.
$$

每一步预测误差消耗同样多的算子误差能量。证明把 source 更新写成正交投影，再对能量差求和。


<a name="pred-01-proof-1"></a>

<details>
<summary>完整证明：固定点接口、正交投影与能量求和</summary>


**第一步：固定点与在线递推一致。** 从 $W_0=0$ 展开，

$$
W_{t-1}=\sum_{s<t}\frac{r_s}{\kappa_s}\phi_s^*.
$$

因此

$$
W_{t-1}\phi_t
=\sum_{s<t}\frac{\langle\phi_s,\phi_t\rangle}{\kappa_s}r_s
=\sum_{s<t}L_{t,s}(y_s-v_s^*).
$$

令 $v_t^*=W_{t-1}\phi_t$，便得到固定点三角方程。反之，该方程先唯一确定 $v_1^*=0$，再依次唯一确定 $v_2^*,v_3^*,\ldots$；以这些残差构造的 $W_t$ 满足同一递推。因此固定点方程与在线递推等价。对任何包含位置 $t$ 的有限前缀，前 $t$ 个三角方程相同，故同一个在线序列与不同前缀的固定点相容。

**第二步：每个算子均在所需空间中。** 若 $u\in\mathbb R^d$、$\phi\in\mathcal H$，则秩一算子 $u\phi^*$ 的 HS 范数为

$$
\lVert u\phi^*\rVert_{\mathrm{HS}}^2
=\lVert u\rVert^2\lVert\phi\rVert_{\mathcal H}^2.
$$

有限个此类算子的和仍为 HS 算子，故每个 $W_t$ 和 $E_t:=W_g-W_t$ 都具有有限 HS 范数。所有后续能量差都因此良定。

**第三步：精确可实现性给出投影递推。** 令

$$
\nu_t=\frac{\phi_t}{\sqrt{\kappa_t}},\qquad
P_t=I-\nu_t\nu_t^*.
$$

因为 $\lVert\nu_t\rVert=1$，有 $P_t^*=P_t$、$P_t^2=P_t$。它是到 $\nu_t^\perp$ 的正交投影。由精确可实现性，

$$
r_t=y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=E_{t-1}\phi_t.
$$

于是

$$
\begin{aligned}
E_t
&=E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\\
&=E_{t-1}\left(I-\frac{\phi_t\phi_t^*}{\kappa_t}\right)
=E_{t-1}P_t.
\end{aligned}
$$

精确可实现性在这一步给出了投影递推。

**第四步：计算一步减少的能量。** 取一组包含 $\nu_t$ 的正交基。$P_t$ 消去 $\nu_t$ 分量并保持其正交补，所以

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_{t-1}P_t\rVert_{\mathrm{HS}}^2
=\lVert E_{t-1}\nu_t\rVert^2.
$$

也可以把 $E_{t-1}$ 分成 $E_{t-1}P_t$ 与 $E_{t-1}(I-P_t)$ 两个 HS 正交分量，得到同一个勾股恒等式。再用

$$
E_{t-1}\nu_t=\frac{r_t}{\sqrt{\kappa_t}},
$$

便得到

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_t\rVert_{\mathrm{HS}}^2
=\frac{\lVert r_t\rVert^2}{\kappa_t}.
$$

**第五步：望远镜求和。** 对 $t=1,\ldots,N$ 求和，中间能量项相消。$E_0=W_g$，故

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert E_N\rVert_{\mathrm{HS}}^2.
$$

右侧不超过初始能量。左侧是非负项的单调部分和，因而收敛；收敛级数的通项趋零，得到加权残差结论。证明完毕。

### 仿射约束的投影解释

同一个 source 更新也是把 $W_{t-1}$ 正交投影到仿射集合

$$
\{W\in\mathrm{HS}(\mathcal H,\mathbb R^d):W\phi_t=y_t\}.
$$

其修正量 $r_t\phi_t^*/\kappa_t$ 使约束恰好满足，而且与所有满足 $H\phi_t=0$ 的可行方向 HS 正交。raw 更新对应约束 $W\phi_t=\kappa_ty_t$，两种目标的关系见 [02｜目标与归一化](02_targets.md)。


</details>



<a name="pred-02"></a>

## PRED-02｜有界自核把预算转成预测一致性

在 PRED-01 的条件下，再假设

$$
\kappa_{\max}:=\sup_{t\ge1}\kappa_t<\infty.
$$

则

$$
\sum_{t\ge1}\lVert r_t\rVert^2
\le \kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2,
\qquad
\lVert r_t\rVert\longrightarrow0.
$$

证明只需用自核上界比较两种平方和。


<a name="pred-02-proof-1"></a>

<details>
<summary>完整证明：从加权预算到残差趋零</summary>


对每个 $N$，

$$
\sum_{t=1}^{N}\lVert r_t\rVert^2
=\sum_{t=1}^{N}\kappa_t\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

取单调极限可得非加权平方和有限；非负可和数列的通项趋零，故残差趋零。


</details>


自核上界把加权预算转成通常的预测误差预算；一般正自核对应的结论是 PRED-01 的 $\lVert r_t\rVert/\sqrt{\kappa_t}\to0$。

### 前缀平均误差

记 $C=\kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2$。有限前缀有

$$
\frac1N\sum_{t=1}^{N}\lVert r_t\rVert^2\le\frac CN.
$$

前 $N$ 个位置的最小平方误差也不超过 $C/N$。最后位置的 $\lVert r_N\rVert^2\le C/N$ 或几何速率需要额外的轨迹结构；持续激励下的结果见 [06｜预测与算子恢复](06_recovery.md)。

### 有限层输出的误差分解

本页的 $r_t=y_t-v_t^*$ 使用三角系统的精确固定点。若实际网络只有 $\ell$ 层，

$$
y_t-v_t^{(\ell)}
=(y_t-v_t^*)+(v_t^*-v_t^{(\ell)}).
$$

第一项由预测预算控制，第二项由 [07｜Attention 实现与深度](07_realization.md) 的矩阵幂和实现条件控制。两部分合起来给出有限层输出的误差。


<a name="pred-03"></a>

## PRED-03｜有界 AR(p) 的仿射核预算

设状态和目标满足

$$
\zeta_t=
\begin{pmatrix}
x_t\\x_{t-1}\\\vdots\\x_{t-p+1}
\end{pmatrix}\in\mathbb R^{pd},
\qquad
y_t=x_{t+1}=\sum_{j=1}^{p}A_jx_{t-j+1}=B\zeta_t,
$$

其中 $B=[A_1\ \cdots\ A_p]$，每个 $A_j\in\mathbb R^{d\times d}$。假设轨迹有界：

$$
\sup_t\lVert\zeta_t\rVert\le R_0.
$$

采用仿射核及其显式特征

$$
K(\zeta,\xi)=1+\zeta^\top\xi,\qquad
\phi(\zeta)=\begin{pmatrix}1\\\zeta\end{pmatrix}.
$$

**预测预算。** 对零在线初始化的 source-normalized CKD，

$$
\sum_{t\ge1}\lVert y_t-v_t^*\rVert^2
\le (1+R_0^2)\sum_{j=1}^{p}\lVert A_j\rVert_F^2.
$$


<a name="pred-03-proof-1"></a>

<details>
<summary>完整证明与这个核的作用</summary>


定义表示矩阵

$$
W_g=[0\ B]\in\mathbb R^{d\times(1+pd)}.
$$

则对每个状态，

$$
W_g\phi(\zeta_t)=0+B\zeta_t=y_t.
$$

因此递推式与所选特征直接给出精确可实现性。特征空间有限维，$W_g$ 自动为 HS 算子，且

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\lVert B\rVert_F^2
=\sum_{j=1}^{p}\lVert A_j\rVert_F^2.
$$

同时

$$
1\le\kappa_t=1+\lVert\zeta_t\rVert^2\le1+R_0^2.
$$

PRED-01 的全部假设满足，再以 $\kappa_{\max}=1+R_0^2$ 使用 PRED-02，便得到所述预算。证明完毕。

仿射常数特征使自核至少为1，因此零状态不会产生分母为零。对齐次线性核 $\phi(\zeta)=\zeta$，若出现 $\zeta_t=0$，则更新公式中的 $\kappa_t$ 为零，必须另行定义跳过或退化规则；本推论没有这个问题。

轨迹有界是本推论的条件；它可由具体递推和初值进一步验证。阶数与输出维度通过 $\zeta_t$、$B$ 的尺寸进入同一预算。


</details>


该预算也适用于只激励少数方向的轨迹。沿轨迹预测趋准以后，参数恢复还取决于这些方向如何覆盖目标算子，见 [06｜预测与算子恢复](06_recovery.md)。


<a name="pred-04"></a>

## PRED-04｜剩余预算衡量尚存的算子误差

沿用 PRED-01 的记号，定义

$$
\Delta_N:=\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

由一步恒等式，$\Delta_N$ 非增且非负，因此它有极限。记

$$
\Delta:=\lim_{N\to\infty}\Delta_N
=\lVert W_g\rVert_{\mathrm{HS}}^2
-\sum_{t\ge1}\frac{\lVert r_t\rVert^2}{\kappa_t}.
$$

**恢复判据。**

$$
\Delta=0
\quad\Longleftrightarrow\quad
W_N\longrightarrow W_g
\quad\text{于 HS 范数}.
$$


<a name="pred-04-proof-1"></a>

<details>
<summary>完整证明：能量剩余量与 HS 恢复</summary>


证明只用定义：$\Delta=0$ 等价于 $\lVert W_g-W_N\rVert_{\mathrm{HS}}\to0$。零误差极限直接给出 $W_N$ 收敛到 $W_g$；当 $\Delta>0$ 时，恢复失败，而 $W_N$ 是否另有极限取决于投影积。


</details>


这说明预算可以严格没有耗尽，同时 $r_t\to0$。每一步残差只检测当下方向 $\phi_t$，并不检测算子的全部方向。具体 AR(2) 的严格正误差极限、周期缺口公式及 RKHS 空间结构见 [06｜预测与算子恢复](06_recovery.md)。

预算剩余量总有能量表达

$$
\Delta=\lVert W_g\rVert_{\mathrm{HS}}^2-
\sum_t\frac{\lVert r_t\rVert^2}{\kappa_t}
$$

在周期或相应投影积收敛条件下，还可以写成

$$
\Delta=\lVert W_g(I-P_V)\rVert_{\mathrm{HS}}^2
$$

其中 $V$ 是特征闭张成。这个空间公式的条件及非周期反例见 [06｜预测与算子恢复](06_recovery.md)。


<a name="pred-05"></a>

## PRED-05｜在线初值和深度初值各自进入哪里

若采用同一在线更新，但令 $W_0$ 为任意 HS 算子，PRED-01 的证明完全保留；唯一变化是初始误差为 $E_0=W_g-W_0$：

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g-W_0\rVert_{\mathrm{HS}}^2
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

这里对应的固定点含有附加项

$$
v_t^{*,W_0}=W_0\phi_t+
\sum_{s<t}L_{t,s}(y_s-v_s^{*,W_0}).
$$

在线初值通过这一附加项进入固定点；若 $W_0$ 在全部已出现特征上为零，附加项消失。预算常数统一为 $\lVert W_g-W_0\rVert_{\mathrm{HS}}^2$。

深度初值 $v^{(0)}$ 决定同一固定点系统的迭代误差：

$$
v^{(\ell)}-v^*=(I-\eta L)^\ell(v^{(0)}-v^*).
$$


<a name="pred-05-proof-1"></a>

<details>
<summary>完整计算：有限输出维度下的 Hilbert–Schmidt 范数</summary>


对于当前有限输出空间 $\mathbb R^d$，一个**有界**线性算子 $W_g:\mathcal H\to\mathbb R^d$ 自动是 HS 算子。若 $(e_j)_{j=1}^d$ 是输出的标准正交基，则

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\sum_{j=1}^{d}\lVert W_g^*e_j\rVert_{\mathcal H}^2
\le d\lVert W_g\rVert_{\mathrm{op}}^2<\infty.
$$

这里的有限范数结论适用于已经实现全部目标的有界算子。


</details>



<a name="pred-06"></a>

## PRED-06｜模型误差通过交叉项进入预算

保留 source 更新，选一个比较算子 $W_g$，用 $\epsilon_t$ 记录标签与该算子的偏差。定义

$$
\epsilon_t:=y_t-W_g\phi_t.
$$

此时 $r_t=E_{t-1}\phi_t+\epsilon_t$。

对每个 $N$，能量恒等式为

$$
\sum_{t=1}^{N}
\frac{\lVert r_t\rVert^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\lVert W_g-W_0\rVert_{\mathrm{HS}}^2
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

将一次更新的误差平方直接展开，就得到上述修正。


<a name="pred-06-proof-1"></a>

<details>
<summary>完整计算：模型失配时的能量差</summary>


直接展开误差平方：

$$
\begin{aligned}
\lVert E_t\rVert_{\mathrm{HS}}^2
&=\left\lVert E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\right\rVert_{\mathrm{HS}}^2\\
&=\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{2\langle E_{t-1}\phi_t,r_t\rangle}{\kappa_t}
+\frac{\lVert r_t\rVert^2}{\kappa_t}\\
&=\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{\lVert r_t\rVert^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}.
\end{aligned}
$$


</details>


交叉项 $2\langle\epsilon_t,r_t\rangle$ 记录模型误差与预测残差的相互作用。它可正可负，因此含噪或近似可实现问题的预算需要进一步控制这一项。

raw 更新的比较算子应实现缩放目标 $h_t=\kappa_ty_t$，并使用相应尺度的残差；这一目标接口见 [02｜目标与归一化](02_targets.md)、[03｜可实现性与周期失配](03_compatibility.md)。


<a name="page-detail-07"></a>

<details>
<summary>版本、证明来源与审签记录</summary>


原稿 Theorem 2、Corollary 1 和 Lemma 1 提供 PRED-01/02/03 的基线；R02 补全初始化、模型误差交叉项及尺度区分，R04 明确预算剩余量与恢复的接口。PRED-01/02/03 为上述条件下的证明与推论，PRED-04 为能量意义的等价，PRED-05/06 为已有解析补充。材料经过 R01–R04 的 AI 推导和复核，人类最终审签尚未记录；状态与后续变更统一见 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。

能量分解与经典 Kaczmarz 投影相接；这里按依赖关系整理现有数学内容，文献归属及优先权继续沿台账管理。最后位置的统一速率、带噪保证、参数恢复和有限深度输出分别需要对应条件。

- [固定 SHA 的原稿 Main Results](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
- [R02 C｜预算与尺度](../provenance/modules/prediction-budgets-r02.md)：R02 抽象预算、两种尺度、初始化及交叉项；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md)：R04 缺口与恢复接口。
- [原稿及四轮全量材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)；[R04 权威回传包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)。


</details>

---

← [03｜可实现性与周期失配](03_compatibility.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [05｜二阶共享几何](05_geometry.md) →
