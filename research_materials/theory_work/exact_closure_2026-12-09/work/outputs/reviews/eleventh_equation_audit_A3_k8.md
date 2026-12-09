# A3.4 第八滞后段的区间复算

**局部 PASS，原 A3.4 仍为 PARTIAL。** 本次签核新增稿第 6 节的 $k=8$ 实际参数段 $[\mu_8,\mu_7)$。四个主系数根均有严格隔离区间，且每个根盒的两个实际衔接差均非零。根盒之外及精确左端点由主系数非零排除，两种一致性在整个第八段均失败。新增稿第 1 至 5 节的扩张结构主张未纳入本次复算的签核范围。

原题 SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`。新增稿作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`，先前最大链正文另含 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。本次审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，冻结注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A3.md](../theory/A3.md)，SHA-256 `5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588`
- [A3_growth.md](../theory/A3_growth.md)，SHA-256 `fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0`
- [A3_expanding_raw.md](../checks/A3_expanding_raw.md)，SHA-256 `e709a051a4aaca11c224a20466a667e932d28a827ba3de406a9cf3ecf0972fbc`
- [A3_expanding_root_isolation.md](../theory/A3_expanding_root_isolation.md)，SHA-256 `ba701080ca2493b2438aee45ef57e42b5c4e3a5548d57fc036c7862590b7e6d6`
- [A3_expanding_higher_lag_roots.md](../theory/A3_expanding_higher_lag_roots.md)，SHA-256 `a0e7f18562df99e03c5c29db75e49edbe05d6313e98e059c36c8ba960bd3458f`
- [A3_higher_lag_certificate.py](../checks/A3_higher_lag_certificate.py)，SHA-256 `aa606d106e39ee65391aae522b7327478825f1dca011aef23f2a4ec514582f51`
- [A3_expanding_near_one.md](../theory/A3_expanding_near_one.md)，SHA-256 `cf52f1e17c09bc1ecc1e99ee8ef13ff8e3363e6f5b6f1a776912c4a135110622`
- [A3_near_one_certificate.py](../checks/A3_near_one_certificate.py)，SHA-256 `d2a0db800b48a80c6a212bcdac36bb213976dfbbd6b87e0ecf572b8db8ede573`
- [A3_k_ge_8_certificate.py](../checks/A3_k_ge_8_certificate.py)，SHA-256 `044bdcebbe31194686def87b8684dc22a735395facf12b8724707ce5ac1ed75c`
- [A3_expanding_k_ge_8.md](../theory/A3_expanding_k_ge_8.md)，SHA-256 `1208a16203382f93eef867a9283eef9be094f2c34855f4c86a466f34401e3b26`

## 真实尾差的推导与区间覆盖

冻结系统固定实际 $G=(2\log2/5)I_2$、$A_1=1+\lambda$、$A_2=-\lambda$、$Z_1=(\lambda,1)$ 及原零初值、单位增益 source。记 $q_t=\lambda^{t-1}$、$S_t=a(q_t^2-1)/(\lambda+1)$、$y_t=\lambda^{t+1}$、$u_t=(-1)^{t-1}r_te^{-S_t}$。主系数非零时，$e^{S_t}$ 同时压过常数和标签规模，两种残差模都趋于无穷。主系数零时要另检查实际前缀与有界尾解。回解第 $s+k$ 行除以主滞后项之后，保留至 $J=16$，其余权重由 $F_j$ 的下降与 $\sum_{j>J}\lambda^{k-j}=\lambda^{k-J}/(\lambda-1)$ 包住。若真实相对一致，回解尾必与真实尾一致。

每个根盒在全部参数上满足 $\Gamma<19/20$。用较高滞后稿的 $R_m$ 与候选尾的最大范数界，实际首槽可由 $(1-\Gamma)|u_m|>R_m$ 严格排除相消。对第二槽，$S_{m+1}-S_m=a(\lambda-1)q_m^2$，$y_{m+1}/y_m=\lambda$，所以前缀上界精确换成 $\lambda e^{-a(\lambda-1)q_m^2} R_m$。再由 $(1-\Gamma)|u_{m+1}|$ 的下界给实际第二尾差的符号。两次符号比较均按 $(-1)^{s-1}u_s$ 转回实际相对残差坐标。

在 $T=70$、指数阈值 $400$ 下，按左端 $1.085$ 验证共同尾的首项和相邻指数增量。函数值余量由 $F=2^{T+3-400}$、$H=2(T-1)2^{-400}$ 给 $F+5H$，一阶导数余量为 $3wF+10wH+21H$，$w=(T+1)4^T$。有限区间用阶乘归一 Taylor 系数与中点区间收紧。证书检查从 $1.08506$ 到 $1.0970$ 的九段相接闭区间；四个严格单调区间各有两端异号的一处简单根，其余五段主系数有定号。最大化滞后的区段 $[\mu_8,\mu_7)$ 完全落在这九段以内。代数左端 $\mu_8\in(1.085070245491,1.085070245492)$ 处主系数严格正，右端 $\mu_7\in(1.09698,1.09699)$ 落在最后正区间。

| 根盒 | $m$ | 首槽差 $d_m$ | 次槽差 $d_{m+1}$ |
| --- | ---: | ---: | ---: |
| $(1.0872224889,1.0872224893)$ | 34 | $+$ | $-$ |
| $(1.0899364825,1.0899364830)$ | 32 | $-$ | $+$ |
| $(1.0928557063,1.0928557069)$ | 31 | $-$ | $+$ |
| $(1.0960059430,1.0960059436)$ | 33 | $+$ | $-$ |

九个闭区间均按作者证书的有理算术复算通过。原程序覆盖前五段；用同一判据和同一尾余量独立分区执行后四段，九段共 273 个闭叶片。根盒端点、两槽和并列点的专项检查也已另行复算，其中根盒用 66 位有向十进制外包分成 16 段，两代数并列点以有理二分缩小后独立认证真实主系数符号。

四个盒的实际相对序列无界，标签增长使实际原单位误差也无界。盒内证书证明的是无界与失败。盒外及左端的主系数证书还给出两种误差趋于无穷。该段的并列点已在相对衔接阶段失败，无需以候选尾交替常数替代物理判定。

## 冻结父题尚缺的比较

现可把连续排除段的左端推进到 $\mu_8$。原题仍需对 $1<\lambda<\mu_8$ 的 $k\ge9$ 各段判断实际衔接向量共零，扣除已单点排除的 $\mu_9$。若另有并列点通过相对衔接，还需认证其原单位交替常数。模板对完整原题填 `NEEDS_REVISION`；上列第八段作为局部复算通过。
