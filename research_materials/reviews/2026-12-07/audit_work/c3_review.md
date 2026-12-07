# C3 完整球面审稿笔记

快照 §6.13（3789–3891 行）中的完整球面静态定理成立。下面给出证明压缩和一处适用边界澄清。

对固定一次行 \(h_b=b\cdot w\)，令 \(p_k=h_b\|w\|^{2k}\)。Fock 内积中 \(\|w\|^2\) 的乘法与 Laplacian 互伴随，\(\Delta p_k=4k(k+n/2)p_{k-1}\)。因此 \(\|p_k\|^2=\|b\|^2d_k,\ d_k=4^kk!(n/2+1)_k\)。完整半径 \(r\) 的角平均 \(\psi_{r,b}\) 为 \(\sum_k r^{2k}p_k/d_k\)。再生性质给 \(\Pi_{\mathcal T_b}\phi(ru)=r(b\cdot u)\psi_{r,b}/\|b\|^2\)，其中 \(\mathcal T_b=\overline{\mathrm{span}}\{p_k\}\)。因此有限壳中 \(h_b\) 的投影精确落在 \(\mathrm{span}\{\psi_{r_j,b}\}\)，Vandermonde 给正定 Gram，归一化缺口 \(\delta_m=1-\mathbf 1^T\mathsf G^{-1}\mathbf1\)。\((b\cdot w)\prod_j(\|w\|^2-r_j^2)\) 在观测上为零而与一次行内积非零，故 \(\delta_m>0\)。角均值与 \(I_{n/2}\) 的系数与 DLMF 10.25.2 一致。完整球面子集的误差下界方向正确。

无限壳。Bessel 构造 \(F_a(s)=\sum(-as/4)^k/[k!(n/2+1)_k]\) 的范数有限，正零点 \(\sqrt a\,r=j_{n/2,j}\)，且 \(F_a(0)=1\)。若 \(r_j^2=j/\rho\) 且 \(0<\rho<1/(2\pi)\)，sinc 在全部正壳为零，偶次项的范数级数相邻比趋于 \((2\pi\rho)^4<1\)。非零一次系数均给正静态缺口。若恰为 \(\rho=1/(2\pi)\)，将 \(\operatorname{sinc}(s/2)\) 除以 \(\prod_{j=1}^J(1+s/(2\pi j))\)，消去有限个负零点得到整函数，其值在零为 1，全部正壳依然零。大圆上 \(O(R^{-J-1}e^{R/2})\)；Cauchy 取 \(R=2k\) 配合 Stirling 给 \(|a_k|^2d_k=O(k^{n/2-2J-1})\)。任取整数 \(J>n/4\)，范数有限，故等号归正缺口一侧。

若 \(\rho>1/(2\pi)\)，对 \(h\in S^\perp\) 取 \(\Pi_{\mathcal T_b}h=(b\cdot w)F_b(\|w\|^2)\)。由于 \(\psi_{r_j,b}\in \mathcal T_b\cap S\)，其内积 \(\|b\|^2F_b(r_j^2)=0\)。径向系数 \(d_k\ge4^k(k!)^2\) 给 \(|F_b(s)|\le C e^{|s|/2}\)。整函数 \(z\mapsto F_b((z+1)/\rho)\) 在所有非负整数为零、全平面型至多 \(1/(2\rho)<\pi\)，满足 Carlson 定理的右半平面全纯、有限指数型、虚轴严格小于 \(\pi\) 的要求（Jonathan Pila, *Note on Carlson’s theorem*, p.1, https://people.maths.ox.ac.uk/pila/carlson.pdf）。于是 \(F_b(0)=0\)，对任意 \(b\) 得 \(H_1\subset S\)。此论证无关于访问顺序，只得静态覆盖。快照的“一次角分量逐坐标”可用上述投影等式写开，使逻辑更易审查。

快照 3846 行“必须有完整球面闭张成”若解作数学必要条件则错误。在相同的严格超临界半径上，每壳仅取 \(2n\) 个点 \(\pm r_j e_i\) 亦有 \(H_1\subset S_{\rm axes}\)。写 \(h(te_i)=\sum_m c_{m,i} t^m/\sqrt{m!}\)，有 \(\sum_m|c_{m,i}|^2\le\|h\|^2\)。奇部除以 \(t\) 写成整函数 \(F_i(t^2)\)，由 Cauchy–Schwarz，
\[
 |F_i(s)|\le \|h\|\left(\sum_{k\ge0}\frac{|s|^{2k}}{(2k+1)!}\right)^{1/2}\le\|h\|e^{|s|/2}.
\]
样本正负相减给 \(F_i(j/\rho)=0\)，由同一 Carlson 定理 \(c_{1,i}=F_i(0)=0\)，对所有坐标成立。与此同时 \(w_1w_2\) 在这些轴全部为零，在完整球面有非零值，故 \(S_{\rm axes}\subsetneq S_{\rm full}\)。只取一根轴则会漏掉其正交的一次方向。应将措辞改为“上述证明适用于完整球面；任意子集须另查”。checks/README.md 第120行开头把严格次临界的 sinc 写为 \(H_1\subseteq S_{\rm full}\) 的证法之一，与其构造实际给出的正缺口相反。
补充推论。对严格超临界的完整球面，上述直线解法甚至给 \(S_{\rm full}=\mathcal H\)。任一单位方向 \(u\) 上写 \(h(tu)=E_u(t^2)+tO_u(t^2)\)。偶部、奇部的系数分别为 \(c_{2k,u}/\sqrt{(2k)!}\)、\(c_{2k+1,u}/\sqrt{(2k+1)!}\)，均给 \(|E_u(s)|,|O_u(s)|\le\|h\|e^{|s|/2}\)。零样本 \(\pm r_j u\) 使两者均在 \(j/\rho\) 消失，Carlson 使两者恒零。于是 \(h\) 在每条实直线上为零，Fock 系数全为零。这也给出一个孤立半径壳组不含实开集的 L3 协议，条件为独立同分布的单行重启且初态分布支撑包含所有这些完整壳。对特定确定性访问顺序还需另证有效性。
