# Q1 常数节点 Jacobi–Bernstein 推导独立短审 v01

**裁定。接受下表实读正文中的命题 1–4，版本绑定限于该实测副本。** 其中真实加权矩反演、常数响应的有限矩阵等价、带符号矩总变差双边界、全阶 $\beta=1/2$ 上界及低半阶测试 $\beta=1/4$ 均成立。全阶严格次临界估计的首个缺口仍是实际常数响应的负矩质量上界。委派指定正文 SHA-256 为 `09baf3128d740cfd84b35eb5dc9dfc097a8fccc840aea4802a528c13140188ee`，与表内实际正文不同。重复计算所得实测值一致，换行、尾换行和 BOM 的常见变换也未复得指定值。本回执的数学判断对应表内字节。

作者 chat_59c71ae3-8c60-a0e3-0a3e-9f2595c81cf1。审阅席 chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23，未参与这份常数节点稿的推导。四块稿采用同版审阅所绑定的 v02。其修订补全了方法稿来源哈希及尾部版本说明，四块数学按原接受范围引用。

## 实际权重与矩反演

根据四块稿 v02 式 (2)–(6)，满射双覆盖送 Haar 概率到原环面。$s=\cos^2\phi$、$t=\cos^2\psi$ 各服从 arcsine 概率 $\mu$，且相互独立。将两个相位因子乘方后，实际块范数使用 $d\nu_u=s^{1-u}(1-s)^u\,d\mu(s)$ 和 $d\nu_v$ 的乘积，两个边际各有质量 $1/2$。$C_0$ 是 Haar 常数投影，故 $x=0$ 的未读出右端是 $\mu_B=e^{3/2}\int e^{-s}d\mu(s)\int e^{-2t}d\mu(t)$，且 $e^{-3/2}\le\mu_B\le e^{3/2}$。两个读出分别取 $(00,11)$ 的差、$(10,01)$ 的和。同一读出内两项正交，平方范数相加。

式 (5)–(6) 的常数正确。余弦或正弦的奇角倍数除去相应的一次因子，给次数 $\ell$ 的 $q_{u,\ell}$。直接按相位作 Haar 内积得 $\sqrt2 q_{u,\ell}$ 正交归一。用二项展开，未归一 Bernstein 系数分别抽偶、奇项，各自绝对值和为 $4^\ell$。升至 $N$ 乘 $(s+1-s)^{N-\ell}$，系数绝对值和至多 $4^\ell 2^{N-\ell}\le4^N$。张量化后每行从矩向量到正交系数的 $\ell^2$ 范数至多 $2\cdot16^N$。$(N+1)^2$ 行合成给
$$
 \|p\|_{\nu_{uv}}\le \kappa_N\|q(p)\|_2,\qquad
 \kappa_N=2(N+1)16^N.
$$
反向每项用块质量 $1/4$ 及 $0\le B_{N,i}B_{N,j}\le1$ 给 $\|q(p)\|_2\le (N+1)\|p\|_{\nu_{uv}}/2$。矩映射在等维空间上单射，故为双射。

## 有限矩阵与带符号总变差

式 (7)–(9) 成立。按四块稿 v02 式 (4)，$d_{k,ij}^{uv}$ 是同一实际 $F^{2k+1}/(2k+1)!$ 的边际系数。对两个允许的边际次数 $A,B\in[0,2k+1]$，可在四格中取交格次数 $\min(A,B)$，再补两边际和总阶，四格非负。故所有系数严格正，每项至少含一项 $c^{2k+1}/(2k+1)!$，$c=5/2$。未归一基升阶的系数正是 $E_{N,k}$ 的两个二项式乘积。于是核系数矩阵为 $M_N=\sum_k E_{N,k}D_kE_{N,k}^{\mathsf T}$，含 $D_N>0$。将实际算子作用写成 $\mathcal A_Np=\mathcal B_N^{\mathsf T}M_Nq(p)$，常数 $1$ 的同基系数为 $b_{N,ij}=\binom Ni\binom Nj$，所以 $q_N=M_N^{-1}b_N$。测度仍用于定义 $q(p)$ 和恢复实际多项式。

令 $\mathcal V_N=\sum_{ij}b_{N,ij}|(q_N)_{ij}|$。$b_{N,ij}\ge1$ 给 $\|q_N\|_2\le\mathcal V_N$。另一方面，带二项系数的非负 Bernstein 基和为一，逐项取绝对值并求和得 $\mathcal V_N\le\int|p_N|d\nu_{uv}\le\|p_N\|_{\nu_{uv}}/2$。因此
$$
 2\mathcal V_N\le\|p_N\|_{\nu_{uv}}\le\kappa_N\mathcal V_N .
$$
$\kappa_N=e^{O(n)}$，所以这两量在允许改变固定指数常数时具有同一阶乘指数判据。该总变差是离散带符号 Bernstein 矩的加权 $\ell^1$ 量。$N=0$ 时 $q_0=1/\lambda_{uv}$、$p_0=4/\lambda_{uv}$，左侧常数 $2$ 达到等号。

## 两个指数的作用域

**全阶上界。** $k=0$ 给 $M_N\succeq\lambda_{uv}b_Nb_N^{\mathsf T}$。能量 $q_N^{\mathsf T}M_Nq_N=z_N=b_N^{\mathsf T}q_N>0$ 因而给 $z_N\le1/\lambda_{uv}$。以 $F(1,1)=16$ 按层求和给 $K_N^{uv}\le e^{16}$，在质量为 $1/4$ 的块上有 $\langle1,\mathcal A_N1\rangle\le e^{16}/16$。逆的 Cauchy–Schwarz 给 $z_N\ge e^{-16}$。$D_N\succeq(c^n/n!)I$ 与同一能量预算合用，得
$$
 \|p_N\|_{\nu_{uv}}\le\kappa_N\sqrt{\frac{n!}{\lambda_{uv}c^n}},\qquad n=2N+1.
$$
这证明边界指数 $\beta=1/2$ 的上界。式 (13) 的等价依赖 $\langle1,p\rangle=\langle p_N,\mathcal A_Np\rangle$ 和 $\mathcal A_N$ 在全块上的可逆性。原节点判据需要严格余量。

**低半阶测试。** 对 $p\in\mathcal P_M$、$m=2M+1$，记 $E=\langle p,\mathcal A_Np\rangle$，第 $M$ 层给 $E\ge c^m\|p\|^2/(m!\kappa_M^2)$，第零层给 $E\ge\lambda_{uv}|\langle1,p\rangle|^2$。Cauchy–Schwarz 给 $E\le\|p\|\|\mathcal A_Np\|$，三者逐步合用得式 (14)。这里 $\mathcal A_N$ 的输出保持在实际全块。取 $M=\lfloor N/2\rfloor$，有 $2m-1\le n$ 及 $(m!)^2\le m(2m-1)!\le mn!$，故 $\sqrt{m!}\le m^{1/4}(n!)^{1/4}$，得到试验空间上的 $\beta=1/4$。这个对偶上界只在 $p\in\mathcal P_M$ 时成立，对应的输出测试空间为 $\mathcal A_N\mathcal P_M$。

## 首个缺口

从低阶测试推广到全阶时，尚无控制
$$
 \|\mathcal A_N p_{\rm low}\|\quad\text{相对于}\quad
 \|\mathcal A_N(p_{\rm low}+p_{\rm high})\|
$$
的适用界。即便高阶部分与常数正交，其全算子输出仍参与分母并可能抵消低阶输出。低阶测试界因此不能用来取全块的对偶上确界。

等价地，定义 $\mathcal V_N^-=\sum_{ij}b_{N,ij}\max\{-(M_N^{-1}b_N)_{ij},0\}$。因 $\mathcal V_N=z_N+2\mathcal V_N^-$ 且 $z_N$ 一致有界，仍需在固定实际四块、所有充分大指定二倍奇阶上，以共同的 $\beta<1/2$ 控制 $\mathcal V_N^-\le e^{Cn}(n!)^\beta$。正质量和 Loewner 次序本身只给上述能量控制。原稿二维算例的第二个逆分量确为 $(\varepsilon-1)/\det M$，而 $M-\tfrac12bb^{\mathsf T}$ 是半正定秩一矩阵加 $\varepsilon I$，故该算例正确界定了通用推理的限度。$N\ge1$ 时去掉第零层仍有 $D_N>0$，Sherman–Morrison 公式同样成立，逐项符号仍待实际系数论证。即使补成 $x=0$ 的严格指数，也还需在同一指定阶序及两个物理扇区上控制全部正节点，满足 $\beta+\delta/4<1/2$ 后才能调用原节点条件定理。

本席用标准库有理数在 $N=0,1$ 对四种权重独立复核了矩反演、矩阵方程和总变差两界。这只是有限校准，上述接受的全阶估计来自解析推导。既有节点和大证书按绑定文献范围引用。

## 实读文件与 SHA-256

| 文件 | 实测 SHA-256 | 用途 |
| --- | --- | --- |
| [jacobi_uniform_source_attempt_v01.md](jacobi_uniform_source_attempt_v01.md) | `2509994ada11b57d86b15ba09d971daca175d010688264c0c126cb611b1e1da0` | 本次实读正文 |
| [director_four_parity_gram_v02.md](director_four_parity_gram_v02.md) | `a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a` | 四块核、Haar 等距和共同右端 |
| [four_parity_gram_scope_review_v02.md](four_parity_gram_scope_review_v02.md) | `0ad1809fc178c0d2ac41e0a59f5ade565bcc9bd44683f76dee2eaf0a5441eed0` | v02 来源纠正和适用范围 |
| [cobalt_attenuated_source_nodes_v01.md](cobalt_attenuated_source_nodes_v01.md) | `f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad` | 衰减源及节点假设 |
| [attenuated_source_nodes_independent_review_v01.md](attenuated_source_nodes_independent_review_v01.md) | `66c486599a8e4741e0c14c4a30d53255c2567f4267f952a1096ace7dbf4279cf` | 节点条件定理的验收范围 |
| [cobalt_fock_budget_v01/method_v01.md](cobalt_fock_budget_v01/method_v01.md) | `a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512` | 实际混合核与物理读出 |
| [cobalt_shell_inverse_v01.md](cobalt_shell_inverse_v01.md) | `8dbfd8393ae26e3ad27c3c5c8eedfd71657eee475d48cdcd7b8434c623733da6` | 完整球逆界的直接来源 |
| [director_shell_inverse_review_v01.md](director_shell_inverse_review_v01.md) | `e7b056731c5a9880df429d68c65c15a6822a499ea8f6b63ee2f667a91b2f3436` | 完整球逆界验收范围 |

