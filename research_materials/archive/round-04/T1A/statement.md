# T1-A 陈述：窗口持续激励（PE-2/PE-3/PE-5）、矩阵乘序与算子恢复

> Round 04 · 任务 T1-A 的**独立**数学结论包。文件：`statement.md`（本文件，陈述与量词）、
> `proof.md`（完整证明）、`checks.py` / `checks.log` / `results.json`（精确有理数与 60 位数值核验）、
> `counterexamples.py` / `counterexamples.log`（分离反例）、`limitations.md`、`signoff_questions.md`。
>
> **独立性声明**：本节定义与全部证明由定义重新推导，**未复制** R02-D 的 `proof.md` 或 R03-B 的
> `independent_proofs.md`；凡与旧稿一致之处在 §6 显式对照并注明强弱。R01–R03 原稿、`paper/`、
> `inputs/` 均**只读未改**；未访问 GitHub/Notion；未向公共检索发送任何未公开正文。
>
> **状态词**：`proved_independent`（AI 独立完整证明，尚待人类合作者签字）、`conditional`（在某条
> 显式未证引理下成立）、`numerical_conjecture`（仅有数值证据）、`refuted`（已给反例）、
> `unverified`（未审）。**浮点 PASS 一律不升级为证明**；`checks.py` 的精确行是实例证书，
> 全称命题的效力来自 `proof.md` 的解析论证。

---

## 0. 一页结论

| 编号 | 内容 | 状态 |
|---|---|---|
| **T1** | PE-3$(L,\mu)\Rightarrow\|\Phi(t,L)\|_2\le q=\sqrt{1-\mu/S_L}\le\sqrt{1-\mu/(4L^2)}<1$，且 $\|E_t\|_2\le q^{\lfloor t/L\rfloor}\|E_0\|_2$ | `proved_independent` |
| **T2** | 同一方法给出更锐的 $S_L\le 2L^2$，即 $q\le\sqrt{1-\mu/(2L^2)}$；$4L^2$ 常数非最优 | `proved_independent` |
| **T3** | 反向候选：PE-5$(L,\gamma)\Rightarrow G_{t,L}\succeq\dfrac{\gamma^2}{(2^L-1)^2}I$（即 $\mu=\gamma^2/(2^L-1)^2$） | `proved_independent`（候选为**真**，未被反驳） |
| **P4** | $L<m$ 时 $\|\Phi(t,L)\|_2=1$ 且 $\lambda_{\min}(G_{t,L})=0$：PE-5 与 PE-3 都**不可能**成立，故非平凡情形必有 $L\ge m$ | `proved_independent` |
| **P5** | 精确恒等式 $G=A\,TT^\top A^\top$、$H=I-\Phi^\top\Phi=AA^\top$，从而 $\mu\ge\lambda_{\min}(TT^\top)(1-\|\Phi\|^2)$ | `proved_independent` |
| **P6** | 若 $\lambda_{\min}(TT^\top)\ge 1/4$，则 $\mu\ge(2\gamma-\gamma^2)/4=\gamma(2-\gamma)/4\ge\gamma/4$，远强于 T3（$\gamma\to0$ 时主项 $\approx\gamma/2$） | `conditional`（引理“$\|T^{-1}\|\le2$”未证；2D 数值极值 $2\cos\frac{\pi}{2L+1}$，$m\ge3$ 数值支持） |
| **R-类** | PE-3 $\Leftrightarrow$ PE-5 $\Rightarrow$ PE-2；PE-2 $\nRightarrow$ PE-3；三者均非恢复之必要 | 见 §4，`proved_independent` |
| **AR** | 抽象 $u_t$ 结论用于二阶 AR/pair-state 另需 (a)–(d) 四条；缺 (d) 时 $r_t\equiv0$ 但 $E_t\not\to0$ | `proved_independent` + 精确反例 |

**最重要的一条**：spec 标注为“新候选”的反向界**成立**（T3），但它**不是** R03 所暗示的“有用常数”：
其常数 $\gamma^2/(2^L-1)^2$ 对 $L$ 指数小；数值上 2D 的真实尺度是 $\mu\approx c_L\gamma$，$c_L\to\frac12$（§5.3）。
因此 T3 只能作为**定性等价**（固定 $L$ 存在正常数）使用，不能写成“至多差常数”。

---

## 1. 符号、维数与定义（严格）

固定整数 $m\ge 2$（环境维数，pair-state 时为 $m=2$），$L\ge1$，$t\ge1$。

| 对象 | 定义 | 维数 | 性质 |
|---|---|---|---|
| $u_t$ | 单位回归方向，$\|u_t\|_2=1$ | $\mathbb R^{m}$（列） | — |
| $P_t$ | $I_m-u_tu_t^\top$ | $m\times m$ | 对称、幂等、$\|P_t\|_2=1$、$\operatorname{rank}=m-1$ |
| $G_{t,L}$ | $\displaystyle\sum_{s=t}^{t+L-1}u_su_s^\top$ | $m\times m$ | 对称 PSD，$\operatorname{tr}G=L$，$\operatorname{rank}G\le\min(L,m)$ |
| $\Phi(t,L)$ | $P_{t+L-1}P_{t+L-2}\cdots P_{t+1}P_t$ | $m\times m$ | $\Phi^\top=P_tP_{t+1}\cdots P_{t+L-1}$，$\|\Phi\|=\|\Phi^\top\|$ |
| $E_t$ | $W_t-W_\ast$ | $1\times m$（**行向量**） | 行向量 × 矩阵的右乘 |
| $a_s$ | $P_tP_{t+1}\cdots P_{t+s-2}\,u_{t+s-1}$（$s=1$ 时 $a_1=u_t$） | $\mathbb R^m$（列） | $\|a_s\|\le1$ |
| $A$ | $[a_1\ \cdots\ a_L]$ | $m\times L$ | 见 P5 |
| $T$ | 单位上三角，$T_{rs}=u_r^\top u_s\ (r<s)$，$T_{ss}=1$ | $L\times L$ | 见 P5 |

**乘序约定（逐字）**：$\Phi(t,L)$ 的最左因子是**最大下标** $P_{t+L-1}$；误差递推为
$E_t=E_{t-1}P_t$（$E$ 为行向量，右乘）。因此
$$E_t=E_0P_1P_2\cdots P_t\quad(t\ge0),\qquad
E_{t+L-1}=E_{t-1}\,P_tP_{t+1}\cdots P_{t+L-1}=E_{t-1}\,\Phi(t,L)^\top .$$
**转置是本质的**：$P$ 两两不可交换，$E_{t-1}\Phi(t,L)\ne E_{t-1}\Phi(t,L)^\top$（`checks.py` B 段精确反例）。

### 1.1 三个 PE 条件的精确量词

$$
\begin{aligned}
\textbf{PE-2（长期平均 Gram）:}\quad&\liminf_{T\to\infty}\lambda_{\min}\!\Big(\tfrac1T S_T\Big)>0,
\qquad S_T=\sum_{s=1}^{T}u_su_s^\top .\\
\textbf{PE-3（一致窗口 Gram）:}\quad&\exists L\in\mathbb N_{\ge1}\ \exists\mu>0\ \forall t\ge1:\ G_{t,L}\succeq\mu I_m .\\
\textbf{PE-5（一致窗口乘积压缩）:}\quad&\exists L\in\mathbb N_{\ge1}\ \exists\gamma\in(0,1]\ \forall t\ge1:\ \|\Phi(t,L)\|_2\le1-\gamma .
\end{aligned}
$$
逐项读法：$L$ 固定且**不依赖 $t$**；$\mu,\gamma$ 固定且**不依赖 $t$**（“一致”的全部含义）；
窗口起点取**一切** $t\ge1$（滑动，不是块对齐，不是“$t$ 充分大”）。PE-2 只对**前缀平均**给
$\liminf$，故 $T=1$ 的秩一性不构成障碍；PE-3/PE-5 则对**每个**窗口要求同一下界。
可行性：$\operatorname{tr}G_{t,L}=L$ 给出 $\mu\le L/m$；且 $\lambda_{\min}(G)>0$ 需 $L\ge m$（P4）。

---

## 2. 前向定理（PE-3 ⇒ 收缩）与更锐常数

### T1（`proved_independent`）
设 PE-3 以 $(L,\mu)$ 成立，$u_t$ 单位，$\Phi(t,L)=P_{t+L-1}\cdots P_t$，$E_t=E_{t-1}P_t$。令
$$
S_L:=\sum_{k=0}^{L-1}\bigl(1+\sqrt{k}\bigr)^2,\qquad q:=q(L,\mu):=\Bigl(1-\frac{\mu}{S_L}\Bigr)^{1/2}.
$$
则对每个 $t\ge1$：
$$
\|\Phi(t,L)\|_2\le q\le\Bigl(1-\frac{\mu}{4L^2}\Bigr)^{1/2}<1,
\qquad
\|E_t\|_2\le q^{\lfloor t/L\rfloor}\,\|E_0\|_2\quad(t\ge0).
$$
因此 $\|E_t\|_2\to0$ 且为几何速率，平均每步因子 $\le q^{1/L}$。

证明见 `proof.md` §2。要点：精确恒等式 $I-\Phi^\top\Phi=\sum_s a_sa_s^\top$，望远镜
$1-\|\Phi v\|^2=\sum_s(v^\top a_s)^2$，并对 $|v^\top u_s|\le\sqrt\delta(1+\sqrt{s-1})$ 求和。
证明**不依赖** $P$ 的可交换性；块迭代中 $B_k=P_{kL+1}\cdots P_{(k+1)L}$ 与 $\Phi$ 的转置关系被显式核对。

### T2（更锐的 $2L^2$，`proved_independent`）
实际有 $S_L\le 2L^2\ (L\ge1)$，故 $q\le\sqrt{1-\mu/(2L^2)}$。于是 spec 目标的 $4L^2$ 常数
**成立但非最优（差因子 2）**。更进一步 $S_L=L^2/2+O(L^{3/2})$，说明该方法在常数上的自然极限约为
$1/2$，再改进需换论证。见 `proof.md` §2.3。

---

## 3. 反向候选（spec 的“新候选”）

### T3（`proved_independent`，候选为真）
设 PE-5 以 $(L,\gamma)$ 成立，$\gamma\in(0,1]$。则对每个 $t\ge1$
$$
G_{t,L}\ \succeq\ \mu I_m,\qquad \mu:=\frac{\gamma^{2}}{(2^{L}-1)^{2}} .
$$
证明见 `proof.md` §3。逐步核对四个量：常数 $2^L-1$、量词（对每个单位 $v$、同一个 $L$、$\mu$ 不依赖 $t$）、
$L$ 的范围（$L\ge2$ 非平凡；$L=1$ 时假设不可能，蕴含空真）、以及可行性
（$L\ge m$ 时 $\gamma^2/(2^L-1)^2\le1\le L/m$）。

**常数核查**：递推 $|b_s|\le\sqrt\varepsilon+\sum_{r<s}|b_r|$ 给出
$\sum_{s\le L}|b_s|\le(2^L-1)\sqrt\varepsilon$；由 $\|v-\Phi v\|\le\sum_s|b_s|$ 与
$\|\Phi v\|\le\|\Phi\|\le1-\gamma$（故 $1-\|\Phi v\|\ge\gamma$）得链
$$
\gamma\ \le\ 1-\|\Phi v\|\ \le\ \|v-\Phi v\|\ \le\ (2^L-1)\sqrt\varepsilon .
$$
**没有隐含的模糊假设**：每一步都只用到 $\|u_s\|=1$、$\|P_s\|=1$、$|u_r^\top u_s|\le1$、三角不等式与 Cauchy–Schwarz。
`checks.py` C 段以精确有理数给出有效实例证书，C6 在 60 位上逐步核对本证明的中间不等式。

**是否为“有用”的界？否**（见 §5）。故 T3 的正确用法是**定性等价**（固定 $L$、存在正常数），
**不能**写成“PE-3 与 PE-5 至多差一个与 $L$ 无关的常数”。这点与 R03 的措辞一致，但必须写死。

### P4（非平凡性，`proved_independent`）
若 $L<m$，则 $\{u_t,\dots,u_{t+L-1}\}$ 的公共正交补维数 $\ge m-L\ge1$，$\Phi(t,L)$ 在其上为恒等，
故 $\|\Phi(t,L)\|_2=1$，PE-5（$\gamma>0$）**不可能**；又 $\operatorname{rank}G_{t,L}\le L<m$，
$\lambda_{\min}(G_{t,L})=0$，PE-3 **不可能**。故两个条件都只在 $L\ge m$ 时可满足。
证明见 `proof.md` §4。

---

## 4. PE-2 / PE-3 / PE-5 的充分 / 必要 / 不充分

**关系图**（全部 `proved_independent`，除注明外）：

```
        PE-3  ⟺  PE-5          （同一个 L；常数不对称）
          │
          ▼
        PE-2                    （PE-2 严格更弱）
```

| 断言 | 命题 | 常数 / 机制 | 证据 |
|---|---|---|---|
| PE-3 ⇒ PE-5 | R1 = T1 | $\gamma=1-q\ge \mu/(2S_L)\ge\mu/(4L^2)$ | `proof.md` §2；`checks` A |
| PE-5 ⇒ PE-3 | R2 = T3 | $\mu=\gamma^2/(2^L-1)^2$ | `proof.md` §3；`checks` C |
| PE-3 ⇒ PE-2 | R3 | $\liminf_T\lambda_{\min}(S_T/T)\ge\mu/L$ | `proof.md` §4.2 |
| PE-2 ⇏ PE-3（故 ⇏ PE-5） | R4 | 慢转周期：$N_k=4^k$，整周期 Gram $=\tfrac{N_k}{2}I$ | X1；`counterexamples` |
| PE-2 ⇏ 算子恢复 | R5 | 同上 $N_k=8^k$：累计积 $\prod|\cos\Delta_s|\ge e^{-4\pi^2/7}>0$，故 $\limsup_t\|E_t\|>0$ | X1；`counterexamples` |
| PE-3/PE-5 非恢复之必要 | R6 | 长驻留块：$\|E_K\|=1/K\to0$ 但 PE 失败 | X2；`counterexamples` |

**因此的精确说法**：
- PE-3 与 PE-5 是**充分**条件（对收缩），且彼此**等价**（固定 $L$，常数不对称）；二者**不是**恢复的
  **必要**条件（R6）。
- PE-2 是 PE-3 的**必要**条件（R3 的逆否：$\neg$PE-2 ⇒ $\neg$PE-3），但**不充分**（R4），对恢复也**不充分**（R5）。
- 三者的“必要/充分”只在**恢复**语境下才有差别：只有 PE-3/PE-5（配合 §5 的附加条件）保证恢复；
  PE-2 不能。

反例的精确性：X1 的整周期 Gram 恒等式用单位根精确证明（$\sum_j\omega^{2j}=0$，$\omega=e^{2\pi i/N}$，
$N>2$）；X2 的乘积因子 $(k-1)/k$ 与望远镜 $\prod_{k=2}^K\frac{k-1}{k}=1/K$ 用有理数/代数数精确核验。

---

## 5. 常数尺度与更强的结构界（P5/P6）

### P5（精确恒等式，`proved_independent`）
令 $U=[u_1\cdots u_L]\in\mathbb R^{m\times L}$、$A=[a_1\cdots a_L]$、$T$ 如 §1。则
$$
U=A\,T,\qquad G_{t,L}=A\,TT^\top A^\top,\qquad H:=I-\Phi^\top\Phi=A\,A^\top .
$$
于是 $G\succeq\lambda_{\min}(TT^\top)\,H\succeq\lambda_{\min}(TT^\top)\,(1-\|\Phi\|^2)\,I$，即
$$
\mu\ \ge\ \lambda_{\min}(TT^\top)\,(2\gamma-\gamma^2).
$$
证明见 `proof.md` §5；`checks.py` D 段对 $L=3,4$、$m=2,3,4$ 用精确有理数验证 $G=ATT^\top A^\top$ 与
$G\succeq\lambda_{\min}(TT^\top)H$。

### P6（`conditional`，依赖未证引理）
**引理 T（未证）**：对上述 $T$ 有 $\|T^{-1}\|_2\le2$（等价 $\lambda_{\min}(TT^\top)\ge1/4$）。
若引理 T 成立，则 $\mu\ge(2\gamma-\gamma^2)/4=\gamma(2-\gamma)/4\ge\gamma/4\ (\gamma\in[0,1])$，远强于 T3；
且 $\gamma\to0$ 时该下界的主项为 $\gamma/2$，与 §5.3 的数值尺度吻合。
数值证据：随机 6 万例中 $\max|T^{-1}_{rs}|\le1$（对角为 1，故恰为 1）、
$\min\lambda_{\min}(TT^\top)=0.2584$；2D 中 $\max\|T^{-1}\|_2$ 的数值极值为
$2\cos\frac{\pi}{2L+1}\to2$（$L\to\infty$），即常数 $1/4$ 在 $L\to\infty$ 时**渐近可达**。**但一般 $m$ 的解析证明尚未完成**，故 P6 只能标 `conditional`，
不得写入签字清单作为定理。

### 尺度对照（`numerical_conjecture`）
2D 中取角度 $\theta_s=(s-1)\Delta$、$\Delta\to0$，角度方差为 $\Delta^2(L^2-1)/12$，故
$\mu\approx\frac{L(L^2-1)}{12}\Delta^2$、$\gamma\approx\frac{L-1}{2}\Delta^2$，
$\mu/\gamma\approx\frac{L(L+1)}6\to\infty$（$L\to\infty$）；而对抗优化给出
$\inf\mu/\gamma=\frac{1}{1+\cos(\pi/L)}\to\frac12$。所以
**真实尺度是 $\mu\asymp\gamma$（同阶线性），T3 的 $\mu\asymp\gamma^2/4^L$ 在 $L$ 上指数保守。**
这不是反驳 T3，而是说明它只能作定性等价。

---

## 6. 与 R02-D / R03-B 旧界的逐条对照

| 项 | 旧稿 | 本包 | 强弱判定 |
|---|---|---|---|
| 前向常数 | R02-D/T1：$\sqrt{1-\mu/(4L^2)}$ | T1 同式；T2 改进为 $\sqrt{1-\mu/(2L^2)}$ | 旧界**正确但非最优**（差因子 2） |
| 前向证明路线 | R02 用 $S_L\le4L^2$ | 独立重推，得 $S_L\le2L^2$ | 结论更强；路线独立 |
| 递推写法 | R02 式 (0.1) 写 $E_{t+L-1}=E_{t-1}\Phi(t,L)$ | 严格证明应为 $E_{t-1}\Phi(t,L)^\top$ | 旧式**作为矩阵恒等式为假**；范数界不受影响 |
| 反向候选 | R03-B 首次给出 $\gamma^2/(2^L-1)^2$ | T3 独立证明，逐步核对常数/量词/$L$ 范围 | 结论**正确**；本包给出独立证明与尺度批评 |
| 反向常数质量 | R03 未讨论锐性 | §5：真实 $\mu\asymp\gamma$，旧常数指数保守 | **新增**（不改变 T3 的真值） |
| $L<m$ 非平凡性 | 旧稿未显式 | P4 | **新增** |
| 结构恒等式 | 旧稿未显式 | P5（精确）+ P6（条件性锐化） | **新增** |
| PE-2/3/5 分离 | R02 有 D2⇏D3、D3 非必要；D5⇒D3 未证 | 本包证 D5(=PE-5)⇔D3，并补 PE-2 的反例与恢复反例 | 等价性**新证**；分离例子独立重建 |

---

## 7. 抽象 $u_t$ 结论用于二阶 AR / pair-state 的附加条件

设 $x_{t+1}=a x_t+b x_{t-1}$（+噪声），$p_t=(x_t,x_{t-1})^\top\in\mathbb R^2$，$W_\ast=(a,b)$，
$y_t=x_{t+1}=W_\ast p_t$，$W_t=W_{t-1}+(y_t-W_{t-1}p_t)p_t^\top/\kappa_t$，$\kappa_t=\|p_t\|^2$。

**定理 T1/T3 只作用于投影积 $\Phi$ 与 $G$（纯几何）。要得到 $W_t\to W_\ast$，还需：**

- **(a) 无噪精确可实现**：$y_t=W_\ast p_t$。若有噪声，$E_t$ 含不消失的噪声项（X4 数值：PE-3 成立时
  $\|W_t-W_\ast\|$ 仍停在约 $0.0394$ 而不趋于 $0$）。
- **(b) 定步长正交投影**：$\kappa_t=\|p_t\|^2$ 且步长为 1，使 $P_t=I-u_tu_t^\top$ 为**投影**。若 $\kappa_t$ 另取
  或步长 $\eta\ne1$，更新矩阵为 $I-\eta u_tu_t^\top$，非投影，T1/T3 的前提不成立（R02 T4 已指出机制）。
- **(c) 特征类**：$y_t$ 必须是 pair-state 的**线性**泛函（degree-one 特征 $\phi(p)=p$）；否则 $W_\ast$ 不等于 AR 系数。
- **(d) 真实轨道满足 PE-3**：这是关于 $\{p_t\}$ 的**轨道性质**，**不由 AR 方程自动保证**，依赖谱与初值。
  这是最容易缺失的一条。

**精确反例（X3，`proved_independent`）**：上述 AR 取 $a=3/2,b=-1/2$，初值使 $x_t\equiv1$
（$x_0=x_1=1$）。则 $p_t=(1,1)$ 恒定，$y_t=1=W_\ast p_t$，CKD 从 $W_0=0$ 起一步得
$W_1=(1/2,1/2)$，此后 $r_t=0$（$t\ge2$）**永远零残差**；但 $W_t\equiv(1/2,1/2)\ne W_\ast=(3/2,-1/2)$，
$E_t\equiv(-1,1)$，$\|E_t\|=\sqrt2\not\to0$。此时 $u_t\equiv(1,1)/\sqrt2$，
$G_{t,L}=L\,uu^\top$ 秩一、$\lambda_{\min}=0$，**PE-3 失败**。这说明：
**预测一致（$r_t\to0$）不能推出算子恢复；抽象 $u_t$ 结果必须把 PE-3 作为额外轨道假设加进去。**
（对应 R03/C3 的“预测一致≠算子恢复”，但此处给出完全有理数的精确 AR 实例。）

渐近版本（X3b，数值）：$x_t=1-2^{-t}$ 时方向 $p_t/\|p_t\|\to(1,1)/\sqrt2$，PE-3 失败；数值上
$\|E_{59}\|\approx0.4125>0$（未见趋零，仅数值证据）。

---

## 8. 文件与证据映射

| 结论 | 证明 | 精确/数值核验 |
|---|---|---|
| T1 前向 | `proof.md` §2 | `checks.py` A（精确有理数 PSD 证书） |
| T2 $2L^2$ | `proof.md` §2.3 | `checks.py` A2（$L\le20000$ 无违反） |
| T3 反向候选 | `proof.md` §3 | `checks.py` C（实例证书；C1b 为 2D 精确 $\gamma$ 的**锐**检验；120k 随机；C6 逐步核对中间不等式） |
| P4 $L\ge m$ | `proof.md` §4.1 | `checks.py` G（精确秩） |
| R1–R6 关系 | `proof.md` §4 | `counterexamples` X1/X2 |
| P5/P6 | `proof.md` §5 | `checks.py` D（精确恒等式）、D4/D5（数值） |
| AR 条件 | `proof.md` §6 | `checks.py` F（精确）、`counterexamples` X3/X4 |
