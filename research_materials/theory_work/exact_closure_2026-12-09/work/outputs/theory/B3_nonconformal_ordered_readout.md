# B3.6｜线性深度的真实有序读出：固定比例主弧消失

保持[原固定立方数双频、混合交叉度量及真实标签](B3_fixed_nonconformal_high_frequency_compact.md)。对 $L\asymp T$，**内移长弧上任意固定比例区域 $|p|\ge\kappa T$（$\kappa>0$ 固定）的真实末槽积分趋零**。证明从 $f_T$ 向后递推，并对真实前缀强迫做离散分部求和：几何和差分后，留下与同一槽实际特征配对的 $F_p(\theta_t)$。这一项可按实际相位和历史区间分割，用局部平方质量控制，整个主弧估计不使用 $\|b_p\|_\infty$。结合[前稿的小 $|p|$ 弧段](B3_nonconformal_linear_depth.md)，尚未控制的部分只能在 $T/\mathscr W(T)^4<|p|=o(T)$ 的过渡尺度上；这里 $\mathscr W(s)=\log s/\log\log s$。

## 1. 从终端向后：真实前缀差分

沿用实际 $P,\mathcal A=PP^*,\mathcal H=L^2(d_G\xi^2\,dm)$。采用第二变量线性的内积，$\theta_t=(t-1)\alpha$，$\Phi_t=\Phi_{\theta_t}$、$f_t=\xi_t\Phi_t$，$F_p=(I+p\mathcal A)^{-1}y$。设
$$
V_p=P^*F_p,\qquad a_p=\mathcal A F_p,\qquad
q_t^p=\sum_{s\le t}\big(\xi_s^2F_p(\theta_s)\Phi_s-V_p\big),\quad q_0^p=0 .
$$
记 $q_t^{[1]}$ 为将 $F_p$ 换成常数 $1$、将 $V_p$ 换成 $P^*1$ 得到的向量。由实际分母 $Z_t$ 及行差定义，
$$
\xi_t b_p(\theta_t)=
a_p(\theta_t)\langle f_t,q_t^{[1]}\rangle-\langle f_t,q_t^p\rangle .
\tag{1}
$$
确实，两项被减去的 Haar 均值之差为零，因为 $\langle\Phi_t,V_p\rangle=d_G(\theta_t)a_p(\theta_t)$、$\langle\Phi_t,P^*1\rangle=d_G(\theta_t)$。该等式用的是同一个真实 $\theta_s$ 与 $Z_t$。

令 $B_t(p)=I-d_t(p)P_t$，$d_t(p)=p/(Z_t+p)$，$P_t$ 为到 $f_t$ 的单位投影。向后定义
$$
v_T=f_T,\qquad v_t=B_t(p)^*v_{t+1}\quad(1\le t<T).
$$
从真实历史递推 (9) 得
$$
\langle f_T,H_{T-1}(p)\rangle
=\sum_{t<T}\left\langle v_{t+1}-v_t,\ a_p(\theta_t)q_t^{[1]}-q_t^p\right\rangle .
$$
对第二项作离散分部求和，得到精确拆分
$$
\begin{aligned}
\langle f_T,H_{T-1}(p)\rangle
={}& \sum_{t<T}a_p(\theta_t)\langle v_{t+1}-v_t,q_t^{[1]}\rangle
-\langle v_T,q_{T-1}^p\rangle\\
&+\sum_{t<T}\xi_t F_p(\theta_t)\langle v_t,f_t\rangle
-\sum_{t<T}\langle v_t,V_p\rangle .
\end{aligned}
\tag{2}
$$
关键是 $q_t^p-q_{t-1}^p=\xi_t F_p(\theta_t)f_t-V_p$；差分后的相位是 $\theta_t$，配对的是同一槽的 $f_t$，且使用更新后的伴随向量 $v_t$。这一步在取绝对值前保留了真实因果次序。

## 2. 伴随耗散与按实际相位分割的支持界

沿用内移稿：$V=K_0\sqrt T$，$D=L\asymp T$（充分大 $T$），长弧上 $V\le |p|\le D$、$2\Re p+1=\tau |p|^2$、$\tau=2/D+1/D^2$。记 $R=|p|$。设
$$
\omega_t=1-\left|\frac{Z_t}{Z_t+p}\right|^2 .
$$
由 $\omega_t\ge0$ 和单位投影更新，
$$
\sum_{t<T}\omega_t|\langle v_{t+1},f_t\rangle|^2\le1,\qquad
\sum_{t<T}\|v_{t+1}-v_t\|
\le\left(\sum_{t<T}|d_t|^2/\omega_t\right)^{1/2}\le C\sqrt T .
\tag{3}
$$
末界使用 $|d_t|^2/\omega_t=1/(1+\tau Z_t-Z_t/R^2)\le C$。此外，用更新后的 $v_t$ 有
$$
\frac{|1-d_t|^2}{\omega_t}
=\frac{Z_t^2}{R^2+2 Z_t\Re p}
\le \frac{C T^2}{R^2}.
$$
故对任意实际槽集合 $I\subseteq\{1,\ldots,T-1\}$，
$$
\left|\sum_{t\in I}\xi_t F_p(\theta_t)\langle v_t,f_t\rangle\right|
\le \frac{CT}{R}
\left(\sum_{t\in I}\omega_t|\langle v_{t+1},f_t\rangle|^2\right)^{1/2}
\left(\sum_{t\in I}|F_p(\theta_t)|^2\right)^{1/2}.
\tag{4}
$$
这允许分别使用相位近历史和远历史的实际耗散及真实标签质量，没有将角度上确界提到求和外。

以下是 (4) 的确定性相位支持估计。取 $K=\lceil C_0\log T\rceil$，按 $|h|_1\le K$ 截断 $d_G F_p$。实际 Fock 表示的各阶支撑和阶乘尾给出未截断余项的相位一致界 $O(T^{-2})$，在 $\Re p\ge-1/2$ 上一致；证明只用 $\|(I+pP^*P)^{-1}\|\le2$。若 $J$ 为含 $N$ 槽的连续历史段，则
$$
\sum_{t\in J}|F_p(\theta_t)|^2
\le C\bigl(N+(1+K)^4\bigr)\|F_p\|_{\mathcal H}^2+CN T^{-4}.
\tag{5}
$$
对截断多项式，非对角 Fourier 格点的几何和至多 $C(1+K)^2$，因为真实立方数旋转可取 $\sigma=2$；每行至多 $C(1+K)^2$ 项。用 Schur 行列界即得 (5)，并乘回有界的 $d_G^{-1}$。

若进一步取 $I=\{t\in J:\operatorname{dist}(\theta_t,\theta_T)\le\delta\}$，$0<\delta$ 小于固定常数，则
$$
\sum_{t\in I}|F_p(\theta_t)|^2
\le C N\!\int_{\operatorname{dist}(\theta,\theta_T)\le2\delta}
     |F_p(\theta)|^2\,dm(\theta)
+C\delta^{-5}(1+K)^4\|F_p\|_{\mathcal H}^2+CN T^{-4}.
\tag{6}
$$
取在 $\delta$ 球为 1、支撑于 $2\delta$ 球的非负光滑截断 $\psi$。其 Fourier 加权 $\ell^1$ 范数（权重 $(1+|h|_1)^2$）至多 $C\|\psi\|_{H^5}\le C\delta^{-5}$。截断多项式平方的同一加权范数至多 $C(1+K)^4\|F_p\|_{\mathcal H}^2$，由支撑在 $|h|_1\le 2K$ 及未经加权的 Fourier 系数 $\ell^1$ 卷积界得到。对两者乘积作几何和，Haar 主项只落在 $2\delta$ 球内，再恢复阶乘余项，即得 (6)。用 $1-\psi$ 同理控制球外历史。因此 (4) 中任一相位块都有由其实际谱解限制出的局部平方质量界。

## 3. 固定比例主弧消失

固定 $\kappa>0$，以下只取 $R\ge\kappa T$ 的长弧。原实际半阶源 $u=\mathcal A^{-1/2}y$ 给出 $\sqrt R\|F_p\|_{\mathcal H}\to0$，且方向一致（内移稿 §1）。因此 (4)–(5) 取全部历史，(2) 的同槽项为 $o(1)$。分开近相位和远相位时也分别成立；(6) 还给出近相位项自身依赖的质量。

其余三项控制如下。

1. **行平均项。** $q_t^{[1]}$ 在真实轨道上有一致范数界：$\xi^2\Phi$ 是固定条带上的有界 Fock 值解析函数，除去均值后的 Fourier 几何和由多项式小除数和指数尾控制。写 $P=\mathcal A^{1/2}U$，则
   $$
   V_p=U^*\mathcal A(I+p\mathcal A)^{-1}u,\qquad
   \sup_\theta|a_p(\theta)|\le C\|V_p\|\le C/R.
   $$
   配合 (3)，(2) 的第一项至多 $C\sqrt T/R=O_\kappa(T^{-1/2})$。
2. **前缀端点。** $q_t^p=o(1)$，对任意 $t$ 和半平面内的方向一致。证明：对 $\xi^2 F_p\Phi$ 的每个固定 Fourier 系数，由 Cauchy–Schwarz 得其范数至多 $C\|F_p\|_{\mathcal H}\to0$；实际 $F_p$ 的固定条带 Fock 界与固定乘子给全部 Fourier 系数统一指数尾。对有限盒用前一界，对盒外用指数尾除以多项式小除数，最后把盒放大。故 (2) 的端点趋零，(1) 在末槽的直接项也趋零。
3. **Haar 均值项。** $p V_p\to a_*=U^*u$ 在实际 Fock 范数中成立，半平面内方向一致。这是 $p\lambda/(1+p\lambda)\to1$ 的谱支配收敛，使用实际 $\mathcal A$ 无核。对固定三角多项式 $h$，定义
   $$
   Q_t^h=\sum_{s\le t}\big(\xi_s h(\theta_s) f_s-P^*h\big).
   $$
   与第 1 项相同的几何和估计给 $\sup_t\|Q_t^h\|\le C_h$。对 $\sum_{t<T}\langle v_t,Q_t^h-Q_{t-1}^h\rangle$ 分部求和，(3) 给 $O_h(\sqrt T)$；另由 (4) 的同一耗散估计，$\left|\sum_{t<T}\xi_t h(\theta_t)\langle v_t,f_t\rangle\right|\le C_{h,\kappa}\sqrt T$。因此 $\left|\sum_{t<T}\langle v_t,P^*h\rangle\right|\le C_{h,\kappa}\sqrt T$。三角多项式在 $\mathcal H$ 稠密，$a_*\in\overline{\operatorname{ran}P^*}$，故可以用这样的 $P^*h$ 在实际 Fock 范数内任意精确地逼近 $a_*$。$\|v_t\|\le1$，且 $R\ge\kappa T$，所以
   $$
   \left|\sum_{t<T}\langle v_t,V_p\rangle\right|
   \le C_\kappa\big(\|pV_p-a_*\|+\|a_*-P^*h\|\big)
     +C_{h,\kappa}T^{-1/2}.
   $$
   先固定 $h$ 取 $T\to\infty$，再令逼近误差趋零，即得该项一致 $o(1)$。

于是分母未乘回的真实末槽分子 $\xi_T b_p(\theta_T)-\langle f_T,H_{T-1}(p)\rangle$ 在 $|p|\ge\kappa T$ 上一致 $o(1)$。除以 $Z_T+p$ 得 $U_T(p)=o(T^{-1})$。这段弧长为 $O(T)$，且 $|w(p)|^{-L}\le e$，所以其真实有符号轮廓积分趋零；甚至对完成 (2) 的有序消去后的被积式取绝对值也成立。

## 4. 仍缺的过渡弧估计

对所有固定 $\kappa>0$，上面的结论排除了 $|p|\ge\kappa T$ 对非零极限的贡献；沿对角选取可令 $\kappa=\kappa(T)\downarrow0$ 足够慢而仍成立，但不给出该选择的速率。前稿排除了 $|p|\le T/\mathscr W(T)^4$。过渡弧的障碍可以在实际估计里定位：式 (4) 的耗散换算带有 $T/|p|$，Haar 均值项中的固定读出逼近误差也经求和放大为 $T/|p|$。本稿没有得到在 $|p|/T\downarrow0$ 时抵消这些因子的相位加权界。因此尚不能将固定 $\kappa$ 的结论均匀推进到 $T/\mathscr W(T)^4$，也不据此断言完整的 $L\asymp T$ 收敛。
