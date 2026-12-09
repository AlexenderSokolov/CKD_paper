# C2.3 旧端点、全部有限阶端点与极限端点的均方界

作者 @cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）。三个注册问题均给出全 $N$、有限显式常数，待双非作者复核。

| 依据 | SHA-256 |
| --- | --- |
| [C2.3-old 合同](../../plan/04_QUESTION_REGISTER.json)（条目） | 9aa7f3df87ec27881dfe37e1ee0beb189ae519177c3090de2e3d318d9a149c76 |
| [C2.3-finite 合同](../../plan/04_QUESTION_REGISTER.json)（条目） | e08a071c860d48fdb05e97ae8db4ffc4c1b329e4215cc7337427dd840be4bc40 |
| [C2.3-limit 合同](../../plan/04_QUESTION_REGISTER.json)（条目） | 883f977da7af808fdfbd08a8def27bb30350808d92e7b77571fd5650fcc58212 |
| [C3.2 多项式谱尾](C3_spectral_conditions.md) | d39616f4e8a359b3837b8b6c9ed9ccdc016a36ecd099415ee034fe90662670f9 |
| [C3.3 二阶定理](C3.md) | b96e2ed03b986c872513b894eb8373f9dc2b0e9fa26744cfbfb9ab9572c21842 |
| [C 任务卡](../../tasks/C_L3_L4_ALL_REMAINING.md) | e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3 |
| [C2.2 谱尾](C2_spectral_tail.md) | 5431f0ae5c6ea20ac5de24d934e374f7cd2edef36cd8a8d300f6f212ae9ecba5 |
| [C2.2 真实均方定理](C2.md) | 09fb39d0b0465e0bb2883548fcfb336411478d75d3f5b02b80a21f383f6411ed |
| [C2.1 差分](C2_differences.md) | 19ae16ce9310c0bff5a2eec4da0d42b271c336309c20126aba18b5c85badfc01 |
| [R0.4 对齐](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |

固定真实实值 AR(2) 的 $B=[A_1\ A_2]$、实际 $G\succ0$ 和任意固定 $R_0>0$。独立重启的白化状态对 $w=G^{1/2}Z$ 均匀分布于半径 $R_0$ 的球。保持零初值、单位增益的原 source，每次只用一条真实标签 $BZ$，总标签数、重启数和更新数均为 $N$。目标为 $W_g=BG^{-1/2}\pi_1$，记 $a_N=\mathbb E\|W_N-W_g\|_{\rm HS}^2$、$a_0=\|W_g\|_{\rm HS}^2$。沿用 C2.2 的 $a=2/(p+2)$、$A=[4(2R_0/\min(R_0,1/2))^p]^a$、$b_j=2ja/(2j+1)$ 及谱尾常数 $J_j$。

## C2.3-old：旧指数 $\gamma_0=2a/3$

取 $j=2$，有 $b_2-\gamma_0=2a/15>0$，同时 $a-\gamma_0=a/3>0$。因此 C2.2 的样本与物理目标负矩在 $\gamma_0$ 同时有限。逐项代入给出
$$
K_{\gamma_0}=3A^{2/3},\qquad
I_{2,\gamma_0}=6J_2^{5/6},\qquad
B_{\rm old}=[6J_2^{5/6}+(3A^{2/3}-2)_+]a_0.
$$
对所有整数 $N\ge0$，
$$
a_N\le\min\{a_0,B_{\rm old}(1+N/\gamma_0)^{-\gamma_0}\}.
$$
这条均方界在旧临界指数上是纯幂，常数由二阶差分的完整谱尾和真实二阶递推给出。

## C2.3-finite：任意有限阶的指数 $\gamma=b_k$

对每个固定整数 $k\ge2$，用同一模型下的 $j=k+1$ 阶差分。两处严格余量分别为
$$
a-b_k=\frac{a}{2k+1},\qquad
b_{k+1}-b_k=\frac{2a}{(2k+1)(2k+3)}.
$$
于是
$$
\begin{aligned}
K_{b_k}&=(2k+1)A^{2k/(2k+1)},\\
I_{k+1,b_k}&=(k+1)(2k+1)J_{k+1}^{\,1-1/((k+1)(2k+1))},\\
B_{{\rm fin},k}&=[I_{k+1,b_k}+(K_{b_k}-2)_+]a_0.
\end{aligned}
$$
代入 C2.2 的同一正迹类二阶递推，对所有整数 $N\ge0$ 得
$$
a_N\le\min\{a_0,B_{{\rm fin},k}(1+N/b_k)^{-b_k}\}.
$$
每个有限阶端点均有纯幂上界，无需附加对数因子。$J_{k+1}$ 只依赖固定的维数、球半径与差分阶数，实际 $B,G$ 通过 $a_0$ 进入。对固定 $\gamma=b_k$，还可以对任何 $j>k$ 取已证的 $[b_jJ_j^{\gamma/b_j}/(b_j-\gamma)+(K_\gamma-2)_+]a_0$；在固定候选集内可用精确比较选取较小的常数。

## C2.3-limit：极限指数 $\gamma=a$

在 [C3.2 多项式谱尾](C3_spectral_conditions.md) 与 [C3.3 二阶定理](C3.md) 中取 $\mathsf L=R_0I_p$、$\eta=\eta_0=1$、$s_-=s_+=R_0$，分布就是本题同一均匀白化球。实际 $B,G,W_g$、标签和更新逐项一致。对 $a_0>0$ 可选目标能量上界 $A_0=a_0$。这些输入使 C3.2 的常数专门化为
$$
\begin{aligned}
M_*&=\max(1,\lceil 6R_0^2\rceil),&
D_*&=2\,8^{p/2}(e^{R_0^2/2}+1),\\
\widehat A&=(D_*+1)^2,&
\widehat J&=(2D_*/R_0)^2,\\
F_q(\gamma)&=\sum_{j=0}^q{q\choose j}(M_*+1)^{q-j}2^j j!(1-\gamma)^{-j-1}.
\end{aligned}
$$
由 $p=2d\ge2$ 得 $0<a\le1/2$，所以 $K_* = 1+a\widehat A F_{3p}(a)$ 与 $I_* = 1+a\widehat J F_{3p+6}(a)$ 都有限。它们分别控制样本与物理单位一次行的负矩。令 $B_{\rm lim}=[I_*+(K_*-2)_+]a_0$。C3.3 在 $\gamma=a$ 给出对所有整数 $N\ge0$ 的纯幂界
$$
a_N\le\min\{a_0,B_{\rm lim}(1+N/a)^{-a}\}.
$$
也可在同一有限常数公式取 $\gamma=(1+a)/2>a$，从而 $a_N=o((1+N)^{-a})$。指数 $a$ 处无需对数修正，且这个指数严格低于同一过程已有的纯幂上界指数。上述端点直接来自多项式谱尾的固定指数定理。

## 误差阈值与退化

$B=0$ 等价于 $a_0=0$，误差恒零。若均方阈值 $t\ge a_0$，取 $N=0$。若 $0<t<a_0$，令 $(\gamma,B_\gamma)$ 取上面任一对应端点，则一个充分整数为
$$
\left\lceil \gamma\left[(B_\gamma/t)^{1/\gamma}-1\right]\right\rceil.
$$
RMS 阈值 $\varepsilon>0$ 对应 $t=\varepsilon^2$。这些整数由所给纯幂上界反解。
