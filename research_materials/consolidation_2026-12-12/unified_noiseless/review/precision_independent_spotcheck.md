# 最新数值专题的独立关键式抽查

审查对象：GitHub 提交 fcf87735d7104f99476d8081290d318a2044ff94 下的 \`research_materials/theory_work/noiseless_precision_2026-12-12/\`。本记录为只读解析抽查；没有新实验、随机测试或扫描，也没有改动原证明。

## 结论

在下列实际核对的范围内，没有发现需要修正的硬数学缺式。01 的因果 Gram、resolvent 和常数；03 的逐坐标有效系数、末槽 mask、终点误差；06 的全部准备下溢和闭式 p，彼此相容。

这不等于对七份原稿每一行重新签发完整独立审阅。本轮逐式重推的是下述核心链条，运算路径的全部实现细节仍按02和声明的函数合同使用。

## 1. 因果 Gram 恒等式、逆范数与末行 √2

统一写 \(\Gamma\) 为单位对角 PSD Gram，\(H=\operatorname{tril}\Gamma\)、\(J=H^{-1}\)、\(F=I-J\)。于是

\[
H+H^\top=I+\Gamma.
\]

左右乘 \(J,J^\top\) 得

\[
J+J^\top=JJ^\top+J\Gamma J^\top,\qquad
FF^\top=I-J\Gamma J^\top\preceq I.
\]

因此 \(\|F\|_2\le1\)，由 \(J=I-F\) 得 \(\|J\|_2\le2\)。因 \(J_{tt}=1\)，取对角有

\[
2=\|e_t^\top J\|_2^2+(J\Gamma J^\top)_{tt},
\]

故每行逆范数至多 \(\sqrt2\)。\(F\) 严格下三角，其第 t 行范数平方为对应 J 行范数平方减1，因而行范数至多1。归一化方程残差 b 因此给物理末槽误差至多 \(\sqrt{2\kappa_T}\|b\|_F\)。

核对位置：01 §2，03 §2。01 中原符号为 C（Gram 下三角）和 H（预测映射），03 中原符号为 H（Gram 下三角）和 F（预测映射）；数学一致，论文整合必须先映射符号。

## 2. row(source) 的解析圆、常数 C_T/B_T 与全层和

令 \(\mu_t=1-Z_t^{-1}\)，\(r=1+(4Z_*)^{-1}\)，\(d_t(w)=1-\mu_tw\)。因为 \(Z_t\le Z_*\)，

\[
r^2\mu_t\le
1-\frac1{2Z_*}-\frac7{16Z_*^2}-\frac1{16Z_*^3}<1,
\]

所以 resolvent 在闭圆盘的邻域解析。圆上

\[
|d_t(w)|^{-1}\le \frac43Z_t.
\]

对 \(a_t(w)=(1-w)/(1-\mu_tw)\)，将 \(w=re^{i\theta}\) 代入，其模平方对 \(x=\cos\theta\) 的导数为

\[
-\frac{2r(1-\mu_t)(1-r^2\mu_t)}
{(1+r^2\mu_t^2-2r\mu_tx)^2}\le0.
\]

最大值确实在 \(w=-r\)，故

\[
\max_{|w|=r}|a_t(w)|
=(1-\beta/Z_t)^{-1},\quad \beta=r/(1+r).
\]

精确因果归纳给 resolvent 的非对角条目只包含中间索引 \(s+1,\ldots,t-1\)，因此统一乘积应为

\[
P_T=\prod_{j=2}^{T-1}(1-\beta/Z_j)^{-1}.
\]

这点没有多算端点或漏掉可能的中间因子。外侧系数满足

\[
\frac r{Z_t}\frac43Z_t\frac43Z_s
\le\frac{20}{9}Z_s
\]

（使用 \(r\le5/4\)），所以

\[
|\mathscr R(w)_{ts}|\le(20/9)P_TZ_s.
\]

最后一行取欧氏范数给

\[
C_T=(20/9)P_T\Big(\sum_sZ_s^2\Big)^{1/2}.
\]

全矩阵 Frobenius 范数给更细常数

\[
B_T^{\rm sharp}=(20/9)P_T
\Big(\sum_s(T-s+1)Z_s^2\Big)^{1/2}
\le B_T=\sqrt T\,C_T.
\]

Cauchy 系数公式产生 \(r^{-k}\)，累计几何和为

\[
\sum_{j=0}^{L-1}r^{-j}=(4Z_*+1)(1-r^{-L}).
\]

上述常数链正确。共同 q 下界带来的 \(P_T\) 多项式界及对应
\(\mathcal G=O(T^{3+5/(9q_-)})\)、
\(\mathcal G^{out}=O(T^{5/2+5/(9q_-)})\)
也与 \(C_T=O(P_TT^{3/2})\)、\(B_T=O(P_TT^2)\) 一致。

核对位置：01 §4–6。这里的核只要求有限前缀的正条目 PSD Gram；不存在频率或守恒假设的暗用。

## 3. source 的有效逐坐标矩阵与 mask

不同输出坐标允许不同舍入，因此不能强迫全坐标共用一个有效矩阵。03 正确写为

\[
(H+E_i)\widehat X_i=(N+E_i)(U_i+e_i)+\xi_i,\quad N=H-I,
\]

其中每个 \(E_i\) 严格下三角，\(\|E_i\|\le h<1/2\)。每个
\(J_i=(H+E_i)^{-1}\) 仍单位下三角，且

\[
J_i+J_i^\top\succeq(1-2h)J_iJ_i^\top.
\]

所以末行的两个范数确为

\[
\|e_T^\top J_i\|\le\sqrt{\frac2{1-2h}},\quad
\|e_T^\top(I-J_i)\|\le\sqrt{\frac{1+2h}{1-2h}}.
\]

相减两方程得到

\[
\widehat X_i-X_i^*
=J_iE_i(U_i-X_i^*)+(I-J_i)e_i+J_i\xi_i.
\]

因 \(E_i\) 最后一列为零，可以且必须用

\[
w=P_{<T}(U-X^*),\quad \|w\|_F\le A
\]

替换 \(E_i(U_i-X_i^*)=E_iw_i\)。零占位最后标签不被当作真实标签套用能量定理。逐坐标取末行后用 Euclidean 合并与 Minkowski，可直接得到原 S0，不引入额外 \(\sqrt d\)。\(h\le1/4\) 时原 S6 的 \(2hA,\sqrt3\nu_Y,2\nu_{abs}\) 常数正确。

实际固定顺序行运算的相对因子最多经过 \(T+1\) 次舍入，\(\gamma_{T+1}\) 是安全计数；准备和行算术按
\(\tau=(1+\rho_q)(1+\gamma_{T+1})-1\) 合并，则
\(|E_i|\le\tau|N|\)。原 \(b_T=\sqrt{T(T-1)/2}\) 来自 Frobenius 上界，充分。差值绝对误差须带后续 q 权重、乘加绝对误差须按数量计；S15–S18 已如此处理。

静态核与标签、确定性固定顺序、同步旧快照、严格过去覆写使第 t 行从 t−1 层起不变；由逐行依赖归纳，全部 \(L\ge T-1\) 等于同一浮点前代。这个结论不能搬到保留旧自槽反馈的原始双头图或 row(source)，原文已经明确限制。

核对位置：03 §1–7。

## 4. 06：全部准备与层下溢的常数闭合

### 4.1 准备链

采用基本运算 \(|\delta|\le u,|\eta|\le\lambda\) 和单独的 exp 函数误差合同。字段误差
\(\epsilon_z=uB_z+\lambda\)、
\(\bar B=(1+u)B_z+\lambda\)、
\(\bar G_1=(1+u)G_1+m^2\lambda\)
分别对应坐标幅值与逐项和。

两个双线性式的字段误差用

\[
\beta_{\rm in}=2[G_1\epsilon_z(B_z+\bar B)+
\bar B^2(uG_1+m^2\lambda)]
\]

覆盖；matvec 后 dot 的相对积用
\((1+\gamma_m)^2\le1+\gamma_{2m}\)，绝对项用
\(a_m=2m\lambda(1+\gamma_m)\)。score 再一次相减给
\(2(1+u)E_{\rm dot}+2uH_b+\lambda\)。这些项包括抵消进入 subnormal 的可能。

权重误差

\[
\rho_q=e^{\beta_\sigma}(1+c_{\exp}u)-1+
\lambda_{\exp}/q_-
\]

正确把 exp 的绝对误差转成相对量。分母、除法和缓存自项分别通过

\[
\theta_Z=\rho_q+\gamma_T(1+\rho_q)
 +(T-1)\lambda(1+\gamma_T),
\]

\[
\rho_A=\frac{(1+\rho_q)(1+u)}{1-\theta_Z}-1+
\lambda/a_{\min},\quad a_{\min}=q_-/(Tq_+),
\]

\[
|\bar b_t-b_t|\le\rho_A+u+\lambda
\]

接续。round-to-nearest 的单调性与从精确1累加非负权重使
\(\bar Z_t\ge1,0\le\bar a_{tt}\le1,0\le\bar b_t\le1\)。
缓存 b 的界没有依赖错误的纯相对误差假设。

### 4.2 闭式常数与 p

在 \(\lambda,\lambda_{\exp}\le u\)、\(u\le1/(4m)\)、
\(C_\sigma u\le1/2\) 下，原 \(B_0,G_0,C_{\rm in},C_{\rm dot}\) 的代入确给
\(\beta_\sigma\le C_\sigma u\)，再由
\(e^x-1\le2x,e^x\le2\) 给
\(\rho_q\le C_q^{all}u\)。

由 \(\rho_q\le1,\gamma_T\le1\) 得
\(\theta_Z\le(C_q^{all}+6T)u\)；
再令 \(\theta_Z\le1/2\)，则

\[
\frac{(1+\rho_q)(1+u)}{1-\theta_Z}-1
=\frac{\rho_q+u+\rho_qu+\theta_Z}{1-\theta_Z}
\le2\rho_q+4u+2\theta_Z,
\]

这正给 \(C_A^{all}=4C_q^{all}+12T+4+a_{\min}^{-1}\)。
没有漏除法绝对误差。

row 的 \(\eta_p,\zeta_p,\nu_{\rm layer}\) 逐项代入后，
\(C_\eta^{all}\) 中的 +2 同时覆盖 u 与缓存 b 的 \(\lambda\)；
\(A_{\rm loc}\) 中的 \(4L_Y\) 覆盖标签下溢，
\(4(T+1)L_T\) 覆盖层下溢。因而原式20成立。

原式21的三组最大值依次确保准备小量条件、
\(uC_\eta^{all}G\le1/2\)、以及

\[
2u\sqrt{\kappa_T}G_{\rm out}
(C_\eta^{all}R_L+A_{\rm loc})\le\varepsilon_{\rm num}.
\]

小增益分母至少1/2，闭式 p 充分。

source 中 \((T-1)\) 是 \(\|N\|_2\) 的合法上界，
\(C_h=(T-1)[C_q^{all}+4(T+1)]\) 给 \(h\le C_hu\)；
\(\nu_{\rm src}\le C_\xi u\) 的常数由
\(\rho_q,\gamma_{T+1}\le1\) 得到。式23确保 \(h\le1/4\) 后，式22直接与容差匹配，没有额外缺失一倍因子。

原文已经把两项分开：\(e_{\min}\le0\) 只保证基本运算
\(\lambda=2^{e_{\min}-p}\le u\)；exp 的
\(\lambda_{\exp}\le u\) 是另外的函数合同。不能把前者推成后者。最大指数仍须覆盖准备和所选层算法的幅值包络；p 本身不排除 overflow。

核对位置：06 §1–6；02 §8 的局部 underflow 推导作为接口核对。source 前代范围的残差闭合和部分和绝对项亦与03 §8相容。

## 5. 真正需要整合时处理的事项

1. **符号冲突是现成的编辑问题。** 01 的 C/H、03 的 H/F、02 的 H/S 等局部记号不能在主文直接串联。01 §6 用 A 作状态半径，03 用 A 作目标 HS 范数；L4 还用 p 作输入维度。这些应先统一再引用常数。
2. **计算图前提要与结论同现。** source 的 \(T-1\) 稳定终点只对严格过去覆写、静态和确定性图成立。实际双头的自项相减须使用对应逐层合同。
3. **精度三部分缺一不可。** 有效位数、最小指数/绝对下溢、最大指数/函数合同是联合充分条件。
4. **逐末槽与平均预测误差不可混用。** L1 的平均平方 \(O(1/N)\) 不能当作指定 T 的 \(O(1/T)\) 末步率；新计算误差和学习误差的相加必须用同一个末槽对象。

未发现：需要恢复旧 B3.4 最优深度问题的理由；需要新增实验来补足以上已检解析链条的缺口。

