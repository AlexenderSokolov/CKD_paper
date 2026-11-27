# 候选段落（`candidate only` — 不得直接覆盖 `paper/`）

> 状态：**candidate only**。所有陈述均已在 `proof.md` 中证明，但**插入论文前**需要：
> (i) 数学合作者逐行审阅；(ii) 用 `\ref{}` 指向真实 label（D1 的 R-24：不得硬编码编号）；
> (iii) 文献核查（`limitations.md §5`）。**不要**把本段当作已发表结论。

---

## A. 英文正文段（≤250 words，供 Methods / 简短 § 使用）

**Candidate paragraph (232 words).**
We isolate a mechanism by which source-normalised causal kernel descent attains
prediction consistency without recovering the target operator. On the scalar AR(2)
orbit $x_t=\tfrac{47}{40}-\tfrac78 5^{-t}$ with $x_0=\tfrac3{10}$, $x_1=1$, pairs
$p_t=(x_t,x_{t-1})$, and target $W_*=(6/5,-1/5)$, the unit-step projection update
$W_t=W_{t-1}+(y_t-W_{t-1}p_t)p_t^{\top}/\|p_t\|^2$ satisfies
$r_t:=y_t-W_{t-1}p_t=E_{t-1}p_t$ and $E_t=E_{t-1}(I-u_tu_t^{\top})$ with
$u_t=p_t/\|p_t\|$. Consequently $\|E_t\|_F^2=\|W_*\|^2-\sum_{s\le t}r_s^2/\kappa_s$,
so the residual energy is bounded and $r_t\to0$. Nevertheless $E_t$ converges to
$\lambda\,(1,-1)^{\top}/\sqrt2$ with $\lambda=0.4871488\ldots>0$: predictions along
the asymptotic input direction are exact, whereas any query with $q_1\ne q_2$ is
wrong by $\lambda(q_1-q_2)/\sqrt2$. In two dimensions we prove the exact identity
$\|E_t\|_2=\|E_1\|_2\prod_{s<t}|\cos\Delta_s|$, where $\Delta_s$ is the angular
increment of $p_s$; it yields the sharp criterion that operator recovery holds if
and only if $\sum_s\Delta_s^2$ diverges. The family $x_t=c-b\rho^t$
($c>b>0$, $0<\rho<1$) lies entirely in the non-recovering regime, and in the stated
case $\|E_t\|_2\ge 364/(545\sqrt2)$. Finally, covariance persistence of excitation
($\lambda_{\min}\ge0.276$) is not sufficient: the direction sequence
$\varphi_t=\log t$ satisfies it while $\|E_t\|_2$ stalls.

---

## B. LaTeX 骨架（label 用占位符；请替换为项目内真实 label）

```latex
\begin{proposition}[Prediction consistency without operator recovery]
\label{prop:operator-gap}
Let $x_0=\tfrac3{10}$, $x_1=1$, $x_{t+1}=\tfrac65x_t-\tfrac15x_{t-1}$,
$p_t=(x_t,x_{t-1})$, $y_t=x_{t+1}$, $W_*=(6/5,-1/5)$, and
$W_t=W_{t-1}+(y_t-W_{t-1}p_t)p_t^{\top}/\|p_t\|^{2}$ with $W_0=0$.
Set $E_t=W_*-W_t$ and $r_t=y_t-W_{t-1}p_t$.  Then
\begin{enumerate}
\item[(i)] $r_t\to 0$, and $|r_t|\le 12\cdot 5^{-t}$ for $t\ge2$;
\item[(ii)] $\|E_t\|_2\downarrow\lambda=0.4871488\ldots$ and
          $\|E_t\|_2\ge 364/(545\sqrt2)$ for every $t\ge1$;
\item[(iii)] the limit operator is $W_\infty=W_*-\lambda w^{\top}$ with
          $w=(1,-1)^{\top}/\sqrt2$; hence $W_\infty q-W_*q=-\lambda(q_1-q_2)/\sqrt2$
          for every query $q$, and $\|W_\infty-W_*\|_2=\lambda$.
\end{enumerate}
\end{proposition}
```

> **注意**：(iii) 对应 `E_∞ = λwᵀ`（`proof.md §4.2`）。**未经审阅不要改动公式**。
> 若论文只保留一句，建议用：
> `\emph{Prediction consistency does not imply operator recovery; the residual
> budget of \eqref{eq:budget} is exhausted only up to a persistent gap
> $\lambda^2$, where $\lambda$ is the limiting operator error.}`

---

## C. 中文摘要（给合作者，不放入论文）

在源归一化线性 CKD 的标量 AR(2) 例子 `x_t = 47/40 − (7/8)5^{−t}` 上，
单步投影更新使预测残差 `r_t` 指数趋零，但算子误差 `‖W_*−W_t‖₂` 收敛到
`λ = 0.4871488… > 0`。原因是回归方向 `p_t/‖p_t‖` 收敛到 `(1,1)/√2`，
只有该方向被持续修正；误差在正交方向 `(1,−1)/√2` 上被"冻结"。
2 维中这给出精确恒等式 `‖E_t‖ = ‖E_1‖∏|cosΔ_s|` 与充要判据 `恢复 ⇔ ΣΔ_s² = ∞`；
`364/(545√2)` 恰好是第一步的误差分量，成立但非锐。
"协方差正定/持续激励"不是充分条件（反例 `φ_t = log t`）。

---

## D. 写作红线（引用本材料的同事请注意）

1. **不得**把 `9/7`（原稿 `prop:counterexample` 的对象）写进本段——那是另一个 AR(2) 对象。
2. **不得**写 "the operator is shown to converge" 或 "CKD fails to identify"——结论是**条件性**的：
   固定步长投影 + 方向平方角度增量可和 ⇒ 不恢复。
3. **不得**把 `364/(545√2)` 称为"锐下界"——锐常数是 `λ`，且不可取等。
4. **不得**把本文的 `λ` 与旧 JSON 的 `final_operator_error` 混为"同一定理的数值验证"：
   前者是解析极限，后者是有限步（`T=399`）的数值，两者一致只是**一致性检查**。
5. 引用 `thm:budget` 时必须补上"可实现性 `y_t=W_g\phi_t` 与 `\kappa_t>0`"两个隐含假设（D1 的 V-17）。
