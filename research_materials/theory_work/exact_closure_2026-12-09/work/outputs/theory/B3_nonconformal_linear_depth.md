# B3.6｜线性深度：长弧分段及标量轮廓估计的障碍

对原固定立方数双频、实际混合交叉块和真实标签，若 $L\asymp T$，内移后长弧上 $|p|\le T/\mathscr W(T)^4$ 的部分已可证明趋零，$\mathscr W(s)=\log s/\log\log s$。但**仅靠实际半阶源谱测度有限、强迫的标量包络、末槽能量上界和复轮廓上的相位，不能推出其余长弧趋零**。下文构造一个满足这些标量约束、使用同一实际末槽分母的解析模型；其完整有符号层系数在线性深度有严格正的下极限。该模型不满足真实强迫与有序因果递推之间的关系，因此排除的是这条标量估计路线，不是原系统的线性收敛。

## 1. 原系统上可去掉的弧段

沿用[内移轮廓稿](B3_nonconformal_normal_rate.md)的 $V=K_0\sqrt T$、$D=\max(L,\lceil8V\rceil)$、$r=D/(D+1)$ 和 $w(p)=p/(1+p)$。在本节 $L\asymp T$，故充分大时 $D=L$。$U_T(p)$ 仍指真实归一化末槽 resolvent。实际长弧上的能量估计为
$$
|U_T(p)|\le C T^{-1/2} B(p)
$$
（因为 $D\log(1+T/D)\asymp T$ 与 $|Z_T+p|\gtrsim T$）。实际 $B(p)$ 满足内移轮廓稿 (1) 的界
$$
B(p)\le \varepsilon(V)|p|^{-1/2}\mathscr W(|p|)^2,\qquad \varepsilon(V)\to0 .
$$
记长弧为 $\Gamma_T$。对 $V\le R_0\le D$，
$$
\int_{\Gamma_T\cap\{|p|\le R_0\}} |p|^{-1/2}|dp|\le C\sqrt{R_0}.
\tag{1}
$$
确实，在 $w=re^{i\theta}$ 参数下，$|p|\asymp ((D+1)^{-2}+\theta^2)^{-1/2}$（$-\pi\le\theta\le\pi$），被积测度为 $r^{1/2}|1-re^{i\theta}|^{-3/2}d\theta$。若 $R_0\le cD$、$c$ 为充分小的固定常数，$|p|\le R_0$ 强制 $|\theta|\gtrsim1/R_0$，积分由 $C\int_{c'/R_0}^\pi\theta^{-3/2}d\theta$ 控制；$R_0>cD$ 时用全圆积分 $O(\sqrt D)$。因此对应的实际系数贡献至多
$$
C\,\varepsilon(V)\mathscr W(R_0)^2\sqrt{R_0/T}.
\tag{2}
$$
取 $R_0=T/\mathscr W(T)^4$，(2) 为 $O(\varepsilon(V))$。直线低段与连接段沿用内移轮廓稿 (4)，仍趋零。这样原问题只剩下 $|p|>T/\mathscr W(T)^4$ 的长弧。

在该剩余弧的中央，若 $\theta=x/L$，对每个有界的实 $x$ 区间一致有
$$
\frac pL\longrightarrow\frac{1}{1-ix},\qquad
w^{-L}\longrightarrow e^{1-ix}.
\tag{3}
$$
第一式来自 $p=re^{ix/L}/(1-re^{ix/L})$，第二式来自 $r^{-L}\to e$。特别地，$|p|\asymp T$ 的固定尺度弧段并不获得随 $T$ 增强的层系数振荡。下面用一个精确的有符号系数计算检验这一限制，同时保留谱支撑权。

## 2. 标量估计的反例

选稀疏的实际前缀 $T_n=2^{2^n}$，令 $z_n=Z_{T_n}$ 为原系统在该前缀的真实末槽分母。$z_n\asymp T_n$，略去有限的初项以令 $z_n>e^e$。在这个反例中只借用 $z_n$：另取一个抽象对角正收缩 $\mathcal S$，其特征值为 $\lambda_n=z_n^{-1}$，源系数为 $u_n=\mathscr W(z_n)^{-2}$。源的谱测度 $\nu=\sum_n |u_n|^2\delta_{\lambda_n}$ 有限，因为 $\sum_n\mathscr W(z_n)^{-4}<\infty$。令
$$
F_\nu(p)=\left(\frac{\sqrt{\lambda_k}u_k}{1+p\lambda_k}\right)_{k\ge1}.
$$
这是单个固定抽象半阶源的精确谱表示，谱质量不随前缀改变。与内移轮廓稿 §1 同理，$\sqrt{|p|}\,\|F_\nu(p)\|_2\to0$，在 $\Re p\ge-1/2$ 的方向上一致。

定义下面两个**标量测试函数**，它们不是原系统的 $b_p,H_{T-1}$：
$$
b_n(p)=z_n^{-1/2}\frac{p/z_n}{(1+p/z_n)^2},
\qquad
\mathcal U_n(p)=\frac{\sqrt{z_n}\, b_n(p)}{z_n+p}
=\frac{z_n p}{(z_n+p)^3}.
\tag{4}
$$
这两个函数在 $\Re p\ge-1/2$ 无极点。它们满足用于长弧估计的两项标量信息：

1. **保留谱支撑的包络。** 用 $F_\nu$ 的第 $n$ 分量可得
   $$
   |b_n(p)|\le C\mathscr W(z_n)^2
   \min(1,|p|/z_n)\,\|F_\nu(p)\|_2
   \le C\mathscr W(|p|)^2\|F_\nu(p)\|_2,\qquad |p|\ge e^e .
   $$
   第一界用 $\Re p\ge-1/2$ 及 $|z_n+p|\gtrsim z_n+|p|$。对第二界，若 $|p|\ge z_n$，用 $\mathscr W$ 的单调性；否则写 $s=z_n/|p|\ge1$，有 $\mathscr W(z_n)/\mathscr W(|p|)\le1+\log s$，再用 $\sup_{s\ge1}s^{-1}(1+\log s)^2<\infty$。所以同一个由有限谱测度导出的 $\varepsilon(V)\to0$ 包络对所有 $n$ 有效。
2. **实际分母与线性深度的能量尺度。** $|\mathcal U_n(p)|=\sqrt{z_n}|b_n(p)|/|z_n+p|$，而 $\sqrt{z_n}\asymp\sqrt{D\log(1+T_n/D)}$ 在 $L\asymp T_n$ 时成立。故该模型保留了原长弧标量能量上界，甚至保留了实际的 $z_n+p$。在 $|p|=O(\sqrt{T_n})$ 上，$|\mathcal U_n(p)|\le C|p|/T_n^2$，不会从直线低段产生非零极限。

将 (4) 代入与真实项同样的层系数积分，**不取绝对值**。通过 $p=w/(1-w)$，
$$
p(1+p)\mathcal U_n(p)
= z_n^{-2}\,\frac{w^2}{[1-(1-z_n^{-1})w]^3}.
$$
因此第 $L\ge2$ 层系数恰为
$$
z_n^{-2}\binom{L}{2}(1-z_n^{-1})^{L-2}.
\tag{5}
$$
取任意 $L_n\asymp T_n$。$L_n/z_n$ 留在 $(0,\infty)$ 的紧子区间内；在任一使 $L_n/z_n\to c>0$ 的子列上，(5) 趋向 $\tfrac12 c^2e^{-c}$，所以整列下极限严格正。按 (1)–(2)，该标量模型的低弧和连接段同样趋零。故不仅绝对积分可以不小：剩余弧的有符号积分本身也可以保持非零。

## 3. 排除范围与实际下一处缺口

这严格排除以下策略：只保留 $\|F_p\|$ 的全谱或局部谱支撑权，把实际末槽替换成 $\sqrt T B(p)/|Z_T+p|$ 级的标量包络，然后试图依赖轮廓分段、解析性或 $w^{-L}$ 的振荡得出线性深度收敛。反例在该策略使用的定量约束内，且 (5) 已保留完整相位。同时，$\nu$ 不是原系统的源谱，$\mathcal U_n$ 也不是原系统的因果响应，因此不能拿 (5) 反驳原物理极限。

该估计缺失的实际信息可写为末槽**有序读出**：把 $B_t(p)=I-d_t(p)P_t$ 代回真实递推，历史项精确等于
$$
\langle f_T,H_{T-1}(p)\rangle
=\sum_{t<T}d_t(p)\,\xi_t b_p(\theta_t)
\left\langle f_T,B_{T-1}(p)\cdots B_{t+1}(p)f_t\right\rangle ,
$$
这里采用第二变量线性的内积约定，空乘积为恒等。要继续线性尺度，需在剩余弧上控制这笔实际加权配对，或从原系统的真实源谱中取得比有限质量更强的定量信息。本文的分段估计没有给出前者；原系统 $L\asymp T$ 仍开放。
