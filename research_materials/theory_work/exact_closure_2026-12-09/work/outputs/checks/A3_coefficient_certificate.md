# A3.2–A3.3　实际相对系数的全尾认证

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。所用原题哈希为 A3.2 b4a569695f5064dc69ce0372582b34e6b6b0d0bb021145e7367b4e05a32e1709 与 A3.3 68521c8d9190d3db098997ad645dcf7834c288c437c293e42b1a123852c1ab39。[主证明](../theory/A3_decay_and_boundary.md) 和 [强极限](A3_limit_tail.md) 固定同一衰减物理族。以下规定任意正精度的系数认证和其精确符号，适用每个固定 \(0<\lambda<1\)。

按实际零初值先预测后揭晓算 \(r_1=\lambda^2\)、\(q_t=\lambda^{t-1}\)、\(c_s=r_s e^{-a q_s^2}\)，并逐行用
\[
r_{t+1}=\lambda^2q_{t+1}-\sum_{s=1}^t c_s e^{a q_{t+1}q_s}.
\]
这是原无限维算法在有限历史上的精确核递推。令 \(J_\lambda=\lambda^2\sqrt{(1+a)e^a}\)，\(C^{(n)}_\lambda=\lambda^2-a\sum_{s=1}^n c_s q_s\)。主证明给绝对残差尾至多 \(J_\lambda\lambda^{n-1}\)，故
\[
C_\lambda\in[C^{(n)}_\lambda-aJ_\lambda\lambda^{n-1},\,
              C^{(n)}_\lambda+aJ_\lambda\lambda^{n-1}].
\]
给有理正容差 \(\delta\)，取使尾上界 \(\le\delta/4\) 的任意有限整数 \(n\)。该整数可先取 \(\lambda\) 的有理外向上端小于 1，再取 \(a,J_\lambda\) 的有理上端。有限的递推用外向有理区间算至 \(C^{(n)}_\lambda\) 的区间宽度至多 \(\delta/2\)，两端再各加相应有理尾即可。适用于给出外向逼近的 \(\lambda\)。对数常数 \(\log2\) 可由 \(2\sum_{j\ge0}(1/3)^{2j+1}/(2j+1)\) 估计，从 \(j=m\) 开始的尾至多 \(2(1/3)^{2m+1}/[(2m+1)(1-1/9)]\)。指数的全部输入在 \([-a,a]\) 中；Taylor 级数在次数 \(m\) 后的绝对尾至多 \(|x|^{m+1}/[(m+1)!(1-|x|/(m+2))]\)。用有理平方根包围和有限区间组合可任意细化。

符号由精确不等式决定。对于 \(t\ge2\) 的 \(r_t<0\)，主证明给 \(C_\lambda\ge\lambda^2(1-a)>0\)。在所有标签位置，\(r_t/y_t\to-(1-\lambda)C_\lambda/\lambda^3\)，误差证书为
\[
\left|r_t/y_t+\frac{1-\lambda}{\lambda^3}C_\lambda\right|
\le\frac{1-\lambda}{\lambda^3}
\left[a^2e^a(\lambda^2+J_\lambda)+aJ_\lambda\right]\lambda^{t-2}.
\]
相对成功当且仅当 \(C_\lambda=0\)，而上述严格下界排除了冻结衰减域上全部零点。
