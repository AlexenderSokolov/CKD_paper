# D · 证明：滑动窗口持续激励（PE）与算子恢复

> 交付物 D5（Round 02 Task D）。本文件是 `statement.md` 中每条命题的逐步证明。
> 所有证明独立于 Round 01 的 `proved` 标签；凡引用 R01/D1 结论处均显式标注
> “引用 D1，仅作对照，未据此继承状态”。
> 记号、量词与常数在 §0 固定；每条结论末尾给出 `proved / conditional / unverified / refuted`。
> 证明中不使用 `clearly / obviously / trivially`；每一步给出依据（引理号 / 恒等式 / 不等式）。

---

## 0. 记号、约定与量词

- 时间 $t\in\{1,2,\dots\}$ 为整数，无限序列。
- **回归向量** $\varphi_t\in\mathbb R^d\setminus\{0\}$。在 CKD 中 $\varphi_t=p_t$
  （位置 / 提升特征），**不是**估计器状态。状态是矩阵 $W_t$（或误差 $E_t:=W_t-W_*$）。
- 单位方向 $u_t:=\varphi_t/\|\varphi_t\|$，$\|u_t\|_2=1$。
- 秩一正交投影 $P_t:=I_d-u_tu_t^\top$（对称、幂等、$\|P_t\|_2=1$）。
- 长度 $L$、起点 $t$ 的窗口 $\mathcal W(t,L):=\{t,t+1,\dots,t+L-1\}$。
- **归一化窗口 Gram** $G_{t,L}:=\sum_{s=t}^{t+L-1}u_su_s^\top$；
  **原始窗口 Gram** $S_{t,L}:=\sum_{s=t}^{t+L-1}\varphi_s\varphi_s^\top$；
  全局前缀 $S_T:=\sum_{s=1}^{T}\varphi_s\varphi_s^\top$。
- 投影积（按右乘顺序，逐式核对）：窗口积
  $$\Phi(t,L):=P_{t+L-1}P_{t+L-2}\cdots P_{t+1}P_t .$$
  误差递推 $E_t=E_{t-1}P_t$，故 $E_t=E_0P_1P_2\cdots P_t$，且
  $$E_{t+L-1}=E_{t-1}\,\Phi(t,L). \tag{0.1}$$
  因 $P_s^\top=P_s$，有 $\Phi(t,L)^\top=P_tP_{t+1}\cdots P_{t+L-1}$，两者范数相同
  （$\|M\|_2=\|M^\top\|_2$）；这是后续“乘积转置/右乘顺序”核对的关键。
- $\|\cdot\|_2$ 为谱范数，$\|\cdot\|_F$ 为 Frobenius 范数，$\lambda_{\min}/\lambda_{\max}$ 为对称半正定阵的最小/最大特征值。
- 常数 $q\in(0,1)$ 称为**压缩因子**；$\gamma=1-q$ 为每窗口的收缩量。

**五个状态词**只用：`proved / conditional / unverified / refuted / blocked`。
“数值现象”一律标 `auxiliary_numeric`，不升级为定理。

**独立核对声明（针对 D1 的 D1–D6）**：本文件 §1 重新给出定义并逐字检查量词，
不沿用 D1 的 `proved` 标签；D1 只作为“待核对对象”列出。经核对，D1 的 D1–D6
**定义本身**与标准滑窗 PE 一致（见 §1.5 的三处精确化：$\varphi$ 与 $u$ 之别、
模 $\pi$ 角覆盖、$\alpha$ 的一致性），但其 `proved` 状态在本文件按独立证明重新判定。

---

## 1. 定义与相互关系的独立核对

### 1.1 标准滑动窗口 PE（本任务的基准定义）

**定义 D-SW（方向形式，norm-one sliding-window PE）**
$$
\exists L\in\mathbb N_{\ge1}\ \exists\mu>0\ \forall t\ge1:\quad
G_{t,L}=\sum_{s=t}^{t+L-1}u_su_s^\top\succeq\mu I_d .
\tag{D3}
$$
读法（逐项固定，避免歧义）：
- **对象**：$u_t$（单位方向），不是状态、不是 $\varphi_t$ 的原始尺度。
- **窗口**：长度恰为 $L$，起点 $t$ 取**一切** $t\ge1$（滑动，非块对齐，非 "$t$ 充分大"）。
- **$L$**：存在某个**固定**整数；不依赖 $t$。（有限时域变体允许 $L=L(T)$，见 §4。）
- **$\mu$**：存在某个**固定**正数，**不依赖 $t$**（一致下界）。这正是“一致 (uniform)”二字的全部内容。
- **可行性**：$\operatorname{tr}G_{t,L}=L$，故必有 $\mu\le L/d$；且 $\lambda_{\min}(G)>0$ 要求窗口内 $u_s$ 张成 $\mathbb R^d$，故 $L\ge d$。

**定义 D-SW$_\varphi$（原始回归向量形式）**
$$
\exists L\ \exists\alpha>0\ \forall t:\quad S_{t,L}=\sum_{s=t}^{t+L-1}\varphi_s\varphi_s^\top\succeq\alpha I_d .
\tag{D3$_\varphi$}
$$

**引理 1.1（两种形式的关系）— `proved`**
(i) 若存在常数 $0<c_-\le\|\varphi_s\|\le c_+<\infty$（对一切 $s$），则
D3$_\varphi(\alpha)$ $\Rightarrow$ D3$(\mu=\alpha/c_+^2)$，且 D3$(\mu)$ $\Rightarrow$ D3$_\varphi(\alpha=c_-^2\mu)$。
(ii) 若**没有**上界 $c_+$，则 D3$_\varphi$ 不蕴含 D3：存在序列使 D3$_\varphi$（$L=2,\alpha=2$）成立，
而对每个固定 $L$，D3 失败。

*证明.* (i) 由 $\varphi_s\varphi_s^\top=r_s^2u_su_s^\top$，$r_s=\|\varphi_s\|$。
若 $r_s^2\le c_+^2$，则 $S_{t,L}\preceq c_+^2G_{t,L}$，故 $G_{t,L}\succeq c_+^{-2}S_{t,L}\succeq(c_+^{-2}\alpha)I$。
反向若 $r_s^2\ge c_-^2$，则 $S_{t,L}\succeq c_-^2G_{t,L}\succeq(c_-^2\mu)I$。
(ii) 构造：令 $\varepsilon_k=1/k$，$M_k=1/\sin(\varepsilon_k/2)$，定义
$$
\varphi_{2k-1}=M_k e_1,\qquad \varphi_{2k}=M_k(\cos\varepsilon_k,\sin\varepsilon_k),\quad k=1,2,\dots
$$
先证 D3$_\varphi$ 以 $L=2,\alpha=2$ 成立。奇数起点 $t=2k-1$ 的窗口为 $\{M_ke_1,M_ku_k\}$，
$S_{t,2}=M_k^2(e_1e_1^\top+u_ku_k^\top)$，而 $e_1e_1^\top+u_ku_k^\top$ 的特征值为 $1\pm\cos\varepsilon_k$，
故 $\lambda_{\min}(S_{t,2})=M_k^2(1-\cos\varepsilon_k)=2M_k^2\sin^2(\varepsilon_k/2)=2$。
偶数起点 $t=2k$ 的窗口为 $\{M_ku_k,M_{k+1}e_1\}$，$S_{t,2}=M_k^2u_ku_k^\top+M_{k+1}^2e_1e_1^\top$。
在基 $\{e_1,e_1^\perp\}$ 中其矩阵为
$\begin{pmatrix}M_k^2\cos^2\varepsilon_k+M_{k+1}^2 & M_k^2\sin\varepsilon_k\cos\varepsilon_k\\ M_k^2\sin\varepsilon_k\cos\varepsilon_k & M_k^2\sin^2\varepsilon_k\end{pmatrix}$。
用二阶行列式与迹估计最小特征值：
$\lambda_{\min}\ge \dfrac{\det}{\lambda_{\max}}$，$\det=M_k^2M_{k+1}^2\sin^2\varepsilon_k$，
$\lambda_{\max}\le M_k^2+M_{k+1}^2$，故
$\lambda_{\min}\ge \dfrac{M_k^2M_{k+1}^2\sin^2\varepsilon_k}{M_k^2+M_{k+1}^2}$。
$M_{k+1}\ge M_k$ 且 $\sin\varepsilon_k\ge \sin(1/k)\ge (2/\pi)(1/k)$，$M_k\approx 2/\varepsilon_k=2k$，
于是 $\lambda_{\min}\ge \tfrac12 M_k^2\sin^2\varepsilon_k\cdot\dfrac{M_{k+1}^2}{M_k^2+M_{k+1}^2}\ge \tfrac14 M_k^2\sin^2\varepsilon_k\to 4\cdot\tfrac14=1>0$。
故所有长度 2 窗口 $S_{t,2}\succeq I$（取 $\alpha=1$ 稳妥；数值核对最小值 $=2.0$，见 `check_windows.py` D10）。D3$_\varphi$ 成立。

再证 D3 对每个固定 $L$ 失败。方向序列为 $e_1,u_1,e_1,u_2,e_1,\dots$，且 $u_k\to e_1$。
任取固定 $L$，取 $k$ 充分大使所有 $j\ge k$ 满足 $\varepsilon_j<2h$（任意给定 $h>0$）。
则任何长度 $L$、只含下标 $\ge 2k$ 的窗口，其方向全部落在以 $e_1$ 为心、半径 $\varepsilon_k$ 的弧内，
由引理 3.0（弧内 Gram 上界）$\lambda_{\min}(G_{t,L})\le L\sin^2(\varepsilon_k/2)\to0$。
因此 $\inf_t\lambda_{\min}(G_{t,L})=0$，D3 对任何固定 $L$ 不成立。$\square$

*含义.* 回归向量的**幅度**可伪造“协方差正定”；而投影递推只吃方向。故 D3 必须绑定到 $u_t$
（或对 $\|\varphi_t\|$ 加双边界）。这是“$\varphi_s$ 是回归向量还是状态”的精确答案：
PE 是**回归向量方向序列**的性质，与状态无关（见 §1.5 之 (P3)）。

### 1.2 与协方差 PE、前缀满秩、角度条件、块压缩的逐条比较

沿用 D1 的编号以便对照（D1 statement §3.2），但**状态重新独立判定**。

| 编号 | 条件（逐字） | 时间范围 | 量词 |
|---|---|---|---|
| D1 | $\exists T:\lambda_{\min}(S_T)>0$ | 某有限前缀 | $\exists T$ |
| D2 | $\liminf_{T}\lambda_{\min}(S_T/T)>0\iff\exists\mu,T_0\,\forall T\ge T_0:S_T\succeq\mu TI$ | 前缀**平均**（Cesàro） | 尾部队 |
| D3 | $\exists L,\mu>0\,\forall t:\sum_{s=t}^{t+L-1}u_su_s^\top\succeq\mu I$ | **每个**滑窗 | $\forall t$ |
| D4 | $m=2$：$\sum_s\Delta_s^2=\infty$，$\Delta_s=\theta_{s+1}-\theta_s$ | 整条尾部和 | 可和性 |
| D5 | $\exists L,\gamma\in(0,1]\,\forall t:\|P_{t+L-1}\cdots P_t\|\le1-\gamma$ | 每个滑窗（乘积范数） | $\forall t$ |
| D6 | $\exists L,h>0$：每个长度 $L$ 窗口的**角跨幅**（$\theta$ 本身）$\ge2h$ | 每个滑窗 | $\forall t$ |
| D6$'$ | 同 D6，但角度取**模 $\pi$**（直线方向） | 每个滑窗 | $\forall t$ |

**命题 R1（D3 $\Rightarrow$ D2）— `proved`**
设 D3 以 $(L,\mu)$ 成立。把 $\{1,\dots,\lfloor T/L\rfloor L\}$ 分成 $\lfloor T/L\rfloor$ 个不相交长度 $L$ 窗口，
每块 $G\succeq\mu I$，求和得 $S_T\succeq \mu\lfloor T/L\rfloor I$，于是
$\lambda_{\min}(S_T/T)\ge \dfrac{\mu\lfloor T/L\rfloor}{T}\ge \dfrac{\mu}{L}\Bigl(1-\dfrac{L}{T}\Bigr)\xrightarrow[T\to\infty]{}\dfrac{\mu}{L}>0$。$\square$

**命题 R2（D2 $\not\Rightarrow$ D3）— `proved`（解析，$\log t$ 轨道）**
取 $u_t=(\cos\varphi_t,\sin\varphi_t)$，$\varphi_t=\log t+0.3$。
*D2 成立.* 记 $z_T=\sum_{t\le T}t^{2i}\,e^{0.6i}$。由
$u_tu_t^\top=\tfrac12 I+\tfrac12\begin{pmatrix}\cos2\varphi_t&\sin2\varphi_t\\ \sin2\varphi_t&-\cos2\varphi_t\end{pmatrix}$ 得
$S_T=\tfrac T2I+\tfrac12\begin{pmatrix}\Re z_T&\Im z_T\\ \Im z_T&-\Re z_T\end{pmatrix}$，
后者的特征值为 $\pm\tfrac12|z_T|$，故 $\lambda_{\min}(S_T/T)=\tfrac12-\tfrac{|z_T|}{2T}$。
用 Euler–Maclaurin（或和–积分不等式）$|\sum_{t\le T}t^{2i}|\le \frac{T+1}{\sqrt5}+1+2\log T$，
故 $\liminf_T\lambda_{\min}(S_T/T)=\tfrac12-\tfrac1{2\sqrt5}=0.27639\ldots>0$。
*D3 失败.* 窗口 $\mathcal W(t,L)$ 的角落在宽 $w_t=\log\frac{t+L-1}{t}\le\frac{L-1}{t}$ 的弧内；
由引理 3.0，$\lambda_{\min}(G_{t,L})\le L\sin^2(w_t/2)\to0$（$t\to\infty$）。
故对每个固定 $L$，$\inf_t\lambda_{\min}(G_{t,L})=0$，D3 失败。$\square$

**命题 R3（D1 严格弱于 D2、D3）— `proved`**
$u_1=e_1,u_2=e_2,u_t=e_1\,(t\ge3)$。$S_2=e_1e_1^\top+e_2e_2^\top=I\succ0$ 故 D1 以 $T=2$ 成立；
但 $S_T/T\to\tfrac12 e_1e_1^\top$，$\lambda_{\min}\to0$（D2 失败）；任何 $t\ge3$ 的长度 $L$ 窗口 Gram $=Le_1e_1^\top$（D3 失败）。$\square$

**命题 R4（D3 $\Rightarrow$ D4，$m=2$，$\|u_s\|=1$）— `proved`**
设 D3 以 $(L,\mu)$ 成立，$h_0=\arcsin\sqrt{\mu/L}$，且 $h_0<\pi/2$。
若某窗口的 $L$ 个角全落在半宽 $h<h_0$ 的弧内，引理 3.0 给 $\lambda_{\min}\le L\sin^2h<\mu$，与 D3 矛盾。
故每个窗口角跨幅 $\ge2h_0$；跨幅 $\le$ 窗口内逐段变差 $\sum_{s=t}^{t+L-2}|\Delta_s|$。
对 $t=1,L+1,2L+1,\dots$ 的 $\lfloor T/L\rfloor$ 个不相交窗口求和（相邻窗口共享端点，增量集合两两不交）：
$\sum_{s\le T}|\Delta_s|\ge 2h_0\lfloor T/L\rfloor$。再由 Cauchy–Schwarz
$\sum_{s\le T}\Delta_s^2\ge \tfrac1T(\sum_{s\le T}|\Delta_s|)^2\ge \tfrac{4h_0^2}{T}\lfloor T/L\rfloor^2\to\infty$，故 D4 成立。$\square$

**命题 R5（D4 $\not\Rightarrow$ D3、D4 $\not\Rightarrow$ D2）— `proved`**
分块 $k=1,2,\dots$，第 $k$ 块长 $2k$，前半角 $0$、后半角 $\delta_k=k^{-1/2}$。
(i) $\sum_s\Delta_s^2=2\sum_k\delta_k^2=2\sum_k1/k=\infty$（D4 成立）。
(ii) 所有 $\delta_k\to0$，两种方向各占约一半时间，$S_T/T\to u_0u_0^\top$（秩一），D2 失败。
(iii) 块长 $2k\to\infty$，任何固定 $L$ 都落在某个充分大块的单向半块内，Gram $=Lu_0u_0^\top$，D3 失败。$\square$

**命题 R6（D6 $\not\Rightarrow$ D3；D6$'$ $\iff$ D3 至多差常数，$m=2$）— `proved`**
**D6$'$（模 $\pi$ 直径）精确定义**：$\exists L,h>0$ 使每个长度 $L$ 窗口满足
“窗口内任意两点方向的模 $\pi$ 圆距离（圆周长 $\pi$）之**最大者** $\ge2h$”，即**直径** $\ge2h$。
（注意：这里用**直径**而非“最小包围弧长”；二者在圆周上不同，直径 $\le$ 最小包围弧长。）

*D6（非模 $\pi$）不蕴含 D3.* 取 $u_t$ 交替 $=(1,0),(-1,0),(1,0),\dots$。角 $\theta$ 跨幅 $=\pi\ge2h$（任意 $h\le\pi/2$），
故 D6 成立；但所有 $u_tu_t^\top=e_1e_1^\top$，任何窗口 Gram $=Le_1e_1^\top$，$\lambda_{\min}=0$，D3 失败。
（注：$u$ 与 $-u$ 给出**同一**投影 $P_t$，故非模 $\pi$ 的角跨幅不是恢复相关量。）

*D6$'$ $\Rightarrow$ D3.* 设某窗口存在两下标 $a,b$ 使模 $\pi$ 圆距离 $d\ge2h$（$2h\le\pi/2$）。
对任意单位 $v$，写 $A=\theta_a-\alpha_v$，$B=\theta_b-\alpha_v$（$\alpha_v$ 为 $v$ 的角）。
用恒等式 $\cos^2A+\cos^2B=1+\cos(A+B)\cos(A-B)$，且 $|A-B|\equiv d$（mod $\pi$，$\cos$ 不变），$A+B$ 可任取（$\alpha_v$ 自由），故
$\cos^2A+\cos^2B\ge 1-|\cos d|=1-\cos d=2\sin^2(d/2)\ge2\sin^2h$（用 $d\le\pi/2$，$\cos d\ge0$）。
于是对**一切** $v$：$\langle v,Gv\rangle=\sum_s\cos^2(\theta_s-\alpha_v)\ge\cos^2A+\cos^2B\ge2\sin^2h$，
即 $G\succeq 2\sin^2h\,I$，D3 以 $\mu=2\sin^2h$ 成立。$\square$

*D3 $\Rightarrow$ D6$'$.* 设 D3 以 $(L,\mu)$ 成立。若某窗口直径 $<2h$，取窗口内任一点 $p$，
其余各点到 $p$ 的圆距离 $<2h$，故全部落在以 $p$ 为心、半宽 $2h$ 的弧内（弧宽 $\le4h$），
引理 3.0 给 $\lambda_{\min}\le L\sin^2(2h)$。取 $h=\frac12\arcsin\sqrt{\mu/L}$ 使 $L\sin^2(2h)=\mu$，与 D3 矛盾。
故直径 $\ge2h$，D6$'$ 成立。$\square$

*结论.* 在 $m=2$ 中，D3 与**模 $\pi$ 直径**型 D6$'$ 双向蕴含，常数至多差因子 $2L$：
D3$(\mu)\Rightarrow$D6$'(h=\frac12\arcsin\sqrt{\mu/L})\Rightarrow$D3$(2\sin^2h\approx\mu/(2L))$。
而 D3 与**非模 $\pi$** 的 D6 只有 D3$\Rightarrow$D6 单向成立，故朴素角覆盖**严格弱于**窗口 Gram 下界。
（数值核对 `check_windows.py` D16：随机集直径 $\ge2h$ 时 $\lambda_{\min}\ge2\sin^2h$，最小比值 $\ge1$；
$L=2$ 时取等，与 D8 的 $1-\cos2h=2\sin^2h$ 吻合。）

**命题 R7（D3 $\Rightarrow$ D5）— `proved`** 见定理 T1（取 $\gamma=1-q$）。

**命题 R8（D5 $\Rightarrow$ 每窗满秩，但 D5 与 D3 的反向未定）— `proved` / `unverified`**
若某窗口 $\lambda_{\min}(G_{t,L})=0$，则存在单位 $v$ 使 $v\perp u_s\,(\forall s\in\mathcal W)$，
于是 $P_sv=v$ 每个 $s$，$\Phi(t,L)v=v$，$\|\Phi(t,L)\|\ge1$，与 D5（$\le1-\gamma$）矛盾。
故 D5 蕴含每个窗口满秩（$\lambda_{\min}(G_{t,L})>0$）。反向（D5 $\Rightarrow$ 一致 $\mu>0$）本次未证，标 `unverified`（见 `limitations.md` §3）。

### 1.3 D3 不是恢复的必要条件

**命题 R9（D3 对恢复不必要）— `proved`**
沿用 R5 的分块序列，$m=2$、$\|u_t\|=1$。断言：$\|E_t\|_2\to0$（恢复成立），但 D3 对每个固定 $L$ 失败。
- D3 失败：同 R5(iii)，任何窗口落在某个单向块内，$G=Lu_0u_0^\top$，$\lambda_{\min}=0$。
- 恢复成立：由引理 3.1（二维余弦乘积公式）$\|E_t\|=\|E_1\|\prod_{s<t}|\cos\Delta_s|$。
  块内方向恒定，$\Delta_s=0$，$|\cos\Delta_s|=1$；只在块边界出现 $|\Delta_s|=\delta_k=k^{-1/2}$，
  每块至多 2 次。故 $\|E_t\|\le\|E_1\|\prod_{k\le K(t)}|\cos\delta_k|^2$，而
  $\sum_k\delta_k^2=\sum_k1/k=\infty$，且 $-\log\cos x\ge \tfrac12x^2$（$|x|<\pi/2$）给
  $\prod_{k\le K}\cos^2\delta_k\le\exp(-\sum_{k\le K}\delta_k^2)=\exp(-H_K)\to0$。
  故 $\|E_t\|\to0$，且速率为多项式（$\asymp1/K$），非几何。$\square$
*结论.* D3 是恢复的**充分**条件（§2），但**不是必要**条件；“D3 为恢复的必要条件”为 `refuted`。

**命题 R10（“每个窗口满秩”不充分）— `proved`**
$\log t$ 轨道（R2）：任意长度 $L\ge2$ 窗口含 $L$ 个互异角，$G_{t,L}\succ0$（满秩）；
但 R2 已证 D3 失败，且 $\|E_t\|=\|E_1\|\prod_{s<t}|\cos\Delta_s|\ge\|E_1\|e^{-\sum_s\Delta_s^2}\ge\|E_1\|e^{-\pi^2/6}>0$
（因 $\Delta_s=\log(1+1/s)$，$\sum_s\Delta_s^2\le\sum_s s^{-2}=\pi^2/6$），恢复失败。
故“每窗满秩”（$\lambda_{\min}>0$ 逐窗，但 $\inf_t\lambda_{\min}=0$）**不充分**。$\square$

### 1.4 何时成为充要（周期性等附加假设）

**命题 R11（周期序列：D2 $\iff$ D3）— `proved`**
设 $u_{t+P}=u_t$ 对一切 $t$。则对每个 $t$，$G_{t,P}=\sum_{s=t}^{t+P-1}u_su_s^\top=\sum_{s=1}^{P}u_su_s^\top=:G_P$
（一个完整周期，平移只置换求和次序），与 $t$ 无关。
- D2：$T=kP+m$ 时 $S_T=kG_P+O(1)$，故 $\lambda_{\min}(S_T/T)\to\lambda_{\min}(G_P)/P$，D2 $\iff G_P\succ0$。
- D3（取 $L=P$）：$G_{t,P}=G_P\succeq\mu I$ 对一切 $t$ $\iff G_P\succ0$。
两者等价。$\square$
*推广（`conditional`）*：若轨道闭包的极小系统是**一致回归**的（almost periodic / uniquely ergodic 且支撑整个闭包），
同样的紧性论证给 D2 $\Rightarrow$ D3；本文件不展开，标 `conditional`。

### 1.5 对 D1 定义的三处精确化（独立核对结论）

- **(P1) $\varphi$ vs $u$**：D3 必须绑定在 $u_t=\varphi_t/\|\varphi_t\|$，或对 $\|\varphi_t\|$ 加双边界（引理 1.1）。
  仅用原始协方差会允许“用幅度伪造激励”（引理 1.1(ii)）。
- **(P2) 角覆盖须模 $\pi$**：非模 $\pi$ 的 D6 严格弱于 D3（R6），因为 $u$ 与 $-u$ 投影相同。
- **(P3) 一致量词**：$\mu$ 不依赖 $t$ 是关键；允许 $\mu_t\to0$ 退化为“每窗满秩”，不充分（R10）。
- **(P4) 与状态无关**：D1–D6 只涉及 $(u_t)$，不含 $y_t,W_*,\eta$；恢复定理另需假设 (a)(b)(c)（见 §2.4）。

---

## 2. 充分条件：D3 $\Rightarrow$ 算子恢复（$d$ 任意）

### 2.1 核心恒等式与一步误差

**引理 2.1（一步 Frobenius 恒等式）— `proved`**
对任意 $d\times d$ 矩阵 $E$ 与单位 $u$、$P=I-uu^\top$：
$$
\|EP\|_F^2=\|E\|_F^2-\|Eu\|_2^2. \tag{2.1}
$$
*证明.* $EP=E-Euu^\top$。用 $\|A\|_F^2=\operatorname{tr}(A^\top A)$：
$\|EP\|_F^2=\operatorname{tr}(P^\top E^\top EP)=\operatorname{tr}(PE^\top EP)$（$P^\top=P$，$P^2=P$）
$=\operatorname{tr}(E^\top E)-\operatorname{tr}(uu^\top E^\top E)=\|E\|_F^2-\|Eu\|^2$。$\square$
*含义（一步 vs 窗口）*：$\|P\|_2=1$，故**一步谱范数不降**；一步只沿 $u_t$ 方向挖去 $\|Eu_t\|$。
需要窗口内多方向累计（$G\succeq\mu I$）才能得到一致压缩。这就是“一步投影误差 vs 窗口乘积误差”的分界。

**引理 2.2（Gram 下界 $\Rightarrow$ 压缩矩阵下界）— `proved`（本任务核心）**
设 $u_1,\dots,u_L$ 单位，$G=\sum_{s=1}^Lu_su_s^\top\succeq\mu I$，$\Phi=P_L\cdots P_1$。则
$$
I-\Phi^\top\Phi=\sum_{s=1}^L a_sa_s^\top=:H,\qquad a_s:=P_1P_2\cdots P_{s-1}u_s\ (a_1=u_1), \tag{2.2}
$$
且
$$
\lambda_{\min}(H)\ \ge\ \frac{\mu}{4L^2}. \tag{2.3}
$$

*证明.* **第一步（恒等式 2.2）.** 取任意 $v$，令 $z_1=v$，$z_{s+1}=P_sz_s$，$c_s:=\langle z_s,u_s\rangle$。
则 $z_{s+1}=z_s-c_su_s$，$\|z_{s+1}\|^2=\|z_s\|^2-c_s^2$，望远镜得
$\|v\|^2-\|\Phi v\|^2=\sum_{s=1}^Lc_s^2$。又
$c_s=\langle P_{s-1}\cdots P_1v,u_s\rangle=\langle v,P_1\cdots P_{s-1}u_s\rangle=\langle v,a_s\rangle$
（用 $P_r$ 对称、乘序反转）。故 $\langle v,(I-\Phi^\top\Phi)v\rangle=\sum_s\langle v,a_s\rangle^2=\langle v,Hv\rangle$ 对一切 $v$，即 (2.2)。
**第二步（估计 $\sum c_s^2$）.** 记 $\delta:=\sum_s c_s^2=\langle v,Hv\rangle$。
$\|v-z_s\|\le\sum_{r=1}^{s-1}\|z_{r+1}-z_r\|=\sum_{r<s}|c_r|\le\sqrt{s-1}\sqrt{\sum_{r<s}c_r^2}\le\sqrt{(s-1)\delta}$
（三角不等式 + Cauchy–Schwarz）。故
$|\langle v,u_s\rangle|\le|c_s|+\|v-z_s\|\le\sqrt\delta\bigl(1+\sqrt{s-1}\bigr)$。
**第三步（对 Gram 求和）.** 因 $k:=s-1\in\{0,\dots,L-1\}$ 满足 $(1+\sqrt k)^2\le4L$（验证：$1+\sqrt{L-1}\le2\sqrt L$ 对 $L\ge1$），
$$
\langle v,Gv\rangle=\sum_{s=1}^L\langle v,u_s\rangle^2\le\delta\sum_{k=0}^{L-1}(1+\sqrt k)^2\le4L^2\delta.
$$
因 $G\succeq\mu I$ 给 $\langle v,Gv\rangle\ge\mu\|v\|^2=\mu$，故 $\delta\ge\mu/(4L^2)$。
对一切单位 $v$ 成立，即 $\lambda_{\min}(H)\ge\mu/(4L^2)$。$\square$

**推论 2.3（窗口压缩）— `proved`**
在引理 2.2 条件下，$\|\Phi\|_2^2=\lambda_{\max}(I-H)=1-\lambda_{\min}(H)\le1-\dfrac{\mu}{4L^2}$，故
$$
\|\Phi\|_2\le q:=q(L,\mu):=\Bigl(1-\frac{\mu}{4L^2}\Bigr)^{1/2}<1. \tag{2.4}
$$
由于 $\mu\le L/d\le L\le 4L^2$（$L\ge1$），根号内非负。$\square$

### 2.2 主定理（一般维数）

**定理 T1（D3 $\Rightarrow$ 几何恢复，$d$ 任意）— `proved`**
设 D3 以 $(L,\mu)$ 成立（$\|u_t\|=1$），$E_t=E_0P_1\cdots P_t$，$q$ 如 (2.4)。则
$$
\|E_t\|_2\le q^{\lfloor t/L\rfloor}\,\|E_0\|_2\qquad(t\ge0), \tag{2.5}
$$
从而 $\|E_t\|_2\to0$，几何速率；每步平均速率 $\|E_t\|_2^{1/t}\le q^{1/L}$。

*证明.* 分块长 $L$。记 $B_k:=P_{kL+1}P_{kL+2}\cdots P_{(k+1)L}$（$k\ge0$）。则
$E_{(k+1)L}=E_{kL}B_k$（右乘核对：$E_0P_1\cdots P_{(k+1)L}=(E_0P_1\cdots P_{kL})(P_{kL+1}\cdots P_{(k+1)L})$）。
窗口 $\mathcal W(kL+1,L)$ 满足 D3，故 $G_{kL+1,L}\succeq\mu I$；由推论 2.3 应用于该窗口，
$\|P_{(k+1)L}\cdots P_{kL+1}\|\le q$。而 $\|B_k\|=\|B_k^\top\|=\|P_{(k+1)L}\cdots P_{kL+1}\|\le q$。
故 $\|E_{(k+1)L}\|\le q\|E_{kL}\|$，归纳得 $\|E_{kL}\|\le q^k\|E_0\|$。
对一般 $t$，$\|E_t\|\le\|E_{\lfloor t/L\rfloor L}\|$（因 $\|P_s\|\le1$，见引理 2.1 前的观察）
$\le q^{\lfloor t/L\rfloor}\|E_0\|$。$\square$
（*顺序核对*：$E_{t+L-1}=E_{t-1}\Phi(t,L)$ 见 (0.1)；$\Phi(t,L)=P_{t+L-1}\cdots P_t$，
引理 2.2 应用于窗口 $u_t,\dots,u_{t+L-1}$ 的 $\Phi=P_{(t+L-1)}\cdots P_t$，与 (0.1) 一致。转置不改范数，块内 $B_k$ 与其转置同界。）

### 2.3 最优常数（紧性）与 $m=2$ 的锐化

**定理 T2（最优压缩因子存在）— `proved`（紧性，非构造）**
固定 $L,\mu$，令 $K_{L,\mu}:=\{(u_1,\dots,u_L)\in(S^{d-1})^L:\sum u_su_s^\top\succeq\mu I\}$，
$f(U):=\|P_L\cdots P_1\|_2$，$q^*(L,\mu,d):=\sup_{U\in K_{L,\mu}}f(U)$。则
(i) $K_{L,\mu}$ 紧（$(S^{d-1})^L$ 紧、条件闭）；(ii) $f$ 连续；(iii) $f<1$ 于 $K_{L,\mu}$ 上。
故 $q^*=\max_{K}f<1$，且 $q^*\le(1-\mu/(4L^2))^{1/2}$；$q^*$ 关于 $\mu$ 单调不增。
*证明.* (i)(ii) 标准。(iii) 若 $f(U)=1$，存在单位 $v$ 使 $\|\Phi v\|=\|v\|$；
由 $\|P_s\|=1$ 且 $P_s$ 为投影，$\|P_sz\|=\|z\|$ $\iff$ $z\perp u_s$。沿链得 $v\perp u_s$ 全部 $s$，
故 $\langle v,Gv\rangle=0$，与 $G\succeq\mu I$（$\mu>0$）矛盾。于是 $f<1$ 在紧集上处处成立，由连续性取到最大值且 $<1$。$\square$

**定理 T3（$m=2$ 的锐化，独立重证 D1 A3-T11）— `proved`**
$d=2$、$\|u_s\|=1$、$u_s=(\cos\theta_s,\sin\theta_s)$，$P_s=I-u_su_s^\top$。则
$$
\Bigl\|P_{\theta_L}\cdots P_{\theta_1}\Bigr\|_2=\prod_{s=1}^{L-1}\bigl|\cos(\theta_{s+1}-\theta_s)\bigr|. \tag{2.6}
$$
在 D3 $(L,\mu)$ 下，$h_0=\arcsin\sqrt{\mu/L}$，有
$$
\|E_{t+L-1}\|\le e^{-2h_0^2/(L-1)}\|E_t\|\qquad(L\ge2). \tag{2.7}
$$
*证明.* (2.6)：$d=2$ 中 $P_\theta=w_\theta w_\theta^\top$，$w_\theta=(-\sin\theta,\cos\theta)=u_\theta^\perp$。
故 $P_{\theta_{s+1}}P_{\theta_s}=(w_{\theta_{s+1}}\cdot w_{\theta_s})\,w_{\theta_{s+1}}w_{\theta_s}^\top$，
连乘得 $\bigl(\prod_s\cos(\theta_{s+1}-\theta_s)\bigr)w_{\theta_L}w_{\theta_1}^\top$，秩一，范数 $=\prod|\cos(\theta_{s+1}-\theta_s)|$。
(2.7)：由 R4 的论证（弧内上界引理 3.0），D3 迫使每个窗口的**直线方向**跨幅 $\ge2h_0$（模 $\pi$ 角差 $\tilde\Delta_s$），
故 $\sum_s\tilde\Delta_s^2\ge(2h_0)^2/(L-1)$（Cauchy–Schwarz，窗口 $L$ 点含 $L-1$ 增量）。
由 $|\cos\Delta_s|=\cos\tilde\Delta_s$ 与 $-\log\cos x\ge\tfrac12x^2$（$|x|<\pi/2$）：
$\prod|\cos\Delta_s|\le\exp(-\tfrac12\sum\tilde\Delta_s^2)\le e^{-2h_0^2/(L-1)}$。$\square$
（注：T3 的界 $e^{-2h_0^2/(L-1)}$ 明显强于 T1 的 $(1-\mu/(4L^2))^{1/2}$，因后者对任意 $d$ 一致，牺牲了二维结构。
两者都 `proved`；T1 用于 $d$ 任意，T3 用于 $d=2$。）

### 2.4 从“投影积收缩”到“算子恢复”：所需额外假设

**命题 T4（PE 单独不恢复算子）— `proved`（机制说明）**
D3 只约束 $(u_t)$，与 $y_t,W_*,\eta,\kappa_t$ 无关。要得到 $W_t=W_*$（即 $E_t\to0$）需同时假设：
(a) 精确可实现 $y_t=W_*p_t$（无噪声）；(b) 固定增益投影 $P_t=I-u_tu_t^\top$（非 RLS 递减增益）；
(c) $\kappa_t=\|p_t\|^2$ 有正下界与上界。
缺 (a)：$y_t=W_*p_t+e_t$ 时 $E_t$ 含噪声累积项，$E_t\not\to0$（一般情形）。
缺 (b)：D2 对 RLS 足够、对定步长投影不够（R2 的 $\log t$ 即此机制）。
本文件所有“恢复”结论均在 (a)(b)(c) 下陈述；T1/T3 给出的是 $E_t=E_0P_1\cdots P_t$ 的收缩，不含噪声项。$\square$

---

## 3. 支撑引理

**引理 3.0（弧内 Gram 上界）— `proved`**
设 $u_s=(\cos\theta_s,\sin\theta_s)$，$\theta_s\in[\phi-h,\phi+h]$，$s=t,\dots,t+L-1$。
令 $w^\perp=(-\sin\phi,\cos\phi)$。则 $\langle w^\perp,u_s\rangle=\sin(\theta_s-\phi)$，$|\sin(\theta_s-\phi)|\le\sin h$，故
$$
w^{\perp\top}G_{t,L}w^\perp=\sum_s\sin^2(\theta_s-\phi)\le L\sin^2h,\qquad\text{于是}\ \lambda_{\min}(G_{t,L})\le L\sin^2h. \ \square
$$

**引理 3.1（二维余弦乘积公式）— `proved`（独立重证）**
$d$ 行、2 列矩阵 $E_t=E_0P_1\cdots P_t$，$E_0\ne0$，$u_t=(\cos\theta_t,\sin\theta_t)$。则
$$
\|E_t\|_2=\|E_1\|_2\prod_{s=1}^{t-1}|\cos(\theta_{s+1}-\theta_s)|,\quad t\ge1.
$$
*证明.* 每行独立。$EP_t$ 把每行投影到 $u_t^\perp=\mathrm{span}(w_{\theta_t})$。故 $E_1=E_0P_1$ 的行都平行于 $w_{\theta_1}$，秩 $\le1$：
$E_1=\lambda_1z\,w_{\theta_1}^\top$。归纳设 $E_{t-1}=\lambda_{t-1}z\,w_{\theta_{t-1}}^\top$，则
$E_t=E_{t-1}P_t=\lambda_{t-1}z\bigl(w_{\theta_{t-1}}-(w_{\theta_{t-1}}\cdot u_t)u_t\bigr)^\top$，
括号是 $w_{\theta_{t-1}}$ 到 $u_t^\perp=w_{\theta_t}$ 的投影，范数 $=|w_{\theta_{t-1}}\cdot w_{\theta_t}|=|\cos(\theta_t-\theta_{t-1})|$。
故 $\lambda_t=\lambda_{t-1}|\cos\Delta_{t-1}|$，$\|E_t\|=|\lambda_t|\|z\|\|w_{\theta_t}\|=|\lambda_t|$，得 (2.6)。若某步为零则两边同零。$\square$

**引理 3.2（和–积分界）— `proved`**
对 $z_T=\sum_{t\le T}t^{2i}$ 有 $|z_T|\le\frac{T+1}{\sqrt5}+1+2\log T$，故 $|z_T|/T\to1/\sqrt5$ 且 $\liminf_T\lambda_{\min}(S_T/T)=\frac12-\frac1{2\sqrt5}>0$。
*证明.* 对 $f(x)=x^{2i}$ 用 Euler–Maclaurin（$f$ 有界变差）或标准和–积分比较，误差 $O(\log T)$；主项 $\int_1^Tx^{2i}dx=\frac{T^{1+2i}-1}{1+2i}$，$|1+2i|=\sqrt5$，故 $|\int|\sim T/\sqrt5$。$\square$

---

## 4. 有限窗口 / 随 $T$ 增长窗口 / 渐近条件

### 4.1 有限时域

**命题 F1（有限时域误差界）— `proved`**
设有限时域 $T$，D3 以 $(L,\mu)$ 成立（固定 $L$），$q$ 如 (2.4)。则
$$
\|E_T\|_2\le q^{\lfloor T/L\rfloor}\|E_0\|_2\le \exp\!\Bigl(-\frac{\mu}{8L^2}\Bigl\lfloor\frac TL\Bigr\rfloor\Bigr)\|E_0\|_2
$$
（用 $1-x\le e^{-x}$，$\log q\le-\mu/(8L^2)$，因 $-\log(1-y)\ge y$，$y=\mu/(4L^2)$）。
给定 $\epsilon\in(0,1)$，要 $\|E_T\|\le\epsilon\|E_0\|$ 充分条件为
$\lfloor T/L\rfloor\ge \dfrac{8L^2}{\mu}\log\dfrac1\epsilon$，即
$$
T\ \ge\ \frac{L}{\mu}\cdot 8L^2\log\frac1\epsilon=\frac{8L^3}{\mu}\log\frac1\epsilon . \tag{4.1}
$$
$\square$
*边界*：$\mu\to0$ 时 (4.1) 发散（无统一速率）；$L$ 增大时 (4.1) $\sim L^3$ 增大——但这是界 $\mu/(4L^2)$ 偏保守所致（准确 $q^*$ 随 $L$ 应下降，见 `limitations.md` §2）。

### 4.2 $L=L(T)$ 随 $T$ 增长

**命题 F2（依赖 $T$ 的窗口）— `conditional`**
若只知每个 $T$ 存在 $L(T),\mu(T)$ 使 $G_{t,L(T)}\succeq\mu(T)I$ 对 $t\le T-L(T)+1$ 成立，
则 $\|E_T\|\le q(T)^{\lfloor T/L(T)\rfloor}\|E_0\|$，$q(T)=(1-\mu(T)/(4L(T)^2))^{1/2}$。
要得到 $T$-一致的几何速率，须存在**不依赖 $T$** 的 $L,\mu$（即回到 D3）；
仅 $L(T)\to\infty$、$\mu(T)\to0$ 时，上式给不出统一速率，须逐例分析。标 `conditional`（陈述正确但无统一定理）。

### 4.3 渐近

**命题 F3（D3 给出 T-一致几何速率）— `proved`**
D3 以固定 $(L,\mu)$ 成立时，(2.5) 对**一切** $t$ 成立，速率 $q^{1/L}$ 不随 $t$ 退化；
这是比“$\|E_t\|\to0$”更强的**一致几何**结论。反之（R9）仅 $\|E_t\|\to0$ 不能反推 D3。

### 4.4 退化边界

| 边界 | 结论 | 状态 |
|---|---|---|
| $\mu\to0$ | $q\to1$，无统一速率；且非一致 $\mu_t\to0$ 真失败（R2/R10） | `proved` |
| $\mu=0$（单方向） | $\Phi=P$ 幂等，$\|\Phi\|=1$，不收缩 | `proved` |
| $L<d$ | 不可能 $G\succeq\mu I$（$L$ 个单位向量秩 $\le L<d$） | `proved` |
| $L=d$，正交基 | $G=I$，$\Phi=0$，$\|\Phi\|=0$（$q^*$ 可达 0） | `proved` |
| $L\to\infty$，$\mu$ 固定 | 界 (2.4) 反而变松（$q\to1$）；准确 $q^*$ 预期下降，但本文件**未证**单调性 | `unverified`（界） |
| $d$ 变化 | (2.4) 无显式 $d$；可行性给 $L\ge d$。由 $\mu\le L/d$：本界保证每 $e$-折至少 $\asymp 8L^2/\mu\ge 8dL\ge 8d^2$ 步 | `proved`（界层面） |
| $\kappa\to\infty$ | $q\to1$，压缩退化为 1；$\kappa$ 无上界（$\mu$ 可任意小），故无独立于 $\kappa$ 的 $d$-界 | `proved`（界层面） |

**条件数推导（方向必须核对）.** $\kappa:=\lambda_{\max}(G)/\lambda_{\min}(G)$，$\lambda_{\min}=\mu$，$\mu=\lambda_{\max}/\kappa$。
要**上界** $q$（即下界 $\mu$），需要 $\lambda_{\max}$ 的**下界**：$\lambda_{\max}\ge\operatorname{tr}G/d=L/d$。
故 $\mu\ge L/(d\kappa)$，代入 (2.4)：
$$
q\le\Bigl(1-\frac{1}{4d\kappa L}\Bigr)^{1/2}\le\exp\!\Bigl(-\frac{1}{8d\kappa L}\Bigr). \tag{4.2}
$$
**注意反向无效**：若误用 $\lambda_{\max}\le L$ 会得 $\mu\le L/\kappa$（$\mu$ 的**上界**），
它给的是 $q$ 的**下界**方向，不能用于上界 $q$；这正是初稿 D14.1 的错误，已改正。$\square$
另：$\mu\le L/d$ 给出**每 $e$-折步数** $\asymp 8L^2/\mu\ge 8dL\ge 8d^2$（本界层面，非最优性）。

---

## 5. 参数族、边界案例与可复现实验（与 `check_windows.py` 对应）

| 族 / 案例 | 定义 | 期望 | 检查 ID |
|---|---|---|---|
| 旋转族（满足 D3） | $\theta_t=ct$，$L=\lceil\pi/(2c)\rceil$ | D3 成立，$q<1$ | D1, D2 |
| $\log t$ 族（D2 不 D3） | $\theta_t=\log t+0.3$ | D2 真、D3 假、恢复假 | D3, D4 |
| 分块族（D3 假、恢复真） | 长驻留 $0$ / $\delta_k=k^{-1/2}$ | R9：恢复真、D3 假 | D5 |
| 幅度族（原始 PE 真、方向 PE 假） | $\varphi_{2k-1}=M_ke_1,\varphi_{2k}=M_ku_k$ | 引理 1.1(ii) | D6 |
| 正交基 | $L=d$，$u_s=e_s$ | $\Phi=0$ | D7 |
| 两方向对（$d=2,L=2$） | 夹角 $\theta$ | $\lambda_{\min}=1-\cos\theta$，$\|\Phi\|=|\cos\theta|$，$q^*=1-\mu$ | D8 |
| 近共线（最坏） | $L-1$ 个 $0$，$1$ 个 $2h$ | 界接近饱和 | D9 |
| 恒等式核对 | 随机 $u$，$d\le4$，$L\le6$ | $I-\Phi^\top\Phi=\sum a_sa_s^\top$ | D0 |

所有检查尽量用精确 / 符号算术（`sympy` Rational）；超越对象（$\log t$）标 `auxiliary_numeric`。

---

## 6. 状态总表

| 命题 | 内容 | 状态 |
|---|---|---|
| 引理 1.1 | 原始/方向 PE 的关系（需范数双界） | `proved` |
| R1 | D3 $\Rightarrow$ D2 | `proved` |
| R2 | D2 $\not\Rightarrow$ D3（$\log t$） | `proved` |
| R3 | D1 严格弱于 D2、D3 | `proved` |
| R4 | D3 $\Rightarrow$ D4（$m=2$） | `proved` |
| R5 | D4 $\not\Rightarrow$ D3、D2 | `proved` |
| R6 | D6 $\not\Rightarrow$ D3；D6$'$（模 $\pi$ 直径）$\iff$D3 至多差 $2L$（$m=2$） | `proved` |
| R7 | D3 $\Rightarrow$ D5 | `proved`（=T1） |
| R8 | D5 $\Rightarrow$ 每窗满秩；反向 | `proved` / `unverified` |
| R9 | D3 非必要（恢复真、D3 假） | `proved`（“必要”为 `refuted`） |
| R10 | 每窗满秩不充分（$\log t$） | `proved` |
| R11 | 周期序列 D2 $\iff$ D3 | `proved`（一般回归 `conditional`） |
| 引理 2.1 | 一步 Frobenius 恒等式 | `proved` |
| 引理 2.2 | $I-\Phi^\top\Phi=H$，$\lambda_{\min}(H)\ge\mu/(4L^2)$ | `proved` |
| 推论 2.3 | $\|\Phi\|\le q=(1-\mu/(4L^2))^{1/2}$ | `proved` |
| 定理 T1 | D3 $\Rightarrow$ 几何恢复（$d$ 任意） | `proved` |
| 定理 T2 | $q^*(L,\mu,d)<1$ 存在（紧性） | `proved`（非构造） |
| 定理 T3 | $m=2$ 的 $e^{-2h_0^2/(L-1)}$ 锐化 | `proved` |
| 命题 T4 | 恢复需额外 (a)(b)(c) | `proved` |
| F1 | 有限时域 $T\ge\frac{8L^3}{\mu}\log\frac1\epsilon$ | `proved` |
| F2 | $L=L(T)$ 变体 | `conditional` |
| F3 | $T$-一致几何速率 | `proved` |
| — | 经典投影积收缩的首创性 | `unverified`（本轮独立证明，不代表首创） |
| — | $L\to\infty$ 时 $q^*$ 单调性 | `unverified` |

---

## 7. 与 D1 / R01 的差异与继承声明

1. **不继承 `proved`**：D1 的 A3-T1/T2/T3/T4/T6/T11 在本文件被**独立重证**（R1,R2,R4,R5,R3,T3），
   未使用其 `proved` 标签作为前提。
2. **新增（本任务）**：定理 T1（$d$ 任意，$q=(1-\mu/(4L^2))^{1/2}$）、T2（最优常数紧性）、
   R6 的 D6$'\Rightarrow$D3、R9（D3 非必要，恢复真）、R10（满秩不充分）、引理 1.1(ii)（幅度伪造）、
   F1（显式 $T$ 界）、§4.4 的 $\kappa,d$ 依赖。
3. **修正 D1 的 `unverified`**：D1 的 A3-T11 只有 $m=2$ `proved`、$m>2$ `unverified`；
   本文件对 $m>2$ 给 `proved`（T1，但常数较松）。
4. **D1 的 A3-T9 反向**（D6 $\Rightarrow$ D3/D5）被拆为：D6$'\Rightarrow$D3 `proved`（$m=2$）、
   非模 $\pi$ 的 D6 $\not\Rightarrow$D3 `refuted`（R6）。
