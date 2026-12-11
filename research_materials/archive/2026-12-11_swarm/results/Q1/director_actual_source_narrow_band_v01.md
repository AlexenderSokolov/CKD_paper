# Q1 实际源的低源阶与窄中频归约

固定原立方双频、实际混合度量、实际权重 \(B=e^{-r(\theta)}\) 和两个真实读出。沿用[分块响应](director_low_high_source_response_v01.md)及[实际源端点](director_actual_source_middle_band_v01.md)的 Haar、Fock 范数。全部源层按物理值 \(x=1\) 使用。

## 命题

固定 \(0<\eta\le 1/6\)。对充分大的奇数 \(n=2N+1\)，取
\[
 m=\operatorname{oddfloor}\bigl((1-2\eta)n\bigr),\qquad
 \ell=\operatorname{oddfloor}\bigl((1-4\eta)n\bigr),\qquad
 R_n=\lceil\eta n\rceil,
\]
其中 \(\operatorname{oddfloor}\) 表示不超过参数的最大正奇数。设 \(L=\{|k|_1\le m\}\)、\(G=L^\perp\)（在实际奇 Fourier 球内）、\(U=\{\ell<|k|_1\le m\}\)，并以 \(\Pi\) 记对应的正交投影。令
\[
 V_{<}=\bigoplus_{0\le j<R_n} U'_{2j+1},\qquad
 V_{\ge}=\bigoplus_{R_n\le j\le N} U'_{2j+1},\qquad
 h^{<}=T_n^{-1}E_{\le n}^*V_{<},\quad
 h^{\ge}=T_n^{-1}E_{\le n}^*V_{\ge}.
\]
每个直和在其余 Fock 层补零。设 \(h=h^{<}+h^{\ge}=H_n(1)\)，\(D_G=\Pi_GT_n|_G\)、\(J=\Pi_LT_n|_G\)。记 \(F_G=\Pi_GE_{\le n}^*(V_{<}+V_{\ge})\)、\(\beta=1/2-\eta\)。有统一界
\[
 \|h_L\|+\|D_G^{-1}F_G\|
 +\|D_G^{-1}J^*\Pi_{\le\ell}h\|
 +\|D_G^{-1}J^*\Pi_U h^{\ge}\|
 \le e^{C_\eta n}(n!)^\beta.
\tag{1}
\]
因而若在两个真实扇区、全部充分大的二倍奇阶 \(n=2^{k+1}-1\) 上存在固定 \(C'_\eta\)，使
\[
 \|D_G^{-1}J^*\Pi_U h^{<}\|\le e^{C'_\eta n}(n!)^\beta,
\tag{2}
\]
则对同一个真实最小源及全部充分大预算
\[
 d_{\bar U_1}(R)\le C_{\eta,\gamma}R^{-\gamma},
 \qquad 0<\gamma<\frac{\eta}{1-2\eta}.
\tag{3}
\]
式 (2) 与同阶的 \(\|\Pi_Gh^{<}\|\) 上界等价，允许改变常数。所有 \(C_\eta\) 及阈值仅依赖于固定实际数据和 \(\eta\)。预算门槛还依赖式 (2) 的常数与 \(\gamma\)。

## 证明

**支撑和能量。** 对任意实际 Fock 源 \(V\)，令 \(h^V=T_n^{-1}E_{\le n}^*V\)。正投影能量给
\(\|E_{\le n}h^V\|^2=\langle E_{\le n}h^V,V\rangle\)，故 \(\|E_{\le n}h^V\|\le\|V\|\)。若 \(p\le n\) 为奇数，\(T_p\preceq T_n\) 并且 \(T_p\) 支撑于原字长至多 \(p\)，已审完整球逆界给
\[
 \|\Pi_{\le p}h^V\|\le\sqrt{14p!\mu^p}\,\|V\|,
 \qquad \mu=32/55+32/63.
\tag{4}
\]
取 \(p=m\)、\(V=V_{<}+V_{\ge}\)，由 \(m=(1-2\eta)n+O(1)\) 得式 (1) 第一项的指数 \(\beta\)。

**直接高阶响应。** \(YC_pB\) 的字长至多 \(p+1\)。从偶数 \(p=m+1\) 起估右端，取 \(\nu=11/2\)。核范数 \(\|C_p\|\le\nu^p/p!\)，故 \(\|F_G\|\le 10\nu^{m+1}/(m+1)!\) 对充分大 \(n\) 成立。限制完整球二次型下界给 \(\|D_G^{-1}\|\le14n!\mu^n\)。直接响应至多 \(e^{O_\eta(n)}n!/(m+1)!\)，阶乘指数 \(2\eta\le\beta\)。

**频带耦合。** \(T_n-T_m\succeq0\) 在 \(L\oplus G\) 上的交叉块是 \(J\)，其低块记为 \(A_{\mathrm{tail}}\)。对充分大 \(m\)，奇阶尾从 \(m+2\) 开始，故
\(\|A_{\mathrm{tail}}\|\le 2\nu^{m+2}/(m+2)!\)。
Schur 补给 \(JD_G^{-1}J^*\preceq A_{\mathrm{tail}}\)，因此
\[
 \|D_G^{-1}J^*p\|
 \le e^{O_\eta(n)}\sqrt{n!/(m+2)!}\,\|p\|,\qquad p\in L.
\tag{5}
\]
将式 (4) 在 \(p=\ell\) 的结果代入式 (5)，得到低频耦合的阶乘部分 \(\sqrt{n!\ell!/(m+2)!}\)。因 \(\ell=(1-4\eta)n+O(1)\)，其指数为 \(\beta\)。同一论证对 \(\Pi_{\le\ell}h^{<}\) 成立。

**源阶切分。** 对 \(j\ge R_n\)，真实导数源层满足
\(\|U'_{2j+1}\|\le5(2j+1)\nu^j/\sqrt{(2j+1)!}\)。正交平方和以首个允许项几何控制，对充分大 \(R_n\) 有
\[
 \|V_{\ge}\|\le 10(2R_n+1)\nu^{R_n}/\sqrt{(2R_n+1)!}.
\]
用式 (4) 的 \(p=m\) 控制 \(\Pi_U h^{\ge}\)，再代入式 (5)。所得阶乘部分为
\(\sqrt{n!\,m!/((m+2)!(2R_n+1)!)}\)，其指数为 \(\beta\)，证明式 (1) 最后一项。以上阶乘指数都由固定比例的 Stirling 等式 \(\log\lfloor an+O(1)\rfloor!=a\log n!+O_a(n)\) 得出。

**剩余项与预算。** 由实际高阶行
\[
 h_G=D_G^{-1}F_G
  -D_G^{-1}J^*\Pi_{\le\ell}h
  -D_G^{-1}J^*\Pi_U h^{\ge}
  -D_G^{-1}J^*\Pi_U h^{<}.
\tag{6}
\]
并且 \(E_{\le n}^*V_{<}\) 的字长至多 \(2R_n-1\le m\) 对充分大的 \(n\) 成立，因为 \(2\eta<1-2\eta\)。故
\[
 \Pi_Gh^{<}
 =-D_G^{-1}J^*\Pi_{\le\ell}h^{<}
  -D_G^{-1}J^*\Pi_U h^{<}.
\tag{7}
\]
已证的低频耦合界给出所述等价。在[实际 Jacobi 坐标](middle_band_coupling_attempt_v01.md)中，这一等价条件是
\[
 \left\|P_G C_N M_N^{-1}\sum_{j=0}^{R_n-1}c_{N,j}\right\|_2
 \le e^{C''_\eta n}(n!)^\beta.
\tag{8}
\]
这里 \(C_N\) 是实际正交基到 Bernstein 行系数的转换，\(M_N\) 是实际核的 Bernstein 系数矩阵，\(c_{N,j}\) 来自真实 \(B\) 的第 \(j\) 源层，\(P_G\) 选择 \(G\) 的正交坐标。式 (8) 与式 (2) 均待证明。坐标等价沿用上述稿件的代数恒等式，不影响 (1)–(3) 的证明。

若式 (2) 成立，则 (1)、(6) 给 \(\|h\|\le e^{O_\eta(n)}(n!)^\beta\)。用真实逼近元 \(g_n=e^{-4}h/b\)。截至 \(n\) 阶的 Fock 误差在实际轨道上评价恒零，实际闭特征空间投影消除这部分。完整奇尾中的合成项用 \(\|E_{>n}\|\|h\|\)，真实源尾用 \(\|U'_{>n}\|\)。二者合计至多 \(e^{-\eta n\log n+O_\eta(n)}\)，预算至多 \(e^{\beta n\log n+O_\eta(n)}\)。两个真实扇区按物理输出系数正交合并。

取任意 \(\beta<a<\eta/(2\gamma)\)，令预算包络 \(\widetilde R_n=e^{a n\log(n+2)}\)。在 \(\widetilde R_n\le R<\widetilde R_{2n+1}\) 使用第 \(n\) 阶逼近元，利用 \(\log\widetilde R_{2n+1}=2a n\log n+O(n)\) 得式 (3)。固定预算包络、源尾和节点匹配均用同一个 \(x=1\) 逼近元。

取 \(\eta=1/24\) 时，尚需控制源阶 \(j<\lceil n/24\rceil\) 向 \((5n/6,11n/12]\) 所对应的奇频中段，再向高阶的响应。目标指数是 \(11/24\)，可推出每个 \(0<\gamma<1/22\)。\(\eta=1/6\) 则给出中频与源层拆分的 \(1/3\) 指数和条件 \(\gamma<1/4\)。

| 冻结输入 | SHA-256 |
|---|---|
| [分块响应](director_low_high_source_response_v01.md) | 245a9aa7a4a74624222e2c1bbf265d993dc70eed752811381390e86f06b32cad |
| [其同版审阅](low_high_source_response_independent_review_v01.md) | e43b4d9230695250d48c8cabce564b1aa060482fdf0507fdb1f0b70bd65d4dd9 |
| [真实端点与预算](director_actual_source_middle_band_v01.md) | 286191da1c1546ba71831102c92cc484cb70f1ba70a03d8fa7bc3c650ace8f38 |
| [其同版审阅](actual_source_middle_band_independent_review_v01.md) | 0e46b54de1779401e47fd8aba2843448e291ca2c143fc93f0b06a132aa4ddac5 |
| [实际 Jacobi 过滤与源层切分](middle_band_coupling_attempt_v01.md) | 5575e30648ca1f0a65f99cf9395eb7674df5786c06a8808e94d7a570a650b0d6 |

本稿为作者推导，待同版非作者审阅。
