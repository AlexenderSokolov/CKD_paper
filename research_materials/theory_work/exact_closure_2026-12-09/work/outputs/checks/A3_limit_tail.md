# A3.2　归一化 Fock 曲线及真实读出极限

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 A3.2 SHA-256 为 b4a569695f5064dc69ce0372582b34e6b6b0d0bb021145e7367b4e05a32e1709。固定真实 \(0<\lambda<1\)，该文件补足 [衰减判据稿](../theory/A3_decay_and_boundary.md) 的强极限和截断尾，不改变读出、轨道、核与标签次序。

设 \(q_t=\lambda^{t-1}\)、\(a=(2\log2/5)(1+\lambda^2)>0\)，物理标签 \(y_t=\lambda^2q_t\)。沿实际白化直线取全 Fock 特征 \(\Phi(q)\)，单位方向 \(\nu(q)=e^{-a q^2/2}\Phi(q)\)。对 \(q,v\in[0,1]\) 的实际实内积为 \(e^{-a(q-v)^2/2}\)。所以
\[
\|\nu(q)-\nu(v)\|^2=2(1-e^{-a(q-v)^2/2})\le a(q-v)^2 .
\]
全轨道方向变差从第 \(n\ge1\) 槽起至多 \(\sqrt a\,q_n\)，因为 \(\sum_{t>n}(q_{t-1}-q_t)=q_n\)。

令 \(V\) 为这条直线各齐次 Fock 次数张成的闭空间，\(E_n=W_g-W^{(n)}\) 为真实更新后的读出误差。\(E_n\) 在 \(V\) 上的算子范数不超过 \(\lambda^2/\sqrt a\)，由一次方向的实际读出和右乘收缩投影得到。它在 \(V^\perp\) 上与 \(E_0\) 一致，因为每次变化只在 \(\nu(q_t)\) 上；\(E_{t-1}\nu(q_{t-1})=0\)。于是对于 \(t\ge2\) 有
\[
\|E_t-E_{t-1}\|_{\rm HS}
=|E_{t-1}\nu(q_t)|\le \lambda^2(q_{t-1}-q_t).
\]
求和给实际有限秩变化的绝对 HS 收敛和精确尾界 \(\|E_\infty-E_n\|_{\rm HS}\le\lambda^2 q_n\) 对每个 \(n\ge1\) 成立。特别地，真实原单位一步误差满足
\[
|r_t| \le e^{a q_t^2/2}\lambda^2(1-\lambda)\lambda^{t-2}
\quad (t\ge2).
\]
这说明绝对一致。强极限仍需与 \(q_t-q_{t-1}\) 的一阶项配合才能判断相对一致，见 [系数与尾证书](A3_coefficient_certificate.md)。
