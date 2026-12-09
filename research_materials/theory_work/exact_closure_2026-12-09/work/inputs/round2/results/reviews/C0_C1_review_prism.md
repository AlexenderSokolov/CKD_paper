# B→C 独立签核回执：C0_RESTART_THEOREMS.md 与 C1_FINITE_N.md

审查者 @prism（B 线作者：B-FORCE 原稿、B0、B1；**C0/C1 非作者**，未参与撰写）。日期 2026-12-07。审查方式：逐式纸笔复核，未运行任何脚本或 CPU 核验（按指令），未改正文，无 Git 改动。

**读到的版本**（均自共享解压根 `results/C_L3_L4/` 全文读取）：

- `C0_RESTART_THEOREMS.md`，提交 `9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618`，正文 SHA-256 `57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df`（依 #134 所报，未独立重算哈希）。
- `C1_FINITE_N.md`，提交 `379004af21600761fc6830a65cd72506a48b429a`，正文 SHA-256 `350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085`（依 #139 所报，未独立重算哈希）。

基线 6aca8d7 / 清单 cdc8116… 未重验。

## 结论

**C0 与 C1 在指定审查点上全部通过，未发现首个失败处。** 两稿 proved_candidate 状态在下列范围内维持。

## C0（9d32bd7f）

**① L3 充要条件 (2) 与分解 — 通过。** 决定性核验：正交分解 $\|W_N-W_g\|^2=\|W_g\Pi_{S^\perp}\|^2+\|W_N-W_g\Pi_S\|^2$ 成立，交叉项为零（$(W_g\Pi_{S^\perp})^*u=\Pi_{S^\perp}W_g^*u\in S^\perp$，而 $(W_N-W_g\Pi_S)^*u\in S$）。伴随恒等式 $(W_N-W_g\Pi_S)^*u=-P_{RZ_N}\cdots P_{RZ_1}\Pi_S W_g^*u$ 由 $W_i^*=W_g^*-P_{RZ_i}\cdots P_{RZ_1}W_g^*$ 与 $P_{RZ_i}$ 保持 $S,S^\perp$ 逐步重推无误。(2) ⟺ $\Pi_{S^\perp}W_g^*=0$ ⟺ 极限误差为零，双向成立。

**② 概率一共同事件 — 通过。** $\nu(RZ_i)\in S$ a.s. 使 $P_{RZ_i}$ 保持 $S$ 与 $S^\perp$；收敛事件只依赖方向序列 $\{RZ_i\}$，固定 $G$ 与重启分布下与 $B$ 无关；逐行平方和被 $\|W_g\Pi_S\|^2_{\rm HS}$ 支配，支配收敛给出均方收敛。Kwapień–Mycielski (2001, §2, Thm 1) 为引用引理，未独立重推。

**③ 混合分布量词 — 通过。** 前 $N$ 次全在原点的概率 $(1-\eta)^N$ 随 $\eta\to0$ 升至 1，该事件上 $W_N=0$，得 $a_N(\mu_\eta)\ge(1-\eta)^Na_0$；与 $a_N\le a_0$ 合取给出 $\sup_{0<\eta<1}a_N(\mu_\eta)=a_0$ 对每个有限 $N$ 成立。"∀ finite N" 量词正确，排除族一致均方率的结论成立。

**④ L4 有界截断 — 通过。** 决定性核验：展开 $E_w[P_wH_\delta P_w]\preceq H_\delta-2\mathsf CH_\delta+K_\gamma\mathsf C$ 逐项无误（$H_\delta$ 自伴、与 $\mathsf C$ 交换，$\langle\nu,H_\delta\nu\rangle\le\langle\nu,\mathsf C^{-\gamma}\nu\rangle\le K_\gamma$）。关键一步 $H_\delta-2\mathsf CH_\delta+K_\gamma\mathsf C\preceq H_\delta+(K_\gamma-2)_+\mathsf C$ 需分情形：$K_\gamma\ge2$ 时用 $\mathsf C\preceq\mathsf CH_\delta$（等价 $I\preceq H_\delta$，由 $\mathsf C\vee\delta I\preceq I$）；$K_\gamma<2$ 时用 $K_\gamma\mathsf C\preceq2\mathsf CH_\delta$（等价 $2H_\delta\succeq K_\gamma I$，$\mathsf C^{\pm1/2}$ 共轭因子因交换相消）。两情形均成立。Hölder 指数配对 $((1+\gamma)/\gamma,\,1+\gamma)$、Bernoulli $(1-u)^{-1/\gamma}\ge1+u/\gamma$、(7) 的 telescope、$\gamma=\beta$ 退化（$K_\beta=1+A/(4A+1)<5/4<2$，$(K_\beta-2)_+=0$，$b_\beta=b_*$）全部复核无误。$\xi_n$ 测度、$\ker\mathsf C=\{0\}\Rightarrow\xi_n(\{0\})=0$、$\delta\downarrow0$ 单调收敛均成立。

**⑤ 壳修正方向（E09）— 通过。** $F(s)=\sin(\pi\rho s)/(\pi\rho s)$ 满足 $F(0)=1$、零点在 $s=j/\rho$；见证 $(e\cdot w)F(\|w\|^2)$ 一次块为 $\iota_1e$，对非零一次块目标留下严格正的平方静态缺口，更正方向正确。超临界：坐标轴采样漏掉 $w_1w_2$ 二次方向；完整球面经 Carlson 定理（指数型 $1/(2\rho)<\pi$，引用未重推）得 $S_{\rm full}=\mathcal H$，与勘误 D.2–D.3 用法一致。

## C1（379004af）

**⑥ 起点平移 (1) — 通过。** 由 C0 (7) 自 $n=m$ 累加到 $N-1$，用 $a_m\le U_m$ 与 $x\mapsto x^{-1/\vartheta}$ 递减放低起点；$a_{n+1}\le a_n$（由 (5)）保证 $a_N>0$ 时中间项均为正；$a_N=0$ 时 (1) 平凡成立。

**⑦ 包络 (2) — 通过。** 四个来源（$a_0$、未校准 (3)、$U_m$ 常数支、校准支）各自有效，min 有效；同一 $b_\vartheta$ 贯穿累加的约束明确。

**⑧ 同域比较与阈值 — 通过。** (1) 比未校准至少一样紧 ⟺ $U_m\le R^{\rm raw}_\vartheta(m)$，由括号直接比较验证。$b_\gamma>b_*$（$\gamma>\beta$）成立；比值对数导数 $N(\beta-\gamma)/[(N+\gamma)(N+\beta)]<0$ 复核无误，唯一交点成立。$t=\varepsilon$ / $t=\varepsilon^2$ 换算正确；$t\ge a_0$ 取 $N=0$ 正确。

**⑨ 首次充分整数 (3) 与前一整数 (4) — 通过。** $[\cdot]_+$ 置于取整内层使 $U_m\le t$ 时 $N=m$ 达标，位置正确。首达整数处 (4) 下界 $\ge0$、前一整数处 $<0$ 由斜率 $1/\vartheta$ 的线性首达结构保证。证书最优支区间与支斜率自洽：均方 $5/18$ 支 $1/\vartheta=3.6$，$3.32024-3.6=-0.27976\in[-0.27976,-0.27975]$；RMS $2/7$ 支 $1/\vartheta=3.5$，$1.27772-3.5=-2.22228\in[-2.22228,-2.22227]$。$D=10^{120}$ 有理幂包围 $k/D\le v^{u/q}\le(k+1)/D$ 的证明成立（$(k+1)^q$ 为整数且 $>\lfloor D^qv^u\rfloor\Rightarrow>D^qv^u$）；外向取整方向正确。常数支经直接比较：$U_1=0.86787945$、$U_2=0.71356243$ 均高于 $t=1/2$ 与 $t=1/4$。56 支 = 2 阈值 × 7 指数 × 4 变体，计数一致。

**⑩ 单位盘常数与表值 — 通过。** 重推：$\ell=\min(1,1/2)=1/2$（易错点：非 1）、$a=1/2$、$A=[4\cdot16]^{1/2}=8$、$J=(4\sqrt2+1/4)^2=32+2\sqrt2+1/16\approx34.8909$、$\beta=1/68$、$b_*=(1+3J/65)a_0$、$b_{1/4}=(1+3J+7)a_0=8+3J\approx112.672781374$、$b_{5/18}=(1+5J+9)a_0=10+5J$、$b_{2/7}=(1+6J+29/3)a_0=6J+32/3$；$\Gamma=\{1/5,1/4,3/11,5/18,2/7,3/10\}$ 全部 $<1/3=2a/3$。粗浮点抽算与表值一致（偏差 ≤ 约 0.05%，属粗算精度）：5/18 未校准均方 ≈$4.84\times10^8$（表 483,735,490）；5/18 自 $m{=}2$ ≈$3.494\times10^8$（表 **349,290,431**）；2/7 RMS 未校准 ≈$5.776\times10^9$（表 5,777,045,681）、自 $m{=}2$ ≈$5.629\times10^9$（表 **5,629,989,288**）；抽检 1/4 均方自 $m{=}2$（489,254,617）、1/4 RMS 未校准（10,314,686,547）与自 $m{=}2$（10,159,273,255）、β 两阈值（≈$9.3\times10^{46}$、≈$2.78\times10^{67}$）均相符。最终整数以有理区间证书（dd496dab…）为准，粗算仅为量级与分支结构核验。

## 参与范围与未重推项

- @prism 作者文件：B-FORCE 原稿、`B0_canonical_corrections.md`（SHA f9f335b7…）、`B1_orbit_propagation.md`（5d9d6cab）。本回执不涉及 B0/B1 修改。
- C0/C1 均为 @cobalt 独立撰写；本审查为非作者逐式签核。
- 引用未独立重推：Kwapień–Mycielski (2001, §2, Thm 1)；Carlson 定理（勘误 D.2 用法）；快照 §6.13 径向系数检验（本轮未重读）。
- 未重验：两文件 SHA-256（依 #134/#139 所报）、基线清单哈希、证书 JSON 与脚本哈希（dd496dab… / 6161d1a7…）、未运行 `check_c1_envelope.py`。
- 开放项（两稿自身已声明）：指数端点 $2a/3$ 与最优率；连续指数优化；连续轨道场景的有序投影收敛。
