# J2｜条件线性 MGF 代理、二阶共享几何与冻结四点创新

**日期：2026-12-12。版本：v1.0。状态：完整解析证明与非作者逐式复核均已通过；最终版本哈希及审阅范围见 reviews/J1_J2_independent_review.md。**

本稿只为既定有限时域分析提供噪声代理及其确定上界。保持同一系统的一条自然连续受扰轨迹、原指数核、指定目标和 source 单位在线增益，不改变模型、预测器、训练或冻结 pilot。核心结论是：一般有界条件零均值创新可取精确方向矩阵代理

\[
\Gamma_t=b_t^2D_tD_t^\top,
\]

而冻结的二维四点创新可取

\[
\Gamma_t=\frac{b^2}{2}D_tD_t^\top.
\]

对固定共同系数 \(v\)，任意连续 \(n\) 步的代理和具有不依赖 \(Q\) 的上界

\[
\boxed{\sum_{s=a}^{a+n-1}\Gamma_s
\preceq c_n I_{2d},\qquad
c_n:=v\left[\left\lfloor\frac n2\right\rfloor(1+|\tau|)+(n\bmod2)\right].}
\tag{G.0}
\]

这里的“精确方向矩阵”指保留真实注入子空间的矩阵结构，不声称真实 MGF 等于高斯 MGF。式 (G.0) 是已经证明的累积矩阵包络，不能直接被当作逐步可递推的标量预算。

## 1. 对象、信息与继承关系

固定整数 \(d\ge1\)、有限整数 \(H\ge1\)、\(|\tau|<1\) 以及固定的 \(Q\in O(d)\)。令

\[
G=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\quad
C=\begin{pmatrix}\tau(Q-I_d)&Q\\I_d&0\end{pmatrix},\quad
J=\begin{pmatrix}I_d\\0\end{pmatrix},\quad
z_{t+1}=Cz_t+J\xi_t.
\tag{G.1}
\]

信息仍满足

\[
\mathcal F_t^-\subseteq\mathcal F_t\subseteq\mathcal F_{t+1}^-,\qquad
z_t\in\mathcal F_t^-,\quad \xi_t\in\mathcal F_t.
\]

这里对随机量属于信息集的写法表示可测。初态对 \(\mathcal F_1^-\) 可测，且 \(\|z_1\|_G\le r_0\) 几乎处处，其中 \(r_0\) 为确定有限数。主合同 B-MDS 是

\[
\mathbb E[\xi_t\mid\mathcal F_t^-]=0,\qquad
\|\xi_t\|\le b_t<\infty\quad\text{几乎处处},
\tag{G.2}
\]

其中 \(b_t\) 为确定数。下文在原信息集下证明所有条件结论，不把未来事件或创新真值加入预测前信息。

设 \(R=G^{1/2}\) 为对称正定平方根，并定义

\[
O=RCR^{-1},\qquad
D_t=O^{-t}RJ,\qquad
\Pi_t=D_tD_t^\top,\qquad
w_t=O^{-(t-1)}Rz_t.
\tag{G.3}
\]

\(\Pi_t\) 是本稿的有限维注入子空间投影；它与 source 能量稿中的 Fock 空间投影 \(P_t\) 不同。实际核和自核仍为

\[
K_{ts}=\exp(z_t^\top Gz_s),\qquad
\kappa_t=\exp(h_t),\qquad h_t=\|z_t\|_G^2.
\tag{G.4}
\]

source 仍使用在线增益 \(1\)，因此原能量恒等式

\[
a_t=a_{t-1}-n_t+i_t,\quad
n_t=\frac{\|e_t\|^2}{\kappa_t},\quad
i_t=\frac{\|\xi_t\|^2}{\kappa_t},\quad
a_0=\frac d{1-\tau^2}
\tag{G.5}
\]

保持原义。本稿不从新的 MGF 代理重新定义这些量。

**来源。** 系统、过滤与核来自 [状态与核稿](../01_STATE_KERNEL.md)，source 接口来自 [能量稿](../02_SOURCE_ENERGY.md)，本轮分工与代理记号来自 [执行计划](00_PLAN.md)。冻结分布和常数仅取自 [pilot 配置](../configs/pilot.json) 及 [创新生成器](../scripts/process_fixture.py)。以下实际使用的几何与 MGF 结论均在本稿独立证明，再为 J1 的联合势函数命题提供参数。

## 2. FH-G1｜旋转坐标和等距注入

**命题。** 对 (G.1) 的每个固定系统，\(G\succ0\)、\(C^\top GC=G\)、\(J^\top GJ=I_d\)。因此

\[
O^\top O=I_{2d},\quad D_t^\top D_t=I_d,\quad
\Pi_t^2=\Pi_t=\Pi_t^\top,\quad \operatorname{rank}\Pi_t=d,
\tag{G.6}
\]

并且逐路径有

\[
\boxed{w_{t+1}=w_t+D_t\xi_t,\qquad
h_t=\|w_t\|^2,\qquad \kappa_t=e^{\|w_t\|^2}.}
\tag{G.7}
\]

**证明。** 对 \(z=(u,v)\)，

\[
z^\top Gz=\frac{1+\tau}{2}\|u+v\|^2+
\frac{1-\tau}{2}\|u-v\|^2>0\quad(z\ne0),
\]

故 \(G\succ0\)。记 \(A=\tau(Q-I_d)\)。分块相乘给

\[
C^\top GC=
\begin{pmatrix}
A^\top A+\tau(A^\top+A)+I_d&(A^\top+\tau I_d)Q\\
Q^\top(A+\tau I_d)&Q^\top Q
\end{pmatrix}.
\]

由于 \(A+\tau I_d=\tau Q\)，两个非对角块均为 \(\tau I_d\)，右下块为 \(I_d\)。又

\[
A^\top A=\tau^2(2I_d-Q-Q^\top),\qquad
\tau(A^\top+A)=\tau^2(Q+Q^\top-2I_d),
\]

两项抵消，故左上块为 \(I_d\)。\(J^\top GJ=I_d\) 直接由 \(G\) 的左上块得到。于是

\[
O^\top O=R^{-1}C^\top GCR^{-1}=I_{2d},\qquad
D_t^\top D_t=J^\top R^2J=I_d.
\]

这证明投影、秩与等距性质。最后将 (G.1) 左乘 \(O^{-t}R\)：

\[
O^{-t}Rz_{t+1}
=O^{-t}ORz_t+O^{-t}RJ\xi_t
=w_t+D_t\xi_t.
\]

正交变换保持欧氏范数，得到 (G.7)。证毕。

所有 \(O,D_t,\Pi_t\) 对固定 \(Q\) 都是确定矩阵。它们属于分析坐标；旋转表示没有使自然轨迹的相邻状态或未来输入相互独立。

## 3. FH-G2｜条件线性 MGF 的矩阵传递与主合同代理

先明确本稿采用的代理约定。若确定矩阵 \(\Gamma_t\succeq0\) 满足对每个 \(\theta\in\mathbb R^{2d}\)，

\[
\mathbb E\!\left[e^{\theta^\top D_t\xi_t}\mid\mathcal F_t^-\right]
\le \exp\!\left(\frac12\theta^\top\Gamma_t\theta\right),
\tag{G.8}
\]

则称其为本步的条件线性 MGF 代理。\(1/2\) 是定义中的固定系数。

**命题。** 若创新有确定矩阵代理 \(V_t^{\rm lin}\succeq0\)，即

\[
\mathbb E[e^{\eta^\top\xi_t}\mid\mathcal F_t^-]
\le e^{\eta^\top V_t^{\rm lin}\eta/2}
\quad(\eta\in\mathbb R^d),
\]

则

\[
\boxed{\Gamma_t=D_tV_t^{\rm lin}D_t^\top}
\tag{G.9}
\]

满足 (G.8)。特别地，主合同 (G.2) 本身蕴含

\[
\boxed{V_t^{\rm lin}=b_t^2I_d,\qquad
\Gamma_t=b_t^2\Pi_t\preceq b_t^2I_{2d}.}
\tag{G.10}
\]

这不需要创新独立或额外的次高斯分布假设。

**证明。** 在创新代理中取 \(\eta=D_t^\top\theta\)，即得 (G.9)。为从主合同推出创新代理，固定 \(\eta\)，设 \(X=\eta^\top\xi_t\) 和 \(L=b_t\|\eta\|\)。若 \(L=0\)，则 \(X=0\)，结论直接成立。若 \(L>0\)，有 \(-L\le X\le L\) 及 \(\mathbb E[X\mid\mathcal F_t^-]=0\)。指数函数在区间端点间的弦界为

\[
e^X\le\frac{L+X}{2L}e^L+\frac{L-X}{2L}e^{-L}.
\]

取原信息集下的条件期望，得到

\[
\mathbb E[e^X\mid\mathcal F_t^-]\le\cosh L\le e^{L^2/2}.
\tag{G.11}
\]

最后一步可逐项比较幂级数：\((2k)!\ge2^kk!\)，故

\[
\cosh u=\sum_{k\ge0}\frac{u^{2k}}{(2k)!}
\le\sum_{k\ge0}\frac{(u^2/2)^k}{k!}=e^{u^2/2}.
\]

将 \(L=b_t\|\eta\|\) 代回，再用 (G.9)，得到 (G.10)。所有本步指数矩均因创新有界而有限。证毕。

**主合同的常数边界。** 仅有 (G.2) 时不能统一将创新的标量系数 \(b_t^2\) 改成更小数。取任一单位向量 \(u\)，令 \(\xi_t=\pm b_tu\) 条件等概率，则沿 \(u\) 的方差为 \(b_t^2\)。任何二次 MGF 代理沿该方向在原点的二阶导数都必须至少等于该方差。遍历 \(u\) 可见，(G.10) 的矩阵也在全部允许的条件分布上具有必要的方向大小；更小系数必须来自额外、明确且已证明的分布信息。

## 4. FH-G3｜冻结二维四点创新的最小矩阵代理

冻结 pilot 使用 \(d=2\)、\(\tau=1/2\)、

\[
Q=\begin{pmatrix}3/5&-4/5\\4/5&3/5\end{pmatrix},\qquad
x_0=(0,0),\quad x_1=(1,0).
\]

创新生成器为每个时间槽选择一个坐标和一个正负号；本节对应的概率合同明确为

\[
\Pr\{\xi_t=be_1\mid\mathcal F_t^-\}
=\Pr\{\xi_t=-be_1\mid\mathcal F_t^-\}
=\Pr\{\xi_t=be_2\mid\mathcal F_t^-\}
=\Pr\{\xi_t=-be_2\mid\mathcal F_t^-\}=\frac14
\tag{G.12}
\]

（\(b>0\)；\(b=0\) 时直接为零创新）。固定种子提供已冻结的可复现路径；以下 MGF 是声明的四点生成分布的解析结论，不由有限个种子的经验频数证明，也不把冻结后的确定路径本身重新称为随机抽样。

**命题。** 在 (G.12) 下，

\[
\mathbb E[\xi_t\mid\mathcal F_t^-]=0,\quad
\mathbb E[\xi_t\xi_t^\top\mid\mathcal F_t^-]=\frac{b^2}{2}I_2,\quad
\|\xi_t\|^2=b^2,
\tag{G.13}
\]

且可取

\[
\boxed{V_t^{\rm lin}=\frac{b^2}{2}I_2,\qquad
\Gamma_t=\frac{b^2}{2}\Pi_t.}
\tag{G.14}
\]

这一矩阵代理等于相应条件协方差，是该分布在 Loewner 序下的最小二次 MGF 代理。

**证明。** (G.13) 由四点条件平均直接得到。对 \(\eta=(\eta_1,\eta_2)\)，精确的条件 MGF 为

\[
\begin{aligned}
\mathbb E[e^{\eta^\top\xi_t}\mid\mathcal F_t^-]
&=\frac{\cosh(b\eta_1)+\cosh(b\eta_2)}2\\
&=\cosh\!\left(\frac{b(\eta_1+\eta_2)}2\right)
  \cosh\!\left(\frac{b(\eta_1-\eta_2)}2\right)\\
&\le\exp\!\left(\frac{b^2(\eta_1+\eta_2)^2}{8}
                 +\frac{b^2(\eta_1-\eta_2)^2}{8}\right)\\
&=\exp\!\left(\frac{b^2\|\eta\|^2}{4}\right).
\end{aligned}
\tag{G.15}
\]

第二行来自双曲余弦的加法恒等式，第三行使用已证明的 \(\cosh u\le e^{u^2/2}\)。按 (G.8) 的系数约定，这正是 \(v=b^2/2\)，再用 (G.9) 得 (G.14)。

若某矩阵 \(U\) 是 \(D_t\xi_t\) 的二次 MGF 代理，对任意固定 \(\theta\) 将 (G.8) 中 \(\theta\) 换成 \(\varepsilon\theta\)，在 \(\varepsilon=0\) 比较二阶项。创新有界且中心化，所以必有

\[
\theta^\top U\theta\ge
\mathbb E[(\theta^\top D_t\xi_t)^2\mid\mathcal F_t^-]
=\frac{b^2}{2}\theta^\top\Pi_t\theta.
\]

因此 \(U\succeq(b^2/2)\Pi_t\)，而 (G.14) 已达到该下界。\(b=0\) 时所有结论退化为零代理。证毕。

**不可混淆的两个系数。** \(v=b^2/2\) 控制单方向的线性 MGF；创新的总平方能量仍为 \(b^2\)。因此 source 注入仍是 \(i_t=b^2/\kappa_t\)，真实下一状态风险中的当前创新项仍是 \(b^2\)。本节没有将 (G.5) 的 source 注入系数减半，也没有改变噪声底的定义。

## 5. FH-G4｜相邻注入子空间的精确二步谱

**命题。** 对每个允许的 \(d,\tau,Q\) 及每个时间 \(t\)，

\[
\boxed{D_t^\top D_{t+1}=\tau Q^\top.}
\tag{G.16}
\]

所以其全部 \(d\) 个奇异值均为 \(|\tau|\)。进一步，\(\Pi_t+\Pi_{t+1}\) 的谱为

\[
1+|\tau|\quad(d\text{ 重}),\qquad
1-|\tau|\quad(d\text{ 重}),
\tag{G.17}
\]

因而

\[
\boxed{(1-|\tau|)I_{2d}\preceq\Pi_t+\Pi_{t+1}
\preceq(1+|\tau|)I_{2d},\qquad
\|\Pi_t+\Pi_{t+1}\|_{\rm op}=1+|\tau|.}
\tag{G.18}
\]

**证明。** 由 \(O\) 正交，

\[
D_t^\top D_{t+1}=J^\top R O^{-1}RJ=J^\top GC^{-1}J.
\]

直接求逆得

\[
C^{-1}=
\begin{pmatrix}0&I_d\\Q^\top&\tau(Q^\top-I_d)\end{pmatrix},\qquad
C^{-1}J=\begin{pmatrix}0\\Q^\top\end{pmatrix}.
\]

左乘 \(J^\top G=(I_d,\tau I_d)\)，即得 (G.16)。\(Q^\top\) 正交，所以 \(\tau Q^\top\) 的奇异值全部等于 \(|\tau|\)。

令方阵 \(T_t=[D_t\ D_{t+1}]\in\mathbb R^{2d\times2d}\)。它的 Gram 矩阵为

\[
T_t^\top T_t=
\begin{pmatrix}I_d&\tau Q^\top\\\tau Q&I_d\end{pmatrix}.
\tag{G.19}
\]

用正交矩阵 \(\operatorname{diag}(I_d,Q)\) 作正交相似变换，将其化为

\[
\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix}.
\]

该矩阵在向量 \((u,u)\)、\((u,-u)\) 上分别有特征值 \(1+\tau\)、\(1-\tau\)，各重数 \(d\)。由于 \(|\tau|<1\)，两者均为正，\(T_t\) 可逆。\(T_tT_t^\top\) 与 \(T_t^\top T_t\) 具有相同谱，而

\[
T_tT_t^\top=D_tD_t^\top+D_{t+1}D_{t+1}^\top
=\Pi_t+\Pi_{t+1}.
\]

将两个特征值按大小写成 \(1\pm|\tau|\)，得到 (G.17)–(G.18)。证毕。

这个结论对任意固定 \(Q\in O(d)\) 成立；不使用周期、特殊谱角、独立重启或轨迹经验激励假设。

## 6. FH-G5｜任意连续窗口的代理累积改进

**命题。** 对一个连续窗口 \(s=a,\ldots,a+n-1\)，设 \(\Gamma_s=v\Pi_s\)，其中 \(v\ge0\) 是固定共同系数，\(n\ge0\)。令空和为零，则 (G.0) 成立。若只知道 \(\Gamma_s=v_s\Pi_s\) 且 \(0\le v_s\le v\)，同一上界也成立。

**证明。** 写 \(n=2k+\varepsilon\)，其中 \(k=\lfloor n/2\rfloor\)、\(\varepsilon\in\{0,1\}\)。将窗口依原时间顺序分成 \(k\) 个相邻二步对，以及可能剩余的最后一步。由 (G.18) 与 \(0\preceq\Pi_s\preceq I_{2d}\)，

\[
\begin{aligned}
\sum_{s=a}^{a+n-1}\Gamma_s
&=v\sum_{j=0}^{k-1}(\Pi_{a+2j}+\Pi_{a+2j+1})
  +\varepsilon v\Pi_{a+2k}\\
&\preceq v\{k(1+|\tau|)+\varepsilon\}I_{2d}.
\end{aligned}
\]

这正是 (G.0)。变系数情况先逐项使用 \(v_s\Pi_s\preceq v\Pi_s\)，再用同一证明。证毕。

相比只使用每步 \(\Gamma_s\preceq vI\) 所得的 \(nv\)，改进量恰为

\[
nv-c_n=v\left\lfloor\frac n2\right\rfloor(1-|\tau|).
\tag{G.20}
\]

它在 \(v>0,n\ge2\) 时严格为正。\(n=1,2\) 的最大特征值界是精确值；一般 \(n>2\) 这里只声称上界，不声称不同二步对都具有共同最大特征向量，也不声称 (G.0) 总是等号。

冻结 pilot 中 \(\tau=1/2\)、\(v=b^2/2\)，所以

\[
\boxed{c_n=\frac{b^2}{8}\{3n+(n\bmod2)\}.}
\tag{G.21}
\]

如果只使用主合同而不使用四点分布，则在同一 \(\tau=1/2\) 下应取 \(v=b^2\)，从而 \(c_n=b^2\{3n+(n\bmod2)\}/4\)。两次改善的来源不同：四点分布改善单步 MGF 系数，共享几何改善这些矩阵的累积谱。

## 7. FH-G6｜合法累积方式、终点核矩和递推边界

### 7.1 条件 MGF 可以按原过滤累积

设确定的 \(\Gamma_s\) 满足 (G.8)，对连续窗口定义

\[
X_{a,n}:=\sum_{s=a}^{a+n-1}D_s\xi_s,\qquad
S_{a,n}:=\sum_{s=a}^{a+n-1}\Gamma_s.
\]

则对每个固定 \(\theta\)，

\[
\boxed{\mathbb E[e^{\theta^\top X_{a,n}}\mid\mathcal F_a^-]
\le e^{\theta^\top S_{a,n}\theta/2}
\le e^{c_n\|\theta\|^2/2},}
\tag{G.22}
\]

其中最后一步仅在 FH-G5 的共同系数假设下使用。

**证明。** 在最后一槽 \(u=a+n-1\)，此前所有增量之和对 \(\mathcal F_u^-\) 可测，故

\[
\mathbb E[e^{\theta^\top X_{a,n}}\mid\mathcal F_u^-]
\le e^{\theta^\top\sum_{s=a}^{u-1}D_s\xi_s}
   e^{\theta^\top\Gamma_u\theta/2}.
\]

对 \(\mathcal F_a^-\) 取条件期望，并依次重复到 \(a\)，得到精确矩阵累积界；再用 (G.0) 得最后一步。这里用的是逐槽条件 MGF 与塔式法则，完全没有要求不同创新独立。\(n=0\) 时两端均为 \(1\)。证毕。

### 7.2 一个不依赖学习误差的终点核矩用途

若 \(I_{2d}-2S_{a,n}\succ0\)，则

\[
\boxed{
\mathbb E[e^{h_{a+n}}\mid\mathcal F_a^-]
\le\det(I_{2d}-2S_{a,n})^{-1/2}
\exp\!\left(w_a^\top(I_{2d}-2S_{a,n})^{-1}w_a\right).}
\tag{G.23}
\]

若进一步 \(2c_n<1\)，则有事先可计算且不依赖 \(Q\) 的上界

\[
\boxed{\mathbb E[e^{h_{a+n}}\mid\mathcal F_a^-]
\le(1-2c_n)^{-d}
\exp\!\left(\frac{h_a}{1-2c_n}\right).}
\tag{G.24}
\]

**证明。** 令 \(g\in\mathbb R^{2d}\) 为仅用于积分的标准高斯变量，使用完成平方所得的恒等式

\[
e^{\|x\|^2}
=(2\pi)^{-d}\int_{\mathbb R^{2d}}
e^{-\|g\|^2/2+\sqrt2\,g^\top x}\,dg.
\]

由 (G.7)，\(w_{a+n}=w_a+X_{a,n}\)。对非负被积函数使用条件 Tonelli，再对每个固定积分方向 \(\theta=\sqrt2\,g\) 使用 (G.22)，得

\[
\begin{aligned}
\mathbb E[e^{\|w_a+X_{a,n}\|^2}\mid\mathcal F_a^-]
&\le (2\pi)^{-d}\int
\exp\!\left[-\frac12g^\top(I-2S_{a,n})g+\sqrt2\,g^\top w_a\right]dg.
\end{aligned}
\]

当 \(I-2S_{a,n}\succ0\) 时，正交对角化并逐坐标完成平方，积分正好等于 (G.23) 的右侧。这个积分变量不进入实际信息集，也没有改变创新条件分布。

若 \(S_{a,n}\preceq c_nI\) 且 \(2c_n<1\)，则每个特征值均不超过 \(c_n\)，从而

\[
\det(I-2S_{a,n})^{-1/2}\le(1-2c_n)^{-d},\qquad
(I-2S_{a,n})^{-1}\preceq(1-2c_n)^{-1}I.
\]

这里矩阵维数是 \(2d\)，故行列式上界的指数是 \(-d\)。代入即得 (G.24)。证毕。

式 (G.23)–(G.24) 仅控制终点自核矩。它们不能把相关的 \(\kappa_t\) 与 source 剩余能量拆成两个独立期望；物理学习风险仍需要 J1 另行证明的联合论证。本稿没有据此宣告新的风险定理。

### 7.3 严格过去索引及可代入的位置

对 \(H\) 个查询，过去和未来代理分别是

\[
\Lambda_t:=\sum_{s=1}^{t-1}\Gamma_s,\qquad
\Sigma_t:=\sum_{s=t}^{H-1}\Gamma_s,\qquad 1\le t\le H.
\tag{G.25}
\]

因此，在 FH-G5 的假设下可合法使用

\[
\Lambda_t\preceq c_{t-1}I_{2d},\qquad
\Sigma_t\preceq c_{H-t}I_{2d},\qquad
\Sigma_1\preceq c_{H-1}I_{2d}.
\tag{G.26}
\]

这些是确定矩阵的实际 Loewner 上界。它们可用于检查 \(I-2\Sigma_1\succ0\) 的充分条件，或在精确矩阵表达式已经建立后上界其谱、逆矩阵和行列式。若某个最终表达式并非单调，仍须逐项证明替换方向；不能因为有 Loewner 包络就任意替换非交换矩阵乘积。第 \(H\) 个查询不使用 \(\xi_H\)，所以这些累积和均截止到 \(H-1\)。

**未来与过去分别标量化还需要额外条件。** 取 \(f_t=c_{H-t}\)、\(p_t=c_{t-1}\)。如果后续评估将未来矩阵和过去矩阵分别放大为 \(f_tI\)、\(p_tI\)，则必须对每个实际使用的位置另外检查

\[
\boxed{\delta_t:=1-2f_t-4f_tp_t>0.}
\tag{G.26a}
\]

这个条件的来源可直接说明。令

\[
\Psi(S,w):=\det(I-2S)^{-1/2}
\exp\!\left(w^\top(I-2S)^{-1}w\right).
\]

若 \(0\preceq S\preceq fI\)、\(f<1/2\)，逐点有

\[
\frac{\Psi(S,w)}{e^{\|w\|^2}}
\le(1-2f)^{-d}\exp\!\left(\frac{2f}{1-2f}\|w\|^2\right).
\]

对过去增量再用 (G.22)，并将 (G.23) 的高斯积分证明按指数系数 \(\alpha=2f/(1-2f)\) 缩放，所得标量积分需要 \(1-2\alpha p>0\)，恰等价于 \(\delta=1-2f-4fp>0\)。在该条件下可合法得到

\[
\mathbb E\!\left[\frac{\Psi(\Sigma_t,w_t)}{\kappa_t}
\mathrel{\big|}\mathcal F_1^-\right]
\le \delta_t^{-d}\exp\!\left(\frac{2f_th_1}{\delta_t}\right).
\tag{G.26b}
\]

这只是解析函数的矩估计，不替代它与学习能量结合所需的 J1 证明。

条件 \(2c_{H-1}<1\) 本身不保证每个 \(\delta_t>0\)。明确反例是 \(\tau=0,H=3,t=2,v=0.4\)：此时 \(\Gamma_1+\Gamma_2=0.4I\)，所以 \(I-2\Sigma_1=0.2I\succ0\) 且 \(c_2=0.4<1/2\)，但分别取包络后 \(p_2=f_2=c_1=0.4\)，于是

\[
\delta_2=1-0.8-0.64=-0.44<0.
\]

这里真实的相邻注入子空间正交，而两个独立的各向同性包络丢失了这个关系。因此标量分裂评估应标记为不适用；它不否定精确矩阵条件，也不推翻 (G.23) 或真实有限时域可积性。

### 7.4 成对包络不是逐步标量 schedule

一个必须保留的区别是：\(S_{a,n}\preceq c_nI\) 不蕴含

\[
\Gamma_t\preceq(c_n-c_{n-1})I
\quad\text{在每一步成立}.
\]

事实上，对 \(k\ge1\)，

\[
c_{2k}-c_{2k-1}=v|\tau|,
\]

而 \(\|\Gamma_t\|_{\rm op}=v\)。当 \(v>0\)、\(|\tau|<1\) 时，

\[
\Gamma_t\npreceq v|\tau|I_{2d}.
\tag{G.27}
\]

因此若某一步高斯卷积或超鞅证明要求“本步标量预算增量支配 \(\Gamma_t\)”，用 \(c_n\) 的差分替换一般不满足该前提。尤其 \(\tau=0\) 时该差分可以为零，真实本步代理却仍非零。本稿的合法操作顺序是：保留 \(\Gamma_t=v\Pi_t\) 做条件递推或直接累积，再对实际矩阵和应用成对谱包络。若要另建两步抽样时钟下的论证，必须重新处理各步学习能量与中间查询；本稿不声称已经完成这种论证。

## 8. 评分端推论｜零预测的精确期望干净风险

继续使用同一冻结系统、相同四点创新合同 (G.12) 以及确定初态 \(z_1\)，定义真实状态二阶矩

\[
\Xi_t^{z}:=\mathbb E[z_tz_t^\top],\qquad
B=[\tau(Q-I_d)\ \ Q],\qquad \mu_t=Bz_t.
\]

这里 \(\Xi_t^z\) 是真实二阶矩，既不是线性 MGF 代理 \(\Gamma_t\)，也不是 source 算子的二阶矩。它满足精确递推

\[
\boxed{\Xi_1^z=z_1z_1^\top,\qquad
\Xi_{t+1}^{z}=C\Xi_t^{z}C^\top+\frac{b^2}{2}JJ^\top.}
\tag{G.28}
\]

因此在同一受扰状态上使用零预测 \(f_t\equiv0\) 时，其期望干净风险为

\[
\boxed{Z_H:=\frac1H\sum_{t=1}^H\mathbb E\|\mu_t\|^2
=\frac1H\sum_{t=1}^H\operatorname{tr}(B\Xi_t^zB^\top).}
\tag{G.29}
\]

**证明。** 将 \(z_{t+1}=Cz_t+J\xi_t\) 与其转置相乘。在原 \(\mathcal F_t^-\) 下，\(z_t\) 可测且 \(\mathbb E[\xi_t\mid\mathcal F_t^-]=0\)，所以两个交叉项的期望为零；(G.13) 给出噪声项 \((b^2/2)JJ^\top\)。取全期望得到 (G.28)。所有矩因有限时域幅度界而有限。再用 \(\|Bz_t\|^2=\operatorname{tr}(Bz_tz_t^\top B^\top)\)，取期望并有限求和即得 (G.29)。计算 \(Z_H\) 只需递推到 \(\Xi_H^z\)，没有使用 \(\xi_H\)。证毕。

这个递推只供评分端计算精确期望基线，不需要新轨迹、新模型或训练，也不向预测器提供真实 \(Q\)。若已证明的 source 期望干净风险上界为 \(U_H\)，则 \(U_H<Z_H\) 才能由该上界直接认证 source 的期望干净风险小于零预测基线；\(U_H\ge Z_H\) 只说明该上界未作出这一认证。不能将一个严格理论上界与若干路径的经验均值直接比较后宣称算法期望优越。

**对整个正交系统族统一的零预测下界。** 另取任一确定初态满足精确归一化 \(h_1=\|z_1\|_G^2=1\)，并设 \(H\) 为正偶数。只需条件零均值和有限二阶矩（因此包含本稿主合同及冻结四点分布），就有

\[
\boxed{Z_H\ge\frac1{2(1+|\tau|)}.}
\tag{G.30}
\]

**证明。** 由状态递推、确定初态与 \(\mathbb E\xi_t=0\)，

\[
\mathbb E z_t=C^{t-1}z_1,\qquad
m_t:=\mathbb E\mu_t=BC^{t-1}z_1.
\]

因此 \(m_t\) 是该系统无噪均值轨道的第 \(t\) 个下一状态输出。对 \(1\le j\le H/2\)，两个相邻输出满足

\[
\begin{pmatrix}m_{2j}\\m_{2j-1}\end{pmatrix}=C^{2j}z_1,
\qquad
\left\|\begin{pmatrix}m_{2j}\\m_{2j-1}\end{pmatrix}\right\|_G^2=1.
\]

由 \(\lambda_{\max}(G)=1+|\tau|\)，

\[
\|m_{2j-1}\|^2+\|m_{2j}\|^2\ge\frac1{1+|\tau|}.
\]

再用有限二阶矩下的 \(\mathbb E\|\mu_t\|^2\ge\|\mathbb E\mu_t\|^2\)，对全部 \(H/2\) 对求和并除以 \(H\)，即得 (G.30)。证毕。

该下界不依赖 \(Q\)、创新幅度或噪声独立性。冻结 \(\tau=1/2\) 给出 \(Z_H\ge1/3\)。这里必须有 \(h_1=1\)；仅知道 \(h_1\le r_0^2\le1\) 不足以得到这个正下界，例如零初态加零创新会使 \(Z_H=0\)。若另有对同一固定初态和同一合同成立的族统一 source 上界 \(U_H<1/[2(1+|\tau|)]\)，它才会与 (G.30) 一起给出严格期望优势的充分认证；具体参数代入与最终判定由独立审阅后的结果页给出。

## 9. 信息边界、有限时域条件与解析检查

| 对象或条件 | 允许的用途与边界 |
| --- | --- |
| \(O,D_t,\Pi_t,\Gamma_t\) 及精确矩阵谱 | 依赖固定真实 \(Q\)，只用于数学分析或评分端后处理。它们不作为未知系统预测器的新输入。 |
| \(c_n\) | 只依赖已声明的 \(\tau,v,n\)，可在轨迹发生前统一计算；若只知 \(|\tau|\le\tau_{\max}<1\)，用 \(\tau_{\max}\) 代替 \(|\tau|\) 仍有效。 |
| \(v=b^2\) 与 \(v=b^2/2\) | 前者来自一般主合同；后者仅来自明确的二维四点条件分布。二者均为 MGF 参数，不替代 source 的总噪声能量。 |
| 创新实现值与冻结种子 | 实现值只供既有轨迹生成和评分；既有种子不变，不追加采样或挑选有利路径。理论条件 MGF 的证明不以经验频数为依据。 |
| 原观测、原核与在线更新 | 保持准确观测、\(e^{z^\top Gq}\) 核和 source 在线增益 \(1\)，没有新增 oracle 信息或修改算法。 |

上述概率结论的量词是：对每个固定 \(Q\in O(d)\) 和每个满足相应合同的过程分布成立。由于 \(c_n\) 不依赖 \(Q\)，确定常数对整个系统族统一；这不额外声称存在对所有 \(Q\) 耦合同时成立的共同样本事件。

**有限时域条件的含义。** \(2c_{H-1}<1\) 是确保终点核矩 (G.23)–(G.24) 以及 \(I-2\Sigma_1\succ0\) 可用的充分条件；分别标量化过去和未来的 (G.26b) 仍须额外逐位置检查 \(\delta_t>0\)。固定有限 \(H\) 下，主合同本来就给出

\[
\|w_t\|\le r_0+\sum_{s<t}b_s,\qquad
\kappa_t\le\exp\!\left[\left(r_0+\sum_{s<t}b_s\right)^2\right]<\infty.
\]

所以当该充分条件不满足时，不能据此断言实际核矩或物理风险发散。它是这一分析方法的可用区间，不是被证明的实际发散阈值。

| 解析边界 | 直接代入结果 |
| --- | --- |
| \(H=1\) | 查询没有过去创新；\(\Lambda_1=\Sigma_1=0\)、\(c_0=0\)，(G.23)–(G.24) 退化为 \(\kappa_1=e^{h_1}\)。 |
| 零创新预算 \(v=0\) | 所有代理与 \(c_n\) 为零；状态 \(G\) 能量和实际自核保持初值。 |
| 单步窗口 \(n=1\) | \(S_{a,1}=v\Pi_a\)，最大特征值正好为 \(v=c_1\)。 |
| 两步窗口 \(n=2\) | 最大特征值正好为 \(v(1+|\tau|)=c_2\)，来自完整 Gram 谱，而非三角不等式。 |
| \(\tau=0\) | 每对相邻投影满足 \(\Pi_t+\Pi_{t+1}=I_{2d}\)；\(c_n=v\lceil n/2\rceil\)，且每个连续窗口的谱上界均为精确值。 |
| \(|\tau|\uparrow1\) | 成对上界趋向 \(2v\)，几何改善量趋向零；端点 \(|\tau|=1\) 不在正定共享几何合同内。 |

对 \(\tau=0\) 的最后一个精确性说明可直接验证：偶数窗口的每个二步对之和均为 \(I\)，故总和为 \((n/2)vI\)；奇数窗口再加一个秩 \(d\) 投影，最大特征值为 \(v\lceil n/2\rceil\)。

**交付与复核状态。** 本稿未改动冻结配置、轨迹、source 或实验脚本。已完成作者解析核对及非作者独立复核：矩阵乘序、\(\tau Q^\top\) 的方向、\(2d\) 维行列式指数、主合同与四点分布参数、总能量与方向代理的区别、\(H-1\) 严格过去索引、成对包络的递推边界及零噪声退化。独立复核按最终哈希签署，完整回执见 reviews/J1_J2_independent_review.md。
