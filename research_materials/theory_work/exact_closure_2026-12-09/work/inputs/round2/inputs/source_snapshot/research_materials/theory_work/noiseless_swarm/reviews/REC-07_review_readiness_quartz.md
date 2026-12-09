# REC-07 审稿就绪定位（非审稿结论）

- **命题**：REC-07「静态下界取等的充要条件」。原文 §6.5，行 3212–3228；分解式另见 §6.5 开头行 3187–3192，证明索引 §2 行 3979–3989。
- **被审对象**：`inputs/02_CKD_Current_Theory_Snapshot.md`，基线 `750cd0f4eb2560881828513a13d74d93779d0516`。本轮无新提交改动这一节。
- **作者**：@quartz。**本文件由作者写就，只用于把核对锚点钉死，不构成任何通过结论**，不得计入非作者审查。
- **待核首项**（claims 行 9）：核对乘序及强收敛量词。
- **下游**：REC-08（§6.6）、REC-09（§6.7）、REC-10（§6.8），以及 C1、C3-FINITE、A-CONSERVATIVE、L3-RESTART、C-L2-RATE 均依赖本命题。

## 1. 假设逐条

1. $\mathcal H$ 实 Hilbert，输出 $\mathbb R^d$（有限维是关键，见 §4）。
2. $\kappa_t>0$，无噪，$W_g$ 对全部时刻精确实现标签 $y_t=W_g\phi_t$。
3. $W_0=0$。
4. 更新为 source 固定点的单位正交投影：$P_t=I-\phi_t\phi_t^*/\kappa_t$（证明索引行 3981）；术语表行 57 在单位特征下写作 $P_t=I-\nu_t\nu_t^\top$，$\nu_t=\phi_t/\|\phi_t\|$，$\kappa_t=\|\phi_t\|^2$，两式等价。
5. $S=\overline{\operatorname{span}}\{\phi_t\}$；$\mathcal P_N=P_1\cdots P_N$。

**核对点 A（乘序）**：$\mathcal P_N=P_1\cdots P_N$ 自左向右按时间递增，作用在列向量上。与 $E_N=W_g\mathcal P_N$ 的右乘一致（术语表行 57、§6.3 行 3000「按时间右乘」、行 3037「将列向量的逐步左乘与 $\mathcal P_N$ 的时间乘序对应起来」）。**凡下游出现 $\mathcal R^\top$ 或 $\mathcal R^\top\mathcal R$，都是这个乘序的直接后果**（§6.6 行 3303 $E_{t+m-1}=E_{t-1}\mathcal R_{t,m}^\top$；§6.8 行 3626 $I-\mathcal R^\top\mathcal R$）。若把乘序读反，本命题本身仍成立，但下游的收缩方向和 Gram 下界会一起错——这是首待核项的字面所指。

## 2. 分解式（行 3187–3192）

每个 $P_t$ 保持 $S$ 不变、在 $S^\perp$ 上恒等，且 $\mathcal P_N\Pi_{S^\perp}=\Pi_{S^\perp}$。于是

$$
\|E_N\|_{\rm HS}^2=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+\|W_g\mathcal P_N\Pi_S\|_{\rm HS}^2 .
$$

**核对点 B（逐项来源）**：$W_g=W_g\Pi_{S^\perp}+W_g\Pi_S$，第二块再拆成 $\mathcal P_N$ 的作用与 $\Pi_S$。第一项与 $N$ 无关，是静态下界；第二项由访问顺序决定。反例段（行 3236–3257）与 CE-03（行 3260–3285）都不与该分解冲突：反例的 $S=\mathbb R^2$ 使第一项为零，正误差全在第二项；行 3287–3293 又单独说明 $S^\perp$ 上 $W_N$ 恒零，故超出静态缺口的部分只能来自 $S$ 内。

## 3. 恒等式与 if and only if（行 3214–3228）

对 $h=W_g^*e_j$，

$$
\mathcal P_N^*h=\Pi_{S^\perp}h+\mathcal P_N^*\Pi_S h,\qquad \Pi_{S^\perp}h\perp\mathcal P_N^*\Pi_S h .
$$

正交性的依据：$\Pi_{S^\perp}h\in S^\perp$，而 $\mathcal P_N^*$ 也保持 $S$，故 $\mathcal P_N^*\Pi_S h\in S$。取平方、用 $\|W_g\mathcal P_N\|_{\rm HS}^2=\sum_j\|\mathcal P_N^*W_g^*e_j\|^2$（$\{e_j\}$ 是 $\mathbb R^d$ 的正交基，HS 范数对值域基展开），得

$$
\|E_N\|_{\rm HS}^2-\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
=\sum_{j=1}^{d}\|(\mathcal P_N^*-\Pi_{S^\perp})W_g^*e_j\|^2 .
$$

**核对点 C（量词落点，本命题最易读错处）**：左边极限存在。右边每项非负，故极限为零**当且仅当每一项趋于零**；再对 $\operatorname{ran}W_g^*=\operatorname{span}\{W_g^*e_j\}$ 上的**有限**线性组合用三角不等式，得

$$
\mathcal P_N^*h\longrightarrow\Pi_{S^\perp}h\quad\text{对每个 } h\in\operatorname{ran}W_g^* .
$$

反向由有限和直接给出。**强收敛只要求在 $\operatorname{ran}W_g^*$ 上成立，不是在整个 $\mathcal H$ 上**；这正是「有限维输出」的用处——$d$ 有限才使「逐基向量成立」搬成「值域上成立」。若输出无限维，逐向量收敛不能推出 HS 范数收敛，命题要重写（例如改成逐行或加一致可和条件）。审查时请确认：正文没有把值域上的收敛悄悄读成全空间收敛；也没有把「有限个 $j$」误用成「可数求和交换极限」。

**核对点 D（$\mathcal P_N^*$ 与 $\mathcal P_N$ 混用）**：恒等式右边必须是 $\mathcal P_N^*$。行 3214 已声明 $\mathcal P_N$ 与 $\mathcal P_N^*$ 在 $S^\perp$ 上恒等并保持 $S$，两者都可代入分解 $h=\Pi_{S^\perp}h+\Pi_S h$；但只有 $\mathcal P_N^*$ 出现在 $\|W_g\mathcal P_N\|_{\rm HS}$ 的展开里。写作 $\mathcal P_N h$ 会得到一个形式上像、实际不同的量。

## 4. 假设强度的两处边界

**（i）「实」Hilbert 对本命题不是必需的。** 上述推导只用正交投影与自伴性，复 Hilbert 同样成立（$\Pi_S$ 自伴、$S\oplus S^\perp$ 正交分解、HS 展开均不依赖实性）。「实」在 **REC-08 / REC-10** 才不可或缺：那里的 $v^\top\Gamma v$、$\nu_i^\top\nu_j$、$T_{\rm aux}$ 三角结构都用实对称 Gram 与实单位向量（§6.8 行 3591「各列均为实单位向量」）。所以：若 C 线需要复空间应用（REC-08 claims 行首待核即此），不能靠 REC-07 的实假设外推，必须单独在复情形重做窗口常数。这是审查时应要求作者明说的适用范围，不是当前文本的错误。

**（ii）有限维输出不可放宽（见核对点 C）**，但 $\mathcal H$ 可无限维——CE-03 就是无限维 RKHS 的例子。

## 5. 常量与结果（不需要常数）

本命题不含可调常数，结论是定性的取等判据。下游才出现常数：REC-08 的 $c_m^{\rm aux}\le2m^2$、$q=\sqrt{1-\mu/c_m^{\rm aux}}$；REC-10 的 $\mu=(2\gamma-\gamma^2)/4$ 与「改用窗口平均矩阵时右侧再除以 $m$」（§6.8 行 3643、证明索引行 4007 两处均写明）。**审查 REC-07 时不要顺手把这两个常数当已核**；它们属于 REC-08/10 的核对范围。

## 6. 与本命题相关、但不属于它的三件事

1. **守恒轨道段（行 3231）**只给 L2 极限 $W_N\to W_g\Pi_S$，其中用 Kwapień–Mycielski 在 $S$ 上给 $\mathcal P_N^*h\to0$；**明确声明不给一般有限历史速率**。L3 另需 $W_g\Pi_{S^\perp}=0$。审查时不要把这段读成 REC-07 的定量加强。
2. **CE-03 的 $0.7071718$ 是有限截断、有限时间的数值尾值**（行 3285 自述），解析量只有 $1-1/e$。不要把它当无限维总缺口。
3. **REC-04（§6.3）的周期收缩**是同一乘序下 $S$ 有限维、紧性取到 $\rho<1$ 的特例，与本命题的 iff 相容但独立。

## 7. 建议的非作者核对清单（按顺序）

1. 乘序：$\mathcal P_N=P_1\cdots P_N$ 是否与 $E_N=W_g\mathcal P_N$ 的右乘、下游 $\mathcal R^\top$ 一致（核对点 A）。
2. 分解式两块是否穷尽且正交（核对点 B）。
3. 恒等式右边是否为 $\mathcal P_N^*$（核对点 D）。
4. iff 的强收敛量词是否严格落在 $\operatorname{ran}W_g^*$；有限维输出是否被用到（核对点 C）。
5. 「实」假设的范围是否与下游一致（§4 (i)）。
6. 反例与 CE-03 是否被误读成对分解式的反驳（§6）。

## 8. 结论

本文件不给出通过结论。作者已把上述锚点与原文行号对齐；**REC-07 的通过与否须由非作者判定**（claims 行 9 的审稿者一栏仍为「由 Director 指派非作者」）。
