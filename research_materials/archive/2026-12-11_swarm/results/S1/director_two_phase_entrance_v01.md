# S1 真实半幂入口的两相下界

## 对象与入口

取固定的真实守恒、紧致有限频 AR(2) 系统 \(x_{t+1}=A_1x_t+A_2x_{t-1}\)，用真实相邻状态 \(z=(x_t,x_{t-1})\)、物理读出 \(y=[A_1\ A_2]z\) 和实际固定 \(G\succ0\)。设其紧致轨道闭包 \(X=\mathbb T^r\times\mathbb Z/p\)，步进 \(\omega\) 生成稠密轨道。固定一个原初相 \(v\in X\) 与一个实单位方向 \(e\)，假设 \(e\cdot y\) 在 \(X\) 上非恒零。令
\[
w(a)=G^{1/2}z(a),\qquad u(a)=\|w(a)\|^2,\qquad
k(d,a)=e^{-\|w(d)-w(a)\|^2/2}\in[a_0,1],\quad
h(a)=e^{-u(a)/2}e\cdot y(a).
\]
这里 \(a_0=\min_{d,a\in X} k(d,a)>0\)。辅助参数 \(x>0\) 沿正实轴趋零。记
\[
 (U_a(x)f)(d)=f(d)+xk(d,a)f(a),\qquad
 R_f(v,x)=\lim_{N\to\infty}
 \frac{(U_{v+(N-1)\omega}(x)\cdots U_v(x)f)(d)}
 {(U_{v+(N-1)\omega}(x)\cdots U_v(x)1)(d)} .
\]
采用冻结入口定理的极限及其对最终查询 \(d\) 的一致性。以下 \(0<x<x_0\) 处于该入口定理的正轴适用范围。

## 命题

令 \(k_0\ge0\) 为首个满足 \(h(v+k_0\omega)\ne0\) 的整数，并记 \(v_*=v+k_0\omega\)。对每个 \(0<x<x_0\) 都有
\[
\max\{|R_h(v_*,x)|,|R_h(v_*+\omega,x)|\}
\ge \frac{a_0|h(v_*)|}{2+x}\,x,
\tag{1}
\]
以及
\[
\max\{|R_h(v,x)|,|R_h(v_*+\omega,x)|\}
\ge \frac{a_0|h(v_*)|}{(2+x)(1+x)^{k_0}}\,x .
\tag{2}
\]
对任意正序列 \(x_j\to0\)，存在固定的 \(v'\in\{v,v+(k_0+1)\omega\}\) 和一个无穷子列，使 \(|R_h(v',x_j)|\ge c_*x_j\) 沿该子列成立。可取 \(c_*=a_0|h(v_*)|/(3\cdot2^{k_0})\)。特别地，所选相位和原固定方向满足
\[
 \limsup_{x\downarrow0}x\log|R_h(v',x)|=0,\qquad\log0=-\infty.
\tag{3}
\]

对这个 \(v'\)，每个固定 \(c>0\) 的半幂深度 \(L_T=\max(1,\lfloor c\sqrt T\rfloor)\) 都满足
\[
\limsup_{T\to\infty}
 \frac{\log\|r_T^{(L_T)}(v')\|}
 {L_T\log(T/L_T)}=1.
\tag{4}
\]
这里每个前缀均以零预测开始，使用单位增益的 source 和严格过去标签。残差为
\[
r^{(L)}_t(v')=\sum_{\ell=0}^L(-1)^\ell (H^\ell y)_t,\quad
(Hf)_t=\sum_{s<t}
  e^{w(v'_t)^{\mathsf T}w(v'_s)-u(v'_s)} f_s,\qquad
v'_t=v'+(t-1)\omega .
\]

## 证明

连续性与正向轨道稠密保证 \(k_0\) 有限。固定 \(x>0\) 时，有限乘积按正核更新，除以同一乘积对 \(1\) 的取值后得到正且保常数的线性泛函。极限继承这些性质，因此 \(|R_h(a,x)|\le\|h\|_\infty\) 对所有 \(a\in X\) 成立。

将第一步 \(U_a(x)\) 从乘积中取出，把其余步骤视作从 \(a+\omega\) 开始。对分子、分母分别应用从 \(a+\omega\) 开始的有限归一化泛函，传到极限可得
\[
\begin{aligned}
R_h(a,x)&=
  \frac{R_h(a+\omega,x)+xD_x(a)h(a)}{1+xD_x(a)},\\
D_x(a)&=R_{k(\cdot,a)}(a+\omega,x)\in[a_0,1].
\end{aligned}
\tag{5}
\]
分母来自 \(U_a(x)1=1+xk(\cdot,a)\)，始终为正。在 \(a=v_*\)，式 (5) 给出
\[
\begin{aligned}
a_0x|h(v_*)|
 &\le xD_x(v_*)|h(v_*)|\\
 &\le(1+xD_x(v_*))|R_h(v_*,x)|+|R_h(v_*+\omega,x)|\\
 &\le (2+x)\max\{|R_h(v_*,x)|,|R_h(v_*+\omega,x)|\}.
\end{aligned}
\]
这就得到式 (1)。对于 \(0\le j<k_0\) 的零标记，式 (5) 给
\(R_h(v+(j+1)\omega,x)=(1+xD_x(v+j\omega))R_h(v+j\omega,x)\)。迭代得
\[
R_h(v_*,x)=\left[\prod_{j=0}^{k_0-1}(1+xD_x(v+j\omega))\right]R_h(v,x).
\]
空积取 \(1\)。乘积位于 \([1,(1+x)^{k_0}]\) 且趋于 \(1\)。把它代入式 (1) 即得式 (2)。

序列 \(x_j\) 最终小于 \(\min(1,x_0)\)。在式 (2) 的两个固定相位中，每项至少有一个达到 \(c_*x_j\)，故其中一个相位在无穷子列上达到此界。沿该子列，\(x_j\log(c_*x_j)\to0\) 给出式 (3) 的下界。入口有界给出上界，式 (3) 成立。相位的选取发生在引入 \(c\) 之前。

最后，对选定的同一 \(v'\) 应用冻结的 last-crossing 结果。其一般 \(0<\beta<1\) 的平坦性推论在 \(\beta=1/2\) 给出：若式 (4) 左边小于 \(1\)，则存在 \(C,a>0\)，使每个固定物理投影的入口在充分小正轴上满足 \(|R_h(v',x)|\le Ce^{-a/x}\)（常数可依投影和固定的 \(c\)）。式 (3) 对所选投影排除此估计。该结果的有限路径绝对上界给式 (4) 左边至多 \(1\)。于是式 (4) 对每个固定的 \(c>0\) 成立。

## 范围与第一缺口

式 (1)–(3) 对固定的非零物理投影成立，常数依赖实际核的最小值、首个非零标记及其位置。式 (4) 是所选相位的范数上极限结论，适用于零 Perron 均值类。指定原相位 \(v\) 上的同一结论还需控制式 (5) 右侧 \(R_h(v+\omega,x)+xD_x(v)h(v)\) 的带符号抵消，或在零前缀后对 \(v_*\) 的对应分子得到下界。

| 冻结输入 | SHA-256 | 使用内容 |
|---|---|---|
| [S1 背景与原稿](../../sources/background/04_S1_HALF_POWER.txt) | 48b2abd1f4cceea145c39ad2f0a7445ff3566c11012ec698e1f93826b3a112f | §§1–2，S1-04 §2 的入口，S1-02 §§1、5 的 last-crossing |
| [证明任务](../../03_PROOF_TASKS.md) §3 | 26956b186742f855976345340ed7a3a3cf8633f1e518d244437f9a8f33d06fd5 | 首个非零标记、零前缀、相位量词 |
| [S1 独立研究评议](../../sources/review/s1_d1_review.md) | 4a57026772892b09565dbcb2ff34833a0e2e629c67f60eef624d3f1288e4e1ae | S01–S03 的适用域校正 |
