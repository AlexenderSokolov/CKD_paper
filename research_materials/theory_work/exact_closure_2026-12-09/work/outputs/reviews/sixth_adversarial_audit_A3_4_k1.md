# A3.4 扩张段的根隔离独立对抗审查

**NEEDS_REVISION，针对 A3.4 完整合同。局部通过范围为 $\lambda\ge\phi$ 的根隔离、$[8/5,\phi)$ 的排除，以及 $r_2=0$ 附近的定点排除。**

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A3.4 | a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0 |

本次根隔离作者为 chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5。充要判据与最大链路线的作者另含 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_decay_and_boundary.md](../theory/A3_decay_and_boundary.md) | cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1 |
| [outputs/theory/A3_growth.md](../theory/A3_growth.md) | fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0 |
| [outputs/checks/A3_expanding_raw.md](../checks/A3_expanding_raw.md) | e709a051a4aaca11c224a20466a667e932d28a827ba3de406a9cf3ecf0972fbc |
| [outputs/theory/A3_boundaries_and_contracts.md](../theory/A3_boundaries_and_contracts.md) | 1bbd21018f8b6617bc4a480321ca3c4632777b4068886ea6765714a54f62d16e |
| [outputs/theory/A3_expanding_root_isolation.md](../theory/A3_expanding_root_isolation.md) | ba701080ca2493b2438aee45ef57e42b5c4e3a5548d57fc036c7862590b7e6d6 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/checks/A3_limit_tail.md](../checks/A3_limit_tail.md) | c1358677eb85242c0d94bf7ecfd26dc3ea4092cf490e738dacdd15d9c298bcf8 |
| [outputs/checks/A3_coefficient_certificate.md](../checks/A3_coefficient_certificate.md) | ff0d3f21d29c3febaae07c51137268eb1c7d81f24489060406944adb82f9e920 |
| [outputs/checks/A3_counterexamples.md](../checks/A3_counterexamples.md) | fd1bfdb89c8394ee0146b973012fd831985aa50f25ad824eb26db0f2b164403e |

令 $\phi=(1+\sqrt5)/2$，$q_t=\lambda^{t-1}$。由物理高斯递推直接归一化，长跳的指数亏损为
$
\Delta_{ts}=\frac{a_\lambda}{\lambda+1}(q_t-q_s)(q_t-\lambda q_s)
\ge a_\lambda\lambda(\lambda-1)^2q_{t-2}^2>0,\qquad s\le t-2.
$
归一化系数 $u_t=(-1)^{t-1}e^{-S_t}r_t$ 因此有极限。步长一为唯一最大项时，$u_\infty$ 是对应的衔接量。在 $\phi$，跳长二和一步的领阶作用并列，两条同余链均需满足衔接条件。本证书由 $u_\infty<0$ 得 $\phi$ 不在零集。

复演了正文中的有理区间计算。手算检查在 $1<\lambda<2$，$w_t=t4^{t-1}$、$|(a_\lambda/(\lambda+1))'|<2$ 给出 $|S_t'|,|\Delta_{j,t}'|\le2w_t$。在相应下界所定阈值后，$w_tF_t,w_tH_t$ 均有小于 $1/2$ 的逐项比，因而可以分别使用几何外尾。导数尾使用 $\sup_t|u_t|<5$、归一化递推的导数上界 $21$，阈值 $80$ 后的导数尾小于 $1/100$。区间代码中的指数下端截到零由实际 $S_t,\Delta_{j,t}\ge0$ 支持。指数区间用单调端点和有理 Taylor 上下界。

- $[8/5,17/10]$ 上 $u_\infty<0$，覆盖 $\phi$ 以下的非空一段。对 $8/5\le\lambda\le\phi$，以 $r_t=(-1)^{t-1}e^{S_t}u_t$ 反代，$S_t$ 对 $t$ 的增长快于物理标签的对数，因此两种误差均发散。$\phi$ 以上的根搜索从 $17/10$ 开始。
- $[17/10,9/5]$ 上 $u_\infty'>1.99$。有理括区两端在加入小于 $1/1000$ 的外尾后仍为异号，得到恰好一根 $\lambda_*\in(1743/1000,1744/1000)$。$[9/5,199/100]$ 上严格为正，此后的正性来自原稿的半线界。根位于 $k=1$ 的开区间，反向衔接定理给出绝对、相对误差同时趋零；其余 $\lambda\ge\phi$ 两者均发散。
- $r_2=\lambda^3-\lambda^2e^{a_\lambda(\lambda-1)}$ 的零点唯一。$a_\lambda$ 严格增加，$\log\lambda/(\lambda-1)$ 是递减函数 $1/x$ 在 $[1,\lambda]$ 上的平均值，故严格减少。$r_2$ 在 $709/500$ 和 $71/50$ 异号，零点位于开区间内。$u_\infty>69/1000$ 覆盖整个括区，因此该零点处两种误差均发散。

**首个剩余缺口。** $1<\lambda<8/5$ 上一般 $k\ge2$ 的 $k$ 条衔接函数缺少共同根的覆盖性隔离。每个最大项并列端点还需判定完整保留的并列转移所给的衔接向量是否为零。现有定点及连续区间排除只覆盖以上实际范围。最小补件是给出覆盖余下开区间和切换点的可审根证书，说明如何处理趋向 $1$ 的无穷多个切换点，再把各共同根代回真实绝对、相对误差判据。
