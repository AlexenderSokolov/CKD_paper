# 候选段落（candidate only）

> **状态：`candidate only`。** 以下文字是本审查的**建议稿**，未经原稿作者确认，**未**写入 `paper/`。
> 其中含**新增**内容（闭式 defect 的 Remark、统一预算的 Corollary），原稿并未陈述；写入前须由作者决定是否采纳，
> 并完成文献核查（本轮**未**做文献核查，故不声明 novelty）。
> 所有数学均已在 `proof.md` 独立证明，对应检查见 `check_blocks.py`。

---

## A. 建议：为 Theorem 3 补一个两行的证明 Remark

原稿 `app:geometry` 的证明在代换后没有核对 $(1,1)$ 块。建议加入下述 Remark（约 110 词），既补缺口，也给出"缺陷有多大"的定量形式。

```latex
\begin{remark}[Closed form of the isometry defect]\label{rem:defect}
Write $D=A_2^{\trans}A_2-I_d$. If $A_1=\tau(A_2-I_d)$, then a direct
block computation gives
\[
 C^{\trans}G_\tau C-G_\tau
 =\begin{bmatrix}\tau I_d\\ I_d\end{bmatrix}D
  \begin{bmatrix}\tau I_d&I_d\end{bmatrix}
 =\begin{bmatrix}\tau^2D&\tau D\\ \tau D&D\end{bmatrix}.
\]
Hence the $(1,1)$ block equals $\tau^2$ times the $(2,2)$ block and is
automatically satisfied once $A_2$ is orthogonal. The proof of
Theorem~\ref{thm:geometry} therefore reduces to two observations:
the $(2,2)$ block forces $A_2^{\trans}A_2=I_d$, and then the $(1,2)$
block equals $E^{\trans}A_2$ for $E=A_1-\tau(A_2-I_d)$, which vanishes
only if $E=0$.
\end{remark}
```

**说明**：这是对原稿证明的**补证/澄清**，不是新定理；若作者已另有约定可省略。

---

## B. 建议新增：整族统一残差预算（需标注 candidate / 新推论）

原稿 `app:geometry`（L79）只说 "Thus Theorem~\texttt{thm:budget} applies with $\kappa_t=e$"，未给常数。本审查把常数算了出来，并确认它与 $Q$ 无关。建议作为 `thm:budget` 之后的 Corollary（约 150 词）：

```latex
\begin{corollary}[Uniform residual budget over the isometry family]
\label{cor:uniform-budget}
Fix $d\ge1$, $|\tau|<1$ and $Q\in\Ocal(d)$; set $A_2=Q$,
$A_1=\tau(Q-I_d)$ and $B_Q=[A_1\ A_2]$. Let $p_t$ be a nonzero orbit of
the companion matrix, $s_\tau^2=p_1^{\trans}G_\tau p_1$, and use the
metric exponential kernel $K(p,q)=\exp(p^{\trans}G_\tau q)$, whose
self-kernel is the constant $e^{s_\tau^2}$. Then
$B_QG_\tau^{-1}B_Q^{\trans}=I_d/(1-\tau^2)$, so
$\|W_g\|_{\HS}^2=d/(1-\tau^2)$, and Theorem~\ref{thm:budget} gives, for
every $N$,
\[
 \sum_{t\le N}\frac{\|r_t\|^2}{e^{s_\tau^2}}
 =\|W_g\|_{\HS}^2-\|W_g-W_N\|_{\HS}^2\le\frac{d}{1-\tau^2}.
\]
Consequently $\sum_{t\ge1}\|r_t\|^2\le e^{s_\tau^2}d/(1-\tau^2)$ and
$\|r_t\|\to0$. The bound depends on $(d,\tau,s_\tau)$ but not on $Q$.
It gives neither a rate nor operator recovery: the budget gap equals
$\lim_N\|W_g-W_N\|_{\HS}^2$ and can be positive.
\end{corollary}
```

**必须同时写出的限定**（否则会被误读为强结论）：
- 条件：**度量指数核**（非线性核）、目标**精确线性**（无噪声）、**固定点**（无限深度）、$|\tau|<1$；
- 只给**残差能量**上界，**不给速率、不给算子恢复**；
- $Q$ 只影响数据/目标，不影响 q/k 参数；不要把"界与 $Q$ 无关"读成"构造与 $Q$ 无关"。

---

## C. 建议：$G_\tau$ 的定位段落（避免"形式相似 = 几何等价"）

原稿的 "prescribed block metric" 措辞本身无误，但容易被读成参数几何或数据几何。建议在 `app:geometry` 加一句（约 120 词）：

```latex
\begin{remark}[What $G_\tau$ is, and what it is not]
$G_\tau$ is a fixed positive-definite metric on the \emph{state} space
$\R^{2d}$, not on a parameter space and not estimated from data. Every
orbit of the family preserves it, so the quadratic form
$p^{\trans}G_\tau p$ and the exponential self-kernel are constant along
the orbit, and in the whitened coordinates $q=G_\tau^{1/2}p$ the family
becomes a set of Euclidean isometries. Up to a positive scalar,
$G_\tau$ is the only symmetric form invariant under the whole family
$\{C_Q\}_{Q\in\Ocal(d)}$; a single member can have a larger space of
invariant forms. These statements concern the state-space geometry of
the data-generating system; they do not identify $G_\tau$ with a Fisher
or covariance metric.
\end{remark}
```

---

## D. 建议：修正 Introduction 中"Euclidean orthogonality"的措辞

原句（`01_introduction.tex` L53–58）："Euclidean orthogonality of $C$ forces $A_1=0$, …"。
建议改为（约 40 词，说明它是 $\tau=0$ 特例并给出强度）：

```latex
Euclidean orthogonality of $C$ is the $\tau=0$ case of
\eqref{eq:geometry}: it forces $A_1=0$ and $A_2\in\Ocal(d)$, so for
$d=1$ only the two oscillators $x_{t+1}=\pm x_{t-1}$ survive.
```

---

## E. 不建议写入论文的内容

1. **"$G_\tau$ 使收敛更快/最优"**：无证据，`unverified`。
2. **"核校正/等距族是必要的"**：`refuted`（充分非必要；有界 $\kappa$ 已足够）。
3. **"族内必然算子恢复"**：`refuted`（数值反例，预算缺口可正）。
4. **"$G_\tau$ 是 Fisher 度量/数据协方差"**：对象空间不同，`refuted`。
5. 任何把本轮数值重建（Table 1 同量级）说成"复现原实验"的表述。

---

## F. 统计

| 段落 | 类型 | 约词数 | 与原稿关系 |
|---|---|---|---|
| A | 证明 Remark | 110 | 补证（非新定理） |
| B | Corollary | 150 | **新增候选** |
| C | 定位 Remark | 120 | 澄清 |
| D | Introduction 改写 | 40 | 措辞收紧 |

以上合计约 420 词，均须标 `candidate only`。
