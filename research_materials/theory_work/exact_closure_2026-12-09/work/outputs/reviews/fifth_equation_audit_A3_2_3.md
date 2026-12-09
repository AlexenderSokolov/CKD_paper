# A3.2–A3.3 衰减纯特征线逐式复核

**PASS。** 固定真实核与物理目标，全部 $0<\lambda<1$ 原单位残差趋零，相对误差趋严格正值。衰减域绝对成功集合为 $(0,1)$，相对成功及渐近系数零集均为空。本题的数学证据集中于衰减正文。指定附件名称尚缺，详见下文。

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，未参与推导。作者为 Director `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。工作树实读 HEAD 为 `da55a1387b638aecd6501b41c5520513ee90014c`，冻结注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。[原合同及冻结题号](../../plan/04_QUESTION_REGISTER.json) · [任务卡 ``6.2–6.3](../../tasks/A_L1_L2_ALL_REMAINING.md)

| 题目 | 原注册项 SHA-256 |
| --- | --- |
| A3.2 | b4a569695f5064dc69ce0372582b34e6b6b0d0bb021145e7367b4e05a32e1709 |
| A3.3 | 68521c8d9190d3db098997ad645dcf7834c288c437c293e42b1a123852c1ab39 |

| 受审证据 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../../outputs/theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_decay_and_boundary.md](../../outputs/theory/A3_decay_and_boundary.md) | cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1 |

## A3.2 · 符号、可和尾与相对尺度

同一个真实 $Z_t=\lambda^{t-1}(\lambda,1)$ 满足相邻拼接与 $y_t=BZ_t=\lambda^{t+1}$。固定实际 $G=(2\log2/5)I_2$，设 $a=g_*(1+\lambda^2)$、$q_t=\lambda^{t-1}$。预测误差函数
$$
F_n(q)=\lambda^2q-\sum_{s\le n}r_s e^{-a q_s^2}e^{a q q_s}
$$
来自实际原单位行更新。单位增益在所用槽给 $F_n(q_n)=0$，下一真标签上的误差为 $F_n(q_{n+1})$。由 $r_1=\lambda^2$、$q_1=1$，首项对导数的贡献为 $-a\lambda^2e^{a(q-1)}$。其余已出现的 $r_s<0$ 时，导数中这些项都非负。在 $0\le q\le1$，$a<1$，于是 $F_n'\ge\lambda^2(1-a)>0$。$q_{n+1}<q_n$ 给 $r_{n+1}<0$，从 $n=1$ 启动归纳后覆盖所有 $t\ge2$。

访问方向生成的白化直线型 Fock 子空间被每个实际投影保持。$W_g$ 限制在此空间的范数为 $\lambda^2/\sqrt a$。对非归一化核 $\exp(aqv)$ 分别求两变量导数并取 $v=q$，得 $\|\phi'(q)\|^2=a(1+aq^2)e^{aq^2}$。故 $|F_n'(q)|\le J_\lambda=\lambda^2\sqrt{(1+a)e^a}$。由均值定理和 $q_{t-1}-q_t=(1-\lambda)\lambda^{t-2}$，有 $|r_t|\le J_\lambda(1-\lambda)\lambda^{t-2}$。其和尾 $s>n$ 至多 $J_\lambda\lambda^{n-1}$。这一误差和还可直接控制实际行算子收敛：单次更新的 HS 范数为 $|r_s|/\|\phi(q_s)\|\le |r_s|$，故 $W_n$ 在 HS 中强收敛，尾至多 $J_\lambda\lambda^{n-1}$。衰减正文对所用一阶系数是直接用残差尾，并未依赖未证的算子弱极限。

$C_\lambda=\lambda^2-a\sum_{s\ge1}r_s q_s e^{-a q_s^2}$ 的下端来自 $F_n'(0)\ge\lambda^2(1-a)$。余项从 $s=n+1$ 起的绝对值至多 $aJ_\lambda\lambda^{n-1}$，统一上界为 $J_\lambda$。在 $q\in[0,1]$ 上，二阶导数绝对值至多 $a^2 e^a(\lambda^2+J_\lambda)=D_\lambda$。均值点 $\xi_t$ 满足 $0\le\xi_t\le q_{t-1}$，故
$$
|F_{t-1}'(\xi_t)-C_\lambda|\le
(D_\lambda+aJ_\lambda)\lambda^{t-2}.
$$
将导数误差乘 $q_t-q_{t-1}$ 后得到 $O_\lambda(q_{t-1}^2)=o_\lambda(y_t)$。因此 $r_t/y_t\to-(1-\lambda)C_\lambda/(\lambda\,\lambda^2)$。全部标签为正，量词沿每个槽位。对任意衰减子紧区间也可在常数上取共同上界，用区间右端替代 $\lambda$ 的幂。

## A3.3 · 完整符号与真实反向见证

逐参数正下界 $\lambda^2(1-a)$ 排除整个衰减域内的 $C_\lambda$ 零点，因此相对成功空集有解析证明，例外根无须隔离。可取 $\lambda=1/2$ 的真实同核同族例，其 $a=(\log 2)/2$，相对误差极限至少 $1-a>1/2$，绝对误差按前式趋零。见证使用该轨道本身的物理读出。$\lambda\uparrow1$ 时限值幅随 $(1-\lambda)/\lambda$ 趋零，$\lambda=1$ 时常值源第一步精确到位。$\lambda\downarrow0$ 时 $C_\lambda/\lambda^2$ 有共同正常数上下界，限值幅为 $\Theta(1/\lambda)$。$\lambda=0$ 的自然延拓产生全零标签，完整绝对残差恒零，相对指标无定义域。

## 证据路径差异

`outputs/checks/A3_limit_tail.md`、`outputs/checks/A3_coefficient_certificate.md`、`outputs/checks/A3_counterexamples.md` 目前未出现。相应的残差尾、系数认证和 $\lambda=1/2$ 真实见证均已核于 `outputs/theory/A3_decay_and_boundary.md`，且衰减正文另外具备标签尺度余项。注册主路径 `outputs/theory/A3.md` 保留 A3.1 的既有字节，A3.2 和 A3.3 的实质证据在同一受审补篇。这三处是结构路径差异，逐题回执以实际读过的证明和原合同绑定。
