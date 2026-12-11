# 同预算临界次阶窗口与非深区上界

初稿，待第一批研究者独立推导和复核。这里的结论是共同截断阶及传播上界的衰减。真实末槽还需满足原传播和固定点修正定理的条件。

## 命题

设 $b,C_0>0$、$J\in\mathbb N_{>0}$ 固定，$D(k)\ge1$。设 $\eta_k\ge0$ 是同一合成预算下的误差。非负序列 $\theta,\omega$ 非降，且分别为 $o(\sqrt k)$，满足 $\theta(k)+\omega(Jk)\to\infty$。对全部充分大整数 $k$，假定
$$
\eta_k\le C_0 e^{-b\sqrt k-\theta(k)},\qquad
\log\log(e+D(k))\le (b/\sqrt J)\sqrt k-\omega(k).
$$
令 $x=\log\log L$，$k_-=\lfloor x^2/(4b^2)\rfloor$，并定义
$$
\Delta_x=\theta(k_-)+\omega(Jk_-),\qquad
h_x=\tfrac12\big(\omega(Jk_-)-\theta(k_-)\big),\qquad
K(L)=\left\lceil\left(\frac{x+h_x}{b}\right)^2\right\rceil .
$$
对所有充分大整数 $L$，同一个截断阶 $K=K(L)$ 满足
$$
\eta_K\log L\le C_0e^{-\Delta_x/2},\qquad
\frac{\log(e+D(JK))}{\log L}\le
\exp\big(-\Delta_x/2+O_b(1/x)\big).
$$
两项均趋于零，且 $K(L)\sim x^2/b^2$。

## 证明

随着 $L\to\infty$，$k_-\sim x^2/(4b^2)$。由于 $J$ 固定，$\theta(k_-)$ 与 $\omega(Jk_-)$ 均为 $o(x)$，所以 $h_x=o(x)$。从某个 $L$ 起有 $x+h_x\ge x/2>0$，从而 $K\ge k_-$。令 $c=(x+h_x)/b$，取整误差满足
$$
e_x=b\sqrt K-(x+h_x)
=b\frac{K-c^2}{\sqrt K+c}
\in\left[0,\frac{b^2}{2(x+h_x)}\right].
$$
于是 $0\le e_x\le b^2/x$，且 $K\sim x^2/b^2$。由余量的非降性，
$$
\begin{aligned}
b\sqrt K+\theta(K)-x
&=h_x+e_x+\theta(K) \ge \tfrac12\Delta_x+e_x,\\
x-b\sqrt K+\omega(JK)
&=-h_x-e_x+\omega(JK) \ge \tfrac12\Delta_x-e_x.
\end{aligned}
$$
用第一行代入 $\eta_K\log L$ 的指数上界。第二行用于 $k=JK$ 的小除数假设，其中 $(b/\sqrt J)\sqrt{JK}=b\sqrt K$。因为 $\log L=e^x$，指数化后得到所需的第二个比值。$\Delta_x\to\infty$ 给出两个极限。阈值依赖 $b,J,C_0$、两个余量及原不等式的起始阶。

## 非深区的统一代入

固定 $C_1>0$ 与 $0<c_0<1/2$。设 $s_K=K\log(K+2)$、$V=\min(L,T^{1-c_0})$。在 $L\le T\log T$ 内，用同一个 $K(L)$ 得
$$
(\eta_K+e^{-s_K})\log(2L)+
e^{C_1s_K}\left(L^{-1/2}+D(JK)\frac{V\log(2T)}{T}\right)
\longrightarrow 0
$$
其中 $T,L$ 独立越过共同阈值。

事实上，$s_K\asymp x^2\log x$ 给出 $s_K=o(\log L)$ 与 $s_K-x\to\infty$。这分别控制 $e^{C_1s_K}L^{-1/2}$ 和 $e^{-s_K}\log(2L)$。$\eta_K\log(2L)$ 由第一条窗口界控制。剩余项使用
$$
C_1s_K+\log D(JK)=o(\log L).
$$
取充分大的 $L$，令该和至多为 $(c_0/4)\log L$。当 $T\ge2$ 且 $L\le T\log T$ 时，$\log L\le2\log T$，故
$$
e^{C_1s_K}D(JK)\frac{V\log(2T)}{T}
\le T^{-c_0/2}\log(2T).
$$
右端只依赖 $T$ 并趋于零。其余项只依赖 $L$，共同阈值可取各项阈值的最大值。

## 接续

原始假设和截断式见 [证明任务第 2 节](../../03_PROOF_TASKS.md)。原严格条件稿的两种尺度及依赖见 [M1 严格充分条件](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/M1/strict_type_v01.md)。将结论写成真实 matched-row 末槽联合尾时，应从那些依赖核对原线中心、带符号外段、$L>T\log T$ 的深区以及 $r_T^*-(M_T^Lr^*)_T$ 的物理固定点修正。这里的双重对数假设用于整个非深区，三重对数的路径版仍需另证。
