# A3.2–A3.3 衰减轨道的绝对成功与相对失败

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本稿对应全部 $0<\lambda<1$ 的冻结衰减域，另列 $\lambda=1,0$。扩张域和 A3 全参数父题另有待证义务。

固定真实标量 AR(2) 系数 $A_1=1+\lambda,\ A_2=-\lambda$、相邻状态 $Z_1=(\lambda,1)$、实际 $G=g_*I_2,\ g_*=2\log2/5$。用同一物理目标 $W_g=BG^{-1/2}\pi_1$、原零初值单位增益 source。记 $q_t=\lambda^{t-1}$、$a=g_*(1+\lambda^2)$，于是 $Z_t=q_t(\lambda,1)$、$y_t=\lambda^2q_t$。在 $0<\lambda<1$，绝对残差总趋零，沿全部标签位置的相对误差有严格正的极限，故相对成功集合为空。精确系数与局部误差界如下。

## 符号和有限步

以 $\phi(q)=\phi(q(\lambda,1))$ 表示同一 Fock 核曲线。递推展开给实际误差函数
$$
F_n(q)=\lambda^2q-\sum_{s=1}^n c_se^{a q q_s},\qquad
c_s=r_s e^{-a q_s^2},\qquad
F_n(q_n)=0,\quad r_{n+1}=F_n(q_{n+1}).
$$
其中 $r_s$ 均为原单位残差。$r_1=\lambda^2$，$a<4\log2/5<1$。假设截至 $n$ 的 $s\ge2$ 全有 $r_s<0$，$n=1$ 时为空条件。在 $[0,1]$ 上，
$$
F_n'(q)=\lambda^2-a\lambda^2e^{a(q-1)}
 -a\sum_{s=2}^n c_s q_s e^{a q q_s}
\ge\lambda^2(1-a)>0.
$$
因 $q_{n+1}<q_n$ 且 $F_n(q_n)=0$，有 $r_{n+1}<0$，从而对每个 $t\ge2$ 归纳成立。

白化直线的 Fock 闭子空间由同一单位向量的各次数张量张成。$W_g$ 在该子空间的唯一非零块为一次方向，其标量行范数为 $\lambda^2/\sqrt a$，因为其与白化向量 $\sqrt a\,q e$ 配对为 $\lambda^2q$。全部投影保持该子空间且为收缩。由对核 $\exp(a q v)$ 两次微分，或张量级数逐项微分，$\|\phi'(q)\|^2=a(1+a q^2)e^{a q^2}$。因此在 $0\le q\le1$ 一致有
$$
|F_n'(q)|\le J_\lambda=\lambda^2\sqrt{(1+a)e^a}.
$$
由均值定理，$|r_t|\le J_\lambda(1-\lambda)\lambda^{t-2}$ 对每个 $t\ge2$ 成立，给绝对成功和可计算的残差尾界。

## 相对渐近系数

由上式，$\sum_s|r_s|\le\lambda^2+J_\lambda$，且 $\sum_{s>n}|r_s|\le J_\lambda\lambda^{n-1}$ 对 $n\ge1$ 成立。故下面从参数与有限三角递推可认证的系数存在，
$$
C_\lambda=\lambda^2-a\sum_{s\ge1}r_s q_s e^{-a q_s^2},
\qquad
\left|C_\lambda-\left(\lambda^2-a\sum_{s=1}^n c_sq_s\right)\right|
\le a J_\lambda\lambda^{n-1}.
$$
$\lambda^2(1-a)\le C_\lambda\le J_\lambda$，所以该系数在整个衰减域无零点。并且在 $[0,1]$，$\sup_n|F''_n|\le a^2e^a(\lambda^2+J_\lambda)=D_\lambda$。取 $\xi_t\in(q_t,q_{t-1})$ 使 $r_t=(q_t-q_{t-1}) F'_{t-1}(\xi_t)$。于是
$$
|F'_{t-1}(\xi_t)-C_\lambda|\le
 (D_\lambda+aJ_\lambda)\lambda^{t-2},\qquad
\frac{r_t}{y_t}\ \longrightarrow\
-\frac{1-\lambda}{\lambda}\frac{C_\lambda}{\lambda^2}.
$$
全部 $y_t\ne0$，故没有抽取有利子序列。极限为负，绝对值给相对误差的严格正极限。对于 $0<\lambda<1$ 的非空失败见证可取 $\lambda=1/2$，实际同一物理目标及核不变。相对成功集合为空由下界证明。

$\lambda\uparrow1$ 时，上下界给相对误差极限趋零。$\lambda=1$ 的状态和标签常值，第一步精确更新后所有残差为零。$\lambda\downarrow0$ 时 $C_\lambda/\lambda^2$ 保持在固定正常数之间，所以相对极限的绝对值与 $1/\lambda$ 同阶。$\lambda=0$ 的自然延拓 $A_1=1,A_2=0,Z_1=(0,1)$ 产生全部零物理标签，所有残差为零，相对渐近指标不适用。
