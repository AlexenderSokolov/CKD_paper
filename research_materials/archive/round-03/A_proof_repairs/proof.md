# Task A — 完整证明与反例

> 对应 `statement.md` 的 A1–A5。所有结论都是**解析证明**；`numeric-support` 标记处只表示
> `counterexamples.py` 提供了一致性检查，**不作为证明**。
> 记号以候选稿 `paper_candidates.tex` 为准（$\|\cdot\|_2$ 为谱范数，$\|\cdot\|_{\HS}$ 为
> Hilbert–Schmidt 范数，$m$ 为环境维数，$d$ 为输出维数）。

---

## §0' 五条核心论证速览（全文见后文对应小节）

**A1.** (i) 对固定 $T$ 与任意 $\pi\in S_T$，$\sum_{t\le T}u_{\pi(t)}u_{\pi(t)}^\top=S_T$（有限和换序）。
(ii) PE-1 等价于“多重集张成 $\mathbb R^m$”，故对整条序列的任意排列不变——但这靠的是
前缀 $\operatorname{span}$ 维数单调递增，**不是**“$S_T$ 无序和”。
(iii) PE-2 反例：同一多重集 $\{e_1^\infty,e_2^\infty\}$，交替序 $S_T/T\to\frac12I$（$\lambda_{\min}\to\frac12$），
二次幂位序（$u_t=e_2\iff t=2^k$）$S_T/T\to e_1e_1^\top$（$\lambda_{\min}\to0$）。
(iv) **恢复的真反例**：多重集 $\{0\}\cup\{\pi/2\}\cup\{k^{-1/2}\}$，$E_0=I$。
序 B $=(0,\pi/2,1,\dots)$：$E_2=I\,e_2e_2^\top e_1e_1^\top=0$（恢复）。
序 A $=(\pi/2,1,\dots,m_0^{-1/2},0,\dots)$：角度总变差有限，故 $\sum\Delta_s^2<(\pi/2)\sum|\Delta_s|<\infty$，
由二维余弦乘积 $\|E_t\|=\prod_{s<t}|\cos\Delta_s|$ 得极限 $>0$（不恢复）。同一多重集、同一 $E_0$，恢复与否不同。

**A2.** 主界：令 $\Phi=P_L\cdots P_1$，$a_s=P_1\cdots P_{s-1}u_s$。望远镜给出
$I-\Phi^\top\Phi=\sum_sa_sa_s^\top=H$；又 $|\langle v,u_s\rangle|\le\sqrt\delta(1+\sqrt{s-1})$，
$\delta=\langle v,Hv\rangle$，故 $\langle v,Gv\rangle\le4L^2\delta$，即 $\lambda_{\min}(H)\ge\mu/(4L^2)$，
$\|\Phi\|\le q(\mu)=(1-\mu/(4L^2))^{1/2}$，分块迭代得 eq.(10)。
末句：$q(\mu)>(1-\frac1{4m\kappa L})^{1/2}\iff\mu<L/(m\kappa)$（两边平方）；而 PE-3 只给
$\mu\le\lambda_{\min}$。故 $m=L=2,G=I,\mu=10^{-6}$ 时 $q=0.99999996875>0.9682458366$。
修正：$\mu_t=\lambda_{\min}(G_{t,L})$，$\mu_*=\inf_t\mu_t$，$\kappa=\sup_t\operatorname{cond}(G_{t,L})<\infty$，
则 $\lambda_{\min}=\lambda_{\max}/\operatorname{cond}\ge(L/m)/\kappa$，故 $\mu_*\ge L/(m\kappa)$，
$q(\mu_*)\le(1-\frac1{4m\kappa L})^{1/2}$。**用的是 $\mu_*$，不是假定的 $\mu$。**
反方向：PE-3 只给 $\operatorname{cond}\le L/\mu$。

**A3.** $\Delta=\|W_g(I-P_V)\|^2_{\HS}$，故 $\Delta=0\iff W_g|_{V^\perp}=0\iff V^\perp\subseteq\ker W_g
\iff\operatorname{ran}(W_g^*)\subseteq V$。原文称 $W_g$ 在 degree-one 上单射：错，
$W_g=B_QR^{-1}:\mathbb R^{2d}\to\mathbb R^d$ 秩 $d$，核 $R\ker B_Q$ 为 $d$ 维。
抽象反例：$H=\mathbb R^2,d=1,W_g=(1,0),V=\operatorname{span}(e_1)$，则 $\Delta=0$ 但
degree-one $=\mathbb R^2\not\subseteq V$。伴随族周期轨道：若 $v=\sum c_i\phi_G(p_i)\in H_1$，
则 $q\mapsto\langle v,\phi_G(q)\rangle=\sum c_ie^{\langle Gp_i,q\rangle}$ 既是指数和又是线性函数；
沿一般方向 $q=su$ 求二阶导并用 $\{e^{\lambda_is}\}$ 的线性无关性得 $c_i=0$，即 $V\cap H_1=\{0\}$。
于是 $H_1\not\subseteq V$ 且 $\operatorname{ran}(W_g^*)\not\subseteq V$，$\Delta>0$：周期轨道永不恢复，
原“当且仅当”空洞地为真。

**A4.** $E_t=W_\star-W_t\in\mathbb R^{1\times2}$；$E_t=A_tv^\top+B_tw^\top$，
$A_t\to0$、$B_t\uparrow\lambda=0.4871488244649379\ldots$，故
$E_t\to\lambda w^\top=(\lambda/\sqrt2,-\lambda/\sqrt2)=(0.3444662372\ldots,-0.3444662372\ldots)$
（**行向量**，不是 $\lambda ww^\top$）。$w$ 单位，故 $\|E_t\|_2\ge|E_tw|=B_t\ge B_1=364/(545\sqrt2)$，
不再除 $\sqrt2$。$9/7$ 与 $0.4871\ldots$ 的伴随矩阵特征多项式 $\lambda^2+\lambda+1$ 与
$\lambda^2-\frac65\lambda+\frac15$ 不同，不相似。

**A5.** $d=1,Q=I,|\tau|<1,x_t\equiv a=1/\sqrt{2(1+\tau)}$，$p_t=(a,a)$，$y_t=a$，
score $=p_t^\top G_\tau p_s-\ell_s=1-1=0$，故 $L$ 为下三角全 $1$。
$Lv^\star=(L-I)\hat y$ 给 $v^\star=a(0,1,1,\dots)^\top$。$v^{(\ell)}-v^\star=-(I-L)^\ell v^\star$，
$(I-L)^\ell=(-1)^\ell N^\ell$，$(N^\ell)_{ij}=\binom{i-j-1}{\ell-1}$，曲棍球棒给出
$[v^{(\ell)}-v^\star]_T=(-1)^{\ell+1}a\binom{T-2}{\ell}$；$T=\ell+2$ 时为 $\pm a$。
只否定“精确达到固定点”。

---

## §0 记号与两条共用事实

**F0-1（一步恒等式）.** 设 $u\in\mathbb R^m$ 单位，$P=I-uu^\top$，$E\in\mathbb R^{k\times m}$。则
$$\|EP\|_F^2=\|E\|_F^2-\|Eu\|^2 .$$
*证明.* $\|EP\|_F^2=\operatorname{tr}(P^\top E^\top EP)=\operatorname{tr}(PE^\top E)=\operatorname{tr}(E^\top E)-\operatorname{tr}(uu^\top E^\top E)=\|E\|_F^2-\|Eu\|^2$，用 $P^\top=P$、$P^2=P$。∎

**F0-2（二维余弦乘积，候选稿 Theorem 4.3，已独立重证）.** $m=2$，$u_s=(\cos\theta_s,\sin\theta_s)$，
$P_s=I-u_su_s^\top$，$E_t=E_0P_1\cdots P_t$。则
$$\|E_t\|_2=\|E_1\|_2\prod_{s=1}^{t-1}\bigl|\cos(\theta_{s+1}-\theta_s)\bigr| .$$
*证明.* $P_{\theta_s}=w_{\theta_s}w_{\theta_s}^\top$，$w_\theta=(-\sin\theta,\cos\theta)$，故
$P_{\theta_{s+1}}P_{\theta_s}=(w_{\theta_{s+1}}\cdot w_{\theta_s})\,w_{\theta_{s+1}}w_{\theta_s}^\top$，
连乘为秩一矩阵 $\bigl(\prod_s\cos\Delta_s\bigr)w_{\theta_t}w_{\theta_1}^\top$；右乘 $E_0$ 后取谱范数即得。∎

由此，在 $m=2$、$\Delta_s:=\theta_{s+1}-\theta_s\in[-\pi/2,\pi/2]$ 时，
$$\|E_t\|_2\to0\iff\prod_{s\ge1}|\cos\Delta_s|=0
\iff\sum_{s\ge1}(1-|\cos\Delta_s|)=\infty .$$
且因 $1-\cos x\in[x^2/3,\,x^2/2]$（$|x|\le1$）：
$$\sum_s\Delta_s^2<\infty\ \Longrightarrow\ \lim_t\|E_t\|_2>0,\qquad
\sum_s\Delta_s^2=\infty\ \Longrightarrow\ \|E_t\|_2\to0 .\tag{F0-2}$$

---

## §A1 PE-2 对无限重排的量词

**约定.** $u_t\in\mathbb R^m$ 单位，$S_T=\sum_{t\le T}u_tu_t^\top$，$P_t=I-u_tu_t^\top$，
$E_t=E_0P_1\cdots P_t$。

### 定理 A1-1（固定前缀内的重排不变）
对任意 $T\ge1$ 与任意排列 $\pi\in S_T$，
$$\sum_{t=1}^{T}u_{\pi(t)}u_{\pi(t)}^\top=\sum_{t=1}^{T}u_tu_t^\top=S_T .$$
进而 $\lambda_{\min}(S_T)$、$\operatorname{tr}S_T$、$\operatorname{rank}S_T$ 与
“前 $T$ 项是否张成 $\mathbb R^m$” 都在 $S_T$ 作用下不变。

*证明.* 有限和与求和次序无关。其余量都是 $S_T$ 的函数。∎
（`numeric-support`：`a1_fixed_prefix`，精确有理数。）

### 命题 A1-2（PE-1 对整条序列的任意排列不变）
设 $\sigma:\mathbb N\to\mathbb N$ 为双射，$u^\sigma_t:=u_{\sigma(t)}$。则
$$\mathrm{PE\text{-}1}(u)\iff \mathrm{PE\text{-}1}(u^\sigma).$$

*证明.* 记 $M=\{u_t\}_{t\ge1}$（带重数的多重集）。PE-1 等价于“$M$ 张成 $\mathbb R^m$”：
- 若某前缀张成 $\mathbb R^m$，则该前缀是 $M$ 的有限子集，故 $M$ 张成；
- 反之若 $M$ 张成 $\mathbb R^m$，因 $\mathbb R^m$ 有限维，存在有限子集 $F\subseteq M$ 张成 $\mathbb R^m$。

而“$M$ 张成 $\mathbb R^m$”与排列无关。∎

**注.** 这里**不能**用“$S_T$ 是无序和”来论证：排列改变的是“哪个有限集是前缀”。
正确论证只用“前缀 $\operatorname{span}$ 单调递增、其并的 $\operatorname{span}$ 等于 $M$ 的
$\operatorname{span}$、维数取整数值”——这是 PE-1（$\exists T$）与 PE-2（$\liminf_T$）的本质差别。

### 命题 A1-3（PE-2 不对无限排列不变）
在 $m=2$ 中，存在同一可数多重集的两个排序 $u$（交替）与 $v$（二次幂位），使
$$\lim_{T}\lambda_{\min}(S_T(u)/T)=\tfrac12,\qquad
\lim_{T}\lambda_{\min}(S_T(v)/T)=0 .$$

*证明.* 取多重集 $\{e_1^{\infty},e_2^{\infty}\}$。
- $u$：$u_{2k-1}=e_1$，$u_{2k}=e_2$。则 $S_{2K}=KI$，$S_{2K-1}=Ke_1e_1^\top+(K-1)e_2e_2^\top$，
  故 $S_T/T\to\frac12 I$，$\lambda_{\min}\to\frac12$。
- $v$：$v_t=e_2$ 当且仅当 $t=2^k$（$k\ge0$），其余 $v_t=e_1$。前 $T$ 项中 $e_2$ 的个数为
  $N_2(T)=\lfloor\log_2T\rfloor+1$，故 $S_T/T=\operatorname{diag}(1-N_2(T)/T,\,N_2(T)/T)\to e_1e_1^\top$，
  $\lambda_{\min}=N_2(T)/T\to0$。

两者作为带重数多重集都是“可数无穷多个 $e_1$ 与可数无穷多个 $e_2$”，**相同**；而 PE-2 一真一假。∎
（`numeric-support`：`a1_pe2_alternating_vs_powers`，$N=10^5$ 时 $0.5$ vs $1.7\times10^{-4}$。）

**原证明的谬误.** 从“固定 $T$ 的 $S_T$ 不变”推出“$S_T/T$ 的极限不变”。排列改变的是前缀集合，
而 $\liminf_T\lambda_{\min}(S_T/T)$ 依赖整条前缀序列，不继承单个 $S_T$ 的对称性。

### 命题 A1-4（PE-2 在有限支撑排列下不变）
若 $\sigma$ 只移动有限多个下标（$\exists N_0$，$\sigma(t)=t$ 对所有 $t>N_0$），则对一切 $T>N_0$
有 $S_T(u^\sigma)=S_T(u)$，故 PE-2 不变。

*证明.* 前 $T$ 项的集合与前 $T$ 项完全相同（当 $T>N_0$），和式逐项相同。∎

**推论.** 可保留的精确定理是：固定前缀重排（A1-1）、PE-1 全排列不变（A1-2）、
PE-2 仅有限支撑排列不变（A1-4）。去掉有限支撑假设即失效（A1-3）。

### 定理 A1-5（无限序列上“顺序决定恢复”的真反例）
存在**同一个可数多重集**的两个排序，使同一初始算子 $E_0=I$ 下的误差满足
$$\text{排序 B：}\ \|E_t\|_2=0\ \ \forall t\ge2;\qquad
\text{排序 A：}\ \lim_{t}\|E_t\|_2=\prod_{s\ge1}|\cos\Delta_s|>0 .$$

*证明.* 取多重集 $M=\{0\}\cup\{\pi/2\}\cup\{\theta_k=k^{-1/2}:k\ge1\}$（角度制），
$u(\theta)=(\cos\theta,\sin\theta)$。固定 $m_0:=100$。

- **排序 B**：$u_1=u(0)=e_1$，$u_2=u(\pi/2)=e_2$，$u_{2+k}=u(\theta_k)$（$k\ge1$）。
  则 $P_1=e_2e_2^\top$，$P_2=e_1e_1^\top$，故 $E_2=E_0P_1P_2=I\,e_2e_2^\top e_1e_1^\top=0$，
  其后 $\|E_t\|_2=0$。**恢复成立。**
- **排序 A**：$u_1=u(\pi/2)$，$u_{1+k}=u(\theta_k)$（$1\le k\le m_0$），$u_{m_0+2}=u(0)$，
  $u_{m_0+2+k}=u(\theta_{m_0+k})$（$k\ge1$）。
  角度序列为 $\pi/2,\,1,\,2^{-1/2},\dots,m_0^{-1/2},\,0,\,(m_0+1)^{-1/2},\dots$，
  全部落在 $[0,\pi/2]$。总变差
  $$\sum_s|\Delta_s|\le\frac\pi2+\sum_{k\ge1}(\theta_k-\theta_{k+1})+2\theta_{m_0}
  \le\frac\pi2+1+2\cdot10^{-1}<\infty .$$
  于是 $\sum_s\Delta_s^2\le(\sup_s|\Delta_s|)\sum_s|\Delta_s|\le\frac\pi2\cdot2.77<\infty$。
  由 (F0-2)，$\lim_t\|E_t\|_2=\|E_1\|_2\prod_s|\cos\Delta_s|>0$（$\|E_1\|_2=1$，且
  $\prod(1-\Delta_s^2/2)>0$）。**恢复不成立。**

两个排序使用多重集 $M$ 的每个元素**恰好一次**（A 中 $0$ 插在第 $m_0+2$ 位、$\pi/2$ 在第 $1$ 位），
故是同一可数多重集。$E_0=I$ 相同。结论：**顺序确实决定恢复极限**，且该反例不依赖任何有限 $T$
的乘积大小比较。∎

（`numeric-support`：`a1_recovery_separation`，排序 A 的 $\|E_t\|$ 在 $t\le4000$ 上稳定于
$0.7855\ldots$；排序 B 在 $t=2$ 后为 $0$。）

### 定理 A1-6（无正交巧合的严格变体）
取多重集 $M'=\{\theta_k=k^{-1/2}:k\ge1\}$（不含 $0$ 与 $\pi/2$），初始算子 $E_0=I$。存在两个排序，使
$$\text{单调序：}\sum_s\Delta_s^2<\infty\ (\text{不恢复});\qquad
\text{二进块序：}\sum_s\Delta_s^2=\infty\ (\text{恢复}).$$

*证明.*
- **单调序** $k=1,2,3,\dots$：$\theta_k-\theta_{k+1}
  =\frac{(k+1)^{1/2}-k^{1/2}}{(k(k+1))^{1/2}}\le\frac1{2k^{3/2}}$，故
  $\sum_k\Delta_k^2\le\frac14\sum_k k^{-3}<\infty$。由 (F0-2)，$\lim\|E_t\|_2>0$。
- **二进块序**：第 $k$ 块为下标区间 $[2^k,2^{k+1}-1]$；块内按
  $j=0,\,2^k-1,\,1,\,2^k-2,\dots$ 交替取 $2^k+j$ 与 $2^{k+1}-1-j$。对 $0\le i\le2^{k-1}-1$，
  $$2^k+i\le 1.5\cdot2^k,\qquad 2^{k+1}-1-i\ge1.75\cdot2^k,$$
  故该次跳跃 $|\Delta|\ge\bigl[(1.5)^{-1/2}-(1.75)^{-1/2}\bigr]2^{-k/2}=c\,2^{-k/2}$，
  $c=0.0606\ldots$。块内有 $\lceil2^{k-1}\rceil$ 次这样的跳跃（其余跳跃非负），于是第 $k$ 块贡献
  $\ge 2^{k-1}c^2 2^{-k}=c^2/2>0$。对 $k$ 求和得 $\sum_s\Delta_s^2=\infty$。
  又所有 $|\Delta_s|\le1$，故 $\sum_s(1-\cos\Delta_s)\ge\frac13\sum_s\Delta_s^2=\infty$，
  从而 $\prod_s|\cos\Delta_s|=0$，即 $\|E_t\|_2\to0$。∎

（`numeric-support`：`a1_block_variant`，单调序 $\sum\Delta^2$ 饱和于 $0.11637$，
块序在 $N=10^3,10^4,10^5,10^6$ 上为 $0.311,0.399,0.479,0.574$，与 $\asymp c^2\log_2N/2$ 一致。）

### 命题 A1-7（PE-3、PE-4 确非排列不变）
同一多重集 $\{e_1^\infty,e_2^\infty\}$：交替序的每个长度 $2$ 窗口 Gram 为 $e_1e_1^\top+e_2e_2^\top=I$，
故 PE-3 以 $(L=2,\mu=1)$ 成立；二次幂位序含连续两个 $e_1$（如 $t=5,6$），该窗口 Gram $=2e_1e_1^\top$ 奇异，
故 PE-3 对 $L=2$ 失败（对更长 $L$ 亦失败，因存在任意长的 $e_1$ 连续段）。同理，由定理 A1-6，
多重集 $\{k^{-1/2}\}$ 的单调序与二进块序分别给出 $\sum\Delta_s^2<\infty$ 与 $=\infty$，故 PE-4 也非排列不变。

*证明.* 交替序：任意连续两项为 $\{e_1,e_2\}$，$G_{t,2}=I\succeq I$。二次幂位序：$t=1,2,4,8,\dots$ 为 $e_2$，
其余为 $e_1$；固定 $L$，取 $t=2^{k}+1$ 使 $[t,t+L-1]$ 全落在 $e_1$ 段内（$2^{k+1}-2^{k}-1\to\infty$），
则 $G_{t,L}=Le_1e_1^\top$ 奇异。PE-4 部分引用定理 A1-6 的 $\sum\Delta^2$ 计算。∎

### A1 结论
Theorem 4.1(f) **作为陈述为假**（PE-2 部分）；**作为证明无效**（用有限 $T$ 的和式对称性推渐近不变性）。
可保留：A1-1、A1-2、A1-4；PE-3、PE-4 的不变性否定（A1-7）成立；真正需要的分离性由 A1-5/A1-6 提供。

---

## §A2 条件数上界

### 定理 A2-1（主界，重新证明；保留 eq. (10)）
设 $u_t$ 单位，$G_{t,L}=\sum_{s=t}^{t+L-1}u_su_s^\top\succeq\mu I$ 对一切 $t\ge1$（PE-3$(L,\mu)$），
$E_t=E_0P_1\cdots P_t$，$q(\mu)=\bigl(1-\mu/(4L^2)\bigr)^{1/2}$。则
$$\|E_t\|_2\le q(\mu)^{\lfloor t/L\rfloor}\|E_0\|_2\qquad(t\ge0).\tag{A2.1}$$

*证明.* 分三步。

**Step 1（恒等式）.** 对窗口 $u_1,\dots,u_L$ 令 $\Phi=P_L\cdots P_1$，$a_s=P_1\cdots P_{s-1}u_s$
（$a_1=u_1$）。对任意 $v$ 令 $z_1=v$，$z_{s+1}=P_sz_s$，$c_s=\langle z_s,u_s\rangle$。则
$z_{s+1}=z_s-c_su_s$，$\|z_{s+1}\|^2=\|z_s\|^2-c_s^2$，望远镜得
$\|v\|^2-\|\Phi v\|^2=\sum_sc_s^2$。又由 $P_r$ 对称与乘序反转，
$c_s=\langle P_{s-1}\cdots P_1v,u_s\rangle=\langle v,P_1\cdots P_{s-1}u_s\rangle=\langle v,a_s\rangle$。
故对一切 $v$：$\langle v,(I-\Phi^\top\Phi)v\rangle=\sum_s\langle v,a_s\rangle^2$，即
$$I-\Phi^\top\Phi=\sum_{s=1}^La_sa_s^\top=:H .$$

**Step 2（$\lambda_{\min}(H)\ge\mu/(4L^2)$）.** 记 $\delta=\sum_sc_s^2=\langle v,Hv\rangle$。
对 $s\ge2$：$\|v-z_s\|\le\sum_{r<s}\|z_{r+1}-z_r\|=\sum_{r<s}|c_r|\le\sqrt{s-1}\sqrt{\textstyle\sum_{r<s}c_r^2}\le\sqrt{(s-1)\delta}$。
故 $|\langle v,u_s\rangle|\le|c_s|+\|v-z_s\|\le\sqrt\delta\,(1+\sqrt{s-1})$。于是
$$\langle v,G_{1,L}v\rangle=\sum_{s=1}^L\langle v,u_s\rangle^2
\le\delta\sum_{k=0}^{L-1}(1+\sqrt k)^2\le4L^2\delta,$$
最后一步用 $(1+\sqrt k)^2\le4L$（$0\le k\le L-1$；等价于 $2\sqrt{L-1}\le3L$，对 $L\ge1$ 成立），
共 $L$ 项。取 $\|v\|=1$：$\mu\le\langle v,Gv\rangle\le4L^2\delta$，故
$\delta\ge\mu/(4L^2)$。$v$ 任意，得 $\lambda_{\min}(H)\ge\mu/(4L^2)$。

**Step 3（分块）.** $B_k:=P_{kL+1}\cdots P_{(k+1)L}$，$E_{(k+1)L}=E_{kL}B_k$。
窗口 $kL+1$ 满足 PE-3，故 $\|B_k\|_2=\|B_k^\top\|_2=\|P_{(k+1)L}\cdots P_{kL+1}\|_2\le q(\mu)$
（转置反转乘积次序，范数不变）。归纳得 $\|E_{kL}\|_2\le q(\mu)^k\|E_0\|_2$。
对一般 $t$，$\|E_t\|_2\le\|E_{\lfloor t/L\rfloor L}\|_2$（每个 $P_s$ 是压缩），故 (A2.1)。∎

### 命题 A2-2（末句为假；精确判据）
设 $\kappa:=\operatorname{cond}(G_{t,L})=\lambda_{\max}(G_{t,L})/\lambda_{\min}(G_{t,L})$。则
$$q(\mu)>\Bigl(1-\frac{1}{4m\kappa L}\Bigr)^{1/2}
\iff \mu<\frac{L}{m\kappa}.$$
特别地，末句对**所有**满足 $\mu<L/(m\kappa)$ 的合法 PE-3 常数失败。

*证明.* 两边平方（均非负）：
$1-\mu/(4L^2)>1-1/(4m\kappa L)\iff \mu/(4L^2)<1/(4m\kappa L)\iff\mu<L/(m\kappa)$。∎

**反例（指定参数）.** $m=L=2$，$G=I$，$\mu=10^{-6}$。
$G=I\succeq10^{-6}I$，故 PE-3$(2,10^{-6})$ 成立；$\kappa=1$；$L/(m\kappa)=1>10^{-6}$。
$$q(\mu)^2=1-\frac{10^{-6}}{16}=\frac{15999999}{16000000},\qquad
\Bigl(1-\frac1{4\cdot2\cdot1\cdot2}\Bigr)=\frac{15}{16},$$
差值 $\frac{999999}{16000000}>0$，即 $q(\mu)=0.99999996875>0.9682458366$。∎
（`numeric-support`：`a2_condition_number`，精确有理数。）

**为何原推导错.** 原文写 “$\lambda_{\max}\ge\tr G/m=L/m$ gives $\mu\ge L/(m\operatorname{cond}(G))$”。
实际得到的是 $\lambda_{\min}=\lambda_{\max}/\operatorname{cond}\ge L/(m\operatorname{cond})$，
即**真实**最小特征值的下界；而 PE-3 只要求 $\mu\le\lambda_{\min}$，两者不能互换。
由于 $q$ 关于 $\mu$ **递减**，把 $\mu$ 换成更大的 $\lambda_{\min}$ 会**加强**结论；
这一步在逻辑上恰好反向。

### 定理 A2-3（修正后可保留的条件数版本）
设 PE-3$(L,\mu)$ 成立，令 $\mu_t:=\lambda_{\min}(G_{t,L})$，$\mu_*:=\inf_{t\ge1}\mu_t$（$\ge\mu>0$），
并**额外**假设 $\kappa:=\sup_{t\ge1}\operatorname{cond}(G_{t,L})<\infty$。则
$$\mu_*\ge\frac{L}{m\kappa},\qquad
\|E_t\|_2\le q(\mu_*)^{\lfloor t/L\rfloor}\|E_0\|_2\le
\Bigl(1-\frac{1}{4m\kappa L}\Bigr)^{\lfloor t/L\rfloor/2}\|E_0\|_2 .$$

*证明.* 由 $\tr G_{t,L}=\sum_{s}\|u_s\|^2=L$ 得 $\lambda_{\max}\ge L/m$。故
$$\lambda_{\min}(G_{t,L})=\frac{\lambda_{\max}}{\operatorname{cond}}\ge\frac{L}{m\operatorname{cond}(G_{t,L})}\ge\frac{L}{m\kappa},$$
对一切 $t$ 成立，取 $\inf$ 得 $\mu_*\ge L/(m\kappa)$。$q$ 关于 $\mu$ 递减，故
$q(\mu_*)\le q(L/(m\kappa))=(1-1/(4m\kappa L))^{1/2}$。再用定理 A2-1 的**逐窗**版本：
第 $k$ 块的窗口下界为 $\mu_{kL+1}\ge\mu_*$，故 $\|B_k\|_2\le q(\mu_*)$，归纳即得。∎

**注（不得用新记号掩盖方向）.** 上式左端的 $\mu_*$ 是**实际**最小特征值的下确界（导出量），
**不是**假设中的 $\mu$；常数 $1/(4m\kappa L)$ 的分子来自 $\tr G=L$，与 $\mu$ 无关。
若只知 $\mu$，唯一正确的推论是**反方向**：

### 命题 A2-4（PE-3 只给条件数的上界）
在定理 A2-1 的假设下，对一切 $t$：$\operatorname{cond}(G_{t,L})\le L/\mu$，故
$\sup_t\operatorname{cond}\le L/\mu<\infty$，且
$$\Bigl(1-\frac{1}{4m\operatorname{cond}(G_{t,L})L}\Bigr)^{1/2}
\le\Bigl(1-\frac{\mu}{4mL^2}\Bigr)^{1/2}\le q(\mu).$$
即 $q$ 的**下界**，不能用于上界 $q$。

*证明.* $\lambda_{\max}\le\tr G=L$，$\lambda_{\min}\ge\mu$，故 $\operatorname{cond}\le L/\mu$。
又 $\kappa\le L/\mu\Rightarrow 1/(4m\kappa L)\ge\mu/(4mL^2)$，两边平方根即得。∎

### A2 结论
主界 (A2.1) 与 eq. (10) **成立并保留**；末句**正式撤回**；可用版本为定理 A2-3
（显式写出 $\mu_*$ 与 $\sup_t\operatorname{cond}(G_{t,L})\le\kappa$），且必须同时报告命题 A2-4 的
反方向事实。

---

## §A3 预算缺口的周期判据与秩

**设定（Theorem 4.2 的伴随族）.** $d\ge1$，$|\tau|<1$，$Q\in O(d)$，$A_1=\tau(Q-I_d)$，$A_2=Q$，
$B_Q=[A_1\ A_2]\in\mathbb R^{d\times2d}$，$p_t=C^{t-1}p_1$，$y_t=B_Qp_t$，
$G_\tau=\begin{pmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{pmatrix}\succ0$，$R=G_\tau^{1/2}$，
$\phi_G(p)=\bigoplus_{m\ge0}(Rp)^{\otimes m}/\sqrt{m!}$，
$W_g=B_QR^{-1}$ 在 degree-one 块上、其余块为 $0$。
记 $\mathcal H=\bigoplus_{m\ge0}(\mathbb R^{2d})^{\otimes m}$，$H_1=\mathbb R^{2d}$ 为 degree-one 块，
$V=\overline{\operatorname{span}}\{\phi_G(p_t)\}$。

**事实.** $\langle\phi_G(p),\phi_G(q)\rangle=e^{p^\top G_\tau q}$；$W_g\phi_G(p)=B_Qp$（degree-one 项）。
$B_Q$ 行满秩（后 $d$ 列为 $Q$，可逆）。

### 引理 A3-1（$\Delta$、极限与周期公式）
(i) $\Delta:=\lim_{N}\|W_g-W_N\|_{\HS}^2=\|W_g\|_{\HS}^2-\sum_{t\ge1}\|r_t\|^2/\kappa_t\ge0$ 存在，且
$\Delta=0\iff W_N\to W_g$（$\HS$）。
(ii) 若轨道周期 $p_{t+P}=p_t$，则 $W_N\to W_gP_V$ 且 $\Delta=\|W_g(I-P_V)\|_{\HS}^2$。

*证明.* (i) 由 Lemma 3.1（账本）$\|W_g-W_N\|^2_{\HS}$ 单调不增且有下界 $0$，且
$\|W_g-W_{t-1}\|^2_{\HS}-\|W_g-W_t\|^2_{\HS}=\|r_t\|^2/\kappa_t$；取极限并用 $W_0=0$ 得
$\Delta=\|W_g\|^2_{\HS}-\sum_t\|r_t\|^2/\kappa_t$。
(ii) 记 $Q_N=P_1\cdots P_N$（$P_t=I-\nu_t\nu_t^*$，$\nu_t=\phi_G(p_t)/\|\phi_G(p_t)\|$），
则 $W_N=W_g(I-Q_N)$。$V$ 有限维（周期轨道只有 $P$ 个不同特征）。每个 $P_t$ 在 $V^\perp$ 上是恒等
（因 $\nu_t\in V$）。令 $R_0:=P_1\cdots P_P$。若存在单位 $v\in V$ 使 $\|R_0v\|=\|v\|$，
则因每个 $P_s$ 是压缩，链条上处处取等；而 $\|P_sz_s\|=\|z_s\|$ 等价于 $\langle z_s,\nu_s\rangle=0$，
此时 $z_{s+1}=P_sz_s=z_s$，故 $z_s\equiv v$，于是 $v\perp\nu_s$ 对所有 $s$ 成立，
即 $v\perp V$，与 $v\in V\setminus\{0\}$ 矛盾。故 $\|R_0v\|<\|v\|$ 对一切 $v\in V\setminus\{0\}$；
$V$ 有限维、单位球紧、范数连续，故 $\|R_0|_V\|<1$。
又 $R_0=I$ 于 $V^\perp$，故 $Q_{kP}=R_0^k\to0\oplus I=P_{V^\perp}$，且一般 $N=kP+r$ 时
$\|Q_N-P_{V^\perp}\|\le\|R_0^k-P_{V^\perp}\|\|Q_r\|\to0$。于是
$W_N=W_g(I-Q_N)\to W_g(I-P_{V^\perp})=W_gP_V$。∎

### 命题 A3-2（正确的一般判据；原“单射”步骤为假）
$$\Delta=0\iff W_g|_{V^\perp}=0\iff V^\perp\subseteq\ker W_g
\iff \operatorname{ran}(W_g^*)\subseteq V .$$
而 $W_g$ 在 degree-one 块上**不是**单射：$W_g=B_QR^{-1}:\mathbb R^{2d}\to\mathbb R^d$，
$\operatorname{rank}B_Q=d$，故 $\ker(W_g|_{H_1})=R\ker B_Q$ 是 $d$ 维的。

*证明.* $\Delta=\|W_g(I-P_V)\|^2_{\HS}$，而 $I-P_V$ 的值域是 $V^\perp$，故 $\Delta=0$ 当且仅当
$W_g$ 在 $V^\perp$ 上为零。$\langle W_gx,z\rangle=\langle x,W_g^*z\rangle$ 给出后者等价于
$W_g^*z\in (V^\perp)^\perp=V$ 对一切 $z$。$\ker(W_g|_{H_1})=\{x_1:B_QR^{-1}x_1=0\}=R\ker B_Q$，
$\dim\ker B_Q=2d-d=d$。∎

**一般陈述的反例（证明步骤错误的实质）.** 取 $\mathcal H=\mathbb R^2$（degree-one 块维数 $2$），
$d=1$，$W_g=(1,0)$（秩 $1=d$，$W_g(x)=x_1$），$V=\operatorname{span}(e_1)$。则
$$W_g(I-P_V)=(1,0)\begin{pmatrix}0&0\\0&1\end{pmatrix}=(0,0),\quad\Delta=0,$$
但 degree-one 块 $=\mathbb R^2\not\subseteq V$；同时 $\operatorname{ran}(W_g^*)=\operatorname{span}(e_1)=V$。
故“$\Delta=0\Rightarrow$ degree-one $\subseteq V$”**作为一般命题为假**（`numeric-support`：`a3_abstract`）。
**注.** 该反例只否定“$W_g$ 支撑在 degree-one、秩 $d$”这一抽象结构下的一般逻辑，
**并未**把它实现为伴随族的某个 $(d,\tau,Q,p_1)$；伴随族的特殊性由定理 A3-3 单独处理。

### 定理 A3-3（伴随族的周期轨道：$V\cap H_1=\{0\}$）
设 $|\tau|<1$，轨道从某项起周期（等价地 $p_t$ 只取有限多个不同值 $p^{(1)},\dots,p^{(P)}$），
$R\succ0$。则
$$V\cap H_1=\{0\}.$$

*证明.* 设 $v=\sum_{i=1}^Pc_i\phi_G(p^{(i)})\in H_1$。对任意 $q\in\mathbb R^{2d}$，
$$\langle v,\phi_G(q)\rangle=\sum_ic_i\,e^{\,q^\top G_\tau p^{(i)}}=\sum_ic_i\,e^{\langle a_i,q\rangle},
\qquad a_i:=G_\tau p^{(i)} .$$
$a_i$ 两两不同（$G_\tau$ 可逆、$p^{(i)}$ 不同）。另一方面 $v=(v_1,0,0,\dots)\in H_1$，故
$$\langle v,\phi_G(q)\rangle=\langle v_1,Rq\rangle=\langle Rv_1,q\rangle ,$$
是 $q$ 的**线性**函数。取 $u$ 使 $\lambda_i:=\langle a_i,u\rangle$ 两两不同且非零（有限多个超平面之外），
令 $g(s):=F(su)=\sum_ic_ie^{\lambda_is}$。$g$ 是 $s$ 的线性函数，故 $g''\equiv0$：
$$\sum_ic_i\lambda_i^2e^{\lambda_is}=0\quad\forall s .$$
函数族 $\{e^{\lambda_is}\}$（$\lambda_i$ 两两不同）线性无关，故 $c_i\lambda_i^2=0$，即 $c_i=0$。
于是 $v=0$。∎

### 推论 A3-4（伴随族周期轨道永不恢复，且原判据空洞）
在定理 A3-3 的条件下：
1. $H_1\subseteq V$ **恒假**（因 $V\cap H_1=\{0\}\ne H_1$）；
2. $\operatorname{ran}(W_g^*)=R^{-1}B_Q^\top\mathbb R^d\subseteq H_1$ 是 $d$ 维非零子空间
   （$B_Q$ 行满秩），故 $\operatorname{ran}(W_g^*)\not\subseteq V$，从而
   $$\Delta=\|W_g\|^2_{\HS}-\|W_gP_V\|^2_{\HS}>0 .$$
   即**伴随族的周期轨道永不恢复算子**，尽管固定点残差 $\|r_t\|\to0$。

*证明.* 1 由定理 A3-3。2：由 $\langle W_gx,z\rangle=\langle x_1,R^{-1}B_Q^\top z\rangle$ 得
$\operatorname{ran}(W_g^*)=\{R^{-1}B_Q^\top z:z\in\mathbb R^d\}\subseteq H_1$，且因 $\operatorname{rank}B_Q=d$，
它是 $H_1$ 中的 $d$ 维非零子空间。若 $\operatorname{ran}(W_g^*)\subseteq V$，则由定理 A3-3
$\operatorname{ran}(W_g^*)\subseteq V\cap H_1=\{0\}$，与非零矛盾。故 $\operatorname{ran}(W_g^*)\not\subseteq V$，
由命题 A3-2 得 $\Delta>0$。∎
（`numeric-support`：`a3_family`，三个周期轨道 $\Delta=1.186,0.067,0.031$；
特征矩阵 $\deg\ge2$ 块列满秩，与 $V\cap H_1=\{0\}$ 一致。）

### A3 结论
- 证明步骤**确定错误**（把 $2d\to d$ 的秩 $d$ 映射当成单射）。
- 一般陈述**为假**（命题 A3-2 的反例：$\Delta=0$、degree-one $\not\subseteq V$）。
- 伴随族的“当且仅当”**空洞地为真**（推论 A3-4：两边恒假），不能作判据；正确判据为
  $\operatorname{ran}(W_g^*)\subseteq V$。充分性 $H_1\subseteq V\Rightarrow\Delta=0$ 仍成立（因
  $V^\perp\subseteq H_{\ge2}\subseteq\ker W_g$）。

---

## §A4 算子极限的维度与常数

### 命题 A4-1（$E_t\in\mathbb R^{1\times2}$；极限是行向量）
在 Proposition 7.1 的设定下（$x_t=\frac{47}{40}-\frac78 5^{-t}$，$p_t=(x_t,x_{t-1})^\top$，
$y_t=x_{t+1}$，$W_\star=(6/5,-1/5)\in\mathbb R^{1\times2}$，$W_0=0$，源归一化投影更新），
$E_t=W_\star-W_t\in\mathbb R^{1\times2}$，且
$$E_t=A_tv^\top+B_tw^\top\ \longrightarrow\ \lambda w^\top
=\Bigl(\tfrac{\lambda}{\sqrt2},-\tfrac{\lambda}{\sqrt2}\Bigr)
=\bigl(0.3444662372\ldots,\,-0.3444662372\ldots\bigr),$$
其中 $v=(1,1)^\top/\sqrt2$，$w=(1,-1)^\top/\sqrt2$，$\lambda=0.4871488244649379\ldots$。

*证明.* (i) 维度：$y_t$ 与 $W_tp_t$ 都是标量，故 $W_t\in\mathbb R^{1\times2}$。
(ii) 坐标递推：$E_t=A_tv^\top+B_tw^\top$，$p_t=\alpha_tv+\beta_tw$，$u_t=p_t/n_t=k_tv+s_tw$
（$k_t=\alpha_t/n_t$，$s_t=\beta_t/n_t$）。由 $v^\top(I-u_tu_t^\top)=s_t^2v^\top-k_ts_tw^\top$、
$w^\top(I-u_tu_t^\top)=-k_ts_tv^\top+k_t^2w^\top$ 得
$$A_t=s_t^2A_{t-1}-k_ts_tB_{t-1},\qquad B_t=k_t^2B_{t-1}-k_ts_tA_{t-1},$$
$A_0=1/\sqrt2$，$B_0=7/(5\sqrt2)$。
(iii) $|A_t|\le s_t^2|A_{t-1}|+s_t|B_{t-1}|\le\sqrt2\,s_t\|E_{t-1}\|_2\le\sqrt2\,s_t\|W_\star\|_2\to0$，
因 $s_t\le\tan\theta_t=\beta_t/\alpha_t\le\beta_t/\alpha_1\to0$（$\beta_t=\frac{7}{10\sqrt2}5^{-(t-1)}$）。
(iv) $B_t$ 单调不减且有上界 $\|W_\star\|_2$：由 $A_{t-1}<0$ 得
$B_t-B_{t-1}=-s_t^2B_{t-1}+k_ts_t|A_{t-1}|\ge0$ 归结为
$k_1^2B_1\ge\rho\sqrt{37}/5$，即 $\frac{169}{218}\cdot0.472269=0.36612\ge0.2\cdot1.21655=0.24331$ ✓
（R01 `proof.md` §4.1 的归纳；常数已用精确有理数复核）。故 $\lambda:=\lim B_t$ 存在且
$\lambda\ge B_1=364/(545\sqrt2)>0$。于是 $E_t\to\lambda w^\top$，分量即 $\pm\lambda/\sqrt2$。∎

（`numeric-support`：`a4_row_vector`，60 位迭代 600 步得
$\lambda=0.487148824464937867947365430251$，与引文 $0.4871488244649378$ 差 $6.8\times10^{-17}$
（即引文截断到 16 位），$\lambda/\sqrt2=0.344466237226213$。）

### 命题 A4-2（$364/(545\sqrt2)$ 与 $\sqrt2$ 的位置）
$|E_1w|=B_1=364/(545\sqrt2)=0.4722694832\ldots$，
$\|E_1\|_2=28\sqrt{109}/545=0.5363827197\ldots$，
$A_1=-196/(545\sqrt2)=-0.2542989\ldots$。且
$$\|E_t\|_2\ge|E_tw|=B_t\ge B_1=\frac{364}{545\sqrt2}\qquad(t\ge1),$$
**无需**再除以 $\sqrt2$。

*证明.* $w$ 单位，故 $|E_tw|\le\|E_t\|_2$ 由 Cauchy–Schwarz。$B_1$ 的精确值：
$k_1^2=169/218$，$k_1s_1=91/218$，
$B_1=k_1^2B_0-k_1s_1A_0=\frac{169}{218}\frac{7}{5\sqrt2}-\frac{91}{218}\frac1{\sqrt2}
=\frac{1183-455}{1090\sqrt2}=\frac{364}{545\sqrt2}$。∎

**R01 内部的一致性.** `statement.md:203` 写 “$B_t\ge B_1=364/545$（在 $w$ 坐标下）”，`:205` 再写
“$\|E_t\|_2\ge B_t/\sqrt2\ge364/(545\sqrt2)$”。两处各错一个 $\sqrt2$、方向相反，故最终不等式正确，
但 $B_1$ 的数值与“除以 $\sqrt2$”的步骤都错。统一写法：$B_1^{(w)}=364/(545\sqrt2)$ 是
$\|E_t\|_2$ 的直接下界，不再除 $\sqrt2$。论文候选稿 (ii) 写 $364/(545\sqrt2)$，**正确**。

### 命题 A4-3（$9/7$ 与 $0.4871\ldots$ 是两个不同对象）
两个伴随矩阵 $C_{9/7}=\begin{pmatrix}-1&-1\\1&0\end{pmatrix}$ 与
$C_{0.487}=\begin{pmatrix}6/5&-1/5\\1&0\end{pmatrix}$ 不相似；也不存在“线性变换 + 时间重标度”
把前者变为后者。

*证明.* 特征多项式分别为 $\lambda^2+\lambda+1$（根 $e^{\pm2\pi i/3}$）与
$\lambda^2-\frac65\lambda+\frac15=(\lambda-1)(\lambda-\frac15)$。相似矩阵有相同特征多项式，故不相似。
时间重标度 $t\mapsto kt$ 只产生子列，由 $C^k$ 驱动，其特征值是原特征值的 $k$ 次幂：
$\{e^{\pm2\pi ik/3}\}$ 仍在单位圆上，而后者有一个模 $1/5$ 的特征值，故仍不可能。∎

两组对象：$9/7$ 属 $x_{t+1}=-x_t-x_{t-1}$ 的 **raw 齐次线性核**（未归一化）与 $3$-周期轨道，
固定点残差 $r_t\to9/7\ne0$；$0.4871\ldots$ 属 $x_{t+1}=\frac65x_t-\frac15x_{t-1}$ 的
**source-normalized** 核与单调轨道，$r_t\to0$ 而 $\|E_t\|\to\lambda>0$。

---

## §A5 固定深度的必要性：真实族反例

### 引理 A5-1（族、核矩阵与固定点）
设 $d=1$，$Q=I$，$|\tau|<1$，$a=1/\sqrt{2(1+\tau)}$，$x_t\equiv a$（即 $x_0=x_1=a$，
$x_{t+1}=\tau(Q-I)x_t+Qx_{t-1}=x_{t-1}$），$p_t=(x_t,x_{t-1})^\top=(a,a)^\top$。则
1. $p_t^\top G_\tau p_t=2a^2(1+\tau)=1$，故 $s_\tau=1$，轨道是 $G_\tau$-单位轨道；
2. $B_Q=[\tau(Q-1),\,Q]=[0,1]$，故 $y_t=B_Qp_t=a$，$C=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，
   $p_{t+1}=Cp_t$，$p_t=(a,a)$ 恒定；
3. 归一化后 $\bar p_t=(a,a)$，$\bar y_t=a$，$\bar\kappa_t=e$，$\ell_t=1$，score
   $\tilde h_{t,s}=\bar p_t^\top G_\tau\bar p_s-\ell_s=1-1=0$，故
   $$L_{t,s}=e^{\tilde h_{t,s}}=1\quad(s\le t),\qquad L=\text{下三角全 1 矩阵};$$
4. 固定点 $Lv^\star=(L-I)\hat y$（$\hat y=a\mathbf 1$）的唯一解为
   $$v^\star_1=0,\qquad v^\star_t=\hat y_{t-1}=a\ (t\ge2),\qquad\text{即 }v^\star=a\,(0,1,1,\dots,1)^\top .$$

*证明.* 1、2 直接代入。3：Definition 4.1 的 prepared token 在单位轨道上满足 $\ell=1$，
score 即内积减 $\ell$。4：第 $t$ 行减第 $t-1$ 行得 $v^\star_t=\hat y_{t-1}$（$t\ge2$），
$v^\star_1=0$；代回第 $t$ 行：$\sum_{s\le t}v^\star_s=\sum_{s<t}\hat y_s$ ✓。∎

**因果性.** token 的每个字段都是 $x_{s-2},x_{s-1},x_s$ 的函数：$p_s=(x_s,x_{s-1})$、
$p_{s-1}=(x_{s-1},x_{s-2})$、$\ell_s=\ell_{s-1}=1$、$\mathrm{flag}_s=\mathbf1\{s=1\}$、$v^0_s=0$。
常数轨道满足原稿的全部因果规定。

### 定理 A5-2（误差公式）
在引理 A5-1 的族中，$\eta=1$、$v^0=0$，第 $\ell$ 层输出满足
$$v^{(\ell)}-v^\star=(I-L)^\ell(v^0-v^\star)=-(I-L)^\ell v^\star,$$
且对 $1\le\ell\le T$、$2\le T$：
$$\bigl[v^{(\ell)}-v^\star\bigr]_T=(-1)^{\ell+1}a\binom{T-2}{\ell}.$$

*证明.* 层映射（候选稿 §6 Step 3，$\eta=1$，$\operatorname{diag}L=I$）为
$v'=v-\bigl(Lv-(L-I)\hat y\bigr)$，即 $v'-v^\star=(I-L)(v-v^\star)$（因 $Lv^\star=(L-I)\hat y$），
迭代 $\ell$ 次即第一式。记 $N$ 为严格下三角全 1 矩阵，则 $I-L=-N$，$(I-L)^\ell=(-1)^\ell N^\ell$，
而
$$(N^\ell)_{ij}=\binom{i-j-1}{\ell-1}\quad(i-j\ge\ell),\qquad 0\ \text{否则}$$
（从 $i$ 到 $j$ 的长度 $\ell$ 严格下降路径数）。故
$$\bigl[v^{(\ell)}-v^\star\bigr]_T=-(-1)^\ell a\sum_{j=2}^{T-\ell}\binom{T-j-1}{\ell-1}
=-(-1)^\ell a\binom{T-2}{\ell}=(-1)^{\ell+1}a\binom{T-2}{\ell},$$
最后一步用曲棍球棒恒等式 $\sum_{m=\ell-1}^{T-3}\binom{m}{\ell-1}=\binom{T-2}{\ell}$
（$m=T-j-1$），并约定 $\binom{n}{k}=0$（$k>n$）。∎

### 推论 A5-3（无固定深度）
1. 对每个固定 $\ell\ge1$ 与 $T=\ell+2$：$\bigl[v^{(\ell)}-v^\star\bigr]_T=(-1)^{\ell+1}a$，
   绝对值恰为 $a$；符号 $(-1)^{\ell+1}$。
2. 对每个 $T$，$\ell=T$ 时 $(I-L)^T=0$（$T\times T$ 严格下三角矩阵幂零指数 $T$），
   故 $v^{(T)}=v^\star$：候选稿 Theorem 4.2 的 $T$ 层精确性成立。
3. 因此不存在与 $T$ 无关的深度 $\ell$ 使 $v^{(T)}=v^\star$ 对一切 $T$ 成立：
   对任意固定 $\ell$，取 $T=\ell+2$ 即得非零误差。

*证明.* 1 由定理 A5-2 与 $\binom{\ell}{\ell}=1$。2 由 $L$ 严格下三角。3 由 1、2。∎
（`numeric-support`：`a5_fixed_depth`，$2\le T\le8$、$1\le\ell\le T-1$ 全部精确有理数匹配
$(-1)^{\ell+1}\binom{T-2}{\ell}$；$T=\ell+2$、$\ell=1..8$ 的 $|error|/a=1$。）

### 注 A5-4（范围，不得越读）
定理 A5-2 是**真实族**（真实 $x_t$、prepared tokens、$v^0=0$、$\eta=1$、source-only 未归一化指数头）
内的**全称**反例，取代原证明的“存在任意初值向量”。它只否定“**精确达到固定点**”：
在 $T=\ell+2$ 处 $\ell$ 层输出为 $v^\star_T\pm a\ne v^\star_T$。
它**不**证明“任何固定层数的预测都不一致”：
- 该族中 $v^\star_T=\hat y_T=a$（残差 $r_T=0$），是最退化的一条轨迹；
- “预测不一致”需对**模型类**（权重、训练、近似）作不同量化，本反例只针对候选稿固定的构造与其权重；
- 层数 $T$ 时预测精确，故失败只发生在 $\ell<T$。

---

## §A 附：数值与证明的边界

`counterexamples.py` 的所有断言分两类：
1. **精确有理数 / 精确整数**：A1-1、A1-3 的计数、A2 的全部不等式、A5 的全部误差
   （`Fraction`）；这些是**可复算的等式/不等式**，但本文的**全称**结论仍由 `proof.md` 的解析论证给出。
2. **60 位数值**：A3 的指数特征和、A4 的 $\lambda$；仅作一致性检查。
   例如 $\lambda$ 的**存在性与正值**由命题 A4-1 的单调有界论证保证，数值只核对到 16–30 位。
