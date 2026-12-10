# 第七轮五份稿件的原合同覆盖审计

**原题新增闭合 0 项，结构通过 53/62，仍为 INCOMPLETE。** 审计人 `/root/scope07`。仅核对五份清单、正文声称的范围与此前覆盖，未参与推导或数学签核。各稿的数学接受以同版双非作者回执为准。文中“新增”以[检查点六余项](../../integration/REMAINING_ATOMS_v04.json)为基线。

[冻结注册表](../../../../plan/04_QUESTION_REGISTER.json)的 62 个题目散列和对应任务卡散列均与[原账本](../../../CLOSURE_LEDGER.json)及注册表相符。重跑交接核验 `--phase resume` 得完整性有效、9 项 PARTIAL、无错误。检查点六的 8 包、16 份回执通过结构核验。本次五份清单中 49 项文件及依赖记录去重后为 36 个文件，SHA-256 均相符。表中短码为各清单 SHA-256 前 12 位。

B 线保持同一真实紧致有限频 AR(2)、固定实际正定度量和初相、零初值、单位增益、已揭晓标签数 $N=T-1$。三篇 source 稿各在表中范围内，对真实输出非恒零的轨道给出 $\limsup_T\log\lVert r_T^{(L_T)}\rVert/[L_T\log(T/L_T)]=1$，每个固定有限容差均有无界坏槽。恒零输出的残差恒零。

| 稿件及原题 | 较既有结论真正增加的范围 | 不能外推的结论 |
|---|---|---|
| [source](../source/source_log_all_phases.md) · [清单](../source/manifest.json) `1c6539a471ed` · B3.3-paths、B3.4、B3.6 | 原正对数调度的失败判定覆盖每个指定初相和分量，去掉算术限制，补齐零 Perron 均值下的例外。还适用于每条固定非减整数调度 $L_T\to\infty$ 且 $L_T=O((\log T)^d)$，$d$ 为固定正整数。 | 仅结清 S-LOG-FIXED 对应的调度判定。无逐槽发散、每个晚期窗口都有坏槽或跨调度共用坏槽的保证。 |
| [powers](../powers/sector_saddle_v01.md) · [清单](../powers/manifest.json) `95ea072d2b28` · 同上三题 | 对每个固定 $c>0$、$2/3<\beta<1$ 的规定取整幂调度，从几乎处处初相和旧特殊域扩至任意算术、每个指定初相与分量，容许入口零点。 | $2/3$ 只标示本方法界限。$\beta=1$ 沿用既有线性分类。 |
| [phase](../phase/common_exception_v01.md) · [清单](../phase/manifest.json) `ed687a9970b6` · 同上三题 | 旧[无算术条件结果](../../integration/BSOURCE_ARBITRARY_ARITHMETIC_GENERIC_ACCEPTANCE_v01.json)先定路径，允许零测例外集随路径变化。现在对连续维数 $r\ge1$ 的连通闭包，及多分量中式 (1) 的 $W$ 在该分量上不恒为零者，各有一个 $\dim_H E\le r-1$ 的初相例外集。集外每个相位同时覆盖全部 $c>0$、$0<\beta<1$ 的规定幂调度。 | 坏槽可依赖相位与调度，未保证共享或任意预选子序列。$r=1$ 的零维集仍可不可数。未断言 $E$ 为解析零集，亦未沿用旧[次指数逆除数域](../../integration/BSOURCE_GENERIC_PHASE_ALL_POWERS_ACCEPTANCE_v01.json)的逐槽发散强度。 |
| [joint](../joint/truncated_discrepancy_v01.md) · [清单](../joint/manifest.json) `6da25078e441` · B3.3-universal、B3.3-paths、BP.2 | matched row 的中段有序误差给出式 (1) 的路径充分条件。用稿内可用条带宽度 $b$ 和外壳指数 $c_0$，旧 $\gamma<b$ 全联合域扩大到 $\gamma<b/(1-c_0/2)$，含 $\gamma=b$。若 $\log\log(e+D(k))=o(k)$ 则所有固定正对数斜率成功，涵盖全部有限 $\gamma$ 和部分无限 $\gamma$。 | $c_0$ 由旧外壳估计确定。新界只量化中段差，其余项用联合趋零。一般算术下的全联合与未覆盖路径仍待判，严格条件的等号及外域不能判失败。 |
| [arithmetic](../arithmetic/primitive_shell_v01.md) · [清单](../arithmetic/manifest.json) `339c1e4923fc` · A-L2.3 | $\sigma>2$ 且可实现频率内域 $U$ 有一点满足 $b(\alpha)>\kappa$ 时，任意合法半径区间含单点均可行。沿用原上界，补齐每个充分大整数 $N$ 上 $D_N^2/V^2$（$V>0$）与 $D_N^2$ 的族上确界同阶下界 $M_N^{2\sigma}/N$，$M_N=\log N/\log\log N$。 | 一次冻结参数组，见证成员可随 $N$ 变化。未定几何边界、最大算术常数、其余族及固定根式端点和准确低谷。$\sigma=2$ 仍保留[第五轮受限族](../../integration/AFAMILY_SIGMA2_ACCEPTANCE_v01.json)。 |

**S-POWER-FIXED 的合并余项。** 排除已由其他定理判定的情形后，$0<\beta\le2/3$ 仍需处理 $E$ 内的指定初相和未通过分量检验的部分。例外集只标出本法未判范围，不能据此认定该处收敛。高幂次稿对 $2/3<\beta<1$ 的所有初相仍适用。

对 joint 的有限 $\gamma$ 幂调度，令 $a=\min(1,b/\gamma)$（$\gamma=0$ 时取 1），$x=\min(\beta,1-c_0)$。充分条件为 $x/2+\min(x,1/2)<a$。此处 $b$ 与算术稿的 $b(\alpha)$ 分属两套定义。

**保留的父题义务。** A-L2.3、B3.3-paths 和 B3.3-universal 的缺口见表。BP.2 仍缺未覆盖增长域的真实有序差定量比较及宣称紧性所需的物理下界。B3.4、B3.6 仍需对齐同系统、同目标、同精度和路径下的充分与必要深度，指定路径失败不能给出最少首达层数或全尾预算。I0.1–I0.3 的七卷终审、最终冻结同步和活动归档仍待完成。
