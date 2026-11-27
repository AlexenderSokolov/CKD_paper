# Task A — 五处数学纠错：命题、逐字审计与最终裁决

> Round 03 · P0 · 交付目录 `results/A_proof_repairs/`。
> 本文件只陈述**被审计的原句**、**逐字审计结论**、**修正后的精确陈述**与**适用边界**；
> 全部证明见 `proof.md`，机器可复算的证据见 `counterexamples.py` / `counterexamples.log` /
> `counterexamples_out.json`，修订后的论文文本见 `patch_suggestions.tex`。
>
> 本文件**不修改** `paper/` 与 `sources/`；不访问 GitHub/Notion。
> 数值只作辅助，**不作为证明**：`proof.md` 中每条结论都是解析证明，数值仅标 `numeric-support`。

---

## 0. 五项独立裁决（不合并为单一 PASS）

| 项 | 对象（候选稿编号 / 台账） | 原句实质 | 裁决 | 一句话理由 |
|---|---|---|---|---|
| **A1** | `paper_candidates.tex` Theorem 4.1(f)，`thm:r02-pe-separations`；D6-23 / `claims.py:307` | “PE-1 与 PE-2 对 $(u_t)$ 的排列不变；故同一多重集两种顺序有相同 $S_T$ 但不同误差积，排列不变条件不能决定恢复” | **corrected** | 固定 $T$ 内重排确实保持 $S_T$，且 PE-1 **确实**排列不变；但 **PE-2 对无限排列不变是假的**（交替 vs 二次幂位：$1/2$ vs $0$）。恢复本身**确有**无限序列反例，但必须新构造，不能用有限 $T$ 乘积差代替 |
| **A2** | Theorem 4.2，`thm:r02-pe-suffices`，末句条件数上界 | $q\le(1-\frac1{4m\,\mathrm{cond}(G)L})^{1/2}$ | **refuted**（末句）；主界 `proved` | $\mu$ 只是**允许的**下界，不能替代真实 $\lambda_{\min}$。$L=m=2,G=I,\mu=10^{-6}$ 时 $q(\mu)=0.99999996875>0.9682458366$，不等式反向 |
| **A3** | Proposition 5.4，`prop:r02-gap`，末句 + Appendix A.4 | “伴随族中右端为零**当且仅当** degree-one sector $\subset V$” | **corrected** | 证明步骤确错（$B_Q:\mathbb R^{2d}\to\mathbb R^d$ 秩 $d$，不可单射）；**一般陈述为假**（秩 1、2 维 sector、$\Delta=0$、sector $\not\subset V$ 的具体反例）；在伴随族中该“当且仅当”**空洞地为真**（两边恒假），正确判据是 $\operatorname{ran}(W_g^*)\subseteq V$ |
| **A4** | `claims.py:735` D6-57 `prop:r02-separation`；Proposition 7.1(iii)；R01 `statement.md` §T5 | `E_t -> lambda w w^T`（2×2）vs `E_t -> lambda w^T` | **corrected** | $E_t\in\mathbb R^{1\times2}$，极限是**行向量** $(\lambda/\sqrt2,\,-\lambda/\sqrt2)=(0.3444662372,-0.3444662372)$；$\lambda=0.4871488244649378\ldots$ 是 $\|E_t\|_2$ 的极限，二者**不是**同一矩阵。$9/7$ 与 $0.4871\ldots$ 保持为两个不同对象 |
| **A5** | Proposition 6.3，`prop:r02-no-fixed-depth`，Appendix A.5 | “用任意初值向量与 $(I-L)^\ell\ne0$ 说明无固定深度” | **corrected** | 原证明用量词“任意 $v^0$”，而 Corollary 2 固定 $v^0=0$：**量词缺口**。结论仍真，但需真实族反例：$T=\ell+2$ 时末位误差 $=\pm a$，一般 $a\binom{T-2}{\ell}$。该反例**只**否定精确达到固定点 |

状态词严格按规范：`proved / corrected / refuted / conditional`。A2 的 `refuted` 只针对**末句**；
主界 $q(\mu)=\sqrt{1-\mu/(4L^2)}$ 与 eq. (10) 一律保留并重新证明（见 `proof.md` §A2.1）。

---

## A1 — PE-2 对无限重排的量词

### A1.1 被审计原句（逐字）

`paper_candidates.tex:391-394`，Theorem 4.1(f)：

> “PE-1 and PE-2 are invariant under permutations of $(u_t)$; PE-3 and PE-4 are not.
> Consequently a permutation-invariant condition that holds for *both* orderings of one multiset
> cannot by itself imply recovery: the two orderings have the same $S_T$ but different error
> products.”

对应台账 D6-23（`claims.py:307-316`）：

> “PE-1 and PE-2 depend only on the multiset of directions; PE-3 and PE-4 do not. Two orderings
> of the same multiset have the same S_T but different error products, so a permutation-invariant
> condition satisfied by both cannot decide recovery.”

Appendix A.3(f) 的证明（`paper_candidates.tex:1058-1065`）只用“$S_T$ 是无序和”，随即用
“$N$ 个 $0$ 角与 $N$ 个 $\varepsilon$ 角，两种顺序 $\sum\Delta^2=\varepsilon^2$ 与 $(2N-1)\varepsilon^2$”
作最小对，然后写 “Recovery is a property of the order.”

### A1.2 逐字审计

1. **正确**：对**固定 $T$**、**任意** $\pi\in S_T$，有
   $\sum_{t\le T}u_{\pi(t)}u_{\pi(t)}^\top=\sum_{t\le T}u_tu_t^\top=S_T$。
   故 $\lambda_{\min}(S_T)$、$\operatorname{tr}S_T$、$\operatorname{rank}S_T$ 在固定前缀内不变
   （`counterexamples.py::a1_fixed_prefix`，精确有理数，6 随机例 + 1 手算例全部相等）。
2. **正确**：PE-1（$\exists T:\lambda_{\min}(S_T)>0$，即某有限前缀张成 $\mathbb R^m$）
   **确实**对整条序列的任意排列不变。理由不是“$S_T$ 无序和”，而是：前缀嵌套递增，
   $\bigcup_T\operatorname{span}\{u_1,\dots,u_T\}=\operatorname{span}(\text{multiset})$，
   有限维下某个 $T$ 必先达到维数 $m$（见 `proof.md` 命题 A1-2）。
3. **错误**：PE-2（$\liminf_T\lambda_{\min}(S_T/T)>0$）**不**对无限排列不变。
   反例：同一多重集 $\{e_1^{\infty},e_2^{\infty}\}$，
   - 交替序 $e_1,e_2,e_1,e_2,\dots$：$S_T/T\to\frac12 I$，$\lambda_{\min}\to\frac12$，**PE-2 成立**；
   - 二次幂位 $u_t=e_2\iff t=2^k$：$e_2$ 在前 $T$ 项只有 $\lfloor\log_2T\rfloor+1$ 个，
     $S_T/T\to e_1e_1^\top$，$\lambda_{\min}\to0$，**PE-2 失败**。

   数值（`counterexamples_out.json::A1_PE2`）：$N=10^5$ 时交替 $\lambda_{\min}=0.5$，二次幂位 $1.7\times10^{-4}$。
   两者都含**无穷多** $e_1$ 与 $e_2$，作为带重数的多重集**相同**。
   **谬误定位**：原证明从“固定 $T$ 的 $S_T$ 不变”直接推到“$S_T/T$ 的极限不变”。
   排列改变的是**哪个有限集当前缀**；PE-2 是**尾部的渐近**命题，不继承有限前缀的和式对称性。
4. **“两个顺序有相同 $S_T$”这句话本身只在固定 $T$ 的意义上成立**：对整条序列的排列，
   第 $T$ 个前缀集合都变了，$S_T$ 一般不同（上例中 $S_T$ 明显不同）。
5. **“Recovery is a property of the order”**：结论方向正确，但 Appendix 的论证是**有限 $2N$ 项**的
   $\sum\Delta^2$ 比较，**不能**据此断言两条无限序列的**恢复极限**不同——
   这正是规范禁止的“用有限 $T$ 的乘积大小差代替”。

### A1.3 修正后的精确陈述（可保留的部分）

- **A1-1（固定前缀）**：$\forall T,\forall\pi\in S_T:\ S_T(\pi)=S_T$。
- **A1-2（PE-1 不变）**：PE-1 对整条序列的任意排列不变（证明靠维数，不靠 $S_T$ 的无序性）。
- **A1-3（PE-2 只在有限支撑排列下不变）**：若 $\sigma$ 只移动有限多个下标
  （$\exists N,\ \sigma(t)=t\ \forall t>N$），则 $S_T$ 对 $T>N$ **逐项相同**，故 PE-2 不变。
  **去掉有限支撑假设即失效**（A1.2 第 3 条）。
- **A1-4（真正的无限序列反例）**：存在**同一个可数多重集**的两个排序，其算子恢复极限不同：
  $\|E_t\|_2\to0$（恢复）与 $\|E_t\|_2\to c>0$（不恢复）。构造与证明见 `proof.md` 定理 A1-5
  （多重集 $\{0\}\cup\{\pi/2\}\cup\{k^{-1/2}\}$）：一个排序在 $t=2$ 后 $\|E_t\|=0$，
  另一个排序 $\|E_t\|\ge0.7855$ 恒成立。**该反例不依赖任何有限 $T$ 的乘积大小比较**。
- **A1-5（严格版本，无正交巧合）**：同一多重集 $\{k^{-1/2}\}_{k\ge1}$，
  单调序 $\sum_s\Delta_s^2<\infty$（不恢复），二进块交替序 $\sum_s\Delta_s^2=\infty$（几何恢复）。
  证明用逐块计数，数值只作辅助（`A1_block_variant`：单调序饱和于 $0.11637$，块序每十倍增长约 $+0.1$）。
- **A1-6（保留的推论，措辞修正）**：任何**排列不变**且在**两序上都成立**的条件，
  都不能**单独**蕴含恢复——但前提是这两序确实展示出不同的恢复极限（A1-4），
  而不是“有相同 $S_T$”。

---

## A2 — 条件数上界

### A2.1 被审计原句（逐字）

`paper_candidates.tex:413-415`（Theorem 4.2 末句）：

> “Writing $\operatorname{cond}(G)=\lambda_{\max}(G_{t,L})/\lambda_{\min}(G_{t,L})$ for the window
> condition number gives $q\le\bigl(1-\frac{1}{4m\,\operatorname{cond}(G)L}\bigr)^{1/2}$.”

Appendix A.3 末行（`paper_candidates.tex:1095-1096`）：

> “Finally $\lambda_{\max}(G_{t,L})\ge\tr G_{t,L}/m=L/m$ gives $\mu\ge L/(m\operatorname{cond}(G))$
> and hence $q\le(1-1/(4m\operatorname{cond}(G)L))^{1/2}$.”

### A2.2 逐字审计

- **保留**：Step 1–3 的恒等式与分块迭代**正确**，给出
  $\|E_t\|_2\le q(\mu)^{\lfloor t/L\rfloor}\|E_0\|_2$，$q(\mu)=\sqrt{1-\mu/(4L^2)}$（eq. (10)）。
  该主界在 `proof.md` §A2.1 被完整重证（常数 $4L^2$ 的来历是 $(1+\sqrt k)^2\le4L$，$0\le k\le L-1$）。
- **错误**：$\lambda_{\max}(G_{t,L})\ge \tr G/m=L/m$ 只说明
  $\lambda_{\min}=\lambda_{\max}/\operatorname{cond}\ge L/(m\operatorname{cond})$，
  即**真实**最小特征值有下界。PE-3 的 $\mu$ 只满足 $\mu\le\lambda_{\min}$，
  **推不出** $\mu\ge L/(m\operatorname{cond}(G))$。方向恰好反了。
- **精确判定**：记 $\kappa=\operatorname{cond}(G)$。有
  $$q(\mu)>\Bigl(1-\frac{1}{4m\kappa L}\Bigr)^{1/2}
  \iff \frac{\mu}{4L^2}<\frac{1}{4m\kappa L}\iff \mu<\frac{L}{m\kappa}.$$
  故末句成立**当且仅当** $\mu\ge L/(m\kappa)$；而 PE-3 只给 $\mu\le\lambda_{\min}\le L$，
  对**任意小**的合法 $\mu$ 都成立（`counterexamples_out.json::A2.criterion_rows` 给出 4 组精确有理数例，
  含 $m=3,L=4,\mu=10^{-2}$：$q^2-\text{RHS}^2=397/19200>0$）。
- **指定反例核对**：$m=L=2$、$G=I$、$\mu=10^{-6}$。$G=I$ 满足 PE-3（$\lambda_{\min}=1\ge10^{-6}$），
  $\operatorname{cond}=1$，$q(\mu)^2=1-10^{-6}/16=15999999/16000000$，
  右端平方 $=1-1/16=15/16$，差值 $999999/16000000>0$，即
  $$q(\mu)=0.99999996875>0.9682458366=\Bigl(1-\tfrac1{16}\Bigr)^{1/2}.$$
  与独立审查 F3-02 一致。**末句正式撤回。**

### A2.3 修正后的精确陈述

记逐窗 $\mu_t:=\lambda_{\min}(G_{t,L})$，全局 $\mu_*:=\inf_{t\ge1}\mu_t$（PE-3 保证 $\mu_*\ge\mu>0$），
$\kappa:=\sup_{t\ge1}\operatorname{cond}(G_{t,L})$。

- **A2-1（主界，proved）**：$\|E_t\|_2\le q(\mu)^{\lfloor t/L\rfloor}\|E_0\|_2$；且
  $\|E_t\|_2\le q(\mu_*)^{\lfloor t/L\rfloor}\|E_0\|_2$，$q(\mu_*)\le q(\mu)$。（eq. (10) 保留）
- **A2-2（条件数版本，conditional，**必须**附加一致性假设）**：若**额外**假设 $\kappa<\infty$，则
  $$\mu_*\ge \frac{L}{m\kappa},\qquad
  q(\mu_*)\le\Bigl(1-\frac{1}{4m\kappa L}\Bigr)^{1/2}.$$
  注意：左端用的是**实际**最小特征值的下确界 $\mu_*$，**不是**假定的 $\mu$；常数 $L/(m\kappa)$ 的
  分子 $L$ 来自 $\tr G=L$。
- **A2-3（反向事实，proved）**：PE-3 单独只能给出 $\operatorname{cond}(G_{t,L})\le L/\mu$
  （$\lambda_{\max}\le\tr=L$，$\lambda_{\min}\ge\mu$），这是对条件数的**上界**，
  给出的是 $q$ 的**下界**方向，不能用来上界 $q$。
- **A2-4（不得写入的句子）**：在只有 PE-3$(L,\mu)$ 的前提下写
  $q(\mu)\le(1-\frac{1}{4m\operatorname{cond}(G)L})^{1/2}$ 一律禁止。
  若要用条件数，必须写成 A2-2 的形式并显式写出 $\mu_*$ 与 $\sup_t\operatorname{cond}(G_{t,L})\le\kappa$。

---

## A3 — 预算缺口的周期判据与秩

### A3.1 被审计原句（逐字）

`paper_candidates.tex:596-605`（Proposition 5.4 结尾）：

> “Then $\Delta=0$ if and only if $W_N\to W_g$ in Hilbert--Schmidt norm. If in addition the orbit
> is periodic from the start, $p_{t+P}=p_t$ for some $P\ge1$ and all $t\ge1$, then
> $W_N\to W_gP_V$ with $P_V$ the orthogonal projection onto $V=\overline{\operatorname{span}}\{\phi_G(p_t)\}$, and
> $\Delta=\|W_g(I-P_V)\|_{\HS}^2$. **In the companion family the right-hand side vanishes if and only
> if the degree-one sector is contained in $V$.**”

Appendix A.4 末句（`paper_candidates.tex:1207-1209`）：

> “Since $W_g$ is supported on the degree-one sector and $B_Q$ has rank $d$, the restriction of
> $W_g$ to that sector is injective, so $\Delta=0$ iff $(I-P_V)$ vanishes there, i.e.\ iff the
> sector is contained in $V$.”

### A3.2 逐字审计（分开“证明步骤错误”与“最终陈述真伪”）

**(a) 证明步骤：确定错误。** $W_g=B_QR^{-1}$ 在 degree-one 块上是 $\mathbb R^{2d}\to\mathbb R^d$，
$\operatorname{rank}B_Q=d$（$B_Q=[\tau(Q-I_d)\ \ Q]$，后 $d$ 列 $Q$ 可逆）。$2d\to d$ 的映射
**不可能**单射，其核在 degree-one 块内是 $d$ 维的（$\ker B_Q$ 平移）。因此
“the restriction of $W_g$ to that sector is injective”是**假命题**。

**(b) 正确的一般判据。** $\Delta=\|W_g(I-P_V)\|_{\HS}^2$，故
$$\Delta=0\iff W_g|_{V^\perp}=0\iff V^\perp\subseteq\ker W_g\iff \operatorname{ran}(W_g^*)\subseteq V.$$
在 degree-one 块的语言里：$\ker W_g$ 含所有 $m\ne1$ 的块，且在 degree-one 块上
$\ker W_g=\{x_1\in R\ker B_Q\}$。所以条件是
$V^\perp\subseteq R\ker B_Q\oplus H_{\ge2}$，等价于
$H_1\cap(R\ker B_Q)^\perp\subseteq V$（$d$ 维条件），**比** “$H_1\subseteq V$”（$2d$ 维）**弱得多**。

**(c) 一般陈述为假（具体反例）。** $H=\mathbb R^2$（degree-one sector 维数 $2$），$d=1$，
$V=\operatorname{span}(e_1)$，$W_g(x)=x_1$（即 $W_g=(1,0)$，秩 $1=d$）。则
$$W_g(I-P_V)=(1,0)\begin{pmatrix}0&0\\0&1\end{pmatrix}=(0,0),\qquad \Delta=0,$$
但 degree-one sector $=\mathbb R^2\not\subseteq V$；同时 $\operatorname{ran}(W_g^*)=\operatorname{span}(e_1)=V$。
（`counterexamples.py::a3_abstract`，精确。）这说明“$\Delta=0\Rightarrow$ degree-one $\subseteq V$”**作为一般命题为假**。

**(d) 在伴随/指数核族中是否更强？——独立检查，结论是否定的（且更强）。**
设 $|\tau|<1$，$R=G_\tau^{1/2}\succ0$，轨道从某项起周期（故特征 $\phi_G(p_t)$ 只取有限多个值
$f_1,\dots,f_P$，$V=\operatorname{span}\{f_i\}$）。则
$$V\cap H_1=\{0\}.$$
（证明见 `proof.md` 定理 A3-3：若 $v=\sum c_if_i$ 落在 degree-one 块，则
$q\mapsto\langle v,\phi_G(q)\rangle$ 是 $q$ 的**线性**函数；但同一函数等于有限指数和
$\sum c_ie^{\langle Gp_i,q\rangle}$，沿一般方向 $q=su$ 对 $s$ 求二阶导并用指数函数的线性无关性得
$c\equiv0$。）于是：
- $H_1\subseteq V$ **恒假**（因 $V\cap H_1=\{0\}\ne H_1$）；
- $\operatorname{ran}(W_g^*)\subseteq H_1$、$\operatorname{ran}(W_g^*)\ne\{0\}$（$B_Q$ 行满秩），
  故 $\operatorname{ran}(W_g^*)\not\subseteq V$，从而 **$\Delta>0$ 恒成立**。
数值一致（`A3_family`：三个周期轨道 $\Delta=1.186,\ 0.067,\ 0.031>0$；
特征矩阵的 $\deg\ge2$ 块列满秩，$V\cap H_1=\{0\}$）。

**因此**：候选稿的“当且仅当”在伴随族的周期轨道上是**空洞地真**（两边恒假），
但由**错误的**单射性论证支撑，且给不出任何 $\Delta=0$ 的实例；正确判据是
$\operatorname{ran}(W_g^*)\subseteq V$。

### A3.3 修正后的精确陈述

- **A3-1（proved）**：$\Delta=\lim_N\|W_g-W_N\|_{\HS}^2\ge0$，且 $\Delta=0\iff W_N\to W_g$。
- **A3-2（proved，周期轨道）**：若 $p_{t+P}=p_t$，则 $W_N\to W_gP_V$ 且
  $\Delta=\|W_g(I-P_V)\|_{\HS}^2$。
- **A3-3（proved，正确判据）**：$\Delta=0\iff\operatorname{ran}(W_g^*)\subseteq V
  \iff V^\perp\subseteq\ker W_g$。
- **A3-4（proved，伴随族的周期轨道）**：$V\cap H_1=\{0\}$，故 $H_1\not\subseteq V$ 且
  $\Delta=\|W_g\|_{\HS}^2-\|W_gP_V\|_{\HS}^2>0$：**伴随族的周期轨道永不恢复算子**。
  因此原句的“当且仅当”**不得**作为判据使用；若保留，必须改写为 A3-3，并删去“sector $\subset V$”。
- **A3-5（充分性仍成立）**：$H_1\subseteq V\Rightarrow\Delta=0$（因 $V^\perp\subseteq H_{\ge2}\subseteq\ker W_g$）。
  该方向无害，但在伴随族中前提恒假。

---

## A4 — 算子极限的维度与两个 AR(2) 对象

### A4.1 被审计对象（逐字）

`claims.py:735-746`（D6-57，`prop:r02-separation`）：

> “... $\|E_t\|_2$ decreases to lambda = 0.4871488244649378... > 0 and stays above
> 364/(545 sqrt2); **E_t -> lambda w w^T with w = (1,-1)/sqrt2**.”

`paper_candidates.tex:770-773`（Proposition 7.1）：

> “(ii) $\|E_t\|_2\downarrow\lambda=0.4871488244649378\ldots>0$ ... (iii)
> $E_t\to\lambda w\trans$ with $w=(1,-1)\trans/\sqrt2$, so $W_\infty q-W_\star q=-\lambda(q_1-q_2)/\sqrt2$.”

### A4.2 审计结论

1. **维度**：$x_t\in\mathbb R$，$p_t\in\mathbb R^2$，$y_t=W_\star p_t$ 为标量，故
   $W_\star=(6/5,-1/5)\in\mathbb R^{1\times2}$，**$E_t=W_\star-W_t\in\mathbb R^{1\times2}$**。
   `lambda * w * w^T` 是 $2\times2$，**维度错误**；LaTeX 的 `\lambda w\trans` 是 $1\times2$，**正确**。
2. **正确极限**（60 位数值 + 解析）：$\|E_t\|_2\downarrow\lambda=0.4871488244649378679\ldots$，
   $A_t=E_tv\to0$，$B_t=E_tw\to\lambda$，$v=(1,1)/\sqrt2$，$w=(1,-1)/\sqrt2$，故
   $$E_t=A_tv^\top+B_tw^\top\to\lambda w^\top
   =\Bigl(\tfrac{\lambda}{\sqrt2},-\tfrac{\lambda}{\sqrt2}\Bigr)
   =(0.3444662372\ldots,\,-0.3444662372\ldots).$$
   （`A4.row_vector_limit`：$0.344466237226213$，与引文逐位一致到 10 位小数。）
3. **下界常数的 $\sqrt2$**：$B_1=|E_1w|=364/(545\sqrt2)=0.4722694832\ldots$，
   $\|E_1\|_2=28\sqrt{109}/545=0.5363827197\ldots$，$A_1=-196/(545\sqrt2)=-0.2542989\ldots$。
   $w$ 是**单位**向量，故 $|E_tw|\le\|E_t\|_2$，直接得 $\|E_t\|_2\ge B_t\ge364/(545\sqrt2)$，
   **不需要**再除以 $\sqrt2$。R01 `statement.md:203` 写“$B_t\ge B_1=364/545$（在 $w$ 坐标下）”，
   `:205` 再“除以 $\sqrt2$”：两处**各错一个 $\sqrt2$，方向相反，乘积正确**。
   论文候选稿 (ii) 直接写 $364/(545\sqrt2)$，**无需修改**；R01 内部符号需按
   $B_1^{(w)}=364/(545\sqrt2)$ 统一（另见 D6-59）。
4. **两个不同对象**（保持区分）：
   - $9/7$：$x_{t+1}=-x_t-x_{t-1}$，$x_0=1,x_1=2$，**raw 齐次线性核**（未归一化
     $A_{t,s}=\mathbf1_{s\le t}p_t^\top p_s$），伴随矩阵特征多项式 $\lambda^2+\lambda+1$，
     $3$-周期轨道，固定点残差 $r_t\to9/7\ne0$；
   - $0.4871\ldots$：$x_{t+1}=\frac65x_t-\frac15x_{t-1}$，**source-normalized** 核，
     特征多项式 $\lambda^2-\frac65\lambda+\frac15$，单调收敛轨道，$r_t\to0$ 但 $\|E_t\|\to\lambda>0$。
   两个伴随矩阵**不相似**（特征根 $\{e^{\pm2\pi i/3}\}$ vs $\{1,1/5\}$），
   任何时间重标度也不能把前者变成后者（$C^k$ 的特征值是原特征值的 $k$ 次幂）。
   **禁止**把 $9/7$ 与 $0.4871$ 放进同一对照。

### A4.3 修正后的精确陈述

- **A4-1（proved，R01-B T3/T5 的维度修正版）**：$E_t\in\mathbb R^{1\times2}$，
  $r_t\to0$（$|r_t|\le12\cdot5^{-t}$，$t\ge2$），$\|E_t\|_2\downarrow\lambda=0.4871488244649379\ldots$，
  $E_t\to\lambda w^\top$（行向量），$W_\infty q-W_\star q=-\lambda(q_1-q_2)/\sqrt2$。
- **A4-2（proved）**：$\|E_t\|_2\ge364/(545\sqrt2)$（$t\ge1$），非锐；锐常数是 $\lambda$，且不取到。
- **A4-3（proved）**：$9/7$ 与 $0.4871\ldots$ 属不同递推、不同归一化、不同（不相似）伴随矩阵。

---

## A5 — 固定深度的必要性：对真实 AR 轨迹的量词缺口

### A5.1 被审计原句（逐字）

`paper_candidates.tex:713-719`（Proposition 6.3）：

> “There is no depth $\ell$ independent of $T$ for which the $T$-layer exactness of
> Theorem 4.2 holds for all $T$. Concretely, for the exponential kernel the entries of $L$ are
> strictly positive, so the $\ell$-th subdiagonal of $(I-L)^\ell$ is non-zero and $(I-L)^\ell\ne0$;
> **hence for $T>\ell$ there are initial vectors whose $\ell$-layer output is not the fixed point.**”

Appendix A.5（`paper_candidates.tex:1272-1281`）：

> “... choosing $v^0$ so that $(I-L)^\ell(v^0-v^\star)\ne0$ gives a non-zero error after $\ell$ layers.”

### A5.2 逐字审计

- **量词缺口**：Theorem 4.2（`thm:r02-cor2`）的构造**固定** $v_s^0=0$（Definition 4.1：
  `v_s^0=0`），且目标 $v^\star$ 来自受限 AR(2) 轨迹。原证明却对**任意** $v^0$ 量化
  （“there are initial vectors”）。$\exists v^0$ 不能推出 $v^0=0$ 时的结论。
  只要 $(I-L)^\ell\ne0$ 但 $(I-L)^\ell v^\star=0$，原证明就完全失效。
- **结论本身仍真**：下面给出真实族反例（`proof.md` 定理 A5-1），证明对**每个**固定 $\ell$
  都存在**合法轨迹**与 $T$ 使 $v^0=0$ 出发的 $\ell$ 层输出偏离 $v^\star_T$ 恰为 $a$。
- **不得越读**：该族只否定“**精确达到固定点**”。它**不**支持“任何固定层数预测都不一致”
  （见 A5.3 与 `limitations.md` §4）。

### A5.3 修正后的精确陈述

设 $d=1$，$Q=I$，$|\tau|<1$，$x_t\equiv a=1/\sqrt{2(1+\tau)}$（故 $p_t=(a,a)$ 为
$G_\tau$-单位、source-only 核），$y_t=a$，$L$ 为下三角全 $1$ 矩阵（$L_{t,s}=e^{\,p_t^\top G_\tau p_s-\ell_s}=e^0=1$，
$\ell_s\equiv1$），$v^0=0$。

- **A5-1（proved，逐项）**：$v^\star_T=0$（$T=1$）、$v^\star_T=a$（$T\ge2$）；第 $\ell$ 层后位置 $T$ 的误差
  $$\bigl[v^{(\ell)}-v^\star\bigr]_T=(-1)^{\ell+1}\,a\,\binom{T-2}{\ell},
  \qquad 1\le\ell\le T-1 .$$
  特别地 $T=\ell+2$ 时误差 $=(-1)^{\ell+1}a$，**绝对值恰为 $a$**。
- **A5-2（proved，推论）**：不存在与 $T$ 无关的深度 $\ell$ 使 $v^{(T)}=v^\star$ 对一切 $T$ 成立；
  事实上对每个固定 $\ell$、$T=\ell+2$，$\ell$ 层输出与固定点相差 $\pm a\ne0$。
- **A5-3（范围）**：A5-1 是**真实族**（真实 $x_t$、真实 prepared tokens、$v^0=0$、$\eta=1$、
  source-only 未归一化指数头）内的全称反例，**不是**“任意向量”的存在性论证；
  但它只推翻“精确到达固定点”。关于预测一致性，它至多说明在该族上 $\ell$ 层输出
  $=v^\star_T\pm a\binom{T-2}{\ell}\ne v^\star_T$；**不**构成“任何固定层数预测都不一致”的证明，
  后者需要另立命题并对模型类作不同量化（见 `limitations.md` §4）。

---

## 交叉引用

| 项 | 证明 | 机器检查 | 论文替换文本 |
|---|---|---|---|
| A1 | `proof.md` §A1（定理 A1-1 … A1-6） | `a1_fixed_prefix`, `a1_pe2_alternating_vs_powers`, `a1_recovery_separation`, `a1_block_variant` | `patch_suggestions.tex` §P1 |
| A2 | `proof.md` §A2（定理 A2-1 … A2-3） | `a2_condition_number` | §P2 |
| A3 | `proof.md` §A3（引理 A3-1 … 定理 A3-4） | `a3_abstract`, `a3_family` | §P3 |
| A4 | `proof.md` §A4 | `a4_row_vector` | §P4 |
| A5 | `proof.md` §A5（定理 A5-1、推论 A5-2） | `a5_fixed_depth` | §P5 |
