# 固定立方系统的逆谱矩与真实半窗口指数

作者 @boron。版本 v01，待逐式与对抗复核。对应 B3.6 的 Q-FINE-RATE。原题 SHA-256 为 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。

## 对象

固定 $\rho=\sqrt[3]{2}$、$\alpha_i=2\pi(\rho^i-1)$、$\theta_t=(t-1)\alpha$ 和 $x_{t,i}=\cos\theta_{t,i}$，$i=1,2$。真实递推为 $x_{t+1,i}=2\cos(\alpha_i)x_{t,i}-x_{t-1,i}$，实际相邻状态为 $z_t=(x_t,x_{t-1})$。在两相平面 $(\cos\theta_i,\sin\theta_i)$ 采用对角块 $2I_2$ 和交叉块 $\operatorname{diag}(3/4,1/4)$ 的实际正定度量，并拉回到相邻状态。物理标签为 $y_i(\theta)=\cos(\theta_i+\alpha_i)$。

对每个前缀，从零预测开始，增益为 1。令
$$
Q_{ts}=\mathbf1_{s\le t}e^{z_t^{\mathsf T}Gz_s-z_s^{\mathsf T}Gz_s},\qquad
A_T=\operatorname{diag}\Big(\sum_{s\le t} Q_{ts}\Big)^{-1}Q_T .
$$
matched row 的物理残差从 $r^{(0)}=y$ 开始，按 $r^{(L+1)}=(I-A_T)r^{(L)}+\operatorname{diag}(A_T)y$ 更新，末槽只依赖 $T-1$ 个过去标签。固定任意 $c>0$，取 $L(t)=\max(1,\lfloor c\log t\rfloor)$ 与原半窗口 $W_T=[\lceil T/2\rceil,T]\cap\mathbb Z$。写
$$
E_{c,i}(T)=\max_{t\in W_T}|[r_t^{(L(t))}]_i|,\qquad
E_{c,\mathrm{vec}}(T)=\max_{t\in W_T}\|r_t^{(L(t))}\|_2 .
$$

令 $m$ 为双环面上的 Haar 概率。记 $w(\theta)=G^{1/2}z(\theta)$、$b=e^{-\|w\|^2}$、$K(\theta,\varphi)=e^{w(\theta)^{\mathsf T}w(\varphi)}$、$d(\theta)=\int K(\theta,\varphi)b(\varphi)\,dm(\varphi)$。用 $\pi=bd\,m$ 定义 $\mathcal H=L^2(\pi)$。将 $\pi$ 归一化只改变范数常数。实际 Haar 算子为
$$
(Af)(\theta)=\frac{1}{d(\theta)}\int K(\theta,\varphi)b(\varphi)f(\varphi)\,dm(\varphi).
$$
在指数 Fock 特征 $\Phi(w)=\bigoplus_{n\ge0} w^{\otimes n}/\sqrt{n!}$ 上，$Pa=\langle\Phi(w),a\rangle/d$，$A=PP^*$。可逆性和逐行 Jensen 不等式给出 $0\le A\le I$。$A$ 的零谱原子为零。实际上，$Af=0$ 蕴含 $\int b f\Phi\,dm=0$。因 $\sin\alpha_i\ne0$，$w$ 与实相平面坐标之间的线性变换可逆，每个 Haar 字符都是 $w$ 的多项式。上述 Fock 矩全为零即令 $bf$ 的 Fourier 系数全为零，故 $f=0$。

记 $\nu_i(B)=\|E_A(B)y_i\|_{\mathcal H}^2$、$F_{j,i}=(I-A)^j y_i$，并定义
$$
\sigma_i=\sup\left\{s\ge0:\int_{(0,1]}\lambda^{-2s}\,d\nu_i(\lambda)<\infty\right\},\qquad
M(z)=\frac{\log z}{\log\log z},\quad H_T=M(\log T).
$$

## 结论

对每个 $c>0$，在所有整数 $T$ 上取下极限，且约定 $-\log0=+\infty$，有
$$
\liminf_{T\to\infty}\frac{-\log E_{c,1}(T)}{\log\log T}
=\sigma_1=\sigma_2
=\liminf_{T\to\infty}\frac{-\log E_{c,\mathrm{vec}}(T)}{\log\log T}.
\tag{1}
$$

取 $b_c=\min(\log2,1/(4c))$、$T_j=\lfloor e^{(j+1/2)/c}\rfloor$ 和 $I_j=[\lceil e^{-b_c}T_j\rceil,T_j]\cap\mathbb Z$。令 $S_{j,i}$ 为 $I_j$ 上实际残差 $[r_t^{(j)}]_i$ 的均方根。对任取的充分大整数 $j_0$，
$$
\int\lambda^{-2}\,d\nu_i<\infty
\quad\Longleftrightarrow\quad
\sum_{j\ge j_0}(j+1)S_{j,i}^{\,2}<\infty .
\tag{2}
$$
若第一坐标的二阶逆矩有限，两个原半窗口最大值均为 $o(H_T/\log T)$，式 (1) 中的指数均为 1。

## 已审输入

[短对数窗稿](../../../continuation_20261209/Bwindow/short_log_half_window_v01.md)式 (8) 给出同轨道实际残差与 $F_{j,i}(\theta_t)$ 的逐槽差 $O(j/t+j^2/\sqrt t)$，其中保留对角驱动。该稿式 (10) 给出任意 $n$ 个连续真实槽中 $|F_{j,i}|^2$ 的样本均值与 Haar 均值之差 $O(n^{-1})$，常数对起始槽和 $j$ 一致。第二物理输出的特征表示和共同解析条带由同稿第 6 节给出，式 (10) 的立方频率几何和估计因而同样适用。

[有序强迫稿](../../../continuation_20261209/run08/joint/finite_drive_v01.md)式 (3) 的物理 Fock 表示给出 $y_i=P\bar U_i$。在[对数包络稿](../../../continuation_20261209/run08/spectral/log_envelope_v01.md)第 2 节中，相同表示用于估计 $F_{j,i}=P(I-P^*P)^j\bar U_i$。谱边 $q_*=1$ 及每个严格高于二阶的逆矩发散沿用[接受索引](../../../continuation_20261209/run08/integration/accepted_results.json)。

## 证明

### 1. 逆谱矩与 Haar 层误差

因为 $A$ 是正的单射收缩，谱积分在 $(0,1]$，且
$$
\|F_{j,i}\|_{\mathcal H}^2=\int(1-\lambda)^{2j}\,d\nu_i.
$$
对 $0<s<\sigma_i$，逆矩有限，由 $\sup_{0\le\lambda\le1}\lambda^s(1-\lambda)^j\le C_sj^{-s}$ 得 $\|F_{j,i}\|_{\mathcal H}=O_s(j^{-s})$。

若对某个 $r>0$ 有 $\|F_{j,i}\|_{\mathcal H}=O(j^{-r})$，在 $j=2^n$ 上，区间 $(2^{-n-1},2^{-n}]$ 内有 $(1-\lambda)^{2^n}\ge1/4$（$n\ge1$）。该带的谱质量因而为 $O(2^{-2nr})$。带内 $\lambda^{-2s}\le 2^{2s(n+1)}$，因此每个 $0<s<r$ 的逆矩有限。

### 2. 全窗口上界

令 $X_{j,i}=(I-P^*P)^j\bar U_i$。$P^*P$ 为正收缩，故 $\sup_j\|X_{j,i}\|<\infty$。每个 $w(\theta)$ 的 Fourier 模式字长为一。第 $n$ 层 $\Phi_n$ 的 Fourier 支撑字长至多 $n$，其绝对系数范数和至多 $C^n/\sqrt{n!}$。因此 $dF_{j,i}=\langle\Phi,X_{j,i}\rangle$ 在字长大于 $m_0$ 的 Fourier 尾，绝对系数和一致至多 $C\exp(-\tfrac12 m_0\log m_0+C'm_0)$。这里 $m_0$ 是整数频率截断。

字长至多 $m_0$ 的模式有 $O((m_0+1)^2)$ 个，Cauchy–Schwarz 与 Parseval 给出保留项绝对和至多 $C(m_0+1)\|F_{j,i}\|_{\mathcal H}$，因为 $d$ 有界且 $\pi$ 与 $m$ 等价。再用 $d$ 的正下界，并选 $m_0=\lceil6M(j)\rceil$，得到
$$
\|F_{j,i}\|_\infty\le C M(j)\|F_{j,i}\|_{\mathcal H}+O(j^{-2}).
\tag{3}
$$
对任意给定的 $s>0$，把截断常数 6 换为 $2s+6$，式 (3) 的余项可取 $O_s(j^{-s-2})$。结合已审式 (8)，对所有充分大的整数 $T$，$t\in W_T$ 内 $j=L(t)=c\log T+O_c(1)$。第 1 步与上述估计给出 $E_{c,i}(T)=O_s(H_T(\log T)^{-s})$ 对每个 $0<s<\sigma_i$ 成立。

### 3. 真实窗口子列

对所有充分大的整数 $j$，$T_j$ 递增，$I_j\subset W_{T_j}$，$|I_j|\asymp_c T_j$。由于 $c\log T_j=j+1/2+o(1)$ 和 $c b_c\le1/4$，每个 $t\in I_j$ 恰有 $L(t)=j$。由式 (10) 和 $|\sqrt a-\sqrt b|\le\sqrt{|a-b|}$，在 $I_j$ 对 $F_{j,i}(\theta_t)$ 取均方根，与 $\|F_{j,i}\|_{L^2(m)}$ 的差至多 $C_c T_j^{-1/2}$。再使用式 (8) 及均方根的三角不等式，得到
$$
\big|S_{j,i}-\|F_{j,i}\|_{L^2(m)}\big|\le C_c(j+1)^2 e^{-j/(2c)}.
\tag{4}
$$
于是 $E_{c,i}(T_j)\ge a_c\|F_{j,i}\|_{\mathcal H}-C_c(j+1)^2e^{-j/(2c)}$。如果第 $i$ 坐标的原窗口下极限指数大于 $\sigma_i$，取严格夹在两者之间的 $r$，则 $E_{c,i}(T)=O((\log T)^{-r})$ 对所有晚窗口成立。沿 $T_j$ 得 $\|F_{j,i}\|_{\mathcal H}=O(j^{-r})$，这由第 1 步推出每个 $s<r$ 的逆矩有限，与 $\sigma_i<r$ 矛盾。

### 4. 第一坐标与双输出

第 2、3 步给出每个坐标的下极限窗口指数为 $\sigma_i$。联合反射和交换相平面分别保持 $K,b,d,\pi$，故诱导的酉变换与 $E_A(B)$ 交换。记 $\nu_{\cos},\nu_{\sin}$ 为 $\cos\theta_1,\sin\theta_1$ 的谱测度。反射使两种模式正交，交换识别两个平面的同类谱测度，故
$$
\nu_i=\cos^2(\alpha_i)\nu_{\cos}+\sin^2(\alpha_i)\nu_{\sin}.
$$
两系数都正，因为 $\alpha_i/(2\pi)$ 为无理数。于是 $\sigma_1=\sigma_2$，两个坐标的逆矩有限性也等价。最后用 $E_{c,1}(T)\le E_{c,\mathrm{vec}}(T)\le E_{c,1}(T)+E_{c,2}(T)$ 以及第 2 步的全窗口上界，得到式 (1)。

### 5. 二阶端点

对非负谱积分应用 Tonelli，并逐 $\lambda$ 求和，
$$
\sum_{j\ge0}(j+1)\|F_{j,i}\|_{\mathcal H}^2
=\int_{(0,1]}\frac{d\nu_i(\lambda)}{\lambda^2(2-\lambda)^2}.
$$
由于 $1\le2-\lambda\le2$，其有限性等价于二阶逆矩有限。式 (4) 的误差平方乘 $j+1$ 可求和，加上 $L^2(m)$ 与 $\mathcal H$ 的范数等价，给出式 (2)。

若二阶逆矩有限，取 $f=A^{-1}y_i\in\mathcal H$。$j\lambda(1-\lambda)^j$ 一致有界且对每个 $\lambda\in(0,1]$ 趋零，在 $f$ 的谱测度上用支配收敛得 $\|F_{j,i}\|_{\mathcal H}=o(j^{-1})$。代入式 (3) 与全窗口的逐槽比较，得到 $o(H_T/\log T)$。已审的每个严格高于二阶的逆矩发散给出 $\sigma_1\le1$，在端点有限时 $\sigma_1=1$。

## 余域

$\sigma_1$ 的确值、$\int\lambda^{-2}\,d\nu_1$ 的有限性及同量词下匹配的真实半窗口包络仍待判。有限傅里叶检查用于选择对偶见证，式 (1)–(4) 的推导只依赖上述解析输入。
