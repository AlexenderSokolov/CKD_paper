# D6 · Claim–Evidence 对照表

> 交付物 D6（Task E：论文候选命题、证明、图注与 Claim–Evidence 对照表）。
> 本文件由 `make_claim_table.py` 从 `claims.py` 生成，与 `status_ledger.csv`、`claims.json` 同源，
> 因此三者的状态不可能互相漂移。命题的**完整陈述与证明**在 `paper_candidates.tex`；
> 本表只给压缩陈述与定位。

## 0 状态词与三条读法

状态词只有五个（SPEC L9），另加一个非状态词 `定义`：

| 状态 | 含义 | 本包中的处置 |
|---|---|---|
| `proved` | 陈述含全部假设，证明完整 | 可进正文或附录 |
| `proved_with_H3` | 补上缺失假设（exact realizability）后为真 | 只以修补版出现，原句记 `refuted_as_stated` |
| `conditional` | 仅在原句未携带的假设下成立 | 必须重述为定理，不得原样引用 |
| `refuted_as_stated` | 原句为假；已给修正版 | 不写入；修正版另立编号 |
| `refuted` | 命题为假（通常是 R01 的某句） | 不写入；作为“已修正”记录 |
| `unverified` | 本轮既无证明也无反例 | 只进 `open_questions.md` |

三条读法：

1. **状态不继承。** D4 明确说“平台把 D1/D2/D3 标为 verified 只说明交付与日志一致，不说明定理正确”。
   本表每条的 `status` 都是按 D4 的逐条复核（`REVIEW_MATRIX.csv`）重定的；D4 标 `需修正` 的 14 条全部改过。
2. **`decision` 与 `status` 是两件事。** 一条命题可以是真的（`proved`）却决定不写（`excluded`），
   例如 Φ_CKD 的同义反复（D6-03 写入脚注，D6-06 整条不写）。
3. **证据必须落到文件与节。** `proof_location` 列给交付物 + 文件 + 节；`verification_script` 列给脚本 + 检查 ID。
   脚本只提供代数见证，全称命题由证明承担（D4 §5）。

## 1 D4 复核意见的落实清单

D4 的 10 个问题簇（S1–S10）与 6 条跨任务项（X-01…X-06）在本包中的落点如下。
**凡 D4 与 D1/D2/D3 冲突处，一律以 D4 为准**，并在下表的“处置”列写明改成了什么。

| D4 编号 | 级别 | 问题 | 本包处置 | 落点 |
|---|---|---|---|---|
| S1 | 高 | `L̄` 在 D2（row-softmax）与 D3（归一化轨迹 S）中指不同对象；`Δ` 双重含义；`D1–D6` 与交付物编号冲突；`C-P6`/`C-T3` 与 R01 同名 | 轨迹 S 权重改记 `L^{(S)}`，`L̄` 只留给 row-softmax；角度增量 `Δ_ang`、预算缺口 `Δ_bud`；PE 定义改 PE-1…PE-6；R02 标签加 `R02-` 或整条废弃（见 notation_map.md） | notation_map.md §1–§3；本表 D6-16 备注；paper_candidates.tex §4 定义 |
| S2 | 高 | A1-P2 的 Φ=½‖Av−B_Aŷ‖² 对任意可逆 A 成立，是**同义反复**，不得当作贡献；R1/R3 的 `refuted` 定级过强 | Φ 降级为 Remark（D6-03，decision=footnote），正文只写二分句；R1/R3 改标 `refuted_as_stated`（D6-08/D6-09）；实质结论改为 D6-04（无固定内积下的梯度流） | D6-03、D6-04、D6-08、D6-09；tex §2；§8 表第 1–3 行 |
| S3 | 中 | B-P16 对原稿句标 `proved`；“欠三个显式假设”表述不准 | B-P16 → `conditional`（D6-38）；定理重写为 D6-37，X1–X3 进入假设；措辞改为“三条件以形容词/上标隐含” | D6-37、D6-38；tex Theorem 6.1 与 Remark 6.5 |
| S4 | 中 | D3 把“陈述缺假设”写成“定理为假” | C-P3 拆为 `refuted_as_stated` / `proved_with_H3`（D6-51 与 D6-47）；正文只写“补上 y_t=W_gφ_t 后成立” | D6-47、D6-51；tex Remark 5.6 |
| S5 | 中 | A3 声称六个 PE 定义但只有 PE-1…PE-4 被分离；PE-5 在两端都没有定理；PE-5 的范数未固定 | PE-5 固定为谱范数；由 Task D 的 T1 补上 PE-3 ⇒ PE-5（任意 m），反向 PE-5 ⇒ PE-3 标 `unverified`（D6-28） | D6-16、D6-25、D6-28；tex §4 |
| S6 | 中 | D2 `H1` 在 T=160 误差 2.5e7 仍记 PASS | 本包不引用 `H1` 的大 T 数值；凡有限层精确性只用 sympy/Fraction 的精确检查（E09）与 D4 RC-11 | check_claims.py E09；D6-36、D6-40 的 Checks 列 |
| S7 | 低 | A4-P5 “空洞地成立”措辞错误 | 改为“退化为 0=‖r_T‖，在 r_T≠0 时为假”（D6-35） | D6-35 |
| S8 | 低 | A1-P6 量词应为 v≠v* | D6-05 量词已收紧 | D6-05 |
| S9 | 低 | D3 `results.json` 把 C-P1 整条记 `conditional` | D6-50 拆成三部分（等式 proved / 周期轨道 proved / 一般轨道 conditional） | D6-50 |
| S10 | 低 | D2 `results.json` 无命题级状态表 | 本包 `status_ledger.csv` 为全部 60 条提供机器可读状态，D2 的 B-P1…B-P18 全部映射到 D6-37…D6-46 | status_ledger.csv |
| X-01…X-06 | 高/中/低 | 跨任务记号与 τ=0 措辞不一致 | X-01→notation_map §2；X-02→§3；X-03→§2；X-04→§4；X-05→§5；X-06→D6-45 与 tex Remark 3.3 | notation_map.md；D6-14、D6-45 |

## 2 主表

列说明：**状态**见 §0；**位置**是论文位置（正文 / 附录 / 脚注 / 不写入 / 暂留）；
**D4** 是 D4 的逐条判定（`confirm` 确认、`needs-fix-fixed` 需修正且已改、`corrected` 已更正、
`not-reviewed` 未复核、`n/a` 不适用）。

### 2.1 A1 — 固定点、可行泛函与梯度结构

*Task A / A1；对应 D1*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-01 | The coordinate recursion (7) equals v - eta(Av - (A - diag A)yhat). No term is missing. <br><sub>`lem:r02-matrix-form`</sub> | A causal; yhat_s = y_s for s <= T-1 | proved | D1 statement.md A4-P1; D1 proof.md 4.1 | check_corrections.py A4.1, A4.4; check_claims.py E01 | 附录 | confirm |
| D6-02 | If A_tt > 0 for all t, the iteration has the unique fixed point v* = A^{-1}(A - D_A)yhat, independent of eta != 0 and v^0. <br><sub>`prop:r02-fixed-point`</sub> | A_tt > 0 | proved | D1 statement.md A1-P1; D1 proof.md 1.1 | check_corrections.py A1.1, A1.2, A1.15 | 附录 | confirm |
| D6-03 | For every invertible A and every b, A^{-1}b is the unique minimiser of (1/2)‖Av-b‖^2, with Hessian A^T A > 0 and value 0 at the minimum. Phi_CKD is that functional with b = B_A yhat; the prediction loss ‖y-v‖^2 is minimised at v = y, not at v*. <br><sub>`rem:r02-feasibility`</sub> | A invertible | proved | D1 statement.md A1-P2; D1 proof.md 1.2; D4 S2 / RC-01 | check_claims.py E03; D4 review_checks.py RC-01 | 脚注/Remark | needs-fix-fixed |
| D6-04 | (i) g = Av-b is a Euclidean gradient iff A = A^T. (ii) It is the M-gradient of some potential iff MA is symmetric. (iii) Such M > 0 exists iff A is diagonalisable over R. (iv) For L with L_tt = 1 this holds iff L = I. Hence L != I implies no constant-metric gradient flow. <br><sub>`thm:r02-no-gradient`</sub> | M > 0 constant (state-independent) | **proved** | D1 statement.md A1-P3, A1-P4; D1 proof.md 1.3-1.4; D4 S2, RC-02 | check_corrections.py A1.7-A1.10; check_claims.py E04 | 正文 | confirm |
| D6-05 | rho(I - eta A) < 1 gives a quadratic Lyapunov function; V(v) = ‖v - v*‖^2 decreases for all v != v* iff ‖I - eta A‖_2 < 1, strictly stronger than rho < 1. <br><sub>`rem:r02-lyapunov`</sub> | A triangular | proved | D1 statement.md A1-P6; D1 proof.md 1.6 | check_corrections.py A1.13, A1.14 | 附录 | needs-fix-fixed |
| D6-06 | Psi(v) = (1/2)(v-yhat)^T A (v-yhat) has stationary set {v : (A+A^T)(v-yhat) = 0}; it does not have v* as a stationary point in general. <br><sub>—</sub> | A + A^T invertible for the sharper form | proved | D1 statement.md A1-P5; D1 proof.md 1.5 | check_corrections.py A1.11, A1.12 | 不写入 | confirm |
| D6-07 | Claim: a convex objective sharing the fixed point exists only for symmetric A. <br><sub>—</sub> | none | refuted | D1 statement.md A1-R2; D4 S2 | check_claims.py E03 (Hessian positive for random non-symmetric A = 3.0e-06 min eigenvalue) | 不写入 | confirm |
| D6-08 | Claim: the fixed point minimises no scalar loss at all. <br><sub>—</sub> | none | refuted_as_stated | D1 statement.md A1-R1; D4 S2 | check_claims.py E03 | 不写入 | needs-fix-fixed |
| D6-09 | Claim: a scalar objective shares the fixed point only in degenerate cases. <br><sub>—</sub> | none | refuted_as_stated | D1 statement.md A1-R3; D4 S2 | check_claims.py E03 | 不写入 | needs-fix-fixed |
| D6-10 | Claim: W_t does not converge to a constant operator even at the depth fixed point. <br><sub>—</sub> | none | unverified | D1 statement.md A1-R5; D1 limitations 3 | - | 暂留 | confirm |

### 2.2 A2 — Theorem 3 的 $\tau=0$ 端点

*Task A / A2；对应 D1*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-11 | C^T G_tau C = G_tau iff A_2 in O(d) and A_1 = tau(A_2 - I), for every tau in R and d >= 1. At tau = 0 this is C^T C = I iff A_1 = 0, A_2 in O(d). <br><sub>`prop:r02-tau-zero-isometry`</sub> | d >= 1; tau in R | **proved** | D1 statement.md A2-P1; D1 proof.md 2.1; D4 confirms (3.1) | check_corrections.py A2.1-A2.4; check_claims.py E05 | 正文 | confirm |
| D6-12 | For tau != 0, Q in O(d), A_2 = Q, A_1 = tau(Q - I): there is c in R with A_1 = c A_2 iff Q in {I, -I}, with c = 0 resp. c = 2 tau. <br><sub>`prop:r02-collinear`</sub> | tau != 0 (essential) | **proved** | D1 statement.md A2-P3; D1 proof.md 2.3; D4 confirms | check_corrections.py A2.7, A2.8; check_claims.py E06 | 正文 | confirm |
| D6-13 | With tau = 0, d = 2, Q = rot(pi/2): A_1 = 0 = 0*A_2, C^T G_0 C = G_0, and Q is neither I nor -I. <br><sub>—</sub> | tau = 0 | refuted_as_stated | D1 statement.md A2-P2; D1 proof.md 2.2; D4 RC-04 | check_corrections.py A2.4-A2.6; check_claims.py E05 | 不写入 | confirm |
| D6-14 | At tau = 0, A_1 = 0: with a zero multiplier allowed the predicate is true for every Q; with a non-zero multiplier required it is false for every Q. The dynamics decouples: p_{t+2} = (Q + Q) p_t. <br><sub>`rem:r02-tau-zero`</sub> | tau = 0 | **proved** | D1 statement.md A2-P4, A2-P5; D1 proof.md 2.4-2.5; D4 X-06 | check_corrections.py A2.6, A2.12, A2.13; check_claims.py E05, E06 | 正文 | confirm |
| D6-15 | All algebraic ingredients (G_0 = I, R = I, s_0 = ‖p_1‖, kappa = e, constant d) are defined at tau = 0. <br><sub>—</sub> | d >= 1; p_1 != 0 | proved | D1 statement.md A2-P6; D1 proof.md 2.5(4); D2 B-P13 | check_corrections.py A2.10, A2.11 | 脚注/Remark | confirm |

### 2.3 A3 — 持续激励（PE-1…PE-6）

*Task A / A3 与 Task D；对应 D1、D5*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-16 | PE-1 prefix full rank; PE-2 Cesaro covariance; PE-3 uniform sliding window; PE-4 square-summable angle increments (m=2); PE-5 uniform product compression (spectral norm); PE-6 / PE-6' angular coverage (unwrapped / mod pi diameter). <br><sub>—</sub> | u_t unit vectors; S_T, G_{t,L}, P_t as defined | 定义 | D1 statement.md 3.2; D5 statement.md 1.3 | check_windows.py D0-D2; check_claims.py E07, E08, E16 | 正文 | needs-fix-fixed |
| D6-17 | PE-3 with (L, mu) gives lambda_min(S_T/T) >= (mu/L)(1 - L/T). <br><sub>`thm:r02-pe-separations`</sub> | u_t unit | **proved** | D1 statement.md A3-T1; D1 proof.md 3.1 | check_corrections.py A3.1, A3.2 | 正文 | confirm |
| D6-18 | u_t = (cos(log t + 0.3), sin(log t + 0.3)): liminf lambda_min(S_T/T) = 1/2 - 1/(2 sqrt5) = 0.276393... > 0, while for every fixed L, inf_t lambda_min(G_{t,L}) = 0. <br><sub>`thm:r02-pe-separations`</sub> | m = 2 | **proved** | D1 statement.md A3-T2; D1 proof.md 3.2 | check_corrections.py A3.3-A3.5; check_claims.py E07 | 正文 | confirm |
| D6-19 | If every window of length L has Gram >= mu I then sum_s Delta_s^2 = infinity. <br><sub>`thm:r02-pe-separations`</sub> | m = 2, unit vectors | proved | D1 statement.md A3-T3; D1 proof.md 3.3; D5 proof.md 1.2 (R4) | check_corrections.py A3.9, A3.10 | 附录 | confirm |
| D6-20 | Along the log t orbit, Delta_s = log(1+1/s) and sum Delta_s^2 <= pi^2/6 < infinity. <br><sub>`thm:r02-pe-separations`</sub> | m = 2 | **proved** | D1 statement.md A3-T5; D1 proof.md 3.5 | check_corrections.py A3.3, A3.5 | 正文 | confirm |
| D6-21 | Block orbit with block lengths 2k, angles 0 then k^{-1/2}: sum Delta^2 = 2 sum 1/k = infinity, but S_T/T -> u_0 u_0^T (rank one) and every fixed window eventually lies in one half-block. <br><sub>—</sub> | m = 2 | proved | D1 statement.md A3-T4; D1 proof.md 3.4; D5 R5 | check_corrections.py A3.8; check_claims.py E08 | 附录 | confirm |
| D6-22 | u_1 = e_1, u_2 = e_2, u_t = e_1 (t >= 3): PE-1 holds with T = 2 while PE-2 and PE-3 fail. <br><sub>—</sub> | m = 2 | proved | D1 statement.md A3-T6; D5 R3 | check_corrections.py A3.6 | 附录 | confirm |
| D6-23 | PE-1 and PE-2 depend only on the multiset of directions; PE-3 and PE-4 do not. Two orderings of the same multiset have the same S_T but different error products. <br><sub>`thm:r02-pe-separations`</sub> | m = 2 | **proved** | D1 statement.md A3-T7; D1 proof.md 3.5; D5 R12 | check_corrections.py A3.6, A3.7 | 正文 | confirm |
| D6-24 | There is an orbit satisfying PE-2 with ‖E_t‖ >= e^{-pi^2/6} ‖E_1‖ > 0 for all t. <br><sub>`rem:r02-pe-scope`</sub> | m = 2; fixed-gain projection recursion; exact realisability | **proved** | D1 statement.md A3-T10; D1 proof.md 3.6 | check_corrections.py A3.3, A3.5; check_claims.py E17 | 正文 | confirm |
| D6-25 | With q = (1 - mu/(4L^2))^{1/2} < 1: ‖E_t‖_2 <= q^{floor(t/L)} ‖E_0‖_2. Hence PE-3 implies PE-5 with gamma = 1 - q. <br><sub>`thm:r02-pe-suffices`</sub> | PE-3 with (L, mu); unit vectors | **proved** | D5 statement.md 2.1-2.2; D5 proof.md 2.1-2.2 (lemmas 2.1, 2.2, corollary 2.3) | check_windows.py D0, D7-D14; check_claims.py E15 (2250 windows) | 正文 | not-reviewed |
| D6-26 | q*(L, mu, m) = sup{‖P_L ... P_1‖ : sum u_s u_s^T >= mu I} is attained and < 1; it is monotone non-increasing in mu and bounded by (1 - mu/(4L^2))^{1/2}. <br><sub>—</sub> | compactness of the constraint set | proved | D5 statement.md 2.2; D5 proof.md 2.3 | check_windows.py D8 | 不写入 | not-reviewed |
| D6-27 | ‖P_{theta_L} ... P_{theta_1}‖ = prod \|cos(theta_{s+1} - theta_s)\|; under PE-3, ‖E_{t+L-1}‖ <= exp(-2 h_0^2/(L-1)) ‖E_t‖ with h_0 = arcsin sqrt(mu/L); for m = 2, PE-3 iff PE-6'. <br><sub>`thm:r02-pe-two-dim`</sub> | m = 2; L >= 2; mu < L (if mu = L the product is 0) | proved | D5 statement.md 2.3; D5 proof.md 2.3, 1.2 (R6) | check_windows.py D8, D9, D16; check_claims.py E16 | 附录 | not-reviewed |
| D6-28 | Only D5 => every window has full rank is proved; the converse (uniform product compression implies a uniform Gram bound) is open. <br><sub>—</sub> | - | unverified | D5 limitations 3; D5 proof.md 1.2 (R8) | - | 暂留 | not-reviewed |
| D6-29 | The block orbit has ‖E_t‖ -> 0 at a polynomial rate while PE-3 fails for every fixed L. <br><sub>`prop:r02-pe-not-necessary`</sub> | m = 2 | **proved** | D5 statement.md 3 (R9); D5 proof.md 1.3 | check_windows.py D5; check_claims.py E08 | 正文 | not-reviewed |
| D6-30 | For the log t orbit every window of length L >= 2 is full rank, yet inf_t lambda_min = 0 and ‖E_t‖ >= e^{-pi^2/6} ‖E_1‖. <br><sub>`prop:r02-pe-fullrank`</sub> | m = 2 | **proved** | D5 statement.md 3 (R10); D5 proof.md 1.3 | check_windows.py D3, D4; check_claims.py E17 | 正文 | not-reviewed |
| D6-31 | PE-6 (unwrapped span) holds while PE-3 fails for the alternating orbit (1,0), (-1,0), ...; PE-6' (mod pi diameter) is equivalent to PE-3 for m = 2 up to the constant. <br><sub>—</sub> | m = 2 | proved | D5 proof.md 1.2 (R6) | check_windows.py D16 | 附录 | not-reviewed |
| D6-32 | With L = L(T) the bound reads ‖E_T‖ <= q(T)^{floor(T/L(T))} ‖E_0‖; a T-uniform rate requires returning to fixed (L, mu). <br><sub>—</sub> | L(T) non-decreasing | conditional | D5 statement.md 4 (F2); D5 proof.md 4.2 | - | 暂留 | not-reviewed |
| D6-33 | If u_{t+P} = u_t for all t then PE-2 iff PE-3 (take L = P). <br><sub>—</sub> | exact periodicity from t = 1 | proved | D5 proof.md 1.4 (R11) | check_windows.py D1 | 附录 | not-reviewed |

### 2.4 A4 — Eq. (7) 的对角排除

*Task A / A4；对应 D1*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-34 | v - L(v - yhat) and v - (Lv - (L - diag L)yhat) coincide iff diag L = 0. For L = [[1,0],[1,1]], yhat = (1,0), v^0 = 0: the correct map gives (0,1), the other gives (1,1). <br><sub>—</sub> | L unit lower triangular | refuted_as_stated | D1 statement.md A4-P2, A4-P3; D1 proof.md 4.2; D4 RC-08 | check_corrections.py A4.2, A4.3, A4.9; check_claims.py E02 | 不写入 | confirm |
| D6-35 | Both maps share the error matrix I - eta A, so the convergence rate and the T-layer termination are unchanged; only the limit changes. Under the wrong map the identity ‖v_T^{(T)} - ybar_T‖ = ‖r_T‖ degenerates to 0 = ‖r_T‖, which is false when r_T != 0. <br><sub>—</sub> | A = L; eta = 1 | proved | D1 statement.md A4-P5; D1 proof.md 4.5 | check_corrections.py A4.7, A4.10; check_claims.py E02 | 附录 | needs-fix-fixed |
| D6-36 | e^{l+1} = (I - eta A) e^l; for A = L, eta = 1, (I-L)^T = 0 and v^{(T)} = v* for every v^0; T-1 layers suffice when v^0 = 0. <br><sub>—</sub> | A_tt > 0; eta = 1 for the termination statement | proved | D1 statement.md A4-P4; D1 proof.md 4.3; D2 proof.md 9 | check_corrections.py A4.5, A4.6, A4.8; check_claims.py E09 | 附录 | confirm |

### 2.5 B — Corollary 2 的精确构造与层数语义

*Task B；对应 D2*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-37 | For every Q in O(d) and every T there is a T-layer two-head exact-prepared-token network with weights depending on (d,tau) only, whose position-T output at depth T equals v_T* exactly and satisfies ‖v_T^{(T)} - xbar_{T+1}‖ = ‖r_T‖ -> 0, with sum ‖r_t‖^2 <= e d/(1-tau^2). <br><sub>`thm:r02-cor2`</sub> | X1 exact prepared tokens; X2 depth = T (a family indexed by T); X3 source-only heads with eta = 1, theta = 1; \|tau\| < 1 | **proved** | D2 statement.md B-P12; D2 proof.md 5.2, 13; D4 3.2 (chain closed, RC-09 1.2e-81) | check_heads.py 45/45 (C1-C11, D1-D9); check_claims.py E09; D4 RC-09, RC-11 | 正文 | confirm |
| D6-38 | Read as printed, with no explicit quantifier on depth and no written hypotheses, the corollary asserts a relation between a limit and a depth that is not fixed. <br><sub>—</sub> | - | conditional | D2 statement.md B-P16; D4 S3 | - | 不写入 | needs-fix-fixed |
| D6-39 | L and Lbar = D^{-1}L have the same fixed point; I - Lbar = D^{-1}(D-I) + D^{-1}(I-L); (I-L)^T = 0 but (I-Lbar)^T != 0 when some Z_t > 1, and the 2x2 error is -c^3 u/(1+c)^2. <br><sub>`prop:r02-lbar-layers`</sub> | exponential kernel so L > 0; unit lower triangular L | proved | D2 statement.md B-P6, B-P9; D2 proof.md 7, 10; D4 RC-10 | check_heads.py C8, C9, D4-D6; check_claims.py E10 | 附录 | confirm |
| D6-40 | No depth independent of T makes the T-layer exactness hold for all T; the l-th subdiagonal of (I-L)^l is non-zero. <br><sub>`prop:r02-no-fixed-depth`</sub> | exponential kernel (all entries of L strictly positive) | **proved** | D2 statement.md B-P15; D2 proof.md 15; D4 RC-11 | check_heads.py D5, D8, D9; check_claims.py E09 | 正文 | confirm |
| D6-41 | Whether the row-softmax version converges as T -> infinity with depth = T is not established. <br><sub>—</sub> | - | unverified | D2 statement.md B-P14; D2 limitations | - | 暂留 | confirm |
| D6-42 | Per-layer weights depend on (d,tau) only; Q enters through the trajectory and the target; W_g = B_Q R^{-1} depends on Q but ‖W_g‖_HS^2 = d/(1-tau^2) does not. <br><sub>`rem:r02-q-dependence`</sub> | Q in O(d) | **proved** | D2 statement.md B-P11; D2 proof.md 12; D4 RC-09, RC-17 | check_heads.py E1-E4 | 正文 | confirm |
| D6-43 | At query t the shifted head reads targets y_s with s <= t-1; token s needs x_{s-2..s}, all observed at time s. <br><sub>—</sub> | X1 | proved | D2 statement.md B-P10; D2 proof.md 11 | check_heads.py F1, F2 | 附录 | confirm |
| D6-44 | With the two heads of A.1 and unnormalized exponentials, one layer computes v - eta(Lv - (L-I)yhat); with matched row-softmax it computes the Lbar analogue. <br><sub>—</sub> | X1, X3 | proved | D2 statement.md B-P4, B-P5; D2 proof.md 5.2, 6 | check_heads.py C1-C7, C11; D4 RC-09 | 附录 | confirm |
| D6-45 | At tau = 0 the algebraic construction is defined (G_0 = I, R = I, kappa = e) and the residual limit holds; the dynamics decouples by parity. <br><sub>`rem:r02-tau-zero`</sub> | \|tau\| < 1 includes 0 | proved | D2 statement.md B-P13; D1 A2-P5; D4 X-06 | check_heads.py G1-G4; D4 RC-12 | 脚注/Remark | needs-fix-fixed |
| D6-46 | theta != 1 changes the implemented matrix; a diagonal perturbation 1 + eps of L breaks the T-layer termination. <br><sub>—</sub> | X3 | proved | D2 statement.md B-P18; D2 proof.md 16.1 | check_heads.py C10, D7 | 不写入 | confirm |

### 2.6 C — 两套预算、缺口与假设修补

*Task C；对应 D3*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-47 | Under exact realisability, kappa_t > 0 and W_0 = 0: sum_{t<=N} ‖r_t‖^2/kappa_t = ‖W_g - W_0‖_HS^2 - ‖W_g - W_N‖_HS^2. <br><sub>`lem:r02-ledger`</sub> | H1-H4 of D3 (Hilbert space, HS target, exact realisability, source-normalised recursion) | proved | D3 statement.md C-L1; D3 proof.md 1 | check_scale.py C1, C5, C11; check_claims.py E11 | 附录 | confirm |
| D6-48 | Trajectory U: sum ‖r_t‖^2/kappa_t = d/(1-tau^2) - ‖W_g - W_N‖^2, sum ‖r_t‖^2 <= e^{s^2} d/(1-tau^2). Trajectory S: the same with kappa = e, plus ‖eps_t‖^2 <= s^2 e d/(1-tau^2) for the physical-unit error. <br><sub>`thm:r02-budget`</sub> | d >= 1, \|tau\| < 1, Q in O(d), p_1 != 0, Q orthogonal | **proved** | D3 statement.md C-T1, C-T2; D3 proof.md 6; D4 RC-14, RC-15, RC-17 | check_scale.py A1-A4, B1-B3, C1-C7; check_claims.py E13 | 正文 | confirm |
| D6-49 | L_{t,s} = (L^{(S)}_{t,s})^{s^2}; if y_1 != 0 and p_2 != p_1 then r_2 = s rbar_2 iff s = 1. Exact instance: r_2 = 2e^{-6}, s rbar_2 = 2e^{-3/2}. <br><sub>`prop:r02-two-scales`</sub> | same family; s > 0 | **proved** | D3 statement.md C-T3; D3 proof.md 7; D4 RC-14 | check_scale.py C8-C10; check_claims.py E12 | 正文 | confirm |
| D6-50 | Delta_bud = ‖W_g‖^2 - sum ‖r_t‖^2/kappa_t = lim ‖W_g - W_N‖^2 >= 0, zero iff W_N -> W_g. On a periodic orbit Delta_bud = ‖W_g(I - P_V)‖^2, which vanishes iff the degree-one sector lies in V. <br><sub>`prop:r02-gap`</sub> | family hypotheses; periodicity from t = 1 for the second part | proved | D3 statement.md C-P1; D3 proof.md 8; D4 3.3 | check_scale.py F1, F2, F4, F5 | 附录 | needs-fix-fixed |
| D6-51 | As printed, thm:budget asserts the identity under 'W_g Hilbert-Schmidt' alone; with phi = 1, kappa = 1, W_g = 0, y_t = (-1)^t the left side is 21 and the right side is -1. <br><sub>—</sub> | as printed | refuted_as_stated | D3 statement.md C-P3; D3 proof.md 3; D4 S4, RC-13 | check_scale.py D1, D2; check_claims.py E14 | 不写入 | needs-fix-fixed |
| D6-52 | For every beta > 0 there is an admissible instance with ‖W_g - W_t‖_HS = Theta(t^{-beta/2}) and ‖r_t‖ = Theta(t^{-(beta+1)/2}). <br><sub>`rem:r02-no-rate`</sub> | H1-H4; m = 2; kappa = 1 | **proved** | D3 statement.md C-P2; D3 proof.md 9; D4 RC-16 | check_scale.py F3; D4 RC-16 (exponents 0.250/0.500/1.000) | 正文 | confirm |
| D6-53 | W_g = B_Q R^{-1} on the degree-one block realises y_t = B_Q p_t, with ‖W_g‖_HS^2 = ‖Q‖_F^2 + tau^2 d/(1-tau^2) = d/(1-tau^2) for orthogonal Q. <br><sub>—</sub> | \|tau\| < 1 | proved | D3 statement.md C-L3; D3 proof.md 4; D4 RC-15 | check_scale.py A1-A4; check_claims.py E13 | 附录 | confirm |
| D6-54 | p_t^T G_tau p_t = s^2 for all t, hence kappa_t = e^{s^2} (unscaled) and kappa = e (normalised). <br><sub>—</sub> | Q in O(d), A_1 = tau(Q - I), \|tau\| < 1 | proved | D3 statement.md C-L4; D3 proof.md 5 | check_scale.py B1-B3 | 附录 | confirm |
| D6-55 | Every bounded W into R^d is HS with ‖W‖_HS <= sqrt(d) ‖W‖_op. <br><sub>—</sub> | d < infinity | proved | D3 statement.md C-P4; D3 proof.md 4.4 | check_scale.py A5, A7, D6 | 不写入 | confirm |
| D6-56 | tau = 0 works (constant d); \|tau\| -> 1 blows up; \|tau\| = 1 fails because the HS representation breaks; Q = +-I work; s = 0 means p_1 = 0 and the normalised trajectory is undefined; W_0 != 0 raises the constant; finite N is exact. <br><sub>—</sub> | as listed | proved | D3 statement.md C-P6; D3 proof.md 10 | check_scale.py E1-E8 | 附录 | confirm |

### 2.7 D — 分离定理与 Fig. 1（原 Fig. 12）

*Round 01 Task B；对应 R01-B，D4 未复核*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-57 | On x_t = 47/40 - (7/8)5^{-t}: r_t -> 0 with \|r_t\| <= 12*5^{-t}; ‖E_t‖_2 decreases to lambda = 0.4871488244649378... > 0 and stays above 364/(545 sqrt2); E_t -> lambda w w^T with w = (1,-1)/sqrt2. <br><sub>`prop:r02-separation`</sub> | exact realisability (identity for this orbit), fixed-gain projection, kappa_t bounded | **proved** | R01 B_operator_gap/statement.md T3, T5; proof.md 4, 6; evidence/fig12_residual_operator_summary.json (legacy, consistency only) | R01 verify_exact.py E9-E14; check_claims.py E18 (lambda^2 bracketed to 1e-19), E20 | 正文 | not-reviewed |
| D6-58 | The companion matrices of x_{t+1} = -x_t - x_{t-1} and x_{t+1} = (6/5)x_t - (1/5)x_{t-1} have characteristic polynomials lambda^2 + lambda + 1 and lambda^2 - (6/5)lambda + 1/5; they are not similar. <br><sub>`rem:r02-two-ar2`</sub> | - | **proved** | R01 B_operator_gap/statement.md 1.3; check_claims.py E20 | check_claims.py E20 | 正文 | not-reviewed |
| D6-59 | R01-B T5 writes B_1 = 364/545 in the w-coordinate and then divides by sqrt2 again; direct computation gives \|E_1 . w\| = 364/(545 sqrt2) = 0.4722694832..., which is the bound actually used. <br><sub>—</sub> | - | proved | R01 B_operator_gap/statement.md T5; check_claims.py E18 | check_claims.py E18 (B1 = 0.472269483214502 vs 364/(545 sqrt2) = 0.472269483214501) | 不写入 | not-reviewed |

### 2.8 X — 跨任务与首创性

*—*

| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |
|---|---|---|---|---|---|---|---|
| D6-60 | No systematic literature comparison was carried out for any item in this pack. <br><sub>—</sub> | - | unverified | D4 8.1 (no literature search); D5 limitations 10 | - | 暂留 | confirm |

## 3 统计

共 **60** 条。按状态：

| 状态 | 条数 |
|---|---|
| `proved` | 47 |
| `refuted_as_stated` | 5 |
| `unverified` | 4 |
| `conditional` | 2 |
| `refuted` | 1 |
| `definition` | 1 |

按论文位置：

| 位置 | 条数 |
|---|---|
| 正文 | 21 |
| 附录 | 19 |
| 脚注/Remark | 3 |
| 不写入 | 12 |
| 暂留 | 5 |

**进正文的 `proved` 命题共 20 条**：D6-04、D6-11、D6-12、D6-14、D6-17、D6-18、D6-20、D6-23、D6-24、D6-25、D6-29、D6-30、D6-37、D6-40、D6-42、D6-48、D6-49、D6-52、D6-57、D6-58。

## 4 不可写入正文的清单（摘要）

完整清单与替换句见 `paper_candidates.tex` 第 8 节表 2。这里只列“为什么不能写”的一句话版本：

| 不能写 | 一句话理由 | 对应条目 |
|---|---|---|
| CKD 最小化 Φ_CKD / 有最小二乘目标 | 对任意可逆 A 都成立，且在极小点恒为 0，与核、特征、预算无关 | D6-03 |
| 只有对称 A 才有凸目标 | AᵀA≻0 与对称性无关（R01 的实质错误） | D6-07 |
| CKD 绝不最优化 / 固定点不最小化任何损失 | 只在字面全称量词下为假；实质问题是梯度结构 | D6-08、D6-09 |
| A₁∝A₂ ⟺ Q∈{±I}（不加 τ≠0） | τ=0 时 A₁≡0，谓词失去内容 | D6-12、D6-13 |
| 协方差 PE ⇒ 恢复 / 经典 PE 不足 | 前者假；后者对滑窗 PE 为假（滑窗 PE 充分） | D6-24、D6-25 |
| PE 是恢复的必要条件 | 分块轨道已否证 | D6-29 |
| 每窗满秩就够了 | log t 轨道每窗满秩但不恢复 | D6-30 |
| 预算给速率 / 统一速率 / 几何加速收敛 | 对每个 β>0 有 t^{−β/2} 的实例 | D6-52 |
| Theorem 3 蕴含算子恢复 | 缺口可正而 r_t→0 | D6-50 |
| 两套预算差一个 s² 因子（可直接互换） | 两条不同序列，L=(L^{(S)})^{s²} | D6-49 |
| 原稿 Eq.(7) 漏项 / 原稿 thm:budget 是错定理 | 错在 R01-C 的矩阵化与假设表，不在原稿 | D6-01、D6-51 |
| 单一固定深度 Transformer 实现 Corollary 2 | B-P15 已否证；结论是网络族 | D6-40 |
| row-softmax 也在 T 层精确终止 | (I−L̄) 不幂零，2×2 误差 −c³u/(1+c)² | D6-39 |
| τ=0 可由连续性含动力学一起延拓 | 轨道按奇偶解耦 | D6-14 |
| 9/7 与 0.4871 是同一现象 | 不同轨道、不同归一化、伴随矩阵不相似 | D6-58 |
| 本文首创 / 首次 | 本轮未做系统文献比对 | D6-60 |

## 5 复现

```bash
cd results/E_paper_integration
python3 -I check_claims.py             # 20 项独立检查（精确有理/符号 + 反例）
python3 -I make_figure.py              # Fig. 1 数据与 PDF（精确有理算术）
python3 build_paper_candidates.py      # 重建 ledger + 图 + 检查 + 两次 pdflatex
pdflatex paper_candidates.tex && pdflatex paper_candidates.tex
```

上游脚本（只读输入，未改动）：`check_corrections.py`（D1，50/50）、`check_heads.py`（D2，45/45）、
`check_scale.py`（D3，50/50）、`review_checks.py`（D4，19/19）、`check_windows.py`（D5）。

## 6 已知缺口

`unverified` / `conditional` 条目共 6 条，全部进入 `open_questions.md`：

- **D6-10** R01: W_t does not converge as an operator — Claim: W_t does not converge to a constant operator even at the depth fixed point.
- **D6-28** PE-5 does not imply PE-3 — Only D5 => every window has full rank is proved; the converse (uniform product compression implies a uniform Gram bound) is open.
- **D6-32** Growing windows L = L(T) — With L = L(T) the bound reads ||E_T|| <= q(T)^{floor(T/L(T))} ||E_0||; a T-uniform rate requires returning to fixed (L, mu).
- **D6-38** The printed Corollary 2 is conditional — Read as printed, with no explicit quantifier on depth and no written hypotheses, the corollary asserts a relation between a limit and a depth that is not fixed.
- **D6-41** Row-softmax limit with depth equal to prefix length — Whether the row-softmax version converges as T -> infinity with depth = T is not established.
- **D6-60** Novelty — No systematic literature comparison was carried out for any item in this pack.

另有一条 R01 内部不一致（D6-59：T5 的中间常数 B₁ 差一个 √2）不影响任何写入的句子，
见 `open_questions.md` Q-8。
