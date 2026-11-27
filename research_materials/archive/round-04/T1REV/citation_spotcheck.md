# T1REV · T2 文献抽查：原文摘录与页码

本文件只记录**我本人**从公开 PDF 读到的原句、页码与定位方法。摘录为核对引文所必需的短句，
不复制正文。四篇公开文献的来源：

| 编号 | 文献 | 我读到的东西 | 获取方式 |
|---|---|---|---|
| W1 | Sander & Peyré, *Towards Understanding the Universality of Transformers for Next-Token Prediction*, ICLR 2025 | arXiv:2410.03011v2 全文 20 页 | `https://arxiv.org/pdf/2410.03011v2` → `pdftotext -layout`，按分页符切页 |
| W2 | Sander, Giryes, Suzuki, Blondel, Peyré, *How do Transformers Perform In-Context Autoregressive Learning?*, ICML 2024 | arXiv:2402.05787v2 全文 20 页 | `https://arxiv.org/pdf/2402.05787v2`；**另**经 Kit 存储副本 `read_source` 逐字复核 p.3–p.4 |
| W3 | Haller & Szwarc, *Kaczmarz algorithm in Hilbert space*, Studia Math. 169 (2005) 123–132 | 出版 PDF 10 页 | DOI `10.4064/sm169-2-2` → IMPAN product 90175 |
| W4 | Kwapień & Mycielski, *On the Kaczmarz algorithm of approximation in infinite-dimensional spaces*, Studia Math. 148 (2001) 75–86 | 出版 PDF 12 页 | DOI `10.4064/sm148-1-7` → IMPAN product 90510 |

页码是**印刷页码**（PDF 中的页眉数字），不是 PDF 物理页序。

---

## W1-p4 — 自核恒定是假设（T2 C1 的支点）

> "Note that for these specific kernel choices, because $\|x_t\| = 1$, one has $k(x_t, x_t) = k(x_1, x_1)$ for all $t$."

判定：**准确**。Assumption 1–2 在 p.4；Assumption 2 的两个实例是 $f(x)=Wx$（$W\in O(d)$）与 $f(x)=\Omega x$
（$\Omega\in O(d)$），故 $\|x_t\|=1$ 成立，自核恒定是该假设的**推论**而非独立假设——T2 的措辞
"自核恒定是假设" 略粗，但结论（P1 的框架不覆盖 $\kappa_t$ 变化）正确。

## W1-p5 — Theorem 1 末句（BND 的正面形式）

> "Finally, for any of the instances above, when $N = id$ or $N = \exp$, we have
> $M_n(x_{1:t}) = M(x_{1:t})$ as long as $n \ge t$, so that $\lim_{n,t\to+\infty,\,n\ge t}(M_n(x_{1:t})-x_{t+1}) = 0$."

判定：**准确**，与 T2 的 BND 归属一致。

## W1-p7 — Proposition 2（$\eta^\star$ 与 $n\ge t$）

> "When $A_{t,s}=k(x_t,x_s)$, then $\eta^\star = \frac{1}{k(x_1,x_1)}$. Moreover, when $\eta=\frac{1}{k(x_1,x_1)}$, $u^n_t=u^\star_t$ if $n\ge t$."

判定：**准确**（Prop 2 在 p.7）。

## W1-p8 — Proposition 4 与"没有保证"那句（**T2 引文不实之处**）

Prop 4（p.8）逐字：

> "Proposition 4 (Estimate Update Recursion). For all $t\ge1$, we have $W_t - W = -W P_1P_2\cdots P_t$."

其后紧接的句子（p.8）逐字：

> "Note that without further assumptions, there is no guarantee that $(W_t-W)\varphi(x)$ converges to $0$ for arbitrary $x$. However, for the specific instances considered in Assumption 2, we are able to establish convergence for vectors $x$ in a certain space."

**T2 引作**：`'this does not necessarily imply the strong convergence of $W_t-W$ ... to 0'`（PRIORITY_VERDICT §2.3①、§3(d)；
PRIOR_ART_MATRIX.csv W1-C3 行）。

该句在全文中**不存在**。p.8 的句子讲的是"对任意 $x$ 的逐点/弱意义收敛无保证"，与"预测收敛不蕴含
算子强收敛"不是同一个命题。可支持较弱归属的原文在 p.7：

> "we will actually prove a stronger result, showing that for the instances in Assumption 2 and in a specific limit sense, $W_t \to W$."

即 P1 把 $W_t\to W$ 说成比预测收敛**更强**的结果——这**间接**支持定性分离，但不是 T2 引的那句话。
**结论：引文必须删除或改写**；`C3 = known` 的标签不受影响（由 W3 Thm 1 支撑）。

## W1-p9 — Proposition 5（两头实现）

> "Proposition 5. For any $\eta>0$, for each configuration of equation 7, there exists an attention-only, one-layer, two-head causal Transformer $T$ … defining $e^k_t := (x_{t-1},0,x_t,1,x_t,u^k_t)$ …"

判定：**准确**（p.9；构造细节在 A.8，pp.17–18）。

## W2-p4 — Assumption 1（交换正交族）

经 Kit 存储副本逐字读取（`read_source`，第 4 页标记）：

> "Assumption 1 (Commutativity). The matrices $W$ in $\mathcal{C}$ commute. Hence, they are co-diagonalizable in a unitary basis of $\mathbb{C}^{d\times d}$. Up to a change of basis, we therefore suppose $\mathcal{C}_U=\{\mathrm{diag}(\lambda_1,\cdots,\lambda_d),|\lambda_i|=1\}$ and $\mathcal{C}_O=\{(\lambda_1,\bar\lambda_1,\cdots,\bar\lambda_\delta,\lambda_\delta),|\lambda_i|=1\}$, with $d=2\delta$."

另（p.3）：

> "In the augmented setting (§4), the tokens are defined as $e_t:=(0,s_t,s_{t-1})$ … In contrast, the non-augmented setting (§5) utilizes a simpler definition where the tokens are simply $e_t:=s_t$."

判定：**准确**。Definition 1 亦在 p.4；配对的 token 在 p.3。T2 的页码归属正确。

## W3-p123 — 式 (1) 与"有效性 ⟺ 乘积强收敛"

> "(1)  $x-x_n=P_nP_{n-1}\cdots P_1P_0x$.
> Therefore the sequence $\{e_n\}^\infty_{n=0}$ is effective if and only if the operators $P_nP_{n-1}\cdots P_1P_0$ tend to zero strongly."

判定：**准确**。与 T1-B 的 $E_t=E_{t-1}P_t$ 及 C3 的归属逐字对应（取 $x=W_g$ 于 HS 空间）。

## W3-p124 — 能量恒等式与周期情形的严格压缩论证

> "$\|x\|^2-\lim_{n\to\infty}\|x-x_n\|^2=\sum_{n=0}^\infty|\langle x,g_n\rangle|^2$."

以及（同一页，Kaczmarz 定理的证明）：

> "We claim that $\|A\|<1$. If not, there is a vector $x$ such that $\|Ax\|=\|x\|=1$. Then $\|P_0x\|\ge\|Ax\|=\|x\|$, hence $P_0x=x$. Similarly $P_1x=x,\dots,P_{N-1}x=x$, which implies that $x\perp e_0,e_1,\dots,e_{N-1}$. Since the vectors $\{e_n\}_{n=0}^{N-1}$ are linearly dense we get $x=0$."

**这条对本审特别重要**：它给出 T1-B 引理 L-4 的**正确**论证——等号情形推出 $P_0x=x$，
即 $x\perp e_0$（不是 $x\parallel e_0$），逐个下去得 $x\perp V$，故 $x=0$。T1-B 的 L-4 证明把这一步
写成了 $z_0\in\ker(I-P_1)=\mathrm{span}\{\nu_1\}$，方向写反（详见 review_matrix T1B-01）。

## W3-p126 — Theorem 1（二分类与载体条件）

> "Theorem 1. The sequence $\{e_n\}^\infty_{n=0}$ is effective if and only if it is linearly dense and $U$ is a partial isometry, i.e. $U^*U$ is an orthogonal projection."

判定：**准确**（p.126）。

## W4-p75 / p-77 — 归一化假设与式 (1.0)、能量恒等式

p.75（引言）：

> "Let $(e_k,f_k)$ be a sequence such that $e_k\in X$, $f_k\in X^*$, $f_k(e_k)=1$ for all positive integers $k$."

p.77（§1 开头重述，同一条件）：

> "Let $(e_k,f_k)$ be a sequence such that $e_k\in X$, $f_k\in X^*$, $f_k(e_k)=1$ for all positive integers $k$."

p.77（式 (1.0) 与能量恒等式）：

> "(1.0)  $x-K_n(x)=P_nP_{n-1}\ldots P_1(x)$."
> "Hence $\|x-x_n\|^2=\|x\|^2-(|g_1(x)|^2+\ldots+|g_n(x)|^2)$."

判定：**式 (1.0) 与能量恒等式在 p.77 正确**；但 T2 的 "normalization $f_k(e_k)=1$ p.76" **页码有误**——
p.75 与 p.77 有该条件，p.76 没有（p.76 讨论的是 Hilbert 情形下 $e_k=f_k$ 与随机化的动机）。
这是页码层面的瑕疵，不影响 `C3 = known` 的归属。

## 未能核验的项（如实记录）

1. **W1 的 Kit 存储副本**：`parse_document` 两次超时（>300 s），故 W1 的引文只能依据我自己下载的
   arXiv v2 PDF；这些句子没有 `cit_` 级别的引文凭据。
2. **W3/W4 的 Kit 副本**为 `unavailable`，同上：依据 IMPAN 出版 PDF，无 `cit_` 凭据。
3. **W6（Tisseur–Meerbergen）**、**W7–W9** 未读；T2 自己也标 `not-reviewed`，且没有 label 依赖它们。
4. **原稿的 "Fig.12"（已核验，支持 T1-C §0）**：在只读解包的原稿上执行
   `grep -rc "\\begin{figure}" --include=*.tex .`，仅 `sections/04_numerical_illustration.tex:1`，
   其 `\label{fig:normalization}` 在第 30 行；`grep -rn "Fig\. *12\|Figure *12" --include=*.tex .` 无命中。
   故原稿确只有一张图，spec 的 "Fig.12" 属命名错位。
