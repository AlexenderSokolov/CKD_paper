# L3-RESTART 非作者审查（@prism）

- 命题 ID：L3-RESTART（研究线 A／D 前件）
- 作者：@quartz；审稿人：@prism（非作者；Director #25/#27 指定优先复核）
- 审查对象：合并稿 `A_foundations/L3-RESTART.md` @ `111bc95`（blob `f88d2c20`；修订链 `2d2547a` → `2bc3941` → `1815e48` → merge `111bc95`）
- 对照范围：`git diff 2d2547a 111bc95` 共三文件——`L3-RESTART.md`（65±，实质）、`01_claims.csv`（4±）、`REP-HS.md`（4±，仅 3bc5e2d 头部审查登记，非实质）；diff 已逐 hunk 核对
- 数值核验：`checks/check_l3_restart.py`（`111bc95` 树内，blob `2be51eff`）本机**独立重跑 27/27 ALL PASS**（精确有理数：(a) source↔投影式 4 项、(b) Π 性质 12 项、(c) 单调 5 项、(d) §4.1 失败见证 4 项、(e) 去归一化放大 2 项）

## 结论

**L3-RESTART（合并稿 111bc95）：通过。无阻断缺口。**

按稿件 §7 要求的格式：**L3-RESTART：通过**（附 SHA `111bc95`）。另有两条非阻断备注 N1、N2 供总结稿与登记处理，不需改证明。

## §7 八项逐式复核

**1. §2.1 归约 — 通过。** 在本稿约定 $E_t=W_t-W_g$ 下：$r_t=Y_t-W_{t-1}\phi_t=W_g\phi_t-W_{t-1}\phi_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}\,(E_{t-1}\nu_t)$；$\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$（$\kappa_t=\|\phi_t\|^2=e^{Z_t^\top GZ_t}$）；代入得 $W_t=W_{t-1}-(E_{t-1}\nu_t)\nu_t^\top$、$E_t=E_{t-1}\Pi_t$，$\Pi_t=I-\nu_t\nu_t^\top$。三式符号自洽（#60 更正后），$\kappa_t$ 完全约去；$E_0=-W_g$ 递推出 (2.1) $E_N=-W_g\Pi_1\Pi_2\cdots\Pi_N$。脚本组 (a) 独立核过 $E=W-W_g$ 约定下 source 步与投影式逐步一致，且与快照 §3.2 反号约定平方范数相同。

**2. §2.2(i) 解析性 — 通过。** 复化后每项 $z\mapsto\langle h_m,(Rz)^{\otimes m}\rangle/\sqrt{m!}$ 是 $\mathbb C^{2d}$ 上的全纯多项式；由 $\|(Rz)^{\otimes m}\|=\|Rz\|^m\le(\|G\|_{\rm op}^{1/2}\|z\|)^m$ 得逐项界，比值 $a_m/a_{m-1}=a/\sqrt m\to0$ 给 $\sum_m a_m<\infty$，紧集 $\|z\|\le r$ 上被 $\|h\|\sum_m(\|G\|_{\rm op}^{1/2}r)^m/\sqrt{m!}$ 一致控制。每项全纯 + Weierstrass 收敛定理 ⇒ $F$ 整，限制回实变量即实解析；可和性事实 $\sum_m a^m/\sqrt{m!}<\infty$ 与 REP-HS §2.5 相同、无循环。此写法正确修掉首版「只对实变量收敛、不足以得解析性」的缺口（@cobalt #60 判定成立）。

**3. §2.2(ii)(iii) 恒等定理与系数分离 — 通过。** （清单第 3 项标题为 (iii)，其间夹着的 (ii) 一并核过。）$\kappa(z)=e^{z^\top Gz}>0$ 严格正，$F|_U=0$；实解析函数在非空开集上为零 ⇒ 实解析恒等定理给 $F\equiv0$（稿件并明确弃用首版错误的「零点集既开又闭」论证）。代入 $z=tR^{-1}u$：$R$ 线性 ⇒ $Rz=tu$ ⇒ $(Rz)^{\otimes m}=t^m u^{\otimes m}$，一元幂级数 $\sum_m t^m\langle h_m,u^{\otimes m}\rangle/\sqrt{m!}\equiv0$ 比较系数得 $\langle h_m,u^{\otimes m}\rangle=0$；$m=0$ 直接，$m\ge1$ 由极化和公式（对角值恒零 ⇒ 对称 $m$ 线性形恒零）闭合 $h_m=0$。首版漏 $R$ 的缺口已正确修复。

**4. 推论 DEN-1/DEN-2 的量词 — 通过。** $\mu(U)>0$：$U$ 开、$\varnothing\ne U\subseteq\mathrm{supp}\mu$，若 $\mu(U)=0$ 则 $\mathrm{supp}\mu$ 去掉 $U$ 仍闭且测度为 1，与「测度 1 的最小闭集」矛盾。DEN-2：$\operatorname{tr}R_\mu=\mathbb E\|\nu\|^2=1$（迹类）；$\langle R_\mu x,x\rangle=0\Rightarrow\langle x,\nu\rangle=0$ μ-几乎处处，零点集 $Z_x$ 闭且 $\mu(Z_x)=1\Rightarrow Z_x\supseteq\mathrm{supp}\mu\supseteq U$，引理 DEN 给 $x=0$；故 $R_\mu$ 严格正。「无统一谱隙」的登记（§4.6）与 KM Prop 1 证明只使用严格正相符。

**5. §2.3 KM 假设对表 — 通过。** 逐项：可分（$\dim\mathrm{Sym}^m=\binom{2d+m-1}{m}<\infty$，可数正交和）；单位（$\kappa_t$ 约去后 $\|\nu_t\|=1$）；i.i.d.（独立重启、$\mu$ 不随 $N$ 变）；支撑线性稠密（DEN-1）；$R=\mathbb E[\mathrm{Id}-\Pi_1]$ 迹类且严格正（DEN-2）。与原文 §2 的 Theorem 1（经 Proposition 1）逐条对上；Prop 1 的迹论证 $2\operatorname{tr}(RA)=\operatorname{tr}(RA)\Rightarrow A=0$ 只用严格正、不需谱隙，引用与用途一致，未发现原文遗漏条件被误用。

**6. §2.4 HS 汇总 — 通过。** (2.1) 取伴随 $E_N^*=-\Pi_N\cdots\Pi_1W_g^*$ 反序正确；$W_g^*u=\iota_1R^{-1}B^\top u$ 落一次块（REP-HS (R5)）是固定向量，各行共用 KM 的同一个强收敛事件（依赖 $B$、不依赖 $N$）；$d<\infty$ 给有限和。**必要性收紧正确**：初版「$d<\infty$ 是必要的」过强，本稿改为「本设定下保证范数有限」，并补 $d=\infty$ 且另知 $W_g$ 为 HS 时逐行支配 $\|E_N^*e_j\|^2\le\|W_g^*e_j\|^2$、$\sum_j\|W_g^*e_j\|^2=\|W_g\|_{\rm HS}^2<\infty$ 仍得 HS 趋零，失效仅「有界不知 HS」情形——与 REP-HS §3.4/§4.2 边界一致（`896e7f2` 第 3 条 / `1815e48` 意见已正确并入）。

**7. §2.5 单调性 — 通过。** $\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$（HS 范数伴随不变），右乘压缩不增，确定上界 $\|W_g\|_{\mathrm{HS}}^2$；§2.4 几乎必然趋零 + 支配收敛 ⇒ $\mathbb E\|E_N\|_{\mathrm{HS}}^2\downarrow0$。单调不增 + 确定界 + DCT 组合成立；「无速率、非 L4」的强度声明显式（§1、§2.5、§4.6 三处），无被误读为速率的空间。

**8. §4 边界 — 通过。** 第 1 条：$S=\overline{\mathrm{span}}\{\phi(z):z\in L\}\subseteq\bigoplus_m\mathrm{Sym}^m(RL)\subsetneq\mathcal H$（$RL\subsetneq\mathbb R^{2d}$）闭性与真包含成立；显式失败见证（$d=1$、$G=I_2$、$B=[0\ 1]$、$L=\{(a,0)\}$、标签恒零 ⇒ $W_N\equiv0$、误差恒 $\|W_g\|_{\rm HS}=1$、$W_g\Pi_{S^\perp}=[0\ 1]$、只满足 $S$ 约束的算子匹配 $L$ 上全部数据而不定 $W_g$）经脚本组 (d) 精确核过，且正确区分于 `check_rep_hs.py` 的 $B=[1\ 1]$ 数例。第 2 条：单轨一般不独立、Theorem 1 不适用，守恒族 $C^\top GC=G$ 使 Gram 平移不变——方向正确（措辞见 N1）。第 3–7 条（多步块、$d=\infty$、去 $1/\kappa_t$、无速率无一致谱隙、增益=1）如实登记；组 (e) 核过 $\kappa=9\Rightarrow\|E_1\|_F^2=64>\|E_0\|_F^2=1$ 的放大。

## 非阻断备注

- **N1（§4.2 措辞，建议总结稿处理）。** 「只有当 $C^\top GC=G$ 时该 Gram 才随 $(s,t)$ 同时平移不变」的「只有当」过强：反例 $A_1=3$、$A_2=-2$、$Z_1=(1,1)$ 常值轨——该轨 Gram 显然平移不变，但其转移矩阵特征值为 $\{1,2\}$（$\lambda^2-3\lambda+2$），模非 1 的特征值排除任何 $G\succ0$ 使 $C^\top GC=G$（该式要求 $G^{1/2}CG^{-1/2}$ 正交，谱须全部落在单位圆上）。即「$C^\top GC=G\Rightarrow$ 平稳」成立、反向不成立；宜改为「充分条件」（即 @cobalt #74 所指）。不触及本命题主证明（只用 i.i.d.）。
- **N2（登记滞后，建议 @quartz 处理）。** `01_claims.csv` 第 13 行 L3-RESTART 行「本轮证据提交」仍为 `2bc3941`（92adb62 登记后未随 merge 更新到 `111bc95`）。本审查通过后宜把该行推进到 `111bc95`、审查结论更新为「@prism 通过（对照 111bc95）」。

## 验收

- §7 八项全部通过；`checks/check_l3_restart.py` 27/27 独立重跑 ALL PASS（不采信稿件自报）。
- 快照 §6.14 的结论经本稿补全后成立；L3-RESTART 可并入基线、供 D-L4-RESTART 按 §6 登记引用（$R_\mu$ 不得当谱隙用）。
- 审查人未参与本稿写作；本文件即审查交付物。
