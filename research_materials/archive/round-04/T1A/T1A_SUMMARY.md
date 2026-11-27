# T1-A 摘要（一页，给下游 worker / 研究经理）

**任务**：Round 04 · T1-A —— 窗口 PE（PE-2/PE-3/PE-5）、矩阵乘序与算子恢复的**独立**数学审查。
**独立性**：全部从定义重推，未复制 R02-D / R03-B 的证明；`inputs/` 与原稿只读（`verify_inputs.py` 全 PASS）。
**证据文件**：`statement.md`、`proof.md`、`checks.py`+`checks.log`+`results.json`（74 项，0 FAIL）、
`counterexamples.py`+`counterexamples.log`、`limitations.md`、`signoff_questions.md`。

## 一、结论表

| 编号 | 结论 | 状态 |
|---|---|---|
| **T1** | PE-3$(L,\mu)\Rightarrow\|\Phi(t,L)\|_2\le q=\sqrt{1-\mu/S_L}\le\sqrt{1-\mu/(4L^2)}<1$，$\|E_t\|\le q^{\lfloor t/L\rfloor}\|E_0\|$ | proved_independent |
| **T2** | $S_L\le2L^2$，故 $q\le\sqrt{1-\mu/(2L^2)}$（$4L^2$ 正确但差因子 2） | proved_independent |
| **T3** | 反向候选 $\|\Phi\|\le1-\gamma\Rightarrow G\succeq\frac{\gamma^2}{(2^L-1)^2}I$ **为真**（非反例） | proved_independent |
| **T3′** | 该常数**指数保守**：真实尺度 2D 为 $\mu\asymp\gamma$，$\inf\mu/\gamma=\frac1{1+\cos(\pi/L)}\to\frac12$ | numerical_conjecture |
| **P4** | $L<m$ 时 $\|\Phi\|=1$ 且 $\lambda_{\min}(G)=0$：PE-3/PE-5 均不可能；非平凡须 $L\ge m$ | proved_independent |
| **P5** | 精确 $U=AT$、$G=ATT^\top A^\top$、$H=I-\Phi^\top\Phi=AA^\top$；$\mu\ge\lambda_{\min}(TT^\top)(1-\|\Phi\|^2)$ | proved_independent |
| **P6** | 若引理 T（$\|T^{-1}\|\le2$，即 $\lambda_{\min}(TT^\top)\ge1/4$）成立，则 $\mu\ge\gamma/4$（小 $\gamma$ 主项 $\gamma/2$） | conditional（引理 T 仅 $L\le3$ 证 + 数值） |

## 二、乘序与递推（关键勘误）

- 定义 $\Phi(t,L)=P_{t+L-1}\cdots P_t$（最大下标最左），$E$ 为 $1\times m$ 行向量，$E_t=E_{t-1}P_t$。
- **正确**：$E_{t+L-1}=E_{t-1}\Phi(t,L)^\top$；**旧稿的 $E_{t-1}\Phi(t,L)$ 作为矩阵恒等式为假**
  （$P$ 不对易；`checks.py` B 段给出精确反例）。范数界不受影响（$\|\Phi\|=\|\Phi^\top\|$）。
- 边界：$t=1$ 用 $E_0$；$L=1$ 退化为单投影；无负下标项。

## 三、PE-2 / PE-3 / PE-5

```
PE-3  ⇔  PE-5      （同一个 L；常数不对称：γ≥μ/(2S_L)，μ=γ²/(2^L−1)²）
  │
  ▼
PE-2               （严格更弱：PE-2 ⇏ PE-3，PE-2 ⇏ 恢复）
```
- PE-3/PE-5 **充分**、**非必要**（长驻留块：$\|E_K\|=1/K\to0$ 但 PE 失败）。
- PE-2 **必要**于 PE-3（PE-3⇒PE-2），但**不充分**（慢转周期：PE-2 真，PE-3/PE-5 假）。
- 反例均可复跑：X1（整周期 Gram $=\frac N2I$，单位根精确；PE-2 liminf$\ge1/8$）；
  X2（$\|P_{u_k}P_{e_1}\|=(k-1)/k$，望远镜 $\prod=1/K$，精确）。

## 四、AR / pair-state（抽象结论的额外条件）

抽象 $u_t$ 结果**仅**关于投影积与 $G$。用于 $x_{t+1}=ax_t+bx_{t-1}$、$p_t=(x_t,x_{t-1})$ 时还需：
(a) 无噪 $y_t=W_\ast p_t$；(b) 步长 1 且 $\kappa_t=\|p_t\|^2$（真投影）；(c) degree-one 线性特征；
**(d) 轨道本身满足 PE-3**（不由 AR 自动保证）。

**精确反例**：$a=3/2,b=-1/2$，$x_0=x_1=1\Rightarrow x_t\equiv1$。则 $p_t=(1,1)$ 恒定、
$r_t=0\ (t\ge2)$（预测永远精确），但 $W_t\equiv(1/2,1/2)\ne W_\ast=(3/2,-1/2)$，
$E_t\equiv(-1,1)$，$\|E_t\|=\sqrt2\not\to0$；PE-3 失败（$G=Luu^\top$，$\lambda_{\min}=0$）。
**即：预测一致 ⇏ 算子恢复；PE-3 必须作为额外轨道假设。**

## 五、明确未完成（不得当定理）

1. **引理 T**（$\|T^{-1}\|\le2$）一般 $m,L$ 未证 → P6 仅 `conditional`。
2. 最优反向常数未证；T3 的指数常数只是**正确但保守**。
3. **前人归属未完成**：公共检索服务 rate-limited/timeout，PE-3⇔PE-5 是否已见于投影积文献标 `unverified`，交 T2。
4. $m\ge3$ 角度刻画未处理（只做压力测试）。
5. 所有 `NUMERIC` 行只是 sanity，不是证明；证明以 `proof.md` 为准。

## 六、给签字人的 3 个阻塞问题（详见 signoff_questions.md）

Q1 T3 的呈现方式（定性等价 vs 追求定量界）；Q2 引理 T 是否已知/可证；Q3 递推转置是否需勘误。
