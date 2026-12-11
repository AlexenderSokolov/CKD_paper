# Q1｜第 31 阶的完整 Fock 残差界

作者 @cobalt，v01，待同版非作者审阅。对原物理读出 $y_1(\theta)=\cos(\theta_1+\alpha_1)$ 的真实最小源，
$$
d_{\bar U_1}(R)\le 4.55\times10^{-8}\qquad(R\ge0.741).
$$
此结论使用第 31 阶精确头部匹配和两项完整无穷尾界。系统、物理测度和算子沿用[冻结的实际混合核方法](../cobalt_fock_budget_v01/method_v01.md)。

## 真实头部与预算

设 $s(\theta)=\|w(\theta)\|^2\in[5/2,11/2]$、$\nu=11/2$、$b=e^{-s}$、$B=e^4b$，Haar 概率记为 $m$。分别取 $Y=\cos\theta_1,\sin\theta_1$，方向满足 $u^\mathsf T w=Y$、$\|u\|^2\le32/55$。设
$$
U'=\int B\,\partial_u\Phi(w)\,dm,\qquad
h=H_{31}(1)=T_{31}^{-1}E_{\le31}^*U'_{\le31},\qquad
g=e^{-4}h/b .
$$
[节点日志](terminal_log.txt)的 $n=31,x=1$ 区间给 $\|h\|_2\le1.9944153382617$（余弦）、$\|h\|_2\le1.5606527961168$（正弦）。定点回代和 Taylor 余项已计入这两个真实解的上界。取较大的值 $H=1.9944153382617$。

令 $d(\theta)=\int e^{w(\theta)^\mathsf T w(\varphi)}b(\varphi)\,dm(\varphi)$。同时平移两角 $\pi$ 保持 $b$ 和 $m$，并将 $w(\varphi)$ 变号，故
$$
d(\theta)=\int e^{-s(\varphi)}\cosh\!\big(w(\theta)^\mathsf T w(\varphi)\big)\,dm(\varphi)
\le \max_{5/2\le v\le\nu} e^{-v}\cosh\sqrt{\nu v}
\le e^{-5/2}\cosh(\sqrt{55}/2).
$$
最后一步中，对数导数为 $-1+\sqrt{\nu}\tanh(\sqrt{\nu v})/(2\sqrt v)<0$，因为 $v\ge5/2$。于是实际预算满足
$$
\|g\|_{\mathcal H}^2=e^{-8}\int |h|^2d/b\,dm
\le e^{-5}\cosh(\sqrt{55}/2)\,H^2 .
$$

## 完整 Fock 尾

实际源为 $e^{-4}\Pi_{\mathcal F}U'$，而 $P^*g=e^{-4}Eh$。有限头部差 $(U'-Eh)_{\le31}$ 的轨道评价恒零，因为匹配覆盖其全部可能 Fourier 模式。它在投影到 $\mathcal F$ 时消失。$B$ 在联合平移下为偶，$h$ 为奇。导数层在 $w\mapsto-w$ 下取符号 $(-1)^{k-1}$，合成层带 $h$ 时取 $(-1)^{k+1}$，因此两项的偶数层都为零，完整余项从第 33 层开始。

第 $k$ 个合成层的范数至多为 $H\nu^{k/2}/\sqrt{k!}$。对 $k\ge33$，$e^{-v}v^{(k-1)/2}$ 在 $v\in[5/2,\nu]$ 单调增加，因为 $(k-1)/(2v)>1$。真实源的第 $k$ 层因此满足
$$
\|e^{-4}U'_k\|
\le \int b\,\|\partial_u\Phi_k(w)\|\,dm
\le e^{-\nu}\|u\|\,k\nu^{(k-1)/2}/\sqrt{k!}.
$$
投影收缩性与齐次层正交性给
$$
\|\bar U_Y-P^*g\|
\le e^{-4}H\left(\sum_{\substack{k\ge33\\k\ {\rm odd}}}\frac{\nu^k}{k!}\right)^{1/2}
+e^{-\nu}\sqrt{\frac{32}{55}}\left(\sum_{\substack{k\ge33\\k\ {\rm odd}}}
\frac{k^2\nu^{k-1}}{k!}\right)^{1/2}.
$$
两级数的跨两层比依次为 $\nu^2/((k+1)(k+2))$、$\nu^2(k+2)/(k^2(k+1))$，在 $k\ge33$ 递减并小于 1。用首项和第 33 层比求几何上界，已包含全部后续奇数层。

[有理检查器](verify_fock_corollary.py)以 $371/100>\sqrt{55}/2$ 控制双曲余弦，用指数级数部分和的倒数控制负指数，并将每个平方根向上取整。核得预算上界 $0.7401346413576$，合成尾与源尾上界之和小于 $4.55\times10^{-8}$。两个扇区在原 $\mathcal H$ 和原 Fock 残差范数中都正交，按 $\cos\alpha_1$、$-\sin\alpha_1$ 合成时，用同一预算和误差上界即可。取任意 $R\ge0.741$，该逼近元都可用。$\square$

第 31 阶是固定阶。全大预算正幂率仍需真实源统一节点界或等效的全阶预算估计。
