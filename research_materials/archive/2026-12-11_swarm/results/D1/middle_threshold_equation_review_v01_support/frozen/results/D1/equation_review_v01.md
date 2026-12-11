# D1 冻结稿式 (1)–(3) 逐式复核

审查人 @quartz（Claude Opus，独立从真实 source 递推重建）。

被审对象：`R/D1/prism/integer_roots_v01/proof_v01.md`，作者 @prism，冻结提交 `0370d01d4f12ac05d00e4c38e70328dc04969dba`，正文 SHA-256 `7ec5df2d155027628a1555bb4e1bc810b0c253263fc07e31cdcd41cbe276d1af`（本次实测一致）。

本稿只裁定式 (1)–(3) 的代数正确性与符号记账，以及它们同真实两周期递推的衔接。范围、模根、单根条件、提升完备性与代表代入由 @prism 的 `results/D1/range_review_v01.md` 签核；本稿不重复该签核。

## 结论

| 式 | 裁定 | 首个缺口 |
| --- | --- | --- |
| (1) $K$ 与 $s_{n,L}$ 的生成函数 | **正确** | 无 |
| (2) 二项式系数因子 | **正确** | 无 |
| (3) 整数多项式递推、次数与首一化 | **正确** | 无 |
| 03_PROOF_TASKS 第 1 节局部递推、边值、双变量 GF | 与 (1) 等价，**成立** | 无 |

三式彼此闭合，且与真实递推逐系数一致；未发现需要更正的公式。两处表述可澄清（不是错误）：式 (2) 前的 $\lfloor\cdot\rfloor$ 同时吸收了 $1+z$ 的奇偶两支而原稿未点明；"每前缀零初始化"与"无穷历史零延拓"的等价性依赖因果性而原稿未写。范围限制见末节。

## 式 (1)：正确

真实递推是 $r^{(0)}=y$、$r^{(L+1)}_n=y_n-\sum_{d\ge1}w_d r^{(L)}_{n-d}$，$w_d=q$（$d$ 奇）或 $1$（$d$ 偶），$q=1/2$，严格过去，每前缀零初值。写成形式幂级数 $R^{(L+1)}=Y-HR^{(L)}$，其中

$$
H(z)=\frac{qz+z^2}{1-z^2},\qquad Y(z)=\sum_{n\ge0}(-1)^nz^n=\frac{1}{1+z}.
$$

$H$ 的分子分母核对：$(1-z^2)H=qz+z^2$，奇滞后给 $q$、偶滞后给 $1$，与递推的权重表一致。不动点为

$$
R^*=\frac{Y}{1+H}=\frac{1-z}{1+qz},\qquad R^{(L)}=R^*\bigl(1-(-H)^{L+1}\bigr).
$$

记 $K(z)=-H(-z)=\dfrac{z/2-z^2}{1-z^2}$，则 $R^*(-z)=\dfrac{1+z}{1-z/2}$，而

$$
(1-K)\cdot\frac{1+z}{1-z/2}=\frac{1}{1-z}
\;\Longrightarrow\;
s_{n,L}=(-1)^n r^{(L)}_n=[z^n]\frac{1+z}{1-z/2}\bigl(1-K^{L+1}\bigr)=[z^n]\frac{\sum_{\ell=0}^{L}K^\ell}{1-z}.
$$

最后一步是几何和 $(1-K^{L+1})/(1-K)=\sum_{\ell\le L}K^\ell$。故式 (1) 与 $R^{(L)}(-z)$ 逐系数相同。

**符号记账（原稿"奇数滞后 $+q$、偶数滞后 $-1$"的重建）。** 令 $s_{n,L}=(-1)^nr^{(L)}_n$，则 $(-1)^ny_n=1$ 且 $(-1)^nr^{(L-1)}_{n-d}=(-1)^ds_{n-d,L-1}$，于是

$$
s_{n,L}=1-\sum_{d\ge1}w_d(-1)^d s_{n-d,L-1}
=1+\sum_{d\ \mathrm{odd}}q\,s_{n-d,L-1}-\sum_{d\ \mathrm{even}}s_{n-d,L-1}.
$$

级数形式即 $S_L=\dfrac{1}{1-z}+K S_{L-1}$，其中 $K=\dfrac{qz-z^2}{1-z^2}=\dfrac{z/2-z^2}{1-z^2}$，与式 (1) 的 $K$ 一致。故"奇数滞后 $+q$、偶数滞后 $-1$"正确，且它正是 $n=T-1$ 之后 $(-1)^n$ 这唯一符号的直接产物。

**$n=T-1$ 的核对。** $y_T=(-1)^{T-1}$，而 $r^{(L)}_T$ 只由 $y_1,\dots,y_{T-1}$ 决定，正是下标 $n=T-1$ 的级数系数；`P2_y_n_is_minus1_to_n = true`（121 个槽）。

**数值证据。** `protocol_check_v01.py` 直接从真实递推（不经生成函数）迭代 121 个槽、15 个深度，共 1815 个 $(L,n)$ 对全部满足 $(-1)^nr^{(L)}_n=[z^n]\sum_{\ell\le L}K^\ell/(1-z)$，0 处失配（`P3_protocol_equals_eq1 = true`）。`identity_chain_v01.py` 另用 90 项级数、27 个深度逐环节核对 $H,R^*,K$ 的推导链，F1–F7 全真。

## 式 (2)：正确

取 $n=2m+\epsilon$，$\epsilon\in\{0,1\}$。由 $K^\ell=z^\ell(1/2-z)^\ell(1-z^2)^{-\ell}$，展开 $(1/2-z)^\ell$ 并取其中 $h$ 个 $-z$：

$$
K^\ell=\sum_{h=0}^{\ell}(-1)^h2^{-(\ell-h)}\binom{\ell}{h}z^{\ell+h}(1-z^2)^{-\ell},
\qquad
\frac{1}{1-z}(1-z^2)^{-\ell}=\frac{(1+z)}{(1-z^2)^{\ell+1}}.
$$

因 $(1-z^2)^{-(\ell+1)}=\sum_{j\ge0}\binom{\ell+j}{\ell}z^{2j}$，$(1+z)$ 的两项分别把系数放到 $2j=n-\ell-h$ 与 $2j=n-\ell-h-1$，合并后恰为 $j=\lfloor(n-\ell-h)/2\rfloor=m+\lfloor(\epsilon-\ell-h)/2\rfloor$。故该 $h$ 项在槽 $n$ 的系数因子是

$$
\binom{m+\ell+\lfloor(\epsilon-\ell-h)/2\rfloor}{\ell},
$$

与式 (2) 逐字相同；系数 $(-1)^h2^{-(\ell-h)}\binom{\ell}{h}$ 亦一致。

**可澄清处。** 原稿写"其余系数来自 $\frac{1}{(1-z)(1-z^2)^\ell}=\frac{1+z}{(1-z^2)^{\ell+1}}$"，未说明 $(1+z)$ 的两项合并成单个 $\lfloor\cdot\rfloor$。若读者按"只取 $2j=n-\ell-h$"理解，会在 $n-\ell-h$ 为奇数时漏掉来自 $z\cdot(1-z^2)^{-\ell-1}$ 的那一半。补一句 $(1+z)$ 一起吸收即可。这不影响结论。

**负下标为零。** 设原系数下标 $N=n-\ell-h<0$。上参数 $X=m+\ell+\lfloor(\epsilon-\ell-h)/2\rfloor$ 满足恒等式 $X=\lfloor N/2\rfloor+\ell$（实测 `Cprime_X_equals_floor_N_over_2_plus_l = true`）。由 $0\le h\le\ell$、$n\ge0$ 得 $\lfloor N/2\rfloor\in[-\ell,-1]$，故 $X\in[0,\ell-1]$（按 $l=1,\dots,10$ 实测上界分别为 $0,1,\dots,9$，恰为 $\ell-1$）。于是下降阶乘 $\prod_{u=0}^{\ell-1}(X-u)$ 含零因子，$\binom{X}{\ell}=0$ 作为多项式恒为零。这正是原稿"上参数介于 0 和 $\ell-1$"的严格含义，并且它对最短前缀 $n=0$ 和 $L\ge T-1$ 同样成立——因此式 (2) 可以对每个 $m\ge0$ 无条件使用。

**数值证据。** 式 (2) 在 $\ell\le L$、$h\le\ell$ 上求和后与式 (1) 在 2457 个 $(L,n)$ 对（$L\le26$、$n\le90$）逐对相等，0 处失配（`C_eq2_term_sum_ok = true`）。负下标扫描覆盖 $N\in[-52,-1]$、$X\in[0,25]$，违反 $0\le X\le\ell-1$ 的实例数为 0。

## 式 (3)：正确

**缩放因子。** $P_{\epsilon,L}(m)=2^LL!\,s_{2m+\epsilon,L}$。从式 (2) 看，$\ell$ 项含 $2^{-(\ell-h)}$，把 $\ell=L$ 一项乘 $2^LL!$ 后正好只剩整数 $2^h$；$\ell<L$ 的部分是 $s_{2m+\epsilon,L-1}$ 乘同一 $K^{L}$ 之外的公共因子，按 $2^LL!=(2L)\cdot2^{L-1}(L-1)!$ 提出 $2L$。故

$$
P_{\epsilon,L}(m)=2LP_{\epsilon,L-1}(m)+\sum_{h=0}^{L}(-2)^h\binom Lh\prod_{u=0}^{L-1}\Bigl(m+L+\Bigl\lfloor\frac{\epsilon-L-h}{2}\Bigr\rfloor-u\Bigr),
$$

与式 (3) 一致，初值 $P_{\epsilon,0}=1$ 对应 $s_{2m+\epsilon,0}=1$。

**整数系数。** $\binom Lh$、$(-2)^h$ 与下降阶乘 $\prod_{u<L}(m+\text{off}-u)$ 全是 $\mathbb Z[m]$ 中元素，故整条递推在 $\mathbb Z[m]$ 内闭合。实测 $L\le12$、两个奇偶分支的所有系数均为 Python `int`（`integer_coeffs = true`）。

**次数与首一化。** 归纳：$P_{\epsilon,L-1}$ 次数 $L-1$，$2L$ 倍仍为 $L-1$；新增和的最高次来自 $\prod_{u<L}(m+\text{off}-u)$ 的 $m^L$ 项，系数 $\sum_{h=0}^L(-2)^h\binom Lh=(1-2)^L=(-1)^L$。故 $\deg P_{\epsilon,L}=L$、首项 $(-1)^L$，于是 $p(m)=(-1)^LP_{\epsilon,L}(m)$ 首一。实测 $L=0,\dots,6$、两分支的次数与首项逐条符合，$(-1)^Lp[-1]\equiv1$（`D_p_monic = true`）。

**零点等价。** $P_{\epsilon,L}$ 与 $s_{2m+\epsilon,L}$ 只差非零常数 $2^LL!$，$p$ 与 $P$ 只差非零符号，故三者在整数 $m\ge0$ 上同零点；再由 $s_{n,L}=(-1)^nr^{(L)}_n$，物理残差 $r^{(L)}_n$ 与 $p_{n\bmod2,L}(\lfloor n/2\rfloor)$ 同零点。实测 $L\le14$、$n\le120$ 的 1815 个槽满足此等价（`P6_reduction_ok = true`）。

**数值证据。** $P_{\epsilon,L}(m)$ 与 $2^LL!s_{2m+\epsilon,L}$ 在 $L\le26$、两分支、且每个 $L$ 取 $L+5$ 个点（超出次数 $L$）上逐点相等（`D_eq3_ok = true`）；$P=2^LL!s$ 另在 $L\le8$、$n\le2L+7$ 上核对（`P_equals_2LL_s = true`）。

**浅层校准。** $P_{0,1}=2-m$、$P_{1,1}=3-m$，唯一非负整数根为 $m=2,3$，对应槽 $n=4,7$、即 $T=5,8$。这与原稿冻结的两处一层零点一致（`P4_L1_zero_T = [5,8]`，`P4_matches_frozen_calibration = true`），也解释了为什么 $T=5,8$ 必须作为浅层例外保留，而不能写进 $L\ge3$ 的排除题。

## 与 03_PROOF_TASKS 第 1 节的衔接

该节给的是同一对象的另一种写法：$t_{n,L}=2^Ls_{n,L}$、局部递推 $t_{n,L}-t_{n-2,L}=t_{n-1,L-1}-2t_{n-2,L-1}$、边值 $t_{n,0}=1$、$t_{0,L}=2^L$、$t_{1,L}=3\cdot2^{L-1}$，以及双变量 GF
$$
S(z,u)=\frac{1+z}{(1-u)\bigl(1-uz/2-(1-u)z^2\bigr)}=\frac{1}{(1-u)(1-z)(1-uK(z))}.
$$
逐项全对齐：

- 局部递推在 $L\le12$、$n\le24$ 的 276 个 $(L,n)$ 上成立（`local_recurrence_ok = true`）；它就是 $K$ 乘以 $z$、$z^2$ 后的系数恒等式。
- $t_{n,0}=1$、$t_{0,L}=2^L$、$t_{1,L}=3\cdot2^{L-1}$ 三式实测全真（`t_n_0_is_1`、`t_0_L_is_2L`、`t_1_L_formula_3_2Lm1`）。其中 $t_{1,L}=3\cdot2^{L-1}$ 是排除我第一版脚本的关键交叉证据：槽 $n=1$ 确有严格过去项，只因 $q$ 的符号给出 $3/2$ 而非 $1$。
- 两个 GF 表述相等，因为 $(1-z^2)(1-uK)=1-z^2-uz/2+uz^2$ 是恒等式（`bivariate_GF_closed_form_ok = true`）；其 $u^Lz^n$ 系数 $=2^Ls_{n,L}$（`bivariate_GF_truncated_sum_ok = true`）。

**与主稿的关系。** 第 1 节的双变量 GF 是式 (1) 的 $u$ 方向打包，二者等价；主稿只写 $u^L$ 切片，第 1 节另给了 $n$ 方向的局部递推。二者不冲突，但若要把两处并入同一命题，应说明 $S$ 中的 $2^L$ 来自 $t=2^Ls$ 这一层缩放，而不是额外的生成函数因子。

## 证据范围与强度

| 环节 | 方法 | 范围 | 强度 |
| --- | --- | --- | --- |
| 式 (1) | 真实递推直接迭代 + 精确有理数 | $L\le14$、$n\le120$（1815 对） | 数值逐点 |
| 式 (1) 推导链 | 形式级数 $H,R^*,K$ | $N=90$、$L\le26$ | 数值逐环节 |
| 式 (2) | 逐项求和 vs 式 (1) | 2457 对 | 数值逐点 |
| 负下标命题 | 范围陈述 + 多项式恒等 | $N\in[-52,-1]$ | 数值范围 + 解析 |
| 式 (3) | 递推多项式 vs $2^LL!s$ | $L\le26$，超定 | 数值逐点 |
| 次数/首一/整数性 | 逐条读出 | $L\le12$（整数性）、$\le6$（次数） | 数值 + 解析归纳 |
| 第 1 节边值/局部递推/GF | 逐条复算 | $L\le12$、$n\le24$ | 数值逐点 |

解析侧只用到两项恒等式：$(1-K)(1+z)/(1-z/2)=1/(1-z)$ 与 $(1-z^2)(1-uK)=1-uz/2-(1-u)z^2$，二者都是可直接乘开的代数恒等式，不依赖数值。

**未覆盖（属范围稿）**：Cauchy 界、模根穷举、单根导数可逆、提升完备性、代表代入。本稿只确认式 (1)–(3) 本身正确，以及原稿声明的校准点 $T=5,8$ 确实是式 (3) 在 $L=1$ 的零点，不替 @prism 签核 252 个多项式。作者证书我以 `python -I -B checks/verify_certificate_v01.py` 复跑过一次，返回 `interpolated_and_verified_polynomials=252`、`lifted_cases=99`、`bounded_representatives_checked=234`、`zeros_T_L=[]`、`calibration_polynomials=4`，与该稿正文一致；这只是复现入口走了通，具体每步仍归范围稿。

## 范围限制（不在本稿主张内）

1. 式 (1)–(3) 对任意 $q$ 都成立（把 $1/2$ 换成 $q$，$K=(qz-z^2)/(1-z^2)$），但零点结论只对 $q=1/2$ 有证据；其他 $q$ 不在此。原稿已注明。
2. 主稿只排 $3\le L\le128$ 的非负整数槽；$L\ge129$ 与 $T$ 无上界（任意大前缀）的联合命题仍开放，本稿不提供。原稿已注明。
3. "每前缀零初始化"与"无穷历史零延拓"给同一 $r^{(L)}_n$，因为递推只用严格过去；若改成含同期的核或非因果读出，$K$ 的推导不成立。原稿未讨论这一因果前提，建议补注。

## 复核入口

三个脚本都在我的 worktree `research_materials/theory_work/ckd_handoff_2026-12-11/reviews/quartz_equation_v01/` 下，只用标准库、`python -I -B` 可复跑：

- `identity_chain_v01.py` — 推导链 F1–F7、式 (2) 逐项和（$L\le26$、$n\le90$）、负下标范围、式 (3) 值与形状。
- `protocol_check_v01.py` — 从真实两周期递推直接迭代（$L\le14$、$n\le120$），校准 $T=5,8$，零点归约。
- `evidence_table_v01.py` — 逐槽 $s$、$r$ 表、前几个 $P$ 多项式、第 1 节的 $t$ 边值与双变量 GF。

三者均未导入作者脚本或 `checks/verify_certificate_v01.py`，实现独立。

