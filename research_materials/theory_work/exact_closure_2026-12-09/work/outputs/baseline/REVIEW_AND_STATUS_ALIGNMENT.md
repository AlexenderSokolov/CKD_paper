# R0.4 既有基线版本、勘误和采用状态

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。各 SHA-256 从本启动包重新计算。以下为旧轮已审接口和本轮勘误入口，新勘误等候非作者复核。

| 既有正文 | SHA-256 | 复核覆盖 |
| --- | --- | --- |
| [A0](../../inputs/round2/results/A_L1_L2/A0_errata.md) | fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547 | E05/E06/E10 的预算、分解、窗口乘序及扩张单例通过，原单位/相对误差和 §1/§9 的对应条文见 [L1 勘误](L1_CANONICAL_ERRATUM.md)。 |
| [A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a | 两个非零旋转分量、实际守恒度量和共同指定丢番图条件下的全前缀平方 HS 界、整数规则与 $O_\eta(N^{-1/2+\eta})$。 |
| [B0](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) | f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c | E01–E04 的最终正文及 E08 纠正。Quartz 的首槽、核与强迫审查，与写回对照及 E03 独立审查各自绑定确切范围。 |
| [B1](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) | a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a | 固定单频真实 matched row 的 $3<K_{\rm orb}<2+e^x$。传播项严格改善要求 $F>0,L\ge2$。B0/B1 采用解析行和，诊断修订见 [范数](PROPAGATION_NORM_ERRATUM.md) 与 [小除数](SMALL_DIVISOR_ERRATUM.md)。 |
| [C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df | 独立重启的物理目标 iff、指定分布族下界、严格合法 $\gamma$ 域及已证等差壳覆盖。 |
| [C1](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md) | 350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085 | 固定有限菜单、给定起点与充分包络的整数认证。旧 56 条曲线按相邻整数有理比较，见 [独立复算](../../inputs/round2/results/checks/c1_independent_certificate_check.json)。 |

受审范围和作者回避见 [审查索引](../../inputs/round2/results/reviews/README.md)、[A 审计](../../inputs/audit_round2/A_review.md)、[B 审计](../../inputs/audit_round2/B_review.md)、[C 审计](../../inputs/audit_round2/C_review.md) 以及 [版本复核](../../inputs/audit_round2/ledger_versions.json)。

## C0/C1 回执四处订正

1. **球壳的径向系数。** 径向权重由 Stirling 给出 $4^k k!(p/2+1)_k\asymp 4^k k^{2k+p/2+1}e^{-2k}$。对整函数指数型 $\tau<1/2$，取 $\tau<\tau'<1/2$ 与 Cauchy 半径 $k/\tau'$，加权项至多 $O((4\tau'^2)^k k^{p/2+1})$。相反 $F(s)=e^{\tau s}$（$\tau>1/2$）的范数项为 $(4\tau^2)^k(p/2+1)_k/k!$，不可和。已审等差临界见证有圆周界 $O(R^{-J-1}e^{R/2})$，以 $R=2k$ 代入，产出 $O(k^{p/2-2J-1})$。$J>p/4$ 充分，等号的实际行为不能从这一上界判定。
2. **独立重启的次序和分块。** $E_N^*=P_N\cdots P_1 W_g^*$，所用共同事件为 $P_N\cdots P_1\Pi_S\to0$ 强成立。所有更新方向在 $S$ 中，投影保持 $S$ 且在 $S^\perp$ 恒等，所以 $W_N\Pi_{S^\perp}=0$。完整误差按正交定义域作平方分解。$\Pi_{S^\perp}W_g^*=0$ 仅在完整覆盖的充要条件中判定。引用共同事件时保持独立同分布、单位特征和在 $S$ 中线性稠密的方向支撑。
3. **两个零起点的连续差值。** 未校准曲线的倒幂括号是 $1+N/\vartheta$。用 $U_0=a_0$ 的校准曲线括号是 $(b_\vartheta/a_0)^{1/\vartheta}+N/\vartheta$。在 $0<t<a_0$，从两条曲线各自解同一个阈值，由未校准所需长度减去校准所需长度的未取整差为 $\vartheta[(b_\vartheta/a_0)^{1/\vartheta}-1]$。整数各自取整。
4. **同起点同指数的两个比较条件。** 两曲线的倒幂括号在 $N\ge m$ 上有相同斜率。平移到 $N=m$ 比较即可。与未校准曲线比较时至少一样紧的条件为 $U_m\le R_\vartheta^{\rm raw}(m)$。与 $m=0,U_0=a_0$ 的校准分支比较，要求严格改善时的条件为 $U_m<R_{\vartheta,0}(m;a_0)$。括号大的曲线给小的均方上界。

对应证据为 [Quartz 历史回执与归档订正](../../inputs/round2/results/reviews/C0_C1_review_quartz.md) 及 [旧 Director 逐式核查](../../inputs/round2/results/reviews/C0_C1_review_director.md)。这里引用订正后的公式。

## 历史状态与下游引用

A0/A1/B0/B1/C0/C1 在旧任务账本为 done。C1 正文的 proved_candidate 及 C 线交接中的待签核是早于终审的状态；引用时使用上述实际受审版本与最终回执。旧命题账本中 REP-HS、HIST-C1-DYNAMIC、HIST-C2-RAW、HIST-C3-SHELLS、L2-CONSERVATIVE、REVIEW-C3-SPARSE 的 pending_canonical_revision 表示规范写回未完成。数学可用范围按旧审查、勘误及上表确定。论文采用仍以旧账本 `paper_integrated=no`、`coauthor_approved=not recorded` 为历史记录。B-ROW-OLD-3478fa4 的 refuted 状态保留，其合法替代使用 B0。

原八项 A2/A3/A4/B2/B3/C2/C3/C4 均在新注册表内，旧账本的 pending 是本轮起点。附加的算术、传播、C1.X、R0 与 I0 也按新注册表跟进。各旧结论的规范入口以数学适用域与实际后续采纳为准。旧状态见 [命题账本](../../inputs/round2/results/01_claims.csv) 与 [任务账本](../../inputs/round2/results/02_tasks.csv)。
