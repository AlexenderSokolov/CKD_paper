# A3.2–A3.3 当前证据逐式复审

**PASS。** 三个正式附件补齐第五批记录的结构缺口，数学内容与既有衰减正文相容。全文覆盖 $0<\lambda<1$ 的绝对成功、相对失败及空零集。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`；作者为 Director `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。本人未参与推导。工作树 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，包校验 268 项通过，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。本次逐一重算题哈希与现行证据哈希。见[冻结注册表](../../plan/04_QUESTION_REGISTER.json)及[第五批原审](fifth_equation_audit_A3_2_3.md)。

- A3.2 原问题 SHA-256 `b4a569695f5064dc69ce0372582b34e6b6b0d0bb021145e7367b4e05a32e1709`
- A3.3 原问题 SHA-256 `68521c8d9190d3db098997ad645dcf7834c288c437c293e42b1a123852c1ab39`

| 受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../../outputs/theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_decay_and_boundary.md](../../outputs/theory/A3_decay_and_boundary.md) | cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1 |
| [outputs/checks/A3_limit_tail.md](../../outputs/checks/A3_limit_tail.md) | c1358677eb85242c0d94bf7ecfd26dc3ea4092cf490e738dacdd15d9c298bcf8 |
| [outputs/checks/A3_coefficient_certificate.md](../../outputs/checks/A3_coefficient_certificate.md) | ff0d3f21d29c3febaae07c51137268eb1c7d81f24489060406944adb82f9e920 |
| [outputs/checks/A3_counterexamples.md](../../outputs/checks/A3_counterexamples.md) | fd1bfdb89c8394ee0146b973012fd831985aa50f25ad824eb26db0f2b164403e |

**方向总变差与 HS 强极限。** 固定原 $G$、相邻状态 $q_t(\lambda,1)$ 及真实 $y_t=\lambda^2q_t$。白化直线的 Fock 核为 $\exp(aqv)$，单位化后为 $\exp(-a(q-v)^2/2)$。由 $1-e^{-s}\le s$ 得 $\|\nu(q)-\nu(v)\|\le\sqrt a|q-v|$，沿衰减槽位的线段差望远镜给全尾 $\sqrt a q_n$。实际更新是 $E_t=E_{t-1}(I-\nu_t\nu_t^*)$，故在前一步有 $E_{t-1}\nu(q_{t-1})=0$；白化直线 Fock 子空间上的读出范数至多 $\lambda^2/\sqrt a$。因此第 $t$ 步变化的 HS 范数为 $|E_{t-1}\nu(q_t)|\le\lambda^2(q_{t-1}-q_t)$，求和给 $\|E_\infty-E_n\|_{\rm HS}\le\lambda^2q_n$。乘回实际自核平方根 $e^{a q_t^2/2}$ 得新附件的原单位残差界，使用的是先预测的读出。

**系数与相对余项。** 精确三角算式中的 $c_s=r_se^{-a q_s^2}$ 来自原列自核。截断系数 $C^{(n)}$ 与全系数之差不超过 $a\sum_{s>n}|r_s|\le aJ_\lambda\lambda^{n-1}$。原正文导数符号给 $C_\lambda\ge\lambda^2(1-a)>0$，覆盖整个含非零标签的衰减域。加权后的均值余项用 $q_{t-1}=\lambda^{t-2}$ 控制，除以 $y_t=\lambda^3\lambda^{t-2}$ 后给附件中的 $(1-\lambda)\lambda^{-3}(D_\lambda+aJ_\lambda)\lambda^{t-2}$，其极限是零。选择有限计算区间宽 $\le\delta/2$，两端各添 $\le\delta/4$ 的尾后总宽 $\le\delta$。$\log2$ 的 atanh 展开余项由公比 $1/9$ 控制；指数级数的绝对尾由首漏项和比率 $|x|/(m+2)<1$ 控制，实际指数自核和交叉项均在 $[-a,a]$，且 $a<1$。有限区间连续收窄与绝对尾控制合起来给任意正精度证书。零集为空由解析不等式直接判定。

**同核反向见证。** 对 $\lambda=1/2$，两个初态确为 $x_0=1,x_1=1/2$，实际 $A_1=3/2,A_2=-1/2$ 产生 $x_{t+1}=2^{-t-1}$。正标签在全部槽位有效。$a=(\log2)/2$ 给相对误差极限至少 $1-(\log2)/2>1/2$，同时原单位残差趋零。这正好否定附件标明的绝对一致推出相对一致候选。系数零集的空性由全域符号承担。三个附件现均以独立正文绑定，当前回执与第五批均保持原字节。
