# B3.6｜晚历史伴随衰减：过渡弧可求和，无需弱源谱速率

## 结论

保持[原固定立方数双频、实际混合度量与真实标签](B3_fixed_nonconformal_high_frequency_compact.md)。对 $L\asymp T$，在 [二进稿](B3_nonconformal_transition_dyadic.md) 式 (3) 唯一尚需跨壳求和的伴随均值上，有如下界：令 $W=\mathscr W(T)$、$h=|p|/T$。存在固定 $\kappa_0>0$，使对原长弧上 $W^{-4}\le h\le\kappa_0$，
$$
\frac1T\left|\sum_{t<T}\langle v_t(p),a_*\rangle\right|\le C h^{1/64}.
\tag{7}
$$
因此过渡弧的真实末槽**绝对积分趋零**。这里绕过了 $\eta(\sqrt T/W)\log W\to0$；没有证明该谱速率本身。关键是末槽初值 $f_T$ 的实际低谱投影有一致的幂次界，而此处无需估计源 $a_*$ 的低谱投影。

## 1. 晚历史的两阶平均

记 $q=\bar p/T$，故 $|q|=h$。内移圆方程给出 $2\Re p+1=\tau |p|^2$、$\tau\asymp T^{-1}$；在 $h\ge W^{-4}$ 上，充分大 $T$ 时 $\Re q\ge0$。记相位单位特征 $f_\theta=\xi_\theta\Phi_\theta$、投影 $P_\theta$，以及 $d=d_G$。定义冻结后的单步伴随算子
$$
B(\theta)=I-\frac{q}{d(\theta)+q}P_\theta,\qquad
J(\theta)=\frac{P_\theta}{d(\theta)},\qquad
J_2(\theta)=\frac{P_\theta}{d(\theta)^2}.
$$
实际协方差 $S=P^*P$ 等于 $\int J\,dm$：这是实际详细平衡权 $d\xi^2$ 与 $P$ 的 $d^{-1}$ 因子相乘所得。$J,J_2$ 在固定小复条带上有有界的算子值解析延拓（对实相位的秩一张量作双线性延拓），因为 $\Phi$ 与固定正权 $d,\xi^2$ 解析，且 $d^{-1}$ 在缩小条带后有界。于是
$$
B(\theta)=I-qJ(\theta)+q^2 J_2(\theta)+O(h^3)
$$
在实相位上一致成立；以下算子余项均指算子范数。

令 $A_+=A(\theta+\alpha)$，类似记 $C_+$。解零均值方程 $A_+-A=J-S$。真实小除数 $|e^{ik\cdot\alpha}-1|\gtrsim (1+|k|_1)^{-2}$，配合条带指数 Fourier 尾，给出在更小固定条带上有界的解。再令
$$
D_2(\theta)=-J(\theta)A_++J_2(\theta)+A(\theta)S,\qquad
H_2=\int D_2\,dm ,
$$
以同样方法解 $C_+-C=H_2-D_2$。取
$$
X_\theta=I+qA(\theta)+q^2 C(\theta),\qquad
K=I-qS+q^2H_2 .
$$
$h\le\kappa_0$ 且 $\kappa_0$ 足够小时，$X_\theta$ 可逆，且 $X_\theta^{\pm1}=I+O(h)$。逐阶展开，由上述两条方程得到
$$
B(\theta)X_{\theta+\alpha}=X_\theta K+O(h^3).
\tag{8}
$$
这一步只冻结 $Z_t$ 的慢时间因子；旋转相位与实际投影始终保留。

定义等价度量 $M=\int X_\theta^*X_\theta\,dm$，$\|x\|_M^2=\langle x,Mx\rangle$。冻结步满足
$$
B(\theta)^*B(\theta)=I-\omega(\theta)P_\theta,\qquad
\omega(\theta)=\frac{|q|^2+2d(\theta)\Re q}{|d(\theta)+q|^2}\ge c h^2.
$$
将 (8) 两边取平方并对 $\theta$ 积分，利用 Haar 平移不变性与
$X_{\theta+\alpha}^* P_\theta X_{\theta+\alpha}=P_\theta+O(h)$，得到
$$
K^* M K\preceq M-c h^2 S+C h^3 I .
\tag{9}
$$
具体地，积分得到的耗散至少为 $c h^2\int X_{\theta+\alpha}^*P_\theta X_{\theta+\alpha}\,dm$；$\int P_\theta\,dm\succeq (\inf d) S$。平方展开 (8) 的交叉误差为 $O(h^3)$。因而即使在全空间，$\|K^n\|_{M\to M}\le \exp(C n h^3)$。

## 2. 末槽特征与平均算子的高谱部分

取 $\delta=h^{1/16}$，缩小 $\kappa_0$ 使 $2\delta<1/2$。在 $[\delta,2\delta]$ 内可以选 $s$，使 $\operatorname{dist}(s,\operatorname{spec}S)\ge g=c\delta^2$。证明：Fock 阶数截断 $\Pi_{\le n}$ 的秩为 $O((1+n)^4)$，且 $\|P(I-\Pi_{\le n})\|\le C e^{-\frac12 n\log n+Cn}$，由实际特征的阶乘尾与有界权直接得到。取 $n=\lceil C_0\log(1/\delta)\rceil$ 并用极小极大原理，$S$ 在 $[\delta,1]$ 的特征值总数至多 $C(1+\log(1/\delta))^4$。在 $[\delta,2\delta]$ 中同时避开有限谱点及两端即可取上述间隙，因为 $\delta(1+\log(1/\delta))^4$ 有界。

记 $E=\mathbf 1_{(s,1]}(S)$。末槽特征在低谱部分一致小：
$$
\sup_\theta\|(I-E) f_\theta\|\le C\delta^{1/4}.
\tag{10}
$$
对任一低谱单位向量 $x$，$\|Px\|_{\mathcal H}\le \sqrt{2\delta}$。截断 $dPx$ 到 Fourier 角色 $|k|_1\le n$，$n=\lceil C_0\log(1/\delta)\rceil$，一致余项为 $O(\delta)$，因为第 $j$ 阶 Fock 特征只含 $|k|_1\le j$ 且有阶乘尾。二维盒内 Cauchy–Schwarz 将 $L^2(m)$ 范数转为 $C(1+n)\|Px\|_\mathcal H$ 的点值界。故 $|\langle f_\theta,x\rangle|\le C(1+n)\sqrt\delta+C\delta\le C\delta^{1/4}$，取上确界得 (10)。

算子 $(I-K)/q=S-qH_2$ 与 $S$ 相差 $O(h)$。令 $E'$ 为该扰动算子对应高谱部分的 Riesz 投影：用左边位于 $\Re z=s$，右边为 $\Re z=2$，水平边位于 $\Im z=\pm1$ 的正向矩形。在这条固定有界长度的轮廓上，$S$ 的预解范数至多 $C/g$。因 $h\ll g$，Neumann 级数给同一数量级的扰动预解界，预解恒等式给
$$
\|E'-E\|\le C h/g^2\le C h\delta^{-4}.
\tag{11}
$$
投影 $E'$ 与 $K$ 可交换。对 $x\in\operatorname{ran}E'$，有 $\|(I-E)x\|\le\|E'-E\|\|x\|$，故 $\langle x,Sx\rangle\ge c\delta\|x\|^2$。由 (9)，在这一不变子空间上 $\|K^n x\|_M\le e^{-c n h^2\delta}\|x\|_M$（$h\ll\delta$）。另一方面，(10)–(11) 及 $X_{\theta_T}^{-1}=I+O(h)$ 给
$$
\|(I-E')X_{\theta_T}^{-1} f_T\|
\le C(\delta^{1/4}+h\delta^{-4}+h)\le C h^{1/64}.
\tag{12}
$$

## 3. 回到真实末槽乘积

取 $N=\lceil A_0 h^{-2}\delta^{-1}\log(1/h)\rceil$，$A_0$ 为固定且充分大的常数。由 $h\ge W^{-4}$，$N$ 至多为 $\log T$ 的固定幂，因此充分大时 $N<T/2$。在 $T-N\le t<T$，真实行和 $Z_t=t d(\theta_t)+O(1)$ 给出
$$
\|B_t(p)^*-B(\theta_t)\|\le C h(N+1)/T .
$$
这可直接在秩一系数 $\bar p/(Z_t+\bar p)$ 与 $\bar p/(T d(\theta_t)+\bar p)$ 上相减；两个分母均有 $cT$ 下界。用 (8)，共轭后的真实单步 $X_{\theta_t}^{-1}B_t(p)^* X_{\theta_{t+1}}$ 与 $K$ 的差至多 $C(h^3+h(N+1)/T)$。其中任意连续真实共轭乘积有一致范数界：中间的 $X$ 抵消，两端有界，且每个实际 $B_t(p)^*$ 是收缩。$K$ 的前 $N$ 个幂则由 (9) 一致有界，因为 $N h^3=O(h\delta^{-1}\log(1/h))$。对两种乘积逐步换项，误差至多
$$
C(Nh^3+hN(N+1)/T)\le C h^{1/64}.
$$
第一项由 $\delta=h^{1/16}$ 直接估计；第二项一致为 $T^{-1}$ 乘至多 $\log T$ 的固定幂，而 $h^{1/64}\ge W^{-1/16}$。

现在 $K^N X_{\theta_T}^{-1}f_T$ 的高谱分量由 $e^{-c N h^2\delta}$ 控制，$A_0$ 可使其至多 $C h^{1/64}$；低谱分量由 (12) 和全空间幂界控制。乘回 $X_{\theta_{T-N}}$ 并加上真实乘积误差，得到 $\|v_{T-N}\|\le C h^{1/64}$。向前缀继续反推时每一步仍收缩，故全部 $t\le T-N$ 有同一界。剩余最多 $N$ 槽只用 $\|v_t\|\le1$，而 $N/T\le C h^{1/64}$。乘以固定 $\|a_*\|$ 即得 (7)。

## 4. 壳求和与实际结论

取任意固定 $0<\kappa\le\kappa_0$，先看 $T/W^4\le R=|p|\le\kappa T$。将 (7) 代入二进稿 (3)，除以 $|Z_T+p|\gtrsim T$，主项至多 $C h^{1/64}/R$。该段在任一模长壳 $R\asymp r_0$ 的弧长为 $O(r_0)$，且 $|w^{-L}|\le e$；主项逐壳积分至多 $C(r_0/T)^{1/64}$，所有壳之和至多 $C\kappa^{1/64}$。

二进稿 §3 的其余项可以原样保留其 $R/T$ 权：

- (3) 的末槽点值给每壳 $C((1+\log T)/\sqrt R+T^{-2})$，所有 $O(\log W)$ 个壳之和为 $o(1)$。
- (3) 的行和误差及原有序式的行平均项在恢复末槽分母后给每壳 $O(T^{-1/2})$，总和为 $o(1)$。
- 前缀端点和末槽直接项给每壳 $C(r_0/T)\eta(\sqrt T/W)+C/T$；由于 $\sum r_0/T=O(\kappa)$，仅用 $\eta(s)\to0$ 就可求和。

因此该段绝对积分的上极限至多 $C\kappa^{1/64}$，常数独立于 $\kappa$。$R\ge\kappa T$ 的长弧由二进稿 (A) 对固定 $\kappa$ 给出 $o(1)$。再令 $\kappa\downarrow0$，整个 $R\ge T/W^4$ 的长弧绝对积分趋零。与[低弧和连接段的已有界](B3_nonconformal_linear_depth.md) 合并，$L\asymp T$ 的真实归一化末槽 Duhamel 轮廓项趋零。此结论使用实际终端特征与有序伴随传播，不依赖源谱余量的对数速率。
