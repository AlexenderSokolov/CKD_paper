# Q1 正幂距离率对真实预测半窗的推论

## 系统、条件与结论

沿用固定立方双频 \(\rho=\sqrt[3]2\)、\(\alpha_i=2\pi(\rho^i-1)\)、\(\theta_t=(t-1)\alpha\) 和 \(x_{t,i}=\cos\theta_{t,i}\)（\(i=1,2\)）。实际相平面度量的两个对角块为 \(2I_2\)，两个交叉块为 \(\operatorname{diag}(3/4,1/4)\)，以原相邻状态拉回得到 \(G\)。真实输出 \(y_i(\theta)=\cos(\theta_i+\alpha_i)\)。采用实际 \(w=G^{1/2}z\)、\(b=e^{-\|w\|^2}\)、
\[
K(\theta,\varphi)=e^{w(\theta)^{\mathsf T}w(\varphi)},\qquad
d(\theta)=\int K(\theta,\varphi)b(\varphi)\,dm(\varphi),\qquad
d\pi=bd\,dm,
\]
其中 \(m\) 为双环面 Haar 概率。记 \(\mathcal H=L^2(\pi)\)，\(A\) 为原 Haar 行归一算子，\(P\) 为实际轨道 Fock 空间到 \(\mathcal H\) 的评价除以 \(d\)，故 \(A=PP^*\)。第一真实输出的最小源为 \(y_1=P\bar U_1\)。

假设存在固定 \(C,R_0,\gamma>0\)，使
\[
d_{\bar U_1}(R)=\inf_{\|g\|_{\mathcal H}\le R}\|\bar U_1-P^*g\|_{\mathcal F}
 \le CR^{-\gamma}\qquad(R\ge R_0).
\tag{1}
\]
对每个前缀使用零预测、单位增益、严格过去标签的 matched row，分母含对角。固定任意 \(c>0\)，设 \(L(t)=\max(1,\lfloor c\log t\rfloor)\)。令
\[
\begin{aligned}
 E_{c,1}(T)&=\max_{\lceil T/2\rceil\le t\le T,\ t\in\mathbb Z}|[r_t^{(L(t))}]_1|,\\
 E_{c,\mathrm{vec}}(T)&=\max_{\lceil T/2\rceil\le t\le T,\ t\in\mathbb Z}\|r_t^{(L(t))}\|_2.
\end{aligned}
\]
**推论。** 写 \(s=1-1/[2(1+\gamma)]\) 及 \(H_T=\log\log T/\log\log\log T\)，则对全部充分大的整数 \(T\)，
\[
 E_{c,1}(T)\le E_{c,\mathrm{vec}}(T)
 \le C_c H_T(\log T)^{-s}.
\tag{2}
\]
这里 \(C_c\) 及起始阈值可依赖固定系统、固定 \(c\) 和式 (1) 的常数。因而两种最大值的全整数 \(T\) 下极限指数均至少为 \(s>1/2\)，取 \(-\log0=+\infty\)。

## 证明

由[已审距离率命题](director_distance_to_haar_v01.md)式 (1)，第一输出的 Haar 层 \(F_{j,1}=(I-A)^j y_1\) 满足 \(\|F_{j,1}\|_{\mathcal H}=O(j^{-s})\) 对全部充分大整数 \(j\) 成立。联合反射 \(\theta\mapsto-\theta\) 及相平面交换保持实际度量、核与 \(\pi\)，故分别诱导与 \((I-A)^j\) 交换的酉算子。反射使正弦和余弦分量在 \(\mathcal H\) 中正交，交换识别两个相平面的同类分量。因此对 \(i=1,2\)，
\[
\|F_{j,i}\|_{\mathcal H}^2=
 \cos^2(\alpha_i)\|(I-A)^j\cos\theta_1\|_{\mathcal H}^2+
 \sin^2(\alpha_i)\|(I-A)^j\sin\theta_1\|_{\mathcal H}^2.
\]
\(\alpha_1/\pi\) 无理，故 \(\cos\alpha_1,\sin\alpha_1\) 都非零。比较两个坐标的系数，得 \(\|F_{j,2}\|_{\mathcal H}\le C_\alpha\|F_{j,1}\|_{\mathcal H}\)，两坐标同有 \(O(j^{-s})\) 的实际 Haar 范数界。

记 \(M(v)=\log v/\log\log v\)。[谱临界阶到真实半窗原稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/Q1/proof_v01.md)式 (3) 已逐式和对抗复核，给两坐标
\[
 \|F_{j,i}\|_\infty\le C M(j)\|F_{j,i}\|_{\mathcal H}+O(j^{-2}).
\]
直接代入刚得到的 Haar 上界。因为 \(s<1\)，余项被主界吸收，故 \(\|F_{j,i}\|_\infty=O(M(j)j^{-s})\)。此处使用同一 \(s\) 的 Haar 范数界，无需临界逆谱矩有限。

[真实短对数半窗稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Bwindow/short_log_half_window_v01.md)式 (8) 对所有有限整数 \(t,j\) 给
\[
 |[r_t^{(j)}]_i-F_{j,i}(\theta_t)|\le C(j/t+j^2/\sqrt t)
 \qquad(i=1,2).
\]
该比较保留实际 matched-row 对角驱动。在 \(t\in[\lceil T/2\rceil,T]\)，\(j=L(t)=c\log T+O_c(1)\)，且 \(M(j)\) 与 \(H_T\) 同阶。逐槽比较误差在全半窗为 \(O_c((\log T)^2/\sqrt T)\)，可吸收入 \(O_c(H_T(\log T)^{-s})\)。取两个坐标的欧氏范数，再取半窗最大值，得式 (2)。最后 \(\log H_T=o(\log\log T)\) 给下极限结论。

## 范围与版本

式 (2) 是条件性的真实物理上界。其前提式 (1) 仍需为同一个固定混合核和真实最小源证明。所用几何、读出、深度路径和半窗均为原固定系统。第一坐标和双输出的精确逆谱矩临界阶、二阶端点及逐槽下界仍依赖相应独立问题。

| 冻结输入 | SHA-256 |
|---|---|
| [距离率到 Haar 衰减](director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| [距离率独立回执](distance_to_haar_independent_review_v01.md) | 38e90fed0f4c59be85a7aad1347f46540fb2138ab5f086a3d50224835dd03c81 |
| [谱临界阶到真实半窗原稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/Q1/proof_v01.md) | 9f2fbdace11f8bfcf0661af2e8071a9cff902624c3a5e64fdb5d531d794fdcb7 |
| [同版对抗回执](spectral_window_adversarial_review_v01.md) | 78bba522a417242cd16ae09ca776806e27904707d92f540c894dc7a36402d1f2 |
| [真实半窗逐槽比较](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Bwindow/short_log_half_window_v01.md) | bb215dc399e424091df58115199c3e7611615ef501554afe9d0eb318d0db8b35 |

新推论稿待独立复核。
