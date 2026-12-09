# B3.6｜固定立方数混合度量的全联合深度：可变轮廓续证

作者 @prism。冻结题 SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。沿用[已双审的线性深度稿](B3_nonconformal_weak_source_rate.md)（`b36000277e702308df7d9a3a7cbc9de275ac11b30db4685393e1bca72ea94e5e`）的固定真实系统、实际混合度量与下一槽标签。本文延伸联合深度，待独立复核。

**结论。** 对该同一固定系统，任意整数路径 $T,L\to\infty$ 上，真实 matched-row 末槽残差趋零。该结论未给一般交叉度量的全域覆盖或同域匹配必要率。

## 1. 轮廓与小模长

先固定 $K_*>0$ 并限制 $0\le L\le K_*T\log T$。在[内移稿 §2](B3_nonconformal_normal_rate.md)的轮廓变形中选 $D=\max(T,L)$、$r=D/(D+1)$、$\tau=2/D+1/D^2$，仍取 $V=K_0\sqrt T$。充分大 $T$ 时 $D\ge8V$，且 $\lvert w^{-L}\rvert\le e$。变形不改变 $U_T(p)$，它由实际因果核和标签确定。直线低段与连接段的原上界一致趋零；后者只需要 $D\ge8V$。写 $R=|p|$、$W=\log T/\log\log T$、$R_0=T/W^4$。长弧的能量上界仍为
$$
 |U_T(p)|\le C T^{-1/2}B(p),\qquad
 B(p)\le \varepsilon(V) R^{-1/2}\mathscr W(R)^2 .
$$
第一式用 $D\log(1+T/D)\le T$ 及 $|Z_T+p|\gtrsim T$。第二式由同一实际半阶源给出，$\varepsilon(V)\to0$。任一模长壳 $r_0\le R\le2r_0$ 的弧长为 $O(r_0)$，常数与 $D$ 无关：以 $w=re^{i\vartheta}$ 参数化，则 $|dp/d\vartheta|=R^2/r$，而覆盖该壳的角度长度为 $O(1/r_0)$，由 $R\asymp(D^{-2}+\vartheta^2)^{-1/2}$ 得到。逐壳求和，$V\le R\le R_0$ 的贡献不超过 $C\varepsilon(V)\sqrt{R_0/T}\,\mathscr W(R_0)^2=o(1)$。

## 2. 过渡壳

固定小 $\kappa>0$。在 $R_0\le R\le\kappa T$，取 $h=R/T$。此处 $2\Re p+1=\tau R^2$，且 $\tau R_0^2\gtrsim T/(W^8\log T)\to\infty$，所以仍有 $\Re(\bar p/T)\ge0$。线性深度稿的两阶伴随平均、谱投影与实际乘积比较各步只使用这个符号、$W^{-4}\le h\le\kappa$、真实 $T$ 和固定系统常数，因而一致给出 $T^{-1}|\sum_{t<T}\langle v_t,a_*\rangle|\le C h^{1/64}$。具体而言，冻结耗散下界来自 $|q|^2+2d\Re q\ge h^2$；真实步仍收缩，冻结窗口长度仅由 $h$ 决定。

代入[二进稿式 (3)](B3_nonconformal_transition_dyadic.md)，得到同一主项 $C h^{1/64}/R$。线性深度稿 §4 的余项仍可逐壳累加：它们只用 $R_0\le R\le\kappa T$、槽能量界、以及恢复分母后的 $T^{-1}$ 因子。于是这一部分的上极限至多 $C\kappa^{1/64}$，常数与 $\kappa$ 无关。

## 3. 外壳和深尾

在 $R\ge\kappa T$，实际分母满足 $|Z_T+p|\gtrsim T+R$，因为 $Z_T\asymp T$、$\Re p\ge-1/2$。直接使用[有序读出稿式 (2)–(5)](B3_nonconformal_ordered_readout.md)。同槽项在分子中至多 $C_\kappa(T/R)^{3/2}\eta(\kappa T)$，其中 $\eta(u)=\sup_{\Re p\ge-1/2,\ |p|\ge u}\sqrt{|p|}\|F_p\|_{\mathcal H}\to0$；继承的采样尾 $T^{-2}$ 给至多 $CT^{-3/2}T/R$。Haar 均值项的分子界为
$$
 \frac{T}{R}\left(\|pV_p-a_*\|+\|a_*-P^*h_0\|\right)
 +C_{h_0,\kappa}\frac{\sqrt T}{R}
$$
对任意固定三角多项式 $h_0$ 成立：在同一实际伴随下，其槽读出和由 $CT/R$ 的耗散因子及 $\sqrt T$ 的采样质量控制，乘回离散分部求和误差仍为 $O_{h_0,\kappa}(\sqrt T)$。先固定 $h_0$，再取 $T\to\infty$，末了用 $P^*h_0$ 逼近 $a_*$。行平均项分子为 $O(\sqrt T/R)$。前缀端点和末槽直接项为 $O(R^{-1/4})$：用 $\|F_p\|\le C/\sqrt R$ 给 $\xi^2F_p\Phi$ 每个 Fourier 系数的界，再与固定条带的指数尾取几何平均。对非零角色乘以多项式小除数逆后仍可和，且 $a_p=O(R^{-1})$。这里每项都沿同一实际轨道、以同一 $Z_T$ 恢复末槽。

除以 $|Z_T+p|\gtrsim T+R$，再乘壳长 $O(R)$ 后，外壳的 $T/R$、$(T/R)^{3/2}$ 和 $R^{-1/4}$ 权重在 $R\ge\kappa T$ 可几何累加，故无需 $D=O(T)$ 即得该段 $o(1)$。先令 $T\to\infty$，再令 $\kappa\downarrow0$，得 $L\le K_*T\log T$ 上真实 Duhamel 末槽一致趋零。理想层点值随 $L\to\infty$ 趋零，真实 source 固定点项对深度一致趋零，故得到真实物理结论。

最后，[BP.3 有限前缀深尾式 (5)](B_PROPAGATION_LONG_DEPTH.md)的多项式前因子和 $\exp[-L/(4Tq_{\max})]$ 表明，可取一个固定且足够大的 $K_*$，使全部 $L\ge K_*T\log T$ 的真实求解误差趋零。固定系统的 source 残差亦趋零。两段在同一个 $K_*$ 接上，覆盖该固定实际系统的任意联合路径。
