# D5 · 局限、未决项与边界（limitations）

> 配套 `statement.md` / `proof.md` / `check_windows.py`。本文件只记录**没有**被证明、
> 被证明得不完整、或只以数值/紧性方式得到的部分；不把任何数值现象抬升为定理。
> 状态词仍只用 `proved / conditional / unverified / refuted / blocked`。

---

## 1. 主定理 T1 的界是**保守界**，不是最优常数

- T1 给 $q=(1-\mu/(4L^2))^{1/2}$，来自
  「$|\langle v,u_s\rangle|\le\sqrt\delta(1+\sqrt{s-1})$ 后对 $s$ 求和」，
  中间用了 $(1+\sqrt{s-1})^2\le4L$，这一步对每个窗口统一放大，损失明显。
- 已证的下界对照（`check_windows.py` D7）：正交基 $L=d$、$\mu=1$ 时真实 $\Phi=0$（$\|\Phi\|=0$），
  而 $q_{\text{bound}}=\sqrt{1-1/(4d^2)}\approx0.97$；D8 的 $d=2,L=2$ 例子真实
  $\|\Phi\|^2=9/25$，界为 $39/40$。
- 因此 **T1 只保证 $q<1$ 与收敛，不保证速率接近真值**。真正的速率由
  $q^*(L,\mu,d)=\sup_{G\succeq\mu I}\|P_L\cdots P_1\|$ 给出（定理 T2，紧性存在但非构造）。
  **未给出 $d\ge3$ 的 $q^*$ 闭式或可计算上界（除 T1）** —— `unverified`。
- **不要把 $q_{\text{bound}}$ 当作“最优压缩因子”引用。**

## 2. $L\to\infty$ 时界的方向

- 直觉上窗口越长（在满足 $G\succeq\mu I$ 的前提下）压缩应越强，即 $q^*$ 关于 $L$ 非增。
- 但 T1 的界 $q=(1-\mu/(4L^2))^{1/2}$ 随 $L$ **变松**（$L\uparrow\Rightarrow q\uparrow$），
  与直觉相反；这是保守界的假象。
- **$q^*(L,\mu,d)$ 关于 $L$ 的单调性本次未证**（部分原因：从长度 $L+1$ 的窗口删去一个向量后，
  Gram 只保证 $\succeq(\mu-1)I$，不能直接回到同一 $\mu$ 的 $L$ 窗口族）。标 `unverified`。
- 同理，F1 的 $T\ge(8L^3/\mu)\log(1/\epsilon)$ 在 $L$ 上偏大，不应被读作“大窗口更慢”。

## 3. D5（块压缩）与 D3 的关系未闭合

- 已证：D3 $\Rightarrow$ D5（R7/T1）；D5 $\Rightarrow$ 每窗满秩（R8）。
- **未证**：D5 $\Rightarrow$ D3（即“乘积范数一致压缩”是否自动给出一致的 Gram 下界）。
  若为真，则 D5 与 D3 等价（至多常数）；若为假，需要构造“每窗乘积 $\le1-\gamma$ 但
  $\inf_t\lambda_{\min}(G_{t,L})=0$”的轨道。本次两种都没做到，标 `unverified`。
- 已排除的简单反例：若某窗 $\lambda_{\min}=0$，则存在 $v\perp$ 全部 $u_s$，$\Phi v=v$，
  $\|\Phi\|=1$，与 D5 矛盾；故 D5 至少蕴含“每窗满秩”（R8）。

## 4. 角度覆盖只在 $m=2$ 有意义

- D6$'$（模 $\pi$ **直径**型角覆盖）$\Rightarrow$ D3 的证明（R6）本质用二维：$\cos^2A+\cos^2B$ 的恒等式与
  “单位向量由单角参数化”。**$m\ge3$ 没有对应的“角跨幅”标量**；
  正确的推广就是窗口 Gram 下界 $G\succeq\mu I$ 本身（“窗口内不存在近公共正交方向”）。
- 因此“角度覆盖是否弱于 Gram 下界”的完整回答只在 $d=2$：非模 $\pi$ 严格弱（`refuted` 方向），
  模 $\pi$ 等价至多差 $L$（`proved`）。$d\ge3$ 标 `blocked`（对象本身未定义）。

## 5. 必要性：只否证了“D3 对收敛必要”，未定“D3 对几何收敛必要”

- R9 证明：存在 $\|E_t\|\to0$（多项式速率 $\asymp1/K$）而 D3 对每个 $L$ 失败的轨道。
  故 **“D3 是恢复的必要条件”为 `refuted`**（对“收敛”这一结论）。
- **未决**：是否存在**几何**恢复（$\|E_t\|\le C\rho^t$）而 D3 失败的轨道？
  R9 的构造只有多项式速率。若反复出现 $\lambda_{\min}=0$ 的窗口（如长驻留），
  这些窗口内 $\|\Phi\|=1$，似应阻止一致几何速率；但窗口可重叠、相位可错开，
  “无限多个零 Gram 窗口 $\Rightarrow$ 无几何速率”的严格论证本次未完成。标 `unverified`。
- 这意味着：本文件**不能**说“D3 是刻画几何恢复的恰当条件”；只能说它**充分**、
  且**不是收敛的必要条件**。

## 6. 恢复定理的额外假设没有放松

- 定理 T1/T3 只证 $E_t=E_0P_1\cdots P_t\to0$。
- 真正的算子恢复 $W_t\to W_*$ 还需 (a) 无噪声精确可实现 $y_t=W_*p_t$、
  (b) 定增益投影（非 RLS 递减增益）、(c) $\kappa_t=\|p_t\|^2$ 有双边界。
- **含噪情形未处理**：$y_t=W_*p_t+e_t$ 时 $E_t$ 含 $\sum_s(\cdot)e_s$ 的累积项，
  即使 D3 完美成立也不保证 $E_t\to0$。这与 D1 的 A3-T12 一致，本文件未新增噪声分析。
- $\kappa_t$ 的双边界与“方向 PE”是**两个独立假设**；本文件不把 $\kappa_t$ 有界并入 “PE” 的定义。

## 7. 原始回归向量 vs 方向：只在双边界下等价

- 引理 1.1 的等价需要 $0<c_-\le\|\varphi_s\|\le c_+$。
- 无上界时给出反例（D6）：原始滑窗 PE 以 $L=2,\alpha\ge1$ 成立，方向 PE 对每个 $L$ 失败。
  该反例的方向序列全局构造，数值核对最小值：raw $\lambda_{\min}=2.0$、dir $\lambda_{\min}\to0$
  （`check_windows.py` D6.1，aux）。
- **未讨论** $\|\varphi_s\|$ 仅有下界无上界、或仅有上界无下界的中间情形（后者平凡：$\alpha\le c_+^2\mu$）。

## 8. 数值证据的范围

- `check_windows.py` 中 `exact_arithmetic=True` 的检查（D0.1, D1.*, D2.*, D5.1, D7.*, D8.*, D9.1,
  D11.1, D12.*, D13.1, D14.*）是精确有理/符号算术；其余（D0.2, D3.*, D4.1, D5.2, D6.1, D15.*）
  标 `auxiliary_numeric`，**只作一致性核对**。
- $\log t$ 轨道的 $|z_T|\le(T+1)/\sqrt5+1+2\log T$ 是解析不等式（引理 3.2），数值只核验其在样本点成立；
  D3.1/D4.1 的 $\lambda_{\min}$ 是有限 $T$ 的浮点值。
- 随机搜索（D15）覆盖 $d\le6$、$L\le16$、三万次；它**不能**替代对全部 $d,L$ 的证明，
  只是对引理 2.2 常数 $\mu/(4L^2)$ 的经验支持（解析证明在 `proof.md` §2）。
- D6.1 的 $M_k=1/\sin(\varepsilon_k/2)$ 含无理数，故为 aux；其代数骨架（引理 1.1(ii)）是解析证明。

## 9. 紧性定理 T2 的非构造性

- T2 只证 $q^*$ 存在、$<1$、关于 $\mu$ 单调不增；**没有**给出 $q^*$ 的算法或闭式（除 $d=2,L=2$ 的 $1-\mu$，D8.3）。
- 因此 T1 的显式 $q$ 与 T2 的 $q^*$ 之间有间隙；报告速率时应同时给出两者，不要混淆。

## 10. 文献与首创性

- 本文件关于“Gram 下界 $\Rightarrow$ 投影积一致压缩”的证明是**本轮独立完成**，
  **不声称首创**。经典投影积 / 离散线性包含的稳定性可参见
  Vladimirov–Elsner–Beyn（`cit_01M889FHSGCZ0688DVH4XQQ2VD`，仅登记为线索，未据其证明）；
  PE 的病态性（幅度伪造激励等）与 Mejia Uzeda–Broucke
  （`cit_01M889FHT647MABPVWVHXYMRK4`）的“regular regressor / PE decomposition”主题相邻，
  但本文件**未**做系统文献比对，novelty 一律 `unverified`。
- 未访问 GitHub / Notion；未修改 `paper/`。

## 11. 与 D1 / R01 的边界

- 未继承 D1 的 `proved`；R1–R11、T1–T3 均独立重推（对照见 `proof.md` §7）。
- D1 的 A3-T11 在 $m>2$ 标 `unverified`，本文件 T1 给 `proved`（但常数较松，见 §1）。
- D1 的 A3-T9 反向（D6$\Rightarrow$D3/D5）在本文件被拆开：D6$'$（模 $\pi$ 直径）$\Rightarrow$D3 `proved`；
  非模 $\pi$ 的 D6$\not\Rightarrow$D3 `refuted`；D6$\Rightarrow$D5 未单独证（由 D6$'\Rightarrow$D3$\Rightarrow$D5 仅覆盖模 $\pi$ 版本）。

---

## 12. 一句话总结

> **能确定的**：D3（一致滑窗方向 PE）$\Rightarrow$ 投影积一致压缩 $\Rightarrow$ 几何恢复，$d$ 任意，
> 显式 $q=(1-\mu/(4L^2))^{1/2}$；D3 与 D2/D4/D5/D6$'$ 的包含与分离多数已定；D3 对收敛不必要。
> **不能确定的**：$q^*$ 的闭式与 $L$-单调性、D5$\Rightarrow$D3、几何恢复是否也需要 D3、
> $d\ge3$ 的角度刻画、含噪恢复、以及任何首创性声明。
