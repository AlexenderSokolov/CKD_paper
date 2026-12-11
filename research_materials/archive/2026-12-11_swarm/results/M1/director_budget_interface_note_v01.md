# M1 临界窗口的同预算接口核对

**裁定。** [M1 v01](critical_window_v01.md) 的整数窗口及条件性真实末槽结论可保留。使用同一已固定预算的实际合成误差和字长倍数，外段截断常数须取外壳引理所允许的值。临界等号轨道是否满足次阶余量条件是单独的实现问题。

审核对象为 [逐式回执](equation_review_v01.md) 第 62–70 行。回执中对整数窗口、真实围道、固定点与深区的逐式核对予以保留。下文核对其中对合成界来源和算术范围的两项判断。

## 上游合成界的范围

[有限合成原稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md) 第 7–9 行的式 (1) 对固定紧致有限频实系统和实际正定度量给出 $\eta_K\le C e^{-b_0\sqrt K}$。第 11 行的小除数条件用于该合成界与传播估计合用后的物理收敛推论。原稿第 119–121 行以 Hilbert 对偶与系数预算证明合成界，第 123 行才在代入传播估计时使用两条算术条件。正文 SHA-256 为 e409e7f032d32dfe322f373beec7b6d60c4a1d7b04ecde41f90a77733a243382。已读回 [逐式回执](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/reviews/resonant_equation.json) 和 [对抗回执](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/reviews/resonant_adversarial.json)，均以该哈希接受上述各自适用范围。

## 本稿的条件与量词

M1 v01 第 86 行的 $b$ 是假设 (1) 中同一 $A_0$ 下的给定常数，第 121 行定理明确要求该固定系统满足假设 (1) 的全部条件。上游合成界可提供一个 $b_0$，但在取 $b=b_0$ 时，单凭 $\eta_K\le C e^{-b_0\sqrt K}$ 无法保证发散的合成次阶余量。算术侧同样需要在该 $b$ 和传播给出的 $J$ 下单独验证。

在抽象算术尺度上，取 $\Psi_2(k)=(b/\sqrt J)\sqrt k-k^{1/4}$，就满足假设 (1) 的算术行，且 $\Psi_2(k)/\sqrt k\to b/\sqrt J>0$。这说明临界次阶条件允许正的临界比值；该例仅用于区分两个不等式的量词，未构造实际轨道。

已有严格域可以按以下方式嵌入。若 $\limsup_k\Psi_2(k)/\sqrt{k}<b_0/\sqrt J$，选取固定 $b$ 严格介于该上极限乘 $\sqrt{J}$ 与 $b_0$ 之间。两边各有严格的主阶间隙，因而可令 $\theta(k)=\omega(k)=k^{1/4}$，并在全部充分大整数上同时得到假设 (1)。临界比值达到正阈值时，这个选择不能提供所需余量，应保留 M1 v01 的实际次阶假设。

## §2 可采用的说明

固定实际系统和一个可用于有限驱动式 (6) 的预算 $A_0$。用该预算定义 $\eta_K$，并取同一传播估计给出的 $J$。假定这组实际数据满足假设 (1)；$b$ 为其中合成不等式的固定系数。$c_0$ 取 [有限驱动 §3](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) 第 92 行由物理外壳估计给出的固定截断常数，或取更小的正数。若外壳估计从 $T^{1-c}$ 起有效，选 $c_0\le c$ 使 $T^{1-c_0}\ge T^{1-c}$。这样 §3 的第二个外段分支直接沿用已审上界。

这一说明不追加 $\Psi_2=o(\sqrt k)$，也不改变原稿式 (1)–(9)。留待后续验证的是哪些实际等号系统在同一预算下具有所需余量。
