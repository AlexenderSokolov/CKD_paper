# T3 — 限制、边界与不可推广之处

## 1. 证明 / 数值 / 未证的界线

| 内容 | 级别 |
|---|---|
| 定理 1（可实现性判据）、推论 1.1–1.3 | 解析证明，无条件（只需 $\kappa_t>0$、有限周期、$y_t=W_g\varphi_t$） |
| 引理 2.1（一个周期严格压缩，C-01 修正版） | 解析证明；$V$ 有限维（恒成立，$V$ 由 $P$ 个向量张成） |
| 引理 2.2（$M_N$ 可逆）、定理 2（稳态与精确残差） | 解析证明 |
| 定理 3（双边界、正下界） | 解析证明；常数由 $G$ 显式给出 |
| 定理 3′（$\kappa$ 变异度上界、修正下界） | 解析证明 |
| 定理 4（不存在一致下界） | 解析证明（显式有理族） |
| 定理 5(a)(b)（有限周期 vs 非周期） | 解析证明 |
| 定理 5(c)（光滑衰减轨道） | **仅数值一致性**；严格反例是 5(b) |
| $\eta\in(0,2)$ 判据不变（§9.3） | 解析（同一等式情形）+ CK-10 数值 |
| 指数核 $K=e^{p^\top Gq}$ 的 $\operatorname{rank}=P$ | 解析（严格正定 + 相异点）；CK-05 数值佐证 |

**没有**把任何数值检查当作全称证明。所有精确陈述在 `counterexamples.py` / `checks.py` 中用
`fractions.Fraction` 复核；浮点只用于奇异值界与指数核。

## 2. 维数与输出数

- 证明按**输出坐标逐列**进行：$\mathrm{Ev}_P$ 的值域是 $(\operatorname{col}\Phi_P)^d$，
  判据 $Z^\top h=0$ 是 $m\times d$ 的矩阵方程，$M_N$ 与 $d$ 无关。故 $d>1$ 不改变任何结论。
- **代码只实现 $d=1$**（两个例子都是标量）。$d>1$ 的结论是逐列推论，未单独跑数值；
  若需要 $d>1$ 的机器检查，应把每个输出列独立送入 `steady_formula`。

## 3. 与经典理论的重叠（novelty 限制）

- **定理 1 是经典线性代数**：$h\in\operatorname{ran}\mathrm{Ev}_P$ 就是线性组 $W\varphi_t=h_t$
  的相容性判据（$\operatorname{col}\Phi$ 与其左零空间正交）。本文的增量只在
  "把它精确地定位到 raw CKD 的对象上"与 $Q_\kappa B^\top$ 的形式。
- **参数递推是行重标度 Kaczmarz**：$W_t=W_{t-1}P_t+y_t\varphi_t^*$ 正是对 $W\varphi_t=h_t$
  作步长 $1/\kappa_t$ 的循环投影。定理 2 的稳态残差因此属于"不相容线性组的循环投影极限"
  这一经典主题（角度加权残差，$D+L$ 中的 $L$ 是访问顺序导致的耦合）。
  T2 已把 Censor–Eggermont–Gordon 1983 列为 `not-reviewed` 风险；本文件**没有**核对该文献，
  故"定理 2 是否已有经典版本"标 **`unverified`**。
- **预测残差不是 Kaczmarz 残差**：$r_t=(h_t-W_{t-1}\varphi_t)/\kappa_t$，
  差一个 $\kappa_t$ 因子。这一区别是本文件唯一可能与纯 Kaczmarz 理论不同的地方，
  但它是否足以构成新意，本文件不作断言。

## 4. 核依赖：C1 的可推广性被硬性限制

- **指数核（原稿理论核）**：严格正定 + 相异点 $\Rightarrow\operatorname{rank}\Phi_P=P$
  $\Rightarrow$ 任意有限周期上 raw 目标恒可实现、周期残差恒为 0（推论 1.2、CK-05）。
  故"state lifting 使 $\kappa$ 变化 $\Rightarrow$ 目标失配"作为**一般机制是假的**；
  该现象只在**低秩特征**（线性、仿射、低次多项式核）且 $P>\operatorname{rank}\Phi_P$ 时出现。
- 原稿的两个反例都是低秩核：$9/7$ 用齐次线性核（$P=3>2$），$\pm4/5$ 用仿射核（$P=6>3$）。
  这与原稿文本一致（Proposition 2 明写 "unnormalized linear kernel"），
  但**不能**把结论写成对 Fock 核成立。
- 在 Fock 核上，raw CKD 的周期**预测**仍然正确（$r\equiv0$），但学到的算子
  $W_*\ne W_g$（例 A′：$W_*=(6,-8,-8)$ vs $W_g=(0,1,-1)$）。
  即"目标失配"在那里表现为**算子失配**而非**预测残差**——这与 C3 的"预测一致 $\ne$ 算子恢复"一致，
  但会削弱 C1 作为"预测失败"叙事的强度。

## 5. 周期、顺序、步长

- **非最小周期/重复点**：结论对任意 $P$ 成立；$\operatorname{rank}\Phi_P$ 计的是相异方向数，
  不是 $P$（CK-06）。若只"最终周期"，$V$ 换成尾部张成，判据针对尾部。
- **顺序**：可实现性与顺序无关；残差多重集在循环平移下不变（CK-08），但精确数值
  $r$ 与 $\sigma(M_N)$ 依赖访问顺序（通过 $L$）。
- **步长**：定理 2 固定 $\eta=1$（原稿 raw 规则）。常数 $\eta\in(0,2)$ 的零/非零判据不变
  （CK-10），但精确残差由 $(D_\eta+L_\eta)r=h-u$ 给出，数值随 $\eta$ 变。
  非对角步长（逐位置 $\eta_t$）未系统处理；只要 $0<\eta_t<2$，引理 2.1 的等式情形仍成立，
  但 $D_\eta=\operatorname{diag}(\kappa_t/\eta_t)$、$(L_\eta)_{ts}=G_{st}\eta_s$，
  定理 3 的常数需重算。
- **$\kappa_t=0$**：排除（$\varphi_t=0$ 使更新除零；原稿 T1-A 的 S-02 也要求 $p_t\ne0$）。

## 6. 一般/稠密轨道

- 定理 1–4 **只对有限周期**成立。定理 5(b) 给出严格反例说明 $r_t\to0\not\Rightarrow$ 可实现性；
  5(c) 只是数值。稠密/等分布轨道上 $V$ 无穷维，正确的对象是 T1-B 的 $\Delta$ 判据
  （需 $Q_N\to P_{V^\perp}$），本文件不作正面断言。
- 因此本文件**不能**被引用来支持"任意有界轨道上 raw CKD 的残差判据"。

## 7. 文献与优先权

- 未访问 GitHub/Notion；未向公共检索发送未公开正文。
- 只用到 Haller–Szwarc 2005 p.124 的经典等式情形论证（经 T1REV `citation_spotcheck` 逐字核对，
  本轮未重新读原文）；未做新的文献检索。故所有"是否经典已知"的判断标 `unverified`。
- 未核对 Censor–Eggermont–Gordon 1983、Kaczmarz 1937、Kwapień–Mycielski 2001 的原文页码；
  涉及它们的句子只作风险提示。

## 8. 与 T1 修正的接口

- **C-01**：引理 2.1 使用更正后的等式情形（$\ker(I-P_t)=\nu_t^\perp$），未复用 T1-B L-4 的错误步骤。
- **C-03**：未使用 T1C-6 的 (D1)/(D2) 分离；T1C-6 仍应为 `conditional`。
- **C-04**：全程使用更新前残差 $r_t$；CK-11 明确记录 $W_t\varphi_t=\kappa_ty_t$ 是同义反复。
- 本文不改变 T1-A/T1-B/T1-C 的任何结论，也不依赖其未证项（如 T1-A P6、T1-B 命题 6.1 的必要方向）。

## 9. 代码与可复现性

- `counterexamples.py`、`checks.py` 只依赖标准库 + numpy；`python -I` 可直接复跑，无网络。
- 精确部分使用 `Fraction`；`steady_formula` 的 nullspace/线性解均为精确有理数。
- 奇异值界（CK-07）与指数核（CK-05）用 float；日志标明其为一致性检查。
- `results.json` 由 `checks.py` 生成，例子表由同一函数输出，避免手抄数字。
- 未发现失败项：`checks.log` 14/14 PASS；`counterexamples.log` 全部公式匹配。
