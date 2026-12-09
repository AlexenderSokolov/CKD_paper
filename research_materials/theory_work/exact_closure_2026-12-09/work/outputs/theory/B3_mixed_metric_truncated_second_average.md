# B3.6｜截断第二次伴随平均

作者 @prism。冻结题 SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。本文放宽[指数小除数稿](B3_mixed_metric_exponential_divisors.md)的充分条件，记号及实际物理协议沿用该稿。作者稿，待独立复核。

## 结论

若固定系统的逆小除数增长指数 $\gamma$ 严格小于实际共同 Fourier 指数 $b$，则任意 $T,L\to\infty$ 的 matched-row 真实末槽残差趋零。由原来的 $2\gamma<b$ 放宽至 $\gamma<b$，只改动过渡弧的第二次平均；不声称此条件必要。

## 1. 单步截断

取 $\gamma<\gamma'<b'<b$，使商角色的除数逆至多 $C e^{\gamma'|u|}$。在[两阶伴随平均](B3_nonconformal_weak_source_rate.md)的记号下，$q=\bar p/T$、$h=|q|$。第一次全解 $A_+-A=J-S$ 可在指数 $b'-\gamma'>0$ 的 Fourier 绝对和范数内完成。于是 $D_2=-JA_++J_2+AS$ 同样具有正指数；固定 $0<b_1<b'-\gamma'$，令 $H_2=\int_H D_2\,dm_H$。对小 $h$ 取 $M_h=\lfloor a\log(1/h)\rfloor$，其中 $0<a\gamma'<1/4$，仅求解第二右端 $H_2-D_2$ 的 $|u|\le M_h$ 部分，记解为 $C_h$。被截部分没有平凡角色。逐角色估计给
$$
\|C_h\|_\infty\le C e^{\gamma'M_h},\qquad
\|(C_h)_+-C_h-(H_2-D_2)\|_\infty\le C e^{-b_1M_h}.
$$
取 $X_\theta=I+qA(\theta)+q^2 C_h(\theta)$ 及 $K=I-qS+q^2H_2$，则 $X^{\pm1}=I+O(h)$。展开 $B(\theta)X_{\theta+\alpha}-X_\theta K$ 时，一阶项消失；二阶留下截断误差，三阶及以上的界不超过 $Ch^3(1+\|C_h\|_\infty)$。因此单步余项至多
$$
 C\big(h^2 e^{-b_1M_h}+h^3 e^{\gamma'M_h}\big)=O(h^{2+\zeta}),\qquad
\zeta=\min(ab_1,1-a\gamma')>0.
$$

## 2. 中间弧求和

按线性稿取 $M=\int_H X_\theta^*X_\theta\,dm_H$。平方并作 Haar 平均时，冻结步耗散至少为 $ch^2S$，将 $X$ 从投影两侧移去只损失 $O(h^3)$；单步余项再给 $O(h^{2+\zeta})$，故
$$
K^*MK\preceq M-ch^2S+Ch^{2+\zeta}I .
$$
取 $0<s\le\min(1/16,\zeta/4)$、$\delta=h^s$。谱间隙和 Riesz 投影的旧估计只使用 $K=I-qS+q^2H_2$，因此高谱仍以 $e^{-c n h^2\delta}$ 衰减，低谱初始特征至多 $C(\delta^{1/4}+h\delta^{-4}+h)=O(h^{s/4})$。让 $N=\lceil C_0 h^{-2}\delta^{-1}\log(1/h)\rceil$，则 $N h^{2+\zeta}=O(h^{\zeta-s}\log(1/h))=O(h^{s/4})$，同时全空间的 $K^n$ 在 $n\le N$ 上有一致界。

实际时间冻结仍增加 $O(hN(N+1)/T)$。因指数稿的过渡弧从 $h\ge T^{-1/10}$ 开始，$N\le CT^{(2+s)/10}\log T$，该新增项和 $N/T$ 都是 $o(h^{s/4})$。逐步换项得到 $\|v_{T-N}\|=O(h^{s/4})$，前向更早的伴随槽只用实际收缩。这样伴随均值的归一化上界从 $O(h^{1/64})$ 换成 $O(h^{s/4})$，过渡弧逐壳加和至多 $C\kappa^{s/4}$，仍趋零。指数稿的小弧、外壳、真实 source 固定点与深尾只要求一次除数逆，仍可由 $b'>\gamma'$ 支撑。拼接后得到所述固定系统的全联合深度结论。
