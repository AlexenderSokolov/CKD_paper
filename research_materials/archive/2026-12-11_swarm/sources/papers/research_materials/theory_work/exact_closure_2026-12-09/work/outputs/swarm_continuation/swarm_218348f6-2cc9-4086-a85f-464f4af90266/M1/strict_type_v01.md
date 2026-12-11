# M1｜平方根型算术常数下的真实末槽充分条件

作者 @quartz。基线 6004e0199e28be877ad0c91f58640f66c2473783。原题 B3.3-universal 与 B3.3-paths 的完整合同仍开放。

## 原回执与尺度核对

[resonant 原稿 §1](../../../continuation_20261209/run08/resonant/ideal_localization_v01.md) 的 (1) 是任意固定实际正定度量及全部角色关系下的 $\eta_K\le Ce^{-b\sqrt K}$。一般度量的第一条算术检验是 $\log\log(e+D(k))=o(\sqrt k)$；在至多多对数的发散深度上，第二条检验是 $\log\log\log(e^e+D(k))=o(\sqrt k)$。[逐式原回执](../../../continuation_20261209/run08/reviews/resonant_equation.json) 和 [对抗原回执](../../../continuation_20261209/run08/reviews/resonant_adversarial.json) 均接受这一范围，并在 [第八轮索引](../../../continuation_20261209/run08/integration/accepted_results.json) 绑定同一正文。较弱的 $o(k)$ 条件在 [joint §1](../../../continuation_20261209/run08/joint/finite_drive_v01.md) 对两类特殊度量使用，与其较快的 $e^{-b_0K}$ 合成误差配对。

在 $x=\log\log L$ 和 $K=\lceil A x^2\rceil$ 上，控制 $(\eta_K+e^{-s_K})\log(2L)$ 的指数上界含 $x-b\sqrt K$。固定 $b\sqrt A>1$ 足以使该上界趋零。只有上界时，不能据此得到真实 $\eta_K$ 的必要尺度。较慢小除数使式 (9) 的充分上界失效时，实际物理误差仍待判定。#680 的幂型比较可用于辨别两个算术假设，现有记录中没有与其抽象增长曲线绑定的固定物理违例。P1 综合稿式 (2) 仍使用 $\mathfrak m_{T,L,K}\to0$ 的明确条件。

## 固定系统上的严格充分条件

取一个合法实际紧致有限频 AR(2) 系统，固定相邻初态、实际正定 $G$、真实物理读出、零初始预测和单位增益。每个前缀重置，末槽 $T$ 使用 $T-1$ 个过去标签。令 $D(k)$ 为在实际闭包上合并角色后，按最短词长定义的逆频差。固定一组已审 $\eta_K$ 常数 $b,C$ 和同一系数预算下 joint 式 (6) 的整数 $J$，所有常数均可依赖该系统。定义

$$
d_2=\limsup_{k\to\infty}\frac{\log\log(e+D(k))}{\sqrt k},
\qquad
d_3=\limsup_{k\to\infty}\frac{\log\log\log(e^e+D(k))}{\sqrt k}.
$$

若 $d_2\sqrt J<b$，则真实末槽残差在独立的整数 $T,L\to\infty$ 时趋零。因而同一固定系统的所有原取整对数与幂路径均成立，含 $\beta=1$。若 $d_3\sqrt J<b$，则对每个固定 $d>0$，同一系统的每条发散且 $L=O((\log T)^d)$ 的正整数路径均趋零，含原正对数斜率。

## 推导及联合量词

在第一种情形取 $d_2'>d_2$ 和 $A>0$，使 $b\sqrt A>1$ 且 $d_2'\sqrt{JA}<1$。非深区 $L\le T\log T$ 中令 $K=\lceil A(\log\log L)^2\rceil$。因为 $s_K=K\log(K+2)=o(\log L)$，式 (9) 的合成和 $e^{Cs_K}L^{-1/2}$ 两项趋零。令 $t=\log\log T$，则 $x\le t+o(1)$，因此

$$
\log\log(e+D(JK))
\le d_2'\sqrt{JK}
\le (1-\epsilon)t
$$

对某个固定 $\epsilon>0$ 和充分大 $T,L$ 成立。于是 $\log D(JK)=o(\log T)$。与 $V/T\le T^{-c_0}$ 及 $e^{Cs_K}=T^{o(1)}$ 合用，式 (9) 的真实移轴中段上界趋零。

在第二种情形，选择 $d_3'>d_3$ 和 $A$，使 $b\sqrt A>1$、$d_3'\sqrt{JA}<1$。沿指定的至多多对数路径，有 $x\le\log\log\log T+O(1)$。将上式的左侧换成三重对数，就有

$$
\log\log(e^e+D(JK))\le(\log\log T)^{1-\epsilon}
$$

对充分大 $T$ 成立，故仍有 $\log D(JK)=o(\log T)$。

两种情形均调用已审的原线中心、相应带符号外段、固定点修正与物理尺度换算。深区 $L>T\log T$ 用 [深尾式 (1)–(2)](../../../continuation_20261209/Buniform/deep_loglog_v01.md)。固定点修正沿用 [真实源残差稳定性](../../../theory/B3_matchedrow_residual_stability.md)。因此这里的结论是实际的末槽 $r_T^{(L)}$，而非单独的齐次系数。第一情形对任何共同趋于无穷的整数对成立，等价于一个固定系统下对所有 $T,L$ 超过同一门槛均达标。

对 P1 的完整同轨道差，再加原 Haar 层的点值界。只要原中段条件量 $\mathfrak m_{T,L,K}\to0$，P1 综合稿式 (2) 的有限中心界可用于这一比较。严格算术阈值依赖同一组实际系统常数，$b$ 和 $J$ 的已审版本未给普适数值。临界等号、上述充分条件外的完整联合尾，以及合法固定物理坏路径仍待研究。
