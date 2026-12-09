# B3.6｜过渡弧的二进分块：真实同槽项消去与定量覆盖

## 结论

保持[原固定立方数双频、实际混合度量和真实标签](B3_fixed_nonconformal_high_frequency_compact.md)，记 $S=P^*P$、$a_*=U^*u$，其中 $P=\mathcal A^{1/2}U$，$u=\mathcal A^{-1/2}y$。定义实际源的谱余量
$$
\eta(s)=\|(I+sS)^{-1}a_*\|
=\left(\int_{(0,1]}(1+s\lambda)^{-2}\,d\mu(\lambda)\right)^{1/2}.
$$
它随 $s\to\infty$ 趋零。取 $L\asymp T$、$W=\mathscr W(T)$、$\rho=\sqrt T/W$，记 $\beta_T=\eta(\rho)+W^{-1}$。对于 [有序读出稿](B3_nonconformal_ordered_readout.md) §4 的过渡弧，任意 $T/W^4\le R_0\le D=L$，都有
$$
\int_{\Gamma_T\cap\{|p|\ge R_0\}}
 |w(p)^{-L}U_T(p)|\,|dp|
\le C\bigl(1+\log_+(T/R_0)\bigr)\beta_T .
\tag{A}
$$
这里 $\Gamma_T$ 是内移后的长弧，$U_T$ 是原真实归一化末槽。特别地，令
$$
m_T=\min\{4\log W,\ \beta_T^{-1/2}\},\qquad R_0=T e^{-m_T}.
\tag{B}
$$
则 $m_T\to\infty$，$R_0=o(T)$，而且 $R_0\ge T/W^4$。从 $R_0$ 往上的绝对积分为 $O(\sqrt{\beta_T})$。这是以实际源谱余量给出的移动截点；若能证明 $\eta(\sqrt T/W)\log W\to0$，(A) 就覆盖整个过渡弧。有限半阶源质量本身没有给出这一速率。

## 1. 同槽项的精确消去

采用第二变量线性的内积，$P$ 取实算子的线性复化，即 $(Pb)(\theta)=d_G(\theta)^{-1}\langle\Phi_\theta,b\rangle$。记
$$
a=(I+pS)^{-1}a_*,\qquad F_p=Pa,\qquad V_p=Sa,\qquad a+pSa=a_* .
$$
这些等式由 $Pa_*=y$ 和 $PS=\mathcal A P$ 得到。令 $R=|p|$，沿用有序读出稿的 $v_t$、$f_t$、$d_t$、$\omega_t$，记 $\Delta v_t=v_{t+1}-v_t$。由投影更新，
$$
\langle v_t,P_t b\rangle
=\frac{Z_t}{p}\langle \Delta v_t,b\rangle
$$
对任意固定 Fock 向量 $b$ 成立：等式两边分别含因子 $1-d_t$ 和 $Z_t d_t/p$，二者相等。

真实行和满足 $Z_t/d_G(\theta_t)=t+e_t$，$|e_t|\le C$。具体地，
$Z_t-t d_G(\theta_t)=\langle\Phi_t,q_t^{[1]}\rangle$；有序读出稿 (1) 中的 $q_t^{[1]}$ 一致有界，因为去均值后的固定 Fock 值条带解析函数 $\xi^2\Phi$ 的 Fourier 系数有指数尾，真实立方数旋转的几何和至多按角色的二次幂增长。再用 $d_G$ 有界离零即得 $e_t$ 的界。因此同槽和恰为
$$
\begin{aligned}
M_p(b)&:=\sum_{t<T}\xi_t(Pb)(\theta_t)\langle v_t,f_t\rangle\\
 &=\frac{(T-1)\langle f_T,b\rangle-\sum_{t<T}\langle v_t,b\rangle}{p}
   +\frac1p\sum_{t<T}e_t\langle\Delta v_t,b\rangle.
\end{aligned}
\tag{1}
$$
这一步保留有序读出稿 (2)、(4) 中的同一槽相位及更新后向量：$\xi_t(Pb)(\theta_t)\langle v_t,f_t\rangle=d_G(\theta_t)^{-1}\langle v_t,P_t b\rangle$，再对 $t\Delta v_t$ 作离散求和。

剩余的行和误差仍可按 (4)–(6) 的实际历史块来估计。令 $E_p(I)=\sum_{t\in I}\omega_t|\langle v_{t+1},f_t\rangle|^2$，则有序读出稿 (3) 的 $|d_t|^2/\omega_t\le C$ 给出
$$
\left|\frac1p\sum_{t\in I}e_t\langle\Delta v_t,b\rangle\right|
\le \frac C R\sqrt{E_p(I)}
  \left(\sum_{t\in I}|\langle f_t,b\rangle|^2\right)^{1/2}.
\tag{2}
$$
若 $b=a$，平方质量就是实际 $F_p(\theta_t)$ 的平方质量乘上权 $(d_G(\theta_t)\xi_t)^2$，该权一致有界且远离零，故原 (5)–(6) 可直接应用。这里的能量换算系数是 $C/R$；原 (4) 中的 $t$ 量级部分已在 (1) 内精确求和。将 (1) 代入原 (2) 的同槽与 Haar 两项，得到
$$
M_p(a)-\sum_{t<T}\langle v_t,V_p\rangle
=\frac{(T-1)\langle f_T,a\rangle-\sum_{t<T}\langle v_t,a_*\rangle}{p}
+\frac1p\sum_{t<T}e_t\langle\Delta v_t,a\rangle .
\tag{3}
$$
其中使用 $a+pV_p=a_*$，Haar 项不再需要独立承担原来 $T/R$ 倍的固定逼近误差。

## 2. 终端伴随均值的定量逼近

对任意 Fock 向量 $b$，置
$$
Q_t(b)=\sum_{s\le t}\big(\xi_s(Pb)(\theta_s) f_s-Sb\big).
$$
有 $\sup_t\|Q_t(b)\|\le C\|b\|$，常数独立于 $b$。事实上，被求和项是 $\xi^2(Pb)\Phi$ 去掉 Haar 均值 $Sb$；实际 Fock 特征在固定小条带内有一致范数界，$d_G^{-1}$ 和 $\xi^2$ 在缩小后的同一条带有界，故这个 Fock 值函数的 Fourier 系数有 $C\|b\|e^{-c|h|_1}$ 尾。用真实旋转的小除数界把几何和逐角色相加即得所需估计。

对 $\sum_{t<T}\langle v_t,Q_t(b)-Q_{t-1}(b)\rangle$ 作分部求和。由 $\sum_{t<T}\|\Delta v_t\|\le C\sqrt T$，其绝对值至多 $C\sqrt T\|b\|$，而该和又等于 $M_p(b)-\sum_{t<T}\langle v_t,Sb\rangle$。用 (1)–(2) 及 $\|v_t\|\le1$，得到
$$
\frac1T\left|\sum_{t<T}\langle v_t,Sb\rangle\right|
\le C(R^{-1}+T^{-1/2})\|b\|.
\tag{4}
$$
选择 $b=\rho(I+\rho S)^{-1}a_*$，则 $\|b\|\le\rho\|a_*\|$ 且 $\|a_*-Sb\|=\eta(\rho)$。由 (4) 和收缩性，
$$
\frac1T\left|\sum_{t<T}\langle v_t,a_*\rangle\right|
\le \eta(\rho)+C\rho(R^{-1}+T^{-1/2}).
\tag{5}
$$
在 $R\ge T/W^4$ 上，$\rho=\sqrt T/W$ 使右端至多 $C\beta_T$。$\eta(s)\to0$ 是因为 $a_*\in\overline{\operatorname{ran}P^*}=(\ker S)^\perp$；极分解把其 $S$ 谱测度等同于原稿的实际 $\mu$。

## 3. 二进壳积分

先核对原 (2) 余下各项。统一取 $R\ge T/W^4$。

- 长弧处于 $\Re p\ge-1/2$。对 $\lambda\in[0,1]$，$|1+p\lambda|^2\ge 1-\lambda+R^2\lambda^2$，因而 $|1+p\lambda|\ge c(1+R\lambda)$（例如分 $\lambda\le 1/2$ 与 $\lambda>1/2$，后者用 $R\ge1$）。故 $\|a\|\le C\eta(\rho)$，$\|V_p\|\le C/R$。
- (3) 的终端点值满足 $|\langle f_T,a\rangle|\le C(1+K)\|F_p\|_{\mathcal H}+CT^{-2}$，$K=\lceil C_0\log T\rceil$。这是原 (5) 的截断加上二维角色盒的 Cauchy–Schwarz：至多 $C(1+K)^2$ 个系数，截断 $d_GF_p$ 的 $L^2(m)$ 范数至多 $C\|F_p\|_{\mathcal H}$。半阶源给 $\|F_p\|_{\mathcal H}\le C/\sqrt R$，所以点值为 $O(W^{-1})$。同式的行和误差由 (2) 取全部槽给 $C\sqrt T\|a\|/R$。
- 原 (2) 的前缀端点用 $\|q^p_{T-1}\|=\|Q_{T-1}(a)\|\le C\eta(\rho)$。行平均项用 $\sup_\theta|a_p(\theta)|\le C\|V_p\|$、$\sup_t\|q_t^{[1]}\|\le C$ 和原 (3)，得 $C\sqrt T/R$。末槽直接项由原 (1) 得 $|\xi_T b_p(\theta_T)|\le C(R^{-1}+\eta(\rho))$。

合并 (3)、(5) 及这三界，再除以 $|Z_T+p|\gtrsim T$；由于 $R\le D\asymp T$，得到 $|U_T(p)|\le C\beta_T/R$。在每个模长壳 $[r_0,2r_0]$ 上，长弧长度最多 $Cr_0$：用 $w=r e^{i\vartheta}$ 参数化时，$|dp/d\vartheta|=R^2/r$，且 $R\asymp((1-r)^2+\vartheta^2)^{-1/2}$ 使壳的角度范围长度至多 $C/r_0$。加上 $|w^{-L}|\le e$，每壳贡献至多 $C\beta_T$。从 $R_0$ 向上累加至 $D$ 即得 (A)，代入 (B) 给出所述扩展。

剩余缺口是如何在 $\eta(\rho)$ 无已证速率时累加最多 $O(\log W)$ 个壳。这里已去掉同槽项的几何损失，并将所需的进一步估计定位到 (3) 的真实伴随均值；(5) 跨壳只给逐壳一致的小量，尚未建立可求和的壳依赖或带符号的壳间抵消。
