# 固定单频和两频的纯 \(1/N\) 端点反例

作者 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。对应冻结 A2.3-pointwise fa1073d2ca156be9e07e292b894ed8f7beadd2b3958d2000bfb0c5ff63e04282、A2.3-uniform 563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68 和 A-L2.3 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。使用 [固定单频和固定 A1 两频的真实物理谱](A_LOCAL_HARDY_PHYSICAL_LOWER.md)（SHA-256 6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1）。本文证明端点下界子命题，待非作者独立双审。

**命题。** 分别固定上述实际 \(G=I_4\) 的单频 \(\alpha_1=\sqrt2-1\) 圆和冻结 A1 的实际度量两频轨道 \((\sqrt2-1,2-\sqrt3)\)。保持各自真实实值 AR(2)、初态、相邻拼接、实际读出 \(B\)、指数 Fock 核与原单轨零初值、单位增益 source。对每个系统存在 \(c>0\) 及无界严格递增整数列 \(N_k\)，其中 \(N\) 计实际标签更新，满足
\[
D_{N_k}^2\ge
\frac{c}{N_k}
\left(\frac{\log N_k}{\log\log N_k}\right)^2 .
\tag{1}
\]
因此两个固定系统各自的可见平方 HS 均没有全整数 \(O(1/N)\) 上界。同一固定实例也否定其所在固定算术类的族一致 \(O(1/N)\) 上界。这里单频类可取共同 \((\kappa,\sigma)=(1/4,1)\)、固定状态平方半径 2 及原物理目标能量规则，两频类为同题上界 \(\mathcal P\)、共同 \((7^{-3},3)\)。不随 \(N\) 改角、读出或度量。证明排除了纯幂端点，精确对数阶仍需匹配。

## 1. 接近物理目标原子的固定谱序列

从所列真实谱取标量 \(F=B_{\rm phys}/A\)，\(A(z)=\sum_k p_k/(1-z\bar\zeta_k)\)，\(\zeta_k=e^{2\pi i k\cdot\alpha}\)。单频取两实输出的复合，\(B_{\rm phys}=e^{-1}\zeta_{e_1}^2/(1-z\zeta_{e_1})\)。两频取第一物理输出，\(B_{\rm phys}=e^{-1}(2\cos(2\pi\alpha_1)-z)/[(1-z\zeta_{e_1})(1-z\bar\zeta_{e_1})]\)。前置稿的实际 Hardy 系数公式给 \(\|F\|_{H^2}\le V\) 和 \(D_N^2\ge\|\mathcal T_N F\|_{H^2}^2\)。\(B_{\rm phys}\) 在物理角色 \(e=-e_1\) 的点 \(\zeta_e=\bar\zeta_{e_1}\) 有非零简单极点；两频分子的值 \(2\cos(2\pi\alpha_1)-\zeta_e=\zeta_{e_1}\ne0\)，另一分母在该点非零。其他边界极点离这个点一个固定正距离。

取正整数 \(q\) 来自 \((1+\sqrt2)^n=m_n+q_n\sqrt2\) 的 \(q_n\)。此时 \(|m_n-\sqrt2 q_n|=1/(m_n+\sqrt2 q_n)\asymp q_n^{-1}\)，且为到整数的距离（\(q_n\) 大时）。所以 \(\|q\alpha_1\|\asymp q^{-1}\)。令 \(\ell=e+qe_1\)、\(\xi=\zeta_\ell\)、\(d=|1-\xi\bar\zeta_e|\asymp q^{-1}\)，\(p=p_\ell>0\)。随 \(q\to\infty\) 的尾原子不是物理极点。令
\[
H=\sum_{\substack{\|k\|_\infty\le2q\\ k\ne\ell}}
   \frac{p_k}{1-\xi\bar\zeta_k},\qquad B_*=B_{\rm phys}(\xi).
\]
把物理角色 \(e\) 单独取出可得
\[
H=\frac{p_e}{1-\xi\bar\zeta_e}+O(1),
\qquad |H|\asymp d^{-1},\quad |B_*|\asymp d^{-1},
\qquad 1/4\le \operatorname{Re}H\le1/2 .
\tag{2}
\]
中间结论中的 \(B_*\) 由上述实际简单极点得到，实部由保留质量的一半得到。证明有界背景时取 \(J=\lfloor\log q\rfloor\)。对 \(\|k\|_\infty\le J,k\ne e\)，固定小除数给 \(\|(e-k)\cdot\alpha\|\ge c(J+1)^{-\sigma}\gg q^{-1}\)。圆距离三角不等式给 \(\|(\ell-k)\cdot\alpha\|\ge \|(e-k)\cdot\alpha\|/2\)。这部分由 \(\sum_k p_k(1+\|k\|_\infty)^\sigma<\infty\) 一致控制。对 \(J<\|k\|_\infty\le2q,\ k\ne\ell\)，下界为 \(c(3q)^{-\sigma}\)，乘被丢掉的小盒外阶乘尾 \(O(\exp[-c'J\log J])\) 仍趋零。这证成 (2)，包括极点部分严格主导。用每坐标 \(I_n(x)\) 的两侧阶乘界也得到
\[
p\asymp s^{q-1}/(q-1)!,\quad
\tau_{2q}/p\le C s^{q+2}(q-1)!/(2q+1)! ,
\quad \tau_{2q}=\sum_{\|k\|_\infty>2q}p_k ,
\tag{3}
\]
其中 \(s=1\)（单频）或 \(s=1/2\)（两频）。由此 \((\tau_{2q}/p)q^b\to0\) 对每个固定正 \(b\)。

## 2. 用由实际背景给出的径向尺度

令 \(h=p/H\)。因 (2) 有 \(\operatorname{Re}h\asymp p d^2\)、\(|h|\lesssim p d\)。置
\[
\Delta=|1+h|-1,\qquad v=(1+h)/|1+h|,\qquad r=1-\Delta .
\]
从 \(\Delta=(2\operatorname{Re}h+|h|^2)/(|1+h|+1)\) 得 \(\Delta\asymp p d^2>0\)。充分大 \(q\) 时 \(r\in[1/2,1)\)。取 \(w=e^{it}\)，用完整真实函数 \(G(w)=F(r\xi v w)\) 与模型
\[
R(w)=\frac{B_*}{H+p/(1-r v w)}
   =\frac{B_*}{H}-\frac{B_*p}{H^2(1+h)}\frac{1}{1-\lambda w},
\qquad \lambda=\frac{r}{1+\Delta}\in(0,1).
\tag{4}
\]
\(\xi v\) 是模型外部极点的方向。\(\Delta\) 的尺度小于原子质量 \(p\)，来自实际背景虚部占优。

在 \(|t|\le\sqrt\Delta\) 有 \(|r\xi v w-\xi|=O(\sqrt\Delta)\)，用到 \(|1-v|\le C|h|\lesssim p d\)。对保留的背景角色，圆上分母大小至少 \(c q^{-\sigma}\)，在该小弧上变化相对量趋零。逐项相减给背景变化 \(O(\sqrt\Delta q^{2\sigma})\)。对所有盒外角色，用半径 \(r\) 给绝对尾上界 \(\tau_{2q}/\Delta\)，由 (3) 和 \(d\asymp q^{-1}\) 趋零。实际分子变化 \(O(\sqrt\Delta q^2)\)，因为物理极点距离为 \(d\)，小弧尺寸 \(o(d)\)。完整和模型分母的实部各有 \(1/2\)、\(1/4\) 的下界，故
\[
\sup_{|t|\le\sqrt\Delta}|G(e^{it})-R(e^{it})|
\le C\left(\sqrt\Delta\,q^2+
     q\sqrt\Delta\,q^{2\sigma}+q\,\tau_{2q}/\Delta\right)=o(1).
\tag{5}
\]
这里 \(q\) 为选中的整数，不是模态乘子。全圆上 \(\|G\|_{H^2}\le V\)，\(\|R\|_{H^2}\lesssim q\)，后者用模型分母实部与 \(|B_*|\lesssim q\)。

## 3. 消去低阶并得到真实末尾量级

令 \(N\) 为任意整数 \(1\le N\le1/\Delta\)。取 \(\Psi(w)=w^N(\Delta/(1-rw))^2\)。其 \(L^1\) 范数至多 \(\Delta\)，平方 \(H^2\) 范数至多 \(2\Delta\)，在 \(|t|>\sqrt\Delta\) 的 \(L^2\) 范数为 \(O(\Delta^{5/4})\)，均由几何级数或 \(\int_{\sqrt\Delta}^\pi t^{-4}\,dt\) 得出。由 (5)、全圆 \(H^2\) 上界与 \(q\Delta^{1/4}\to0\)，有
\[
|\langle G-R,\Psi\rangle|=o(\Delta)+O(q\Delta^{5/4})=o(\Delta)
\]
一致于所列 \(N\)。这一步只在半径 \(r<1\) 计算完整原公式，未用实圆上稠密原子的逐项极限。模型的非恒定部分各系数按 \(\lambda\) 几何衰减，与 \(w^N\) 以上的检验配对得到
\[
\langle R,\Psi\rangle
=-\frac{B_*p}{H^2(1+h)}
  \frac{\Delta^2\lambda^N}{(1-r\lambda)^2}.
\tag{6}
\]
因为 \(1-r\lambda=(3\Delta-\Delta^2)/(1+\Delta)\asymp\Delta\)，且在 \(N\le1/\Delta\) 时 \(\lambda^N\) 有固定正下界，式 (2) 给 (6) 的模至少 \(c p d\)。相对而言 \(\Delta\asymp p d^2\)，故实际配对也至少 \(c' p d\) 对充分大 \(q\) 成立。直接由检验的低阶系数为零、径向收缩及 Cauchy–Schwarz 得
\[
D_N^2\ge\|\mathcal T_N G\|_{H^2}^2
\ge|\langle G,\Psi\rangle|^2/\|\Psi\|_{H^2}^2
\ge c''\,p^2d^2/\Delta\ge c'''p .
\tag{7}
\]
取 \(N_q=\lfloor1/\Delta\rfloor\)，得 \(N_q\Delta\ge1/2\)，于是 \(N_qD_{N_q}^2\gtrsim d^{-2}\asymp q^2\)。由 (3) 和 \(\Delta\asymp p q^{-2}\)，\(\log N_q=(q-1)\log(q-1)+O(q)\)，所以 \(q\asymp\log N_q/\log\log N_q\)。取严格递增无界子列即为 (1)。若要求给可计算整数，可认证选择 \(N_q\Delta\in[1/3,1]\)，只需 \(\Delta\) 的有理外向包围，精确取整等号无需判定。

新下界在相同物理频率下已排除纯幂端点，并给至少平方对数尺度的子序列因子。原两频最坏上界、单频上界的其余对数幂以及全部大整数的匹配继续开放。
