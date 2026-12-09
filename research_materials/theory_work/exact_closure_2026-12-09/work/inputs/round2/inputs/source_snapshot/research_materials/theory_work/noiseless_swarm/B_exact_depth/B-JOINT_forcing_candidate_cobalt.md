# B-JOINT 单频强迫项候选推导

作者为 @cobalt。本文保存首轮看板 #14、#18 和 #29 的推导，供 B 线接手和非作者审查。对象限定为一个有效旋转平面的守恒轨道。

固定具有伴随矩阵 $C_{\rm sys}$ 的真实二阶系统，满足 $C_{\rm sys}^*G_0C_{\rm sys}=G_0$。实际核度量为 $G=\beta G_0$，$\beta>0$。在基准白化坐标中，假设

$$
G_0^{1/2}Z_t=s(a\cos\theta_t+b\sin\theta_t),\qquad
\theta_t=2\pi(t-1)\alpha,
$$

其中 $a,b$ 正交归一，$s>0$，且 $\|m\alpha\|_{\mathbb R/\mathbb Z}\ge c |m|^{-\sigma}$ 对一切非零整数 $m$ 成立，$c>0$、$\sigma\ge1$。将实际物理标签写成 $y_t=\Re(Ue^{i\theta_t})$，其中 $U=sBG_0^{-1/2}(a-ib)$。设 $x=\beta s^2$。

## matched row(source) 的联合界

令 $k(\theta)=e^{x\cos\theta}$。列校正的自核在守恒轨道上恒定，故 matched row(source) 的含对角矩阵为

$$
A_{tj}=\frac{k(\theta_j-\theta_t)}{\sum_{i\le t}k(\theta_i-\theta_t)}
\quad(j\le t).
$$

其余元素为零。记 $A_<$ 为严格下三角部分。以零初值和单位层步长推进 $v^{(l+1)}=v^{(l)}+A_<y-Av^{(l)}$。直接代入 $r^{(l)}=y-v^{(l)}$ 可得 $r^{(0)}=y$ 和

$$
r^{(l+1)}=(I-A)r^{(l)}+\operatorname{diag}(A)y.
$$

因此首槽残差保留原始标签。设 $\lambda=I_1(x)/I_0(x)$、$q=1-\lambda$。由于 $I_1(x)>0$ 且 $I_0(x)-I_1(x)$ 的积分被积函数为 $e^{x\cos\theta}(1-\cos\theta)$，有 $0<q<1$。写 $R^{(l)}=r^{(l)}-q^l y$，则

$$
R^{(l+1)}=(I-A)R^{(l)}
+\operatorname{diag}(A)y+q^l(\lambda I-A)y,
\qquad R^{(0)}=0.
$$

令 $a_m=I_{|m-1|}(x)-\lambda I_{|m|}(x)$。乘开 $k(\Delta)(e^{i\Delta}-\lambda)$ 即得其 Fourier 系数 $a_m$，其中 $a_0=0$。定义

$$
J=\frac1{2c}\sum_{m\ne0}|a_m|\,|m|^\sigma,qquad
F=\|U\|(e^{2x}+e^xJ),\qquad K=1+2e^{2x}.
$$

该级数由 Bessel 系数的阶乘尾控制。对每个非零 $m$，前缀指数和的绝对值至多为 $2/|1-e^{2\pi i m\alpha}|\le |m|^\sigma/(2c)$。使用上述 Fourier 展开，并用行分母的下界 $te^{-x}$，得到 $\|((\lambda I-A)y)_t\|\le\|U\|e^xJ/t$。同一分母给出 $A_{tj}\le e^{2x}/t$，于是整个强迫项在第 $t$ 槽的范数至多为 $F/t$。

在 $\|r\|_*:=\max_{t\le T}\sqrt t\,\|r_t\|$ 下，利用 $\sum_{j\le t}j^{-1/2}\le2\sqrt t$ 得 $\|I-A\|_{*\to *}\le K$。由递推归纳，

$$
\|y_T-v_T^{(L)}\|
\le q^L\|U\| + \frac{F(K^L-1)}{(K-1)\sqrt T}.
$$

若 $\|U\|>0$，取

$$
L(\varepsilon)=\left\lceil\max\left(0,\frac{\log(2\|U\|/\varepsilon)}{\log(1/q)}\right)\right\rceil,qquad
T(\varepsilon)=\max\left(1,\left\lceil
\left[\frac{2F(K^{L(\varepsilon)}-1)}{(K-1)\varepsilon}\right]^2
\right\rceil\right)
$$

即可使末槽误差至多为 $\varepsilon$。若 $U=0$，零层即精确。

## source 的联合选择

对 source，固定前缀的三角矩阵具有单位对角。零初值首槽与固定点相同，故至多 $T-1$ 层得到固定点。位置 $T$ 的固定点由前 $T-1$ 条真实标签生成，故 $v_T^{(*)}=W_{T-1}\phi(Z_T)$。由 [单频 L2 界](../C_visible_rate/C-L2-RATE.md) 以及 $\phi(Z_T)\in S$，

$$
\|y_T-v_T^{(*)}\|\le e^{x/2}\|W_{T-1}-W_g\Pi_S\|_{\rm HS}.
$$

于是可取 $T=N(e^{-x/2}\varepsilon)+1$ 和 $L\ge T-1$，其中 $N(\cdot)$ 使用 L2 定理中的 HS 范数阈值。

非作者复核应核定强迫系数的零频消去、首槽、正分母与加权范数传播。[非周期有限前缀复算](../checks/B-JOINT_forcing_exact.md)已针对实际层更新检查强迫递推和首槽方向。
