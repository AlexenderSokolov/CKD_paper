# A3.4：$k=9$ 全段有理证书的独立静态审查

**静态审查通过。** 在脚本按稿件所述以默认断言执行且全部断言通过的前提下，证书足以隔离 $k=9$ 段的五个主根，在每个根处严格排除次主迹为零，并覆盖左端并列点。没有收到运行日志，本次未执行证书、未独立复算数值断言。仅第 5 节所述的 $k=9$ 子定理通过本次静态审查；冻结的 A3.4 原题仍未闭合。

- `reviewer_id`: `chat_69da43a7-77ec-c134-268f-cceb9eb38cea`
- `review_role`: `adversarial_audit`
- `independence_confirmed`: `true`。未参与所审稿件或证书写作，未读其他审稿，未转派。
- `answers_original_contract`: `false`；`verdict`: `NEEDS_REVISION`；`subtheorem_verdict`: `PASS`（静态）。
- `covered_questions`: `A3.4` → `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`。
- `reviewed_artifacts`（路径相对于冻结包根；裸 SHA-256 均已按文件字节核对）：
  - `outputs/theory/A3_expanding_two_scale_separation.md`: `291887a358cfad692c33e89d965322c272a8e03539d2d0b795b89a134adbc167`（第 5 节）
  - `outputs/checks/A3_k9_transition_certificate.py`: `b9a596f84b0501e93a9476cf17b044ba0cea7b3287a29cf84c2519a2dd1ce895`
  - `outputs/checks/A3_k_ge_8_certificate.py`: `044bdcebbe31194686def87b8684dc22a735395facf12b8724707ce5ac1ed75c`（载入路径）
  - `outputs/checks/A3_near_one_certificate.py`: `d2a0db800b48a80c6a212bcdac36bb213976dfbbd6b87e0ecf572b8db8ede573`（前缀与自适应覆区）
  - `outputs/checks/A3_higher_lag_certificate.py`: `aa606d106e39ee65391aae522b7327478825f1dca011aef23f2a4ec514582f51`（尾界、端点、判号和 Taylor 前缀）
  - `outputs/theory/A3_expanding_root_isolation.md`: `ba701080ca2493b2438aee45ef57e42b5c4e3a5548d57fc036c7862590b7e6d6`（载入的定点区间运算与点前缀）

## 五根及整段覆盖

- **切换点与半开区间。** 对 $\lambda>1$，多项式 $\lambda^{j+1}-\lambda-1$ 严格递增；`rising_polynomial_box` 用有理端点的严格异号夹住 $\mu_j$。滞后定义中的 $\lambda^9<1+\lambda\le\lambda^{10}$ 恰给 $[\mu_9,\mu_8)$：纳入 $\mu_9$，不纳入 $\mu_8$。主脚本第 225–237 行核 11 个闭段首尾有公共端点、两个切换根盒分别严格落在首尾定号段。因此左端并列点适用 $U<0$；末个正号段覆盖直至右端外侧，未改变 $k=9$ 的半开范围。
- **覆区判号。** `verify_fast_partition` 对全部 11 段调用实际绑定的 `adaptive_cover`。二分子段都是闭区间且并集为原段；任何失败叶子继续拆分，超过深度即报错。`passes` 在每个接受叶上检查所有前缀槽的 $|u_t|<4$，导数段同时检查 $|u'_t|<20$，末槽的带符号下界必须严格超过对应尾误差。`compact_tail` 从 $n=T+1$ 估计源项与核行和，首项相邻比至多 $1/8$，后续比不增；通过 `err < 1e-15` 的截断也保证 $H<1$。导数权重的相邻增长因子至多 $(T+2)R^2/(T+1)$，乘上 $1/8$ 后仍小于 $1/2$。故几何尾界、有限前缀预算与 $F+5H$、$4wF+10wH+21H$ 的比较相容；导数尾在每个子段统一可和。Taylor 居中用归一化导数，移位系数 $\binom{j+n}{j}$ 与最后一阶的区间余项吻合；两种指数实现用偶、奇阶截断分别给出上、下界。
- **五个窄根盒。** `NARROW` 的五个定位串按 $p=\lfloor10^{84}\cdot\mathrm{locator}\rfloor$ 生成端点；静态提取的五个 $p$ 与稿件表逐一一致。定位串只选盒。断言先逐盒核实严格内含于对应粗盒及单调段，再以 $T=82$ 的点前缀和统一有理尾界分别验证左右端的严格异号。由连续性及各自单调段上严格的 $U'$ 符号，每个盒内恰有一根，每个单调段无第二根；其余定号段和公共端点无遗漏。这里的静态核对验证了断言链与表格对应，未重新求值端点符号。

## 次主迹的严格离零

对每个闭根盒，第 198–221 行重新包围前缀，取 $V_{m-1}$ 的区间为锚、早期全部 $V_s$ 的绝对上界为 $P$。`div(row[0], exp2(xi))` 中的 `xi` 使用以 $\log 2$ 除过的指数，除以 $2^{-\mathrm{xi}}$ 恢复 $V_s=e^{\xi_s}u_s$。$\gamma$ 随 $\lambda$ 递增，可以用左端估计 $\kappa_m$；按式 (2) 合并两类项后，固定下标 $n$ 的计数至多 $n^2$，因此几何上界与 `K` 的表达式一致。源项首比小于 $1/2$ 及其后的递减保证 `F` 是上界。代码检查 $K<1/2$，使 $(F+KP)/(1-K)$ 可用；它随 $F,K,P$ 非减，适合外向包围。

脚本要求“锚区间加减余量”严格内含于预先列出的开区间。这五个开区间的符号依次为 $+,-,+,-,+$，每个都与零有严格距离，且与相应主根斜率同号。该条件包围只在 $U=0$ 时用于 $V_\infty$，所以覆盖的正是五个已隔离的候选根。若所有断言通过，便得到 $k=9$ 全段两种真实误差都趋于无穷：非根由 $U\ne0$ 给出，根处由 $V_\infty\ne0$ 及 $1+\lambda-\lambda^2>0$ 给出。该审查不对 $k\ge10$ 作出排除结论。
