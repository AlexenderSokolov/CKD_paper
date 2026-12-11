# Q1 真实法向源的齐次表示

作者为本轮主控。v01 待非作者复核。适用对象为原固定立方双频、实际混合度量、真实 $x=1$ 及原物理读出。本稿把径向与混合法向的和写成显式密度的合成层与二次多项式乘子。混合行列式部分在可见投影后可用一个乘子表示，其归一化全阶算子范数至多 $2/\sqrt{55}$。

## 原算子和符号

取两角乘积 Haar 概率 $m$、$f=(\cos,\sin)$、$V=f(\phi)\otimes f(\psi)$、$w=DV$，其中 $D=\operatorname{diag}(\sqrt{\lambda_{uv}})$，$(\lambda_{uv})=\frac12\left(\begin{smallmatrix}11&7\\9&5\end{smallmatrix}\right)$。记 $s=\cos^2\phi$、$t=\cos^2\psi$、$b=e^{-5/2-s-2t}$。各密度以原预算空间 $\mathcal H=L^2(bd\,dm)$ 计量，$d(\phi,\psi)=\int b\,e^{w(\phi,\psi)^{\mathsf T}w}\,dm$。实际伴随为 $P^*g=\int bg\Phi(w)\,dm$。设 $\Pi$ 是环境 Fock 空间到实际可见空间 $\mathcal F=\overline{\operatorname{span}}\{\Phi(w)\}$ 的正交投影，$S_j g$ 是 $P^*g$ 的第 $j$ 个环境齐次分量。以下将环境齐次分量认作多项式，$\xi^\alpha/\sqrt{\alpha!}$ 为正交归一单项式。

固定块 $u,v\in\{0,1\}$，记 $Y=f_u(\phi)f_v(\psi)$、$W=f_u'(\phi)f_v'(\psi)$、$\lambda=\lambda_{uv}$。方向 $D^{-1}e_{uv}$ 在 $w,w_\phi,w_\psi,w_{\phi\psi}$ 的展开来自 $V,V_\phi,V_\psi,V_{\phi\psi}$ 的正交归一性。径向和混合法向之和为
$$
U_{uv}^{\rm rem}=\frac{1}{\lambda}\int b\bigl(Y\,\partial_w\Phi(w)+W\,\partial_{w_{\phi\psi}}\Phi(w)\bigr)\,dm.
$$
两项切向导数的固定预算回接由[切向分解](cobalt_source_tangent_exact_v01/README.md)给出。原第一坐标用该稿式 (4) 的 $\gamma_{uv}$ 组合各块，第二坐标同样保留自己的原物理相位系数。

令 $H(\xi)=(\sqrt{\lambda_{ab}}\xi_{ab})_{a,b=0,1}$，并记
$$
 C=f(\phi)^{\mathsf T}H(\xi)f(\psi),\quad
 K_j=C^j/j!,\quad K_{-2}=K_{-1}=0,\quad
 \Delta=\det H(\xi),
$$
$$
 R_\phi=(Hf(\psi))^{\mathsf T}(Hf(\psi)),\qquad
 R_\psi=(H^{\mathsf T}f(\phi))^{\mathsf T}(H^{\mathsf T}f(\phi)).
$$
这里的平方是多项式平方。$S_jg(\xi)=\int bgK_j\,dm$ 对每个整数 $j\ge0$ 成立。

## 命题

对每个整数 $j\ge1$，环境分量满足
$$
 (U_{uv}^{\rm rem})_j=
 \frac1j S_j h_{uv}
 +\frac1{j\lambda}\int b
 \left(\frac{Y}{2}(R_\phi+R_\psi)+W\Delta\right)K_{j-2}\,dm ,
 \tag{1}
$$
其中显式密度为
$$
 h_{uv}=\frac{Y}{\lambda}
 \left[10-2u-4v-6s-16t+2s^2+8t^2
       +(3-2u-2s)(5-4v-4t)\right].
 \tag{2}
$$
零阶及偶数阶分量为零。式 (1) 可以在环境 Fock 范数中逐层求和，再作实际可见投影。式中第一项的密度为两角各至五次谐波。二次项是固定二次单项式乘两角各至三次谐波的密度合成层，并除以相应阶数。

设 $\mathcal C$ 是全阶乘子，定义为
$$
 (\mathcal C F)_j=-\frac{4}{j\sqrt{55}}\,\xi_{00}\xi_{11}F_{j-2}
 \quad (j\ge2),\qquad
 (\mathcal C F)_0=(\mathcal C F)_1=0 .
 \tag{3}
$$
式 (1) 中行列式项求和后，其实际可见投影恰为 $\Pi\mathcal C(P^*(W/\lambda))$，且 $\|\mathcal C\|\le 2/\sqrt{55}$。记 $F_{>n}$ 为环境齐次投影的高阶部分。对任何整数 $n\ge2$，只保留行列式项的 $j>n$ 再作可见投影，所得范数至多
$$
 \frac{2}{\sqrt{55}}\bigl\|(P^*(W/\lambda))_{>n-2}\bigr\| .
 \tag{4}
$$

## 证明

$f''=-f$ 给 $C_{\phi\phi}=C_{\psi\psi}=-C$。由于 $f,f'$ 构成正交归一基，
$$
 R_\phi=C^2+C_\phi^2,\qquad R_\psi=C^2+C_\psi^2.
$$
列基矩阵 $(f,f')$ 的行列式为 $1$。对两轴分别变换行列基，得 $CC_{\phi\psi}-C_\phi C_\psi=\Delta$。于是对 $j\ge1$，
$$
 \partial_\phi^2K_j=-j^2K_j+R_\phi K_{j-2},\qquad
 \partial_\psi^2K_j=-j^2K_j+R_\psi K_{j-2},\qquad
 \partial_\phi\partial_\psi K_j=jC_{\phi\psi} K_{j-1}-\Delta K_{j-2}.
 \tag{5}
$$
例如 $\partial_\phi^2K_j=C_\phi^2K_{j-2}-CK_{j-1}$，并有 $C^2K_{j-2}=j(j-1)K_j$、$CK_{j-1}=jK_j$。$j=1$ 的三个公式也直接成立。环境源的第 $j$ 层是 $\lambda^{-1}\int b(jY K_j+ W C_{\phi\psi}K_{j-1})\,dm$。代入式 (5)，将二阶导数按周期移至权重，得式 (1)，其中
$$
 \lambda b h_{uv}=-\tfrac12(\partial_\phi^2+\partial_\psi^2)(bY)
                        +\partial_\phi\partial_\psi(bW).
$$
利用 $s'f'_u=2(1-u-s)f_u$、$t'f'_v=2(1-v-t)f_v$，得到
$$
 \begin{aligned}
 \partial_\phi^2(bY)&=bY(-7+4u+12s-4s^2),\\
 \partial_\psi^2(bY)&=bY(-13+8v+32t-16t^2),\\
 \partial_\phi\partial_\psi(bW)&=bY(3-2u-2s)(5-4v-4t).
 \end{aligned}
$$
这就是式 (2)。单角平移 $\pi$ 令 $C,C_{\phi\psi},Y,W$ 全部反号且保留 $b$，所以原源相应的偶阶积分为零。零阶导数为零。

把 $R_\phi=\sum_a(\sum_b\sqrt{\lambda_{ab}}\xi_{ab}f_b(\psi))^2$ 和 $R_\psi=\sum_b(\sum_a\sqrt{\lambda_{ab}}\xi_{ab}f_a(\phi))^2$ 展开，即得式 (1) 的有限项合成表示。对任一二次单项式，乘 $\xi_a\xi_b$ 从第 $j-2$ 层进到第 $j$ 层的系数范数至多 $j$。$a\ne b$ 时，归一基上的倍率为 $\sqrt{(\alpha_a+1)(\alpha_b+1)}\le j/2$。$a=b$ 时，倍率为 $\sqrt{(\alpha_a+1)(\alpha_a+2)}\le j$。各项乘 $1/j$ 后是有界齐次移位。所有密度是有限三角多项式，在原 $\mathcal H$ 中有界。$P^*$ 有界，且 $\|P^*\|\le1$ 来自实际 $PP^*=A\le I$。第一项的 $1/j$ 在环境齐次分解中也有界，因此逐层求和在 Fock 范数中成立，原源分部积分所得分量可在求和后一起投影。

在实际轨道的点 $\xi=w(\phi',\psi')$ 上，$D^{-1}\xi$ 是秩一张量。因此
$$
 \frac{\xi_{00}\xi_{11}}{\sqrt{\lambda_{00}\lambda_{11}}}
 -\frac{\xi_{01}\xi_{10}}{\sqrt{\lambda_{01}\lambda_{10}}}=0.
$$
代入原四个 $\lambda_{uv}$，得到 $\Delta(w)=-4 w_{00}w_{11}/\sqrt{55}$。对每个 $j$，$\Delta$ 与 $-4\xi_{00}\xi_{11}/\sqrt{55}$ 的差乘以 $S_{j-2}(W/\lambda)$ 后仍在实际轨道上消失。再生性质使该多项式与 $\mathcal F$ 正交。两种二次乘子的归一化级数均收敛，投影后相同。异坐标的 $j/2$ 倍率给出式 (3) 的全阶范数和式 (4) 的高阶界。

## 适用范围和后续估计

式 (1)–(4) 给出实际最小源在原切向密度之外的有限密度表示。所有常数依赖固定的四块度量和原预算测度，式 (3) 的 $2/\sqrt{55}$ 只来自四个实际 $\lambda_{uv}$ 与 Fock 归一化。式 (4) 的截断先在环境空间取齐次尾，再作可见投影。

现有估计控制密度合成后施加齐次乘子的 Fock 范数。要给全大预算距离率，仍需对这组特定密度给出级数作用后到 $\operatorname{Ran} P^*$ 的预算逼近。等价地可继续控制实际四块在共同无界尺度上的带符号矩与低阶 Gram 误差。环境乘子界本身没有提供这种逆估计。[实际正幂可行性判据](director_approximate_moment_power_criterion_v01.md)。

## 固定来源

| 输入 | SHA-256 |
|:--|:--|
| [实际四块和白化](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [真实切向项及法向定义](cobalt_source_tangent_exact_v01/README.md) | 1cfb7a4c0d30aaf933e00897c273dc760a5aed07ae85788ab7b4dfa887d67d8c |
| [实际物理伴随](director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
