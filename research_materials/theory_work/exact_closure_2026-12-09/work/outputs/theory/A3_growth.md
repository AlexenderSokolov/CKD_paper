## A3.4 扩张纯特征线的绝对与相对 L1 成功集合

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。参与作者 Director（`chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`）提出最大链归一化及长跳指数差。作者稿，待独立双审。原问题 SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`。

**定理。** 固定 $\lambda>1$，取 $A_1=1+\lambda$、$A_2=-\lambda$、$Z_1=(\lambda,1)$、$G=(2\log2/5)I_2$，采用真实指数 Fock 特征、物理读出 $W_g=BG^{-1/2}\pi_1$ 和零初值、单位增益、先预测后更新的单轨 source 协议。令 $r_t$ 为原单位残差，$y_t=\lambda^{t+1}$。下面构造由 $\lambda$ 决定的有限组函数 $\mathcal B_t(\lambda)$ 及并列情形中的一个函数 $\mathcal L(\lambda)$。令 $k$ 为使 $\lambda^{k+1}\ge\lambda+1$ 的最小正整数，$\tau=\mathbf1_{\{\lambda^{k+1}=\lambda+1\}}$。结论为
$$
\begin{aligned}
|r_t|/y_t\longrightarrow0
&\iff \mathcal B_t(\lambda)=0\text{ 对全部衔接指标成立},\\
|r_t|\longrightarrow0
&\iff \mathcal B_t(\lambda)=0\text{ 对全部衔接指标成立，且 }
      \big(\tau=0\text{ 或 }\mathcal L(\lambda)=0\big).
\end{aligned}
$$
这些零集由有限递推和具显式余量的收敛级数定义。两个成功集合均非空，在 $(17/10,9/5)$ 内存在共同成功参数。$\lambda\ge199/100$ 时两个误差均趋于无穷。$\lambda>(1+\sqrt5)/2$ 时，两个成功集合也等于最大链主系数 $u_\infty(\lambda)$ 的零集。

### 1. 实际原单位三角系统与指数最大的滞后项

按 [A3.1](A3.md)，相邻拼接的实际轨道为 $Z_t=q_t(\lambda,1)$，$q_t=\lambda^{t-1}$，物理标签 $BZ_t=y_t=\lambda^2q_t$。令 $a=(2\log2/5)(1+\lambda^2)$，写有符号相对残差 $\rho_t=r_t/y_t$。实际归约
$$
r_t=y_t-\sum_{s<t}r_s e^{a(q_tq_s-q_s^2)}
$$
等价于
$$
\rho_t+\sum_{j=1}^{t-1}\lambda^{-j}e^{a q_t^2 F_j}\rho_{t-j}=1,
\qquad
F_j=\lambda^{-j}(1-\lambda^{-j}).
\tag{1}
$$
它从 $\rho_1=1$ 唯一向前确定。差 $F_{j+1}-F_j$ 等于 $(\lambda^{-j}-\lambda^{-j-1})(\lambda^{-j}+\lambda^{-j-1}-1)$。第二因子严格递减并趋于 $-1$，首个非正差在 $j=k$。因此最大项在 $k$，并列时仅 $k,k+1$ 取最大。令 $J=\{k\}$（$\tau=0$）或 $\{k,k+1\}$（$\tau=1$）。令
$$
\delta=\min\left(\{F_k-F_{k+1+\tau}\}
\cup\{F_k-F_{k-1}:k>1\}\right)>0.
$$
左邻项在 $k=1$ 时省去。由两侧单调性，对全部 $j\notin J$ 有 $F_k-F_j\ge\delta$，且 $\delta<F_k$。这包括任意靠近 $1$ 的固定 $\lambda>1$，此时使用由其自身确定的 $k,\delta$。对每个整数 $k\ge1$，函数 $\lambda^{k+1}-\lambda-1$ 在 $(1,\infty)$ 严格递增，从负值变正，故该 $k$ 的并列点唯一。这些点随 $k$ 增大降至 $1$，因为对每个固定 $\lambda>1$，足够大的 $k$ 都满足 $\lambda^{k+1}>\lambda+1$。

### 2. 用有限初值和收缩级数构造尾解

记 $\epsilon_t=e^{-a\delta q_t^2}$、$C=\lambda^{k+1}/(\lambda-1)$。选择任意整数 $m\ge2$，使
$$
C\epsilon_{m+k}\le\frac{1-\tau/\lambda}{2}.
\tag{2}
$$
$\epsilon_t\to0$ 保证可以逐个整数找到 $m$。令 $\gamma=(1+\tau/\lambda)/2<1$。用 (1) 算出 $\rho_1,\ldots,\rho_{m-1}$。给定实有界尾 $z=(z_s)_{s\ge m}$，用 $\widehat z_i=\rho_i$（$i<m$）、$\widehat z_i=z_i$（$i\ge m$）拼成完整序列。对每个 $s\ge m$，定义
$$
\begin{aligned}
w_{s,0}&=\lambda^k e^{-a F_k q_{s+k}^2},\\
w_{s,j}&=\lambda^{k-j}e^{-a(F_k-F_j)q_{s+k}^2}
          &&(1\le j<s+k,\ j\ne k),\\
(\Phi z)_s&=w_{s,0}(1-\widehat z_{s+k})
  -\sum_{\substack{1\le j<s+k\\j\ne k}}w_{s,j}\widehat z_{s+k-j}.
\end{aligned}
\tag{3}
$$
在 (1) 取 $t=s+k$ 并除以第 $k$ 个系数即得该等式。若有并列，$j=k+1$ 的比重恰为 $\lambda^{-1}$，对应 $\widehat z_{s-1}$。其余各比重和 $w_{s,0}$ 的和不超过
$$
\epsilon_{s+k}\left(\lambda^k+\sum_{j\ge1}\lambda^{k-j}\right)
=C\epsilon_{s+k}.
$$
所以 $\Phi$ 将 $\ell^\infty$ 映入自身。它的线性部分 $Tz=\Phi z-\Phi 0$ 在最大范数下至多为 $\gamma$。设 $c=\Phi 0$，定义尾解
$$
z^*=\sum_{h=0}^\infty T^h c .
\tag{4}
$$
级数在最大范数下绝对收敛，且 $z^*=\Phi z^*$。若两个有界尾都满足这个方程，其差的范数至多为自身的 $\gamma$ 倍，故尾解唯一。一个坐标的每个有限级数截断仅需有限个算式，截在 $h=H$ 时误差至多 $\gamma^{H+1}\|c\|_\infty/(1-\gamma)$。可取 $\|c\|_\infty\le\lambda^k\epsilon_{m+k}+\gamma\max_{i<m}|\rho_i|$，因为 $c$ 的各项只含常数和有限前缀。

### 3. 两个成功集合及并列点渐近式

用 (4) 拼出 $\widehat z^*$。衔接指标为 $m\le t\le m+k-1$，定义
$$
\mathcal B_t(\lambda)
=\widehat z_t^*+\sum_{j=1}^{t-1}\lambda^{-j}e^{aF_j q_t^2}\widehat z_{t-j}^*-1.
\tag{5}
$$
若实际 $\rho$ 有界，其尾必为唯一解 (4)，所以这些函数都等于零。反之，若 (5) 全为零，则 $\widehat z^*$ 在 $t<m$ 满足有限前缀方程，在 $t\ge m+k$ 满足 (3) 所对应的方程，并在余下 $k$ 个时刻满足 (5)。由 (1) 的前向唯一性，实际 $\rho=\widehat z^*$，因此有界。这一等价也表明零集不依赖满足 (2) 的具体 $m$。

对拼出的尾，令 $P=\max(1,\max_{i<m}|\rho_i|,\|z^*\|_\infty)$。去掉并列项后定义
$$
\eta_s=w_{s,0}(1-\widehat z^*_{s+k})
-\sum_{\substack{1\le j<s+k\\j\notin J}}w_{s,j}\widehat z^*_{s+k-j}
\quad(s\ge m).
$$
有 $|\eta_s|\le C(1+P)\epsilon_{s+k}$，且 $\widehat z^*_s=-\tau\lambda^{-1}\widehat z^*_{s-1}+\eta_s$。若 $\tau=0$，则 $y_s|\widehat z_s^*|\le y_s C(1+P)\epsilon_{s+k}\to0$。若 $\tau=1$，定义
$$
\mathcal L(\lambda)=(-1)^{m-1}y_{m-1}\rho_{m-1}
   +\sum_{s=m}^\infty (-1)^s y_s\eta_s .
\tag{6}
$$
该级数绝对收敛，因为 $y_{s+1}\epsilon_{s+k+1}/(y_s\epsilon_{s+k})
=\lambda\exp[-a\delta(\lambda^2-1)q_{s+k}^2]\to0$。乘递推以 $(-1)^s y_s$ 后望远镜求和，得
$$
y_s\widehat z^*_s=(-1)^s\mathcal L(\lambda)
     +O\big(y_{s+1}\epsilon_{s+k+1}\big).
\tag{7}
$$
余项由从 $s+1$ 开始的 $y_j\epsilon_{j+k}$ 几何尾控制。两种情况下，有界相对尾都满足 $\widehat z_s^*\to0$。任一种实际误差趋零都会使 $\rho$ 有界，故必须满足 (5)；在并列点，(7) 进一步给出绝对成功恰当于 (6) 为零。由此得到两条等价。若任一衔接式非零，则实际相对残差无界，所以两个指标均失败。

式 (4)–(6) 使用 $\lambda$、原核系数和有限前缀。每条衔接式的包围可用 (4) 的余量乘以其有限行绝对系数和。对 (6)，每项中的 $z^*$ 截断误差至多为 $C\epsilon_{s+k}$ 乘最大范数误差，外层余项另由上面的几何尾控制。由此得到显式零集判据和对非零的有限认证。仅给有限精度参数时，精确等号仍需另外证实。

### 4. 最大链系数与显式参数段

令 $S_t=a(q_t^2-1)/(\lambda+1)$、$u_t=(-1)^{t-1}e^{-S_t}r_t$。归一化后相邻项系数为 $1$，对 $s\le t-2$ 的系数绝对值至多为 $\exp[-a\lambda(\lambda-1)^2 q_{t-2}^2]$。由 [原单位残差核对](../checks/A3_expanding_raw.md) 的增量估计，$u_\infty$ 对每个 $\lambda>1$ 存在，且 $\lambda\ge199/100$ 时 $u_\infty/\lambda^2>161/1025$。当 $u_\infty\ne0$，$|r_t|\sim|u_\infty|e^{S_t}$，故绝对误差及相对误差都发散。归一化取法及衔接判据均不要求 $r_2\ne0$。

若 $k=1$，可把 $m$ 取得更大，使 $\sum_{t\ge m+1} H_t\le1/4$，其中 $H_t=(t-2)e^{-a\lambda(\lambda-1)^2q_{t-2}^2}$。真序列与拼接序列的差自 $t=m+1$ 起满足齐次递推，且在 $t<m$ 恒为零。令 $v_t=(-1)^{t-1}e^{-S_t}(r_t-y_t\widehat z_t^*)$。用齐次版最大链增量估计，$\sup_{t\ge m}|v_t|\le(4/3)|v_m|$，故 $|v_\infty-v_m|\le |v_m|/3$。拼接序列有界于相对尺度，故其最大链归一化趋零。于是 $u_\infty=v_\infty$，且 $u_\infty=0$ 当且仅当 $v_m=0$。后者就是唯一方程 $\mathcal B_m=0$，因为 (1) 中该步的前缀相同。对 $\lambda>(1+\sqrt5)/2$，$k=1,\tau=0$，所以两个成功集合均等于此区间上的 $u_\infty$ 零集。对等号 $\lambda=(1+\sqrt5)/2$，$k=1,\tau=1$，相对成功保留该零集，绝对成功还由 (6) 判定。$k\ge2$ 时，最大链的主系数可以作为非零见证；完整的 L1 判定使用 (5)–(6)。


在 $[17/10,9/5]$ 上有 $\lambda^2>\lambda+1$。有理区间复算给出 $u_\infty(17/10)<0<u_\infty(9/5)$。有限步 $u_t$ 在各个紧子区间上一致趋于 $u_\infty$，故 $u_\infty$ 连续。介值定理给出至少一个 $\lambda_*\in(17/10,9/5)$，使该真实轨道的绝对与相对误差都趋零。端点证书和一致性证明见 [原单位残差核对](../checks/A3_expanding_raw.md)。

冻结版本、最大链尾界及复算见 [原单位残差核对](../checks/A3_expanding_raw.md)。本定理只用原单位三角系统；A4 的可见 HS 缺口与本判据对应不同观测量。
