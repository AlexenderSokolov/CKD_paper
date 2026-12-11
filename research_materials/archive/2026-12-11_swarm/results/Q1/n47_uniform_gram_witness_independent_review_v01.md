# Q1 第 47 阶 Gram 证书延拓 v01 非作者回执

**同版接受式 (1)、式 (2) 及两个物理扇区的固定预算。** 对实际 $x=1$ 的同一混合核，固定第 47 阶的精确密度即可为每个整数 $N\ge23$ 构造试验矩。逐块未缩放 Gram 误差严格小于 $3.15\times10^{-13}$。未见硬缺式。

## 版本绑定

受审稿哈希与指定值一致，三项直接依赖与受审稿的绑定表一致。下表为本席实测 SHA-256，路径相对本目录。第 47 阶证书的清单所列日志、检查器、输出及第 31 阶尾公式的哈希也与实测值一致。

| 文件 | SHA-256 |
| --- | --- |
| [director_n47_uniform_gram_witness_v01.md](director_n47_uniform_gram_witness_v01.md) | `2cb33c2cf06ee4b8d0baf19f2ee05005da2855f8b71e94fdb3a0006a7a8f96a2` |
| [第 47 阶交叉回执](cobalt_quartz_attenuation_47_review_v01/README.md) | `78c4ce057c3eb1958f5859b2dae06d804f460c0e47560938b467661e1e339a45` |
| [实际四块 Gram](director_four_parity_gram_v02.md) | `a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a` |
| [实际 Fock 合成与头部匹配](cobalt_fock_budget_v01/method_v01.md) | `a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512` |
| [第 47 阶证书清单](cobalt_quartz_attenuation_47_review_v01/manifest.json) | `0a2618b3edffb9c8db12b1d3e5f22fb0ea52705015b2ac0723e713ad7fc99eb9` |
| [第 47 阶原日志](cobalt_quartz_attenuation_47_review_v01/terminal_log.txt) | `73fc39c212a49269bffe89b656255e3c5f269a67118c89fbecff72237b7a660c` |
| [第 47 阶检查器](cobalt_quartz_attenuation_47_review_v01/verify_review.py) | `b7d97cc9c43321f82dffb5d174222b5b7d2bc2eb7703a932430a609d3c1bd748` |
| [第 47 阶检查记录](cobalt_quartz_attenuation_47_review_v01/review_check.json) | `b32214271a9e4943ca7db7ff561d8e5134d5bee1d8eca9fc71084a4eec6826e2` |
| [第 31 阶完整奇尾公式](cobalt_attenuated_nodes_31_v01/fock_corollary_v01.md) | `234970beeed13591d5a6d649e6a3797d66de3fe38fa87d2945cd2c72039d7a0f` |

## 式 (1) 与投影前证书

- 原日志第 826、1021 行是两个实际 $x=1$ 节点，含定点求解和原权重校正。采用已审的真实精确密度界，余弦、正弦分别为 $1.9944405880389$、$1.5606860754779$，取共同上界 $H=1.9944405880389$。两块等距正交且扇区系数为 $\pm1$，每块的 $L^2(\nu_u\otimes\nu_v)$ 范数至多 $H$。块权重质量为 $1/4$，故 Bernstein 单位分解和 Cauchy–Schwarz 给试验矩的加权绝对和至多 $H/2<1$。实际预算为同一个 $g=e^{-4}H_M/b$ 的预算，每扇区均小于 $0.740145$。
- 对每个扇区，联合半转令精确合成尾与真实导数源尾的偶数层均为零，首个尾层是 49。令 $\nu=11/2$。缩放后的合成层用 $e^{-4}H\nu^{d/2}/\sqrt{d!}$，导数层用 $e^{-\nu}\sqrt{32/55}\,d\nu^{(d-1)/2}/\sqrt{d!}$。后者使用 $e^{-v}v^{(d-1)/2}$ 在 $5/2\le v\le\nu$ 单调增加以及两方向共同的范数界。齐次层正交，分别用平方项的两步比求和后取平方根，再用三角不等式，直接给 $e^{-4}\|(EH_M-U')_{>47}\|<5.712\times10^{-15}$，全程在 $\Pi_{\mathcal F}$ 之前。小量有理复核确认该尾常数和预算常数。
- $Z_M=(U'-EH_M)_{\le47}$ 的评价只涉及原奇 Fourier 球，精确 Gram 匹配使所有这些系数为零。故 $Z_M\perp\mathcal F$。对任意 $n=2N+1\ge47$ 及任意允许的 $v$，$\langle Z_M,E_{\le n}v\rangle=\langle Z_M,Ev\rangle=0$，因此 $Z_M\perp\mathcal W_n$。$H_M$ 属于更大的 Fourier 球，而 $E_{\le n}H_N=\Pi_{\mathcal W_n}U'_{\le n}$。两式相减即得原稿的投影恒等式，符号及 $47<d\le n$ 均正确。$N=23$ 时中间段为空，矩差为零。
- 每扇区的两反射块在 Fock 中也正交。按实际分层，每块的平方能量为 $(r_N^{uv}-q_N^{uv})^{\mathsf T}M_N^{uv}(r_N^{uv}-q_N^{uv})$，这里是原未缩放 Bernstein 矩和 Gram。每块范数至多该扇区范数，投影收缩后可用证书去掉 $e^{-4}$。由 $e^4<55$，上界严格小于 $55\cdot5.712\times10^{-15}=3.1416\times10^{-13}<3.15\times10^{-13}$，没有额外的覆盖或扇区倍数。

## 式 (2) 与可采用范围

对 $0\le k\le N$，令 $d_k=2k+1$，两组正弦次数为 $A=2a+u$、$B=2b+v$，均在 $[0,d_k]$。四格分配的共同正弦数可取整数 $\eta_{11}=\max(0,A+B-d_k)\le\min(A,B)$，其余三格由边际与 $d_k$ 决定，均非负。这一单项式已经给 $D_k^{uv}$ 的对应对角元至少 $(5/2)^{d_k}/d_k!$，因为各 $\lambda_{uv}\ge5/2$，且该项的多项式展开系数含正整数的组合因子。保留这一 Gram 层及这一分量即可推出 (2)。升阶恒等式给 $E_{N,k}^{\mathsf T}r_N^{uv}$ 恰为固定 $p_M^{uv}$ 的 $k$ 阶矩。$k=4$ 的阈值由平方后有理比较确认为小于 $3.1\times10^{-12}$。

适用域是同一个固定试验密度在全部 $N\ge23$ 的固定容差。式 (2) 对每个固定 $k$ 给出统一于 $N$ 的分量区间，随 $k$ 的系数保留阶乘。$r_N$ 的加权绝对和界只适用于试验矩，实际精确矩 $q_N$ 的全阶总变差及随阶减小的误差包络仍待证明。第 47 阶两行日志提供已审的有限输入，全阶延拓由上述恒等式推出。
