# 半整数端点归约：核验记录

本次未能形成用户要求的完整双向证明，故不把未核实的原稿常数冒充已证结论。以下列出已核事实与首个缺式。

## 定义
固定整数 $n\ge60$，记 $m=n+1$，$a=2^{-m}\sqrt2$，$b=3^{-m}\sqrt3$，$\kappa=(4+3a+b)^{-1}$，$\alpha_*=(\kappa,(2+a)\kappa)$。定义 $\lambda_d(\beta)=\liminf_{\|h\|_\infty\to\infty}\|h\|_\infty^2\|h\cdot\beta\|_{\mathbb T}$。目标是固定该 $n$ 证明 $\lambda_d(\alpha_*)$ 与 $\lambda_d(\sqrt2,\sqrt3)$同正同零。

## 已核恒等式
对 $h=(h_1,h_2)$、$p\in\mathbb Z$ 令 $u=h_1+2h_2-4p$、$v=h_2-3p$。则
\[
h\cdot\alpha_*-p=\kappa(u+va-pb).
\]
整数矩阵
\[
T=\begin{pmatrix}1&2&-4\\0&1&-3\\0&0&1\end{pmatrix},\quad T^{-1}=\begin{pmatrix}1&-2&-2\\0&1&3\\0&0&1\end{pmatrix},\quad\det T=1
\]
给出 $(h_1,h_2,p)\leftrightarrow(u,v,p)$ 的整数双射。

## 清分母与准确子格
取 $M=6^m u$、$A=3^m v$、$B=-2^m p$，则
\[
h\cdot\alpha_*-p=\frac{\kappa}{6^m}(M+A\sqrt2+B\sqrt3).
\]
这只覆盖
\[
\mathcal L_m=6^m\mathbb Z\times3^m\mathbb Z\times2^m\mathbb Z,\qquad[\mathbb Z^3:\mathcal L_m]=6^m3^m2^m=36^m.
\]
因此一般 $(M,A,B)$ 不能直接逆变换；要从任意根式近共振得到半整数频率，必须证明子格内仍有相应趋零无穷序列，或在正下界方向证明相应下确界保持正。有限指数本身不能替代该证明。

对最近整数 $p$，$|p|\le(|\alpha_{*,1}|+|\alpha_{*,2}|)H+1/2\le2H$，故 $|u|\le11H$、$|v|\le7H$。因此清分母后三元高度 $K\le11\cdot6^mH$。若 $H\to\infty$ 且二维误差趋于零，则 $K\to\infty$：若 $K$ 有界，则 $u,v,p$ 有界，整数逆矩阵给出 $h$ 有界，矛盾。

## 二维高度与齐次三元高度
令 $H_2=\max(|A|,|B|)$、$K=\max(|M|,|A|,|B|)$。给定 $(A,B)\ne(0,0)$，取 $M$ 为 $-(A\sqrt2+B\sqrt3)$ 的最近整数，则 $K\le4H_2$，且 $|M+A\sqrt2+B\sqrt3|=\|A\sqrt2+B\sqrt3\|_{\mathbb T}$。反过来任意三元组有 $|M+A\sqrt2+B\sqrt3|\ge\|A\sqrt2+B\sqrt3\|_{\mathbb T}$、$H_2\le K$。在残差趋零的无穷序列上，$K\to\infty$；若 $(A,B)$ 有界，则最近整数代表也有界，不能趋于无穷高度；若 $A=B=0$，非零整数 $M$ 的残差至少为 $1$。这些事实将二维定义中的所有小残差序列与齐次三元表述连接起来，并给出高度方向的固定常数控制。

## 反向原稿公式核验及首个缺式
来源原稿建议令 $(u,v,p)=(M,2^mA,-3^mB)$，再经 $T^{-1}$ 回到 $h$。但代入 $u+va-pb$ 得到 $M+2^mA(2^{-m}\sqrt2)-(-3^mB)(3^{-m}\sqrt3)=M+A\sqrt2+B\sqrt3$，等式成立；于是
\[
h\cdot\alpha_*-p=\kappa(M+A\sqrt2+B\sqrt3),\quad H\le4\cdot3^mK_2,\quad K_2=\max(|A|,|B|,|M|).
\]
这是显式反向整数映射，其对应根式三元点 $(M,A,B)$ 未清分母；对应 $(u,v,p)$ 的格点正是 $M$ 任意、$v$ 被 $2^m$ 整除、$p$ 被 $3^m$ 整除，指数为 $6^m$。当 $|M+A\sqrt2+B\sqrt3|<1/(2\kappa)$ 时，因 $|h\cdot\alpha_*-p|<1/2$，该 $p$ 是最近整数。还须证明构造的 $h$ 非零且高度无界。若 $h=0$，则等式左侧为 $-p$；足够小强制 $p=0$，再由 $(u,v,p)=(M,2^mA,-3^mB)$ 和 $T$ 可逆推出 $M=A=B=0$，与非零近共振三元组矛盾。若反向三元序列 $K_2\to\infty$，且误差趋零，则 $H\to\infty$：否则整数 $h$ 有界，最近整数 $p$ 也有界，代换关系迫使 $M,A,B$ 有界。

不过，要从任意小根式残差序列构造反向所需的整除条件，同时保持残差阶与高度的乘积控制，仍须证明相应子格序列引理。原稿列出的比较常数为 $\frac{\kappa}{49\cdot54^m}\lambda_d(\sqrt2,\sqrt3)\le\lambda_d(\alpha_*)\le16\cdot9^m\kappa\lambda_d(\sqrt2,\sqrt3)$；当前只核验了代数变换，尚未从上述两种不同嵌入独立导出这些精确常数。因此目标双向等价在本稿中未证明。

**首个缺式：**将任意根式小残差序列送入满足 $2^m\mid v$、$3^m\mid p$ 的反向子格，并证明所选高度与残差给出固定 $n$ 的双向乘积常数；正下界方向同样需对子格中的所有充分大高度作控制。

## 物理回接与引用范围
半整数物理推论还需分别满足原 A2 稿的 $d\ge4$、$L^2\ge d/g_+$、合法频率、原半径与相邻初态选择、读出条件及谱端点判据范围；其候选稿仍待逐式验收。固定根式普通端点的正性/零性本身开放。这里不推出 Littlewood 双向关系，也不关闭物理父题。

本稿可引用范围限于变量代换恒等式、$T$ 的整系数可逆性、清分母指数以及正向高度控制；反向整除序列与定理结论尚待补证。

## 来源 SHA-256
- `03_PROOF_TASKS.md`: `26956B186742F855976345340ED7A3A3CF8633F1E518D244437F9A8F33D06FD5`
- `sources/review/arithmetic_review.md`: `7709DC22079B0EC279BC87A7889AE63AD161FE244CCD6127981AE936FA2FB9FE`
- `sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/pulsar/A2/half_integer_extremum_v01.md`: `5668FA39E63FF4937509565B83A224C900B1A079E68E099F154FA68C642981AC`

