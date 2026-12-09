# B 线续研交接｜六个冻结问题，三个可并行的研究方向

**截至 2026-12-09 停止快照，BP.2、BP.3、B3.3-paths、B3.3-universal、B3.4、B3.6 在正式账本均为 `PARTIAL`。** 全项目 62 项中已闭合 51 项。下文按原稿、审稿及证书整理，保留原作者和非作者的结论层级。这次交接核对了关键稿件的字节与状态，没有重新证明所有定理。下列路径从新包根解析。原合同及验收规则见 `work/tasks/B_DEPTH_ALL_REMAINING.md` §§2、5.3、6.2–6.3、7.3–7.6、8–9，逐题原哈希、责任稿与已登记回执见 `work/outputs/CLOSURE_LEDGER.json`。以 `work/outputs/OPEN_ITEMS.md`、`work/outputs/FINAL_REPORT.md` 确认停止边界；`work/outputs/RESUME.md` 含多轮时间线，末尾旧分工不等于待执行队列。

**接手第一步。** 将第十六轮已有逐式回执补登记到续研工作账本中的 B3.4 子项，并在 B3.3-paths 对应参数行引用该局部结论。先核受审正文与两份回执的完整路径、哈希、局部和父级字段（见方向二的四周期条目）。保留原上传账本作为停止快照，续研工作账本中六个父项仍为 PARTIAL。

## 固定模型和读数

固定一个真实有限维守恒 AR(2) 系统及初态，轨道紧致、有限频，允许共振、有限闭包、直流、零幅及负一模态。实际正定度量 \(G\) 可以不守恒。相邻状态为 \(z_t=(x_t,x_{t-1})\)，物理标签 \(y_t=Bz_t=x_{t+1}\)，核 \(K_{ts}=\exp(z_t^\top Gz_s)\)，读出 \(W_g=BG^{-1/2}\pi_1\)。每个前缀从零预测开始，单位层步长。第 \(T\) 槽只读 \(N=T-1\) 个已揭晓标签，\(L\) 单独计。默认取原单位欧氏末槽误差；使用第一输出、时间窗最大、前缀均方或两阶段极限时逐项标注。

令 \(Q_{ts}=\mathbf1_{s\le t}K_{ts}/K_{ss}\)，\(Z_t=\sum_sQ_{ts}\)，\(A_{ts}=Q_{ts}/Z_t\)，\(D_A=\mathrm{diag}(1/Z_t)\)，\(U=I-A\)。原 source 与 matched row 的公共固定点残差满足 \(Qr^*=y\)。真实有限前缀分别为

\[
 r_{\rm src}^{(L)}=r^*+(I-Q)^L(y-r^*),\qquad
 r_{\rm row}^{(L)}=r^*+U^L(y-r^*).
\]

在 \(T=1\) 两者均保留 \(y_1\)。全称结论的系统、\(G\)、读出、初态须先固定。若以坏路径否定全称，给明确 \((T_j,L_j)\to(\infty,\infty)\)、实际相位访问及无界子序列上的物理误差违例。跨参数族的上确界须列出可变参数与共享常数。

## 逐题验收

| 原 ID | 已有可用接口 | 完成原题时要交的具体东西 |
|---|---|---|
| BP.2 | 同前缀真实强迫的有序展开、有限 \(T,L\) 认证和在有 \(F/t\) 界时的短层改善；B3.2 已审的同系统比较 | 在冻结域给可计算的全整数 \(T,L\) 物理余项，连到增长层及 B3 指定路径。对同一系统、同一 \(\varepsilon\) 与 B1 比较改善、无改善、整数持平区。对子域声称紧或不可改善时，提供同物理量、同量词的下界。账本此项 review_records 为空，不能把邻题回执当本题全审。 |
| BP.3 | 给定前缀的全后续层求解包络；周期的物理固定点尾；有界失谐族另有物理尾 | 一般固定非周期实际 \(G\) 下，给 \(0<\delta<\varepsilon\) 的有效全晚前缀门槛 \(T_0(\varepsilon,\delta;\mathcal P)\)，使每个 \(T\ge T_0\) 都有 \(\|r_T^*\|\le\varepsilon-\delta\)；接上可计算的 \(L_0(T,\delta)\)，认证所有 \(L\ge L_0\)，再与 BP.2 对接中间层。固定某个 \(T\) 时也可直接核该槽的门槛。 |
| B3.3-paths | source 全系统预定路径保证的充要边界与若干非退化子域；matched row 固定层上极限及若干联合充分域 | 在同一张域表中分算法列固定 \(L\)、\(\max(1,\lfloor c\log T\rfloor)\)、\(\max(1,\lfloor cT^\beta\rfloor)\)（先固定 \(c>0,0<\beta\le1\)）、过固定点门槛后的大层全尾、source 的 \(T-1\) 及真实必要性。列充分、失败、必要、等号与相邻整数。另列固定 \(T\) 的极限和固定精度的可行整数对。 |
| B3.3-universal | 固定非零常值系统已否定 source 的任意联合路径命题。matched row 在固定周期、实际度量于活动轨道上守恒以及已审算术条带域有正面证据 | 对剩余的一般非守恒、非周期、过强小除数的固定系统，证明 matched row 沿任意整数 \(T,L\to\infty\) 的真实末槽趋零，或给一个固定系统、明确路径和真实非零误差子序列。反例若成，仅关闭该真伪问题；五类路径仍各有验收。 |
| B3.4 | 常值 source 的真实最少 \(T-1\) 层、matched row 的不同谱式；非常值 source 有三项局部定理及无直流四周期局部双审 | 分算法给非周期/多频及一般 \(G\) 的实际必要深度。对 source 分精确达到固定点与达到物理容差，处理临界等号和取整。对 matched row 验实际物理慢模系数、其余模式与 \(r_T^*\) 合成后的下界。 |
| B3.6 | 同域对照初稿，固定混合实例至多项式、指数条带的递进双审，第一输出两阶段真实谱矩双审 | 交“系统域、算法、物理目标、量词、充分率、必要率、尚未匹配区间”的更新对照。需对超出已审条带的原域、预指定路径必要率、真实谱边缘、非周期 source 有效起点分别写明数学结果及其证据。逐系统收敛本身不给有效整数调度。 |

## 方向一｜同轨道强迫与全部联合路径（BP.2、B3.3-universal，供 B3.3-paths、B3.6 使用）

1. **从已保存的真实恒等式出发。** 记 \(J\) 为同一轨道的相位采样，\(\mathcal A\) 为实际归一化 Haar 算子，\(f_\ell=(I-\mathcal A)^\ell y\)。则 \(H^{(\ell)}=(J\mathcal A-AJ)f_\ell+D_A Jy\)，\(r^{(L)}-Jf_L=\sum_{\ell<L}U^{L-1-\ell}H^{(\ell)}\)。这里的 \(y\) 表示相位标签函数，有限前缀值由 \(J\) 采样。所有行和层共享 \(A\) 和真实标签。已有带符号路径式；在 \(\|H_t^{(\ell)}\|\le F/t\) 分支，余项有 \(\frac FT\sum_{k<L}\binom L{k+1}(C_0\mathcal H_T)^k/k!\)，\(C_0=q_{\max}/q_{\min}\)，\(\mathcal H_T=\sum_{u<T}1/u\)。B3.2 的固定无直流守恒圆 \(x=1/100\) 在 \(c=93/200\) 有严格扩大后的短对数双边率，条件式 (5) 等号仍不能据此判定。入口为 `work/outputs/theory/B_PROPAGATION_FORCING.md` §§2–5、`work/outputs/theory/B3.md` (4)–(7)、`work/outputs/theory/B3_matchedrow_general_metric_forcing.md`。
2. **已有域先划入覆盖表。** 第七轮局部逐式记录包括每个有限周期任意 \(G\)、实际 \(G\) 在活动轨道上守恒的固定任意有限频（含共振及固定 Liouville），以及全父域中单项 \(\sup_L\|[U_T^Lr^*]_T\|\to0\)。第十九至二十七轮逐步处理固定立方数混合度量实例的高频和线性深度，第二十七轮已到该实例任意整数联合路径。第二十八轮局部双审推广至固定多项式小除数；第二十九轮局部双审覆盖 \(2\gamma<b\)，真实混合、非守恒、共振与有限成分均可，常数逐系统。令 \(D(K)=\max(1,\max_{0<|u|\le K}|1-\chi_u(\alpha)|^{-1})\)，其中只取商群非平凡角色，\(\gamma=\limsup_K K^{-1}\log D(K)\)。\(b\) 是实际核乘子、\(d_G^{-1}\)、特征以及冻结步 \(J,J_2\) 等共享的可用 Fourier 指数。核的某个单独解析宽度不能充当共同 \(b\)。证据为 `work/outputs/reviews/seventh_equation_audit_B3_universal.md`、`work/outputs/theory/B3_mixed_metric_polynomial_divisors.md`、`work/outputs/theory/B3_mixed_metric_exponential_divisors.md`、`work/outputs/reviews/twentyninth_equation_audit_B3_exponential.md`、`work/outputs/reviews/twentyninth_adversarial_audit_B3_exponential.md`。
3. **首个可独立复核的增量。** `work/outputs/theory/B3_mixed_metric_truncated_second_average.md`（SHA 前缀 `a6b5bb5b1a75`）把第二次伴随共轭截在 \(M_h=\lfloor a\log(1/h)\rfloor\)，声称充分条件可放宽至 \(\gamma<b\)。对冻结原稿独立核 \(O(h^{2+\zeta})\) 一步余项、\(N=O(h^{-2-s}\log(1/h))\) 步累积、时间冻结损失，以及小弧、外壳、source 固定点项和深尾的每一次除数损耗。用同一正条带逐段核算，再与第二十九轮两份审稿对照；目前不把 \(\gamma=b\) 或任何逆命题计入。
4. **超预算和有限精度分别推进。** 对超预算的固定非守恒轨道，在真实查询相位下保留有限几何和 \(\min(t,2/|1-\chi_u(\alpha)|)\)，与实际 \(F_p=(I+p\mathcal A)^{-1}y\) 的高频尾同时估计；或者直接估带符号的 Duhamel 末槽。可检验的另一接口是对实际强迫分子 \(b_0\) 及可和层差 \(b_{\ell+1}-b_\ell\)，控制 \(K_{T,j}b=[(I-U_T^j)Q_T^{-1}Jb]_T\) 的跨 \(T,j\) 作用。多项式小除数下已得层差 \(O((\ell+1)^{-5/4})\)；在更弱算术条件使用前须重证其适用性。参见 `work/outputs/theory/B_PROPAGATION_FORCING_VARIATION.md` §3、`work/outputs/theory/B3_depth_matching_map.md` §3。即使条带子域已有定性全路径定理，BP.2 仍需要算术输入表示、常数、符号与尾误差、指定 \((T,L)\) 的可计算上界。

## 方向二｜物理固定点、source 门槛与两协议必要性（BP.3、B3.4，供两项 B3.3 使用）

- **已有长深度与失谐结果。** 一般固定前缀有 \(\|[U_T^L(y-r^*)]_T\|\le P_T\eta_T^{L/2}\)，\(\eta_T=1-\frac12\min_{t\le T}1/Z_t\)，\(P_T^2=\sum_{s\le T}w_s\|y_s-r_s^*\|^2/w_T\)，权 \(w\) 见原稿 §2。若 \(P_T\le\delta\) 取 \(L_0=0\)，其余可取 \(\lceil\log(P_T^2/\delta^2)/[-\log\eta_T]\rceil\)。有限周期另有 Gram 收缩固定点尾。第十三、十四、十七轮分别对四周期失谐导数/峰值、固定深度缩放失谐、四阶失谐商全深度及真实物理标签子域给出局部审查。最后的物理域为 \(\alpha=\pi/2-\beta\)，\(0\le T\beta\le C_0\)，预先固定正定矩阵紧集、读出统一有界，真实下一槽用 \(B=(2\cos\alpha,-1)\)。得 \(\|r_T^*\|=O(T^{-1})\)，matched-row 求解尾 \(O((L+1)^{-1/4}+T^{-1/4})\)。这允许随 \(T\) 换频率；固定非零失谐最终离开该缩放域。入口为 `work/outputs/theory/B_PROPAGATION_LONG_DEPTH.md`、`work/outputs/theory/B_PROPAGATION_PERIODIC_RAMP_LIMIT.md`、`work/outputs/theory/B_PROPAGATION_JOINT_DETUNING_FIXED_DEPTH.md`、`work/outputs/theory/B_PROPAGATION_JOINT_DETUNING_HARMONIC_TAIL.md`、`work/outputs/theory/B_PROPAGATION_JOINT_DETUNING_PHYSICAL.md`，物理稿对应 `work/outputs/reviews/seventeenth_equation_audit_BP3_A1.md` 和 `work/outputs/reviews/seventeenth_adversarial_audit_BP3_A1.md`。
- **BP.3 第一处缺口。** 能量不等式 \(\sum_t\|r_t^*\|^2/K_{tt}\le\|W_g\|_{HS}^2\) 与自核有界给 \(r_t^*\to0\)，尚缺一般非周期轨道可认证的有效整尾模。先固定有效输入和 \(0<\delta<\varepsilon\)，为 \(\sup_{T\ge T_0}\|r_T^*\|\le\varepsilon-\delta\) 构造终止证书。可直接控制物理读出，或在有实际轨道特征闭张成空间 \(\mathcal S\) 的可计算投影时，验证 \(\|(W_g-W_{N_0})\Pi_{\mathcal S}\|_{HS}\le(\varepsilon-\delta)e^{-M^2/2}\)，\(M\ge\sup_t\|G^{1/2}z_t\|\)，并证明算法在声明域终止。仅固定能量总额无法定位最后一次较大误差。将 \(N_0,T_0,L_0\) 的整数及前一允许整数写清，再与方向一上界在同一前缀取包络。
- **B3.4 已有物理见证。** 非零常值 \(b\) 的固定 source 在 \(T\ge2,\ 0\le L\le T-2\) 恰有 \(r_T^{(L)}=(-1)^L\binom{T-2}{L}b\)，其后为零；对 \(\varepsilon<|b|\) 最少层数恰为 \(T-1\)。同一系统 matched row 一层已给 \(b/T\)，固定 \(T\) 的深尾幅值渐近 \(|b|(1-1/T)^L\)。第十三轮局部双审的非常值 source 有三段：活动非恒定有限频在任意实际 \(G\) 下足够近终止时瞬态指数小；若含一个恒正标签坐标且 \(R=\sup_t z_t^\top Gz_t<\log2\)，任何 \(1\le L=o(T)\) 发散；进一步要求实际 \(G\) 守恒时有唯一固定线性斜率分界，临界处**瞬态**为 \(T^{-1/2}\) 阶，物理残差趋零。参见 `work/outputs/checks/B3_source_necessity.md`、`work/outputs/theory/B3_source_nonconstant_depth_threshold.md`、`work/outputs/reviews/thirteenth_equation_audit_B3_4_nonconstant_source.md`、`work/outputs/reviews/thirteenth_adversarial_audit_B3_4_nonconstant_source.md`。
- **无直流四周期已完成同版局部双审，需补回执索引。** 真实双分量 \(x_t=b i^t\)（实平面记法），\(A_1=0,A_2=-I_2,G=g I_4, b,g>0\)，\(y_t=x_{t+1}\)。\(L=0\) 误差恒 \(b\)，所有 \(1\le L(T)=o(T)\) 发散。对于固定 \(0<c<1\)、指定的 \(\max(1,\lfloor cT\rfloor)\)，唯一 \(c_*\) 以下发散，从 \(c_*\) 起收敛，等号的**真实物理误差**双边 \(\asymp T^{-1/2}\)。\(c\ge1\) 最终达到固定点；\(T-2\) 层仍有非零、指数小的瞬态 \(b e^{-2gb^2(T-1)}\)。不据此判定仅有 \(L/T\to c_*\) 的任意整数路径。原件 `work/outputs/theory/B3_source_quarter_turn_no_dc.md`（SHA `d50ac5061492870ce8c3b7768196fa3d8fa675323590b4708e3ae5956516d16c`）。`work/outputs/reviews/sixteenth_equation_audit_B3_4_quarter_turn_no_dc.json` 的 `child_verdict=PASS` 与 `work/outputs/reviews/sixteenth_adversarial_audit_B3_4_quarter_turn_no_dc.json` 的 `subtheorem_verdict=PASS` 对同一稿，两份 JSON 的顶层 `verdict=NEEDS_REVISION`、`answers_original_contract=false`。B3.4 的旧账本只挂对抗 JSON，B3.3-paths 的旧摘要也仍称该子稿待审。下一次更新工作账本时补挂已有逐式记录（SHA `68614bc9fcf62b8b78b1e9debf0ca1190541184a5388e71edc84c45866d37f2f`），并在 B3.3 引用该子域。
- **下一数学动作。** 对一般实际 \(G\) 的非周期/多频 source，用 \((I-Q)^L(y-r^*)=(-1)^L(Q-I)^L(y-r^*)\) 的真实带符号多链与 \(r_T^*\) 对齐，先从 \(L=T-2\) 的单条链和临界附近相邻整数做域内比较。对 matched row，从固定前缀实际读出 \(e_T^\top P_\lambda(y-r^*)\) 着手，\(P_\lambda\) 是 \(U_T\) 对慢特征值的谱投影；若并列则保留广义块，给 \(r_T^*\)、其余块和相消的控制。随后单列 \(T\) 是否增长、阈值可否有效、下界是哪一个真实物理分量。

## 方向三｜指定深度与物理谱的同域匹配（B3.3-paths、B3.6）

**先填已可判的格。** 固定 \(T\)，两协议趋 \(r_T^*\)。固定 \(L\) 时 matched row 的晚前缀上极限是 \(\max_{\theta\in H}\|f_L(\theta)\|\)，全晚容差的等号需实际余项判定。对确定的整数路径，source **对全部固定系统保证**的充分必要时序是最终 \(L(T)\ge T-1\)（常值见证可用于所有未达边界的无界子序列）。所以固定 \(c>0\) 的对数路径全域保证失败；幂路径只有 \(\beta=1,c\ge1\) 给全域保证；非恒定子域有前述更细分界。取 \(L=T-2,T\to\infty\) 即给 source 任意联合全称的固定反例。对 matched row 的每个正对数及幂路径，在方向一已审联合域内收敛，其他域及路径的必要率仍需单列。旧对照稿写成时为 47/62–48/62，其中“固定混合度量线性/幂深度仍缺”的文字已由第二十六至二十九轮局部双审推进，不能照抄为当前待办。参见 `work/outputs/reviews/seventh_equation_audit_B3_paths.md`、`work/outputs/theory/B3_depth_matching_map.md`、`work/outputs/RESUME.md` 记录 #525、#550、#563、#568。

**谱证书的对象。** 固定 \(\rho=\sqrt[3]2\)，\(\alpha=2\pi(\rho-1,\rho^2-1)\)，\(x_{t,j}=\cos((t-1)\alpha_j)\)，相位平面度量对角块 \(2I_2\)，交叉块 \(\frac12 I_2+\frac14\mathrm{diag}(1,-1)\)，拉回到相邻状态。只取真实下一槽第一输出。\(\lambda_*=\inf\operatorname{supp}\nu_y\)，\(q_*=1-\lambda_*\)，其中 \(\nu_y\) 为此实际标签的 Haar 算子谱测度。定义 \(M_L=\limsup_{T\to\infty}|[r_T^{(L)}]_1|\)。以下三类运行或稿件须保持各自量词。

| 状态 | 真正得到的量 | 首次接手时核对的证据或动作 |
|---|---|---|
| 第三十轮同版局部双审 | \(J_{24}(1/8)<-5.66\cdot10^{-11}\)，\(\|g_{24}\|^2<1.64\cdot10^{-9}\)，从而 \(J_{24}(0.091)<0\)。\(\lim_{L\to\infty}M_L^{1/L}=q_*>0.909\)。 | `work/outputs/checks/B3_physical_spectral_sign_bound.md`、`work/outputs/reviews/thirtieth_equation_audit_B3_physical_spectrum.md`、`work/outputs/reviews/thirtieth_adversarial_audit_B3_physical_spectrum.md`，运行 `work/outputs/closeout/logs/030e62ce-5f2e-4ab3-9ae2-51b4a1bb1b06.log`。 |
| 同一系统低阈值作者证书，有限区间合成有复核，原稿待双审 | 声称 \(J_{96}(0.025)\le-1.779\cdot10^{-13}\)、\(\|g_{96}\|^2<3.90\cdot10^{-11}\)，由此 \(J_{96}(0.0205)<0\) 与 \(q_*>0.9795\)。 | `work/outputs/checks/B3_physical_spectral_sign_low_threshold.md`（SHA 前缀 `df9149f0836b`）、`work/outputs/closeout/logs/8ddca77a-0afe-4351-ab90-476cea293225.log`。按 192×192 网格、96 层逐步舍入递推、真实 Haar 与网格误差及转阈值的严格余量独立签核。 |
| 预指定短对数路径作者稿，待双审 | \(L(t)=\max(1,\lfloor c\log t\rfloor)\)，\(E_c(T)=\max_{\lceil T/2\rceil\le t\le T}\lvert[r_t^{(L(t))}]_1\rvert\)。若 \(c\log(1/q_*)<1/4\)，声称 \(\lim_T\log E_c(T)/\log T=c\log q_*\)。 | `work/outputs/theory/B3_physical_short_log_window_rate.md`（SHA 前缀 `ba5f6503d2f8`）。核同一实际有序余量 \(CLt^{-1/4}\)、二倍窗内的等深平台、随层一致的 Haar 平方均值误差及物理下界；分开处理两阶段极限、窗最大与逐槽读数。 |

看板 #570–571、#583–585 对 \(1/2\) 扩展、双分量推广、近匹配槽计数、正边缘主剖面给了待审推导，见 `work/outputs/closeout/runtime/BOARD_HISTORY.json`。先审冻结作者稿再决定是否另行冻结这些推导。一次或有限多个严格负谱矩只认证对应阈值以下有物理质量；判定 \(\lambda_*=0\) 需对任意趋零阈值证明正质量，或证明并定位正下边缘。若 \(q_*=1\)，窗指数零也容许次幂衰减；等号 \(c\log(1/q_*)=1/4\)、个别槽位零点及全向量逐槽必要率须保持开放。

## 与旧证书对接时容易重做或误用的路线

- BP.3 旧峰值的乘序已撤回。取实际 \(U^m r^*\) 后再按折扣权作全后续层尾界；五个前缀 \(T=16,32,64,128,256\) 的证书控制这一项，其中峰值层依次为 2、1、1、4、2。这个有限前缀样例及单层预像都不足以给 \(T,j\) 统一真强迫或总残差。参见 `work/outputs/checks/B_BP3_fixed_point_peak_all_depths.md`、`work/outputs/checks/B_BP3_first_forcing_preimage.md`、`work/outputs/RESUME.md`。
- 真实带权块最大诱导范数为 \(\max_t(1-A_{tt}+\sum_{s<t}A_{ts}\sqrt{t/s})\)；和相似变换后的谱二范数分开。黄金比小除数旧 \(1/\sqrt5\) 已在 \(j=1\) 被否，沿用安全 \(1/3\) 或独立有效证明。两项勘误见 `work/outputs/baseline/PROPAGATION_NORM_ERRATUM.md`、`work/outputs/baseline/SMALL_DIVISOR_ERRATUM.md`。
- 强 Liouville 下连续共轭势路线失效，仅否定该势法。抽象标量反例、随长度换频率、半阶源给出的形式谱尾、固定点传播的一项、前缀均方或有限壳浮点读数均不能单独提供固定系统的物理末槽反例。检查二次平均的乘序 \(D_2=-JA_++J_2+AS\)，及实际特征进入复条带时的双线性延拓；共轭约定、分母 \(Z_t\) 与实际对角项须从真实更新核对。
- 汇总每个新结论时保存原题 ID/原哈希、系统与算法、指标和量词、首个未闭合式、受审制品 SHA、两名独立非作者的角色及范围。下界若只在第一分量、某固定坏相位、某二倍窗或某个指定 \(c\) 成立，就在该格使用。没有单调性时不二分求最少深度。接受某一子定理后，由 B3.6 更新同域表，再把仍缺的格交回对应原题。
