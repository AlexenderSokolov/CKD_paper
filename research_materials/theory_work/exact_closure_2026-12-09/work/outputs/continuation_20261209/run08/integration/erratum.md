# 两处记号更正与影响范围

## 交叉块估计的第一个区间

[旧稿 §2 第 3 项](../../../theory/B3_general_metric_cross_block.md) 将两个区间都写成 $|u+v|=P+M$。在 $u=p\ge m=-v\ge0$ 且 $0\le x<m$ 的区间，实际有 $d=m-x$，$P=p-d$，$M=m-d$。故
\[
 |u+v|=p-m=P-M\le P+M.
\]
例如 $p=5,m=3,x=1$ 给出 $P=3,M=1$，两边分别是 2 和 4。另一个区间 $P=-x,M=x+p-m$ 的等式成立。所需的是 $R_*^{|u+v|}\le R_*^{P+M}$，由 $R_*\ge1$ 得到，因而原阶乘尾上界保留。两份复核均按此式核验。

[逐式复核](../reviews/joint_equation.md) · [对抗复核](../reviews/joint_adversarial.md) · [调用处](../joint/finite_drive_v01.md)

## Fock 范数的平方

[满环面稿](../frame/complex_orbit_v01.md) 的单项式系数平方和与高斯加权模平方积分表示**范数平方**。若 $f(z)=\sum_\alpha c_\alpha z^\alpha$，约定为
\[
 \|f\|_{\mathcal F}^2=\sum_\alpha |c_\alpha|^2\alpha!
 =\pi^{-D}\int_{\mathbb C^D}|f(z)|^2e^{-|z|^2}\,dV(z).
\]
使用范数作估计时取平方根。正文的归一化求值、核估计和阶乘平方根按此解释，衰减率不变。[对抗复核](../reviews/frame_adversarial.md)

原稿和复核记录均保留原字节。本页随第八轮索引一并校验。
