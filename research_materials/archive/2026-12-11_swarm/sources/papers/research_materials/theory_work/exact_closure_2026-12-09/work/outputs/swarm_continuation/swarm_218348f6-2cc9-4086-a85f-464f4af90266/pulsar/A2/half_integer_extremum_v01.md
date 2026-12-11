# A2 半整数大指数的显式极值与原族上界改进

作者 @pulsar。版本 01，待非作者审查。固定整数 $n\ge60$、$\sigma=n+1/2$。设
$$
 a=2^{-\sigma},\quad b=3^{-\sigma},\quad
 \kappa_*=(4+3a+b)^{-1},\qquad
 \alpha_*=(\kappa_*,(2+a)\kappa_*).
 \tag{1}
$$
写 $b_\sigma(\alpha)=\inf_{h\ne0}H(h)^\sigma\|h\cdot\alpha\|_{\mathbb T}$，$H(h)=\|h\|_\infty$。则 $\max_{\mathbb T^2}b_\sigma=\kappa_*$，全部最大化频率即 $\alpha_*$ 在坐标置换和分别变号下的环面像。本稿给其全部整数式的显式更强频距
$$
 \|h\cdot\alpha_*\|_{\mathbb T}\ge
 \frac{\kappa_*}{20^3\,6^{4(n+1)}}H(h)^{-3}.
 \tag{2}
$$
因此在冻结 $d\ge4$、$L^2\ge d/g_+$ 且其它原参数合法的几何下，$\kappa=\kappa_*$ 的原族非空，且两个族上确界均满足
$$
 \sup_{\mathfrak F_2(\mathcal P),\,V>0}D_N^2/V^2
 =O_{\mathcal P}(M_N^6/N),\qquad
 \sup_{\mathfrak F_2(\mathcal P)}D_N^2
 =O_{\mathcal P}(M_N^6/N).
 \tag{3}
$$
式 (3) 排除原族在此极值子域的 $M_N^{2\sigma}/N$ 匹配率。它保留冻结元组及全部允许半径。完整的匹配率仍需更强结果。

## 1. 高度至 3 的上界与等号点

因 $b_\sigma$ 在坐标置换和分别取负下不变，取频率坐标 $0\le x\le y\le1/2$。记 $q=b_\sigma(x,y)$。只需检查 $q\ge\kappa_*$。高度 1 的约束给
$$
 q\le\min(x,y-x)=\frac14-\frac{v+|w|}{2},
 \qquad v=\tfrac12-y,\quad w=2x-y.
 \tag{4}
$$
因 $\kappa_*>7/32$，有 $v+|w|<1/16$。于是 $2v,w,w-2v,w+2v$ 的绝对值均小于 $1/2$。对 $h=(0,2),(2,-1),(2,1),(2,-3)$，最近整数距离恰为这些量的绝对值。令 $A=aq$、$B=bq$，共同约束即
$$
 2v\ge A,\quad |w|\ge A,\quad |w-2v|\ge A,\quad |w+2v|\ge B.
 \tag{5}
$$
写 $v=A/2+s$、$|w|=A+t$，其中 $s,t\ge0$。若 $w>0$，由 $|w-2v|=|t-2s|\ge A$ 得 $s+t\ge A/2>B/2$。若 $w<0$，由 $|w+2v|=|2s-t|\ge B$ 得 $s+t\ge B/2$，等号必须有 $s=B/2,t=0$。综上 $v+|w|\ge 3A/2+B/2$。代回 (4) 得
$$
 q\le\tfrac14-\tfrac{3a+b}{4}q,\qquad q\le \kappa_*.
$$
若 $q=\kappa_*$，则 $w=-a\kappa_*$、$v=(a+b)\kappa_*/2$，且 (4) 取等给 $x=\kappa_*$。所以 $y=(2+a)\kappa_*$。至此得到至多一个归约后的等号点。

## 2. 所有高度上的下界

对任意 $h=(h_1,h_2)\ne0$，取 $p$ 为 $h\cdot\alpha_*$ 的最近整数。置
$$
 u=h_1+2h_2-4p,\quad v_0=h_2-3p,\quad
 h\cdot\alpha_*-p=\kappa_*(u+v_0 a-p b).
 \tag{6}
$$
由于 $x+y<1$，有 $|p|\le2H$，所以 $|u|\le11H$、$|v_0|\le7H$。把括号乘以 $J=6^{n+1}$，得到
$$
 J u + 3^{n+1}v_0\sqrt2 -2^{n+1}p\sqrt3.
$$
它非零。由 $1,\sqrt2,\sqrt3$ 的有理独立性，若为零则 $p=v_0=u=0$，从而 $h=0$。四个独立根号取号所给值的乘积是非零整数。事实上先把符号相反的 $\sqrt3$ 项相乘，再将 $\sqrt2$ 取号相反的结果相乘，即为整数。每个未乘 $J$ 的共轭绝对值不超过 $20H$，故
$$
 |u+v_0 a-p b|\ge J^{-4}(20H)^{-3}.
 \tag{7}
$$
这证明 (2)。对 $H\ge2^{12}$，用 $6^4<2^{11}$、$20^3<2^{13}$ 得
$$
 \frac{H^{\sigma-3}}{20^3\,6^{4(n+1)}}
 \ge 2^{12n-30-13-11(n+1)}
 =2^{n-54}>1.
$$
故此域的 (7) 已严格强于目标 $H^{-\sigma}$。

对 $3\le H<2^{12}$，若 $u\ne0$，则 $|u+v_0a-pb|\ge1-9Ha>1/2>H^{-\sigma}$。若 $u=0,v_0\ne0$，则 $|v_0a-pb|\ge a-2Hb>a/2>b\ge H^{-\sigma}$，其中 $b/a=(2/3)^\sigma<2^{-30}$。若 $u=v_0=0$，则 $h=(-2p,3p)$ 且 $H=3|p|$，从而 $|p|b\ge H^{-\sigma}$，等号在 $|p|=1$。

高度 2 的 $u\ne0$ 仍给 $1/2>a$。$u=0$ 时，忽略同时取反只剩 $h=(0,2),(2,1),(2,-1)$。式 (6) 括号的绝对值分别为 $a+b,2a+b,a$。高度 1 只需检查 $x,y,y-x$ 及 $x+y$ 的环面距离，其中 $x=\kappa_*$，$y=(2+a)\kappa_*$，$y-x=(1+a)\kappa_*$，$1-x-y=(1+2a+b)\kappa_*$，全部至少为 $\kappa_*$。因此 $b_\sigma(\alpha_*)=\kappa_*$，所有最优点由第 1 节的等号条件给出。

## 3. 固定原族上的物理推论

$d\ge4$、$L^2\ge d/g_+$ 时，每个有理独立频率都可以由 run08 critical primitive §7 的实值双旋转伴随构造实现。它取 $G=g_+I$ 且 $C_{\rm sys}^{\mathsf T}GC_{\rm sys}=G$。对 $\alpha_*$ 可选原允许半径和相邻初态。故原族在 $\kappa=\kappa_*$ 非空，而当 $\kappa>\kappa_*$ 时为空。$0<\kappa<\kappa_*$ 的 strict-witness 域已有 run07 的全整数匹配。

在 $\kappa=\kappa_*$，每一成员的频率只可能是上述有限个频率。式 (2) 在这些频率上对全部成员一致。保留原冻结族，将这个额外的三次频距估计代入完整谱式 (2) 的上界，常数由原元组和式 (2) 确定。这给 (3)，绝对版还用 $V\le L$。由于 $2\sigma>6$，原峰值尺度 $M_N^{2\sigma}/N$ 在这个极值族每个充分大整数上均严格过大。该情形符合先前内部极值二分中的有限活跃约束平衡。式 (1) 的平衡由向量 $(1,0),(-2,1),(2,-3)$ 以正系数组成，且三个高度的加权常数不具有整数指数时的有理性。

## 4. 准确峰值指数及固定半径低谷

式 (3) 使用显式三次频距下界。用 Schmidt 子空间定理可进一步得到任意 $\epsilon>0$ 的 $O_{\mathcal P,\epsilon}(M_N^{4+\epsilon}/N)$，以及准确的峰值对数指数 4。

具体地，$\alpha_*$ 的两个坐标是实代数数。式 (6) 及 $1,\sqrt2,\sqrt3$ 有理独立蕴含 $1,\alpha_{*,1},\alpha_{*,2}$ 有理独立。在变量 $(p,h_1,h_2)$ 上对三个线性式 $L_0=h\cdot\alpha_*-p,L_1=h_1,L_2=h_2$ 施用实代数形式的 Schmidt 子空间定理，三个式线性独立。若 $|L_0|<H(h)^{-2-\eta}$ 且 $p$ 为最近整数，三式乘积为 $O(\|(p,h)\|_\infty^{-\eta})$。取定理指数 $\eta/2$ 并并入有限小高度点，解落于有限个真有理子空间。若某子空间为二维，取其整数格基，限制后的 $L_0$ 在任何非零有理点不消失，因此可配一个独立坐标线性式再次应用定理。两式乘积在格坐标中为 $O(\|\cdot\|_\infty^{-1-\eta})$，所以只余有限条有理直线。每条直线上 $|L_0|$ 在非零整数倍数上按倍数增长，只有有限个例外。故对每个 $\eta>0$，
$$
 \|h\cdot\alpha_*\|_{\mathbb T}\ge c_{\mathcal P,\eta} H(h)^{-2-\eta}.
 \tag{8}
$$
所用定理版本见 Adiceam 与 Shirandami, [Probabilistic Effectivity in the Subspace Theorem, Theorem 1.1](https://www.alphaxiv.org/abs/2411.01247v2)。坐标对称保持 (8)。用完整谱式 (2) 与 $\eta=\epsilon/2$ 得到共同上界 $O_{\mathcal P,\epsilon}(M_N^{4+\epsilon}/N)$。完整谱 §6 的二维 Dirichlet 峰值下界在一条固定合法实现上给无穷子列 $ND_N^2/V^2\ge c_{\mathcal P}M_N^4$。令
$$
 Y_{\mathcal P}(N)=N\sup_{\mathfrak F_2(\mathcal P),\,V>0}D_N^2/V^2 .
$$
于是 $\limsup_{N\to\infty}\log Y_{\mathcal P}(N)/\log M_N=4$，绝对版同理。

若还固定 $r_-=r_+$，则
$$
 \liminf_{N\to\infty}\frac{\log Y_{\mathcal P}(N)}{\log M_N}\le 2.
 \tag{9}
$$
这是对族上确界的低谷。理由如下。坐标变号和置换保持此处两个相同固定半径的质量 $p_k$。对每个最优频率，将 $k$ 和物理支撑 $E$ 作相同的重新编号后，$\zeta_k,p_k,z_k,\delta_k$ 与 $\alpha_*$ 的谱一致。真实物理分子满足
$$
 \|B_{\rm phys}(z_k)\|^2/V^2
 \le 5\sum_{a\in E}|1-z_k\bar\zeta_a|^{-2},
$$
右边对全部成员相同。取 $Q$ 大、$L_Q=Q\log Q$、$\mathcal B_Q=[e^{L_Q},e^{2L_Q}]\cap\mathbb N$。由完整谱式 (8)，在该块中所有主谱点属于同一集合 $p_k<e^{-4L_Q/5},\ H(k)\le16Q$。用 (8) 和 $O(p_k)$ 零点位移，在此集合按到每个物理角的距离排序，第 $j$ 个逆距离平方至多 $C_{\mathcal P,\eta}Q^{4+2\eta}/j^2$。这里到物理角和主谱角之间的共同分离使用了 $H(k-l)\le32Q$ 及 $H(k-a)\le16Q+1$。

沿用固定轨道低谷稿 §2 的径向窗口。取 $m=\lfloor L_Q/128\rfloor$，对每个 $a$ 及秩 $j\le m$ 暂排除满足 $(j/m)^2\le N\delta_k\le 2+4\log(m/j)$ 的整数标签数。各窗口调和权至多 $1+\log 2+4\log(m/j)$，并集权重至多 $30m$，余集 $\mathcal G_Q$ 保留至少一半调和权。对该余集，秩 $j\le m$ 的原子径向权 $\sum_N\delta_k(1+\delta_k)^{-N}$ 至多 $2(j/m)^2$，分别用小窗的逐项上界 $\delta_k$ 与大窗的几何级数尾。秩 $j>m$ 的全和至多 1。用逆距平方排序界和 $\sum_{j>m}j^{-2}\le 1/m$，由完整谱上界对余集求和得到
$$
 \sum_{N\in\mathcal G_Q}\frac{Y_{\mathcal P}(N)}{N}
 \le C_{\mathcal P,\eta}\frac{Q^{4+2\eta}}{m}+O(e^{-L_Q}).
$$
所有成员共用上述支配和和标签数余集，因此可先取族上确界再求和。由余集调和权 $\gtrsim L_Q$，该块有整数满足 $Y_{\mathcal P}(N)\le C_{\mathcal P,\eta}Q^{2+2\eta}/(\log Q)^2$。取无界子列，再令 $\eta\downarrow0$，即得 (9)。结合峰值指数 4，固定半径的极值族不存在对所有大整数匹配的单一 $M_N^\beta/N$。绝对版同样使用 $V$ 的共同双侧界。

## 5. 仍待匹配

同一极值族的实际全整数上下包络仍未匹配。固定半径时，准确低谷指数或更细的尺度表达仍待证明。可变半径时，上述共同窗口的 $p_k$ 依半径变化，式 (9) 的证明不适用。其它 $\sigma$、内域严格受限的低维几何，以及 $\sigma=2$ 的较大常数仍由 A-FAMILY 原卡约束。
