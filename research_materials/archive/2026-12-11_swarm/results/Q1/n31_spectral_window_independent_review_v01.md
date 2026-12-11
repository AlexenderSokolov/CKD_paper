# Q1 第 31 阶证书到谱尾及真实半窗：同版非作者短审

日期：2026-12-11。审阅者：chat_0f057da3-f0c9-a7cb-2340-18e6536a97af，非作者；作者及委派方为主控 chat_35081e20-aaa9-4698-8f03-a23df9519883。

**裁定：接受指定冻结推论。** 一般谱尾与 Haar 层两项界、同一第 31 阶物理预算的代入、真实对数深度半窗上界均成立，未发现硬缺式。接受范围采用已复核的第 31 阶、$x=1$ 两个实际密度范数证书及完整 Fock 尾；本次不重新验算有限节点、大矩阵求解或其原始范数认证。

## 1. 实测输入绑定

共享根为 `E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11`。下列 SHA-256 均为本次实际读取文件的字节哈希。记 $W$ 为根下 `sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work`，$R_*$ 为 $W/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266$，只用于缩短路径。

| 文件（相对共享根，或使用上述路径简称） | 实测 SHA-256 |
|---|---|
| results/Q1/director_n31_spectral_window_v01.md | 5dfeccb449b7c7996d789797f94beb9743c0edd4e75ce841734c424d6974a9b8 |
| results/Q1/n31_fock_corollary_independent_review_v01.md | 7833139d676280a9b2440452613c289ba41ea2d71c18ab24cf4be6163ffea370 |
| results/Q1/cobalt_attenuated_nodes_31_v01/fock_corollary_v01.md | 234970beeed13591d5a6d649e6a3797d66de3fe38fa87d2945cd2c72039d7a0f |
| results/Q1/director_distance_to_haar_v01.md | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| results/Q1/director_distance_to_physical_window_v01.md | 0d75e7d8b779b1d131754042432b809498fa839231f574acd4d3f2ca99fa4c43 |
| results/Q1/distance_to_physical_window_independent_review_v01.md | 0b1e9ef8eba58c95c1e48d3b6d2b5e5cd2b6ed64528b0e1ec3adfbc55d751346 |
| $R_*$/Q1/proof_v01.md | 9f2fbdace11f8bfcf0661af2e8071a9cff902624c3a5e64fdb5d531d794fdcb7 |
| $W$/outputs/continuation_20261209/Bwindow/short_log_half_window_v01.md | bb215dc399e424091df58115199c3e7611615ef501554afe9d0eb318d0db8b35 |

正文与最新前置接受回执的实测哈希均与委派指定值相同。以下 L 行号指正文。前四个下游接口文件完整读取；两个较长历史原稿只直接核对实际调用的范数比较、对角驱动与全有限层比较，并采用已接受的接口范围。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/Q1/director_n31_spectral_window_v01.md" />

## 2. 谱投影及两项幂界（L5—L27）

保持实际未归一化 $d\pi=bd\,dm$、$\mathcal H=L^2(\pi)$、$P:\mathcal F\to\mathcal H$ 和 $A=PP^*$。行内 Jensen 与可逆测度不变性给 $0\le A\le I$；本次没有更换归一化后沿用原伴随。

令同一逼近元满足 $\|g\|\le R$、$\|e\|\le\varepsilon$，其中 $e=\bar U_1-P^*g$，则严格有

$$
y_1=Pe+Ag.
$$

对 $E=E_A([0,\lambda])$，谱投影自伴且与 $A$ 交换，因而

$$
\|EP\|^2=\|(EP)(EP)^*\|=\|EAE\|\le\lambda,
\qquad \|EA\|\le\lambda.
$$

所以 $\nu_1([0,\lambda])^{1/2}=\|Ey_1\|\le\varepsilon\sqrt\lambda+R\lambda$。$\lambda=0$ 时同样合法，得到零点谱原子为零；$\lambda=1$ 也在域内。

令 $B_j=(I-A)^j$，$j\ge1$。有

$$
\|B_jP\|^2=\|B_jAB_j\|
\le\sup_{t\in[0,1]}t(1-t)^{2j}\le(2ej)^{-1},
$$

$$
\|B_jA\|\le\sup_{t\in[0,1]}t(1-t)^j\le(ej)^{-1}.
$$

最后两步使用 $1-t\le e^{-t}$ 及 $\sup_{t\ge0}te^{-ut}=1/(eu)$。第一式取平方根后正是 $1/\sqrt{2ej}$，第二式没有平方根。因此

$$
\|B_jy_1\|_{\mathcal H}\le\frac{\varepsilon}{\sqrt{2ej}}+\frac{R}{ej}.
$$

原式 (2) 两部分均正确，既不要求 $e$ 与 $P^*g$ 正交，也未把对同一向量的两项三角界误写成平方和。预算和误差来自同一个 $g$，不是分别选取两个最优元。

## 3. 第 31 阶证书的准确使用范围（L31—L36）

采用最新接受回执绑定的第 31 阶 $x=1$ 真正匹配密度范数：余弦不超过 1.9944153382617，正弦不超过 1.5606527961168。其验收已核对实际权重修正、精确头部投影和从第 33 层开始的完整奇尾；两扇区按真实相位合并后提供同一个实际逼近元，满足

$$
\|g\|_{\mathcal H}<0.741,\qquad
\|\bar U_1-P^*g\|_{\mathcal F}<4.55\times10^{-8}.
$$

所以可取外向包络 $R=0.741$、$\varepsilon=4.55\times10^{-8}$，同时代入第 2 节两式，无需由距离函数下确界推断最优元一定存在。前置回执明确构造了这样的真实元。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/Q1/n31_fock_corollary_independent_review_v01.md" />

该前置回执的数值审阅范围是采用绑定的第 31 阶两项密度范数外向证书，独立核其来源和误差公式，并验证下游预算与无穷尾常数。它没有重新执行原全部 56 个节点证书或 512 维大矩阵消元；本次短审也不扩大这一数值验收范围。第 31 阶固定，但残差范数界覆盖真实无限 Fock 尾，不是仅有一个有限维残差。

## 4. 第二真实坐标、点值常数与半窗（L38—L48）

令 $F_{j,i}=(I-A)^jy_i$。联合反射与平面交换保持实际核、$b,d,\pi$，与 $A$ 交换。写

$$
X_j=\|(I-A)^j\cos\theta_1\|_{\mathcal H}^2,\quad
Y_j=\|(I-A)^j\sin\theta_1\|_{\mathcal H}^2,
$$

则 $\|F_{j,i}\|^2=\cos^2\alpha_iX_j+\sin^2\alpha_iY_j$。$\alpha_1/\pi$ 无理，两个第一坐标系数均非零，故

$$
\|F_{j,2}\|\le C_\alpha\|F_{j,1}\|,\quad
C_\alpha=\max\left(\frac{|\cos\alpha_2|}{|\cos\alpha_1|},
\frac{|\sin\alpha_2|}{|\sin\alpha_1|}\right)<\infty.
$$

所以第一坐标的同一预算两项界可带固定因子用于第二坐标，无须另行宣称两坐标谱测度相等。

已接受点值接口是

$$
\|F_{j,i}\|_\infty\le C M(j)\|F_{j,i}\|_{\mathcal H}+O(j^{-2}),
\quad M(j)=\frac{\log j}{\log\log j}.
$$

它依赖原固定物理源的统一 Fock 范数及 Fourier 尾，与是否已证正幂距离率无关。代入本次两项 Haar 界不会循环使用正幂假设。$\pi$ 与 Haar 的固定范数比较、$d$ 的正下界和 $C_\alpha$ 均进入固定常数；$O(j^{-2})$ 常数也不是从 $\varepsilon$ 线性缩小而来。

真实 matched-row 的递推保留

$$
r^{(0)}=y,\qquad
r^{(L+1)}=(I-A_T)r^{(L)}+\operatorname{diag}(A_T)y,
$$

分母含对角，但末槽仅有 $t-1$ 个已揭示标签。采用全有限层逐槽比较

$$
|[r_t^{(j)}]_i-F_{j,i}(\theta_t)|\le C_i(j/t+j^2/\sqrt t).
$$

该比较不要求短窗几何匹配结论的斜率限制，因而此处可取每个固定 $c>0$。没有把真实非齐次残差换成齐次幂。

对原整数半窗内全部 $t$，$j=\max(1,\lfloor c\log t\rfloor)=c\log T+O_c(1)$，故同时有

$$
M(j)\asymp_c H_T,\quad j^{-1/2}\le C_c(\log T)^{-1/2},\quad
j^{-1}\le C_c(\log T)^{-1}.
$$

另有 $j^{-2}=O_c((\log T)^{-2})$，且 $j/t+j^2/\sqrt t=O_c((\log T)^2/\sqrt T)$。两坐标欧氏范数最多引入固定的 $\sqrt2$ 或对应坐标常数，再取整段半窗最大值，得到正文式 (4)。常数可统一增大为一个 $C_c$；起始阈值可依赖固定系统和 $c$。$H_T$ 只在足够大 $T$ 使用，分母的符号及对数定义域无边界问题。

## 5. 小半阶前因子与未证指数的界线（L52）

接受的显式谱尾、Haar 层上界保留 $R$ 与 $\varepsilon$ 的数值系数。物理半窗界中的小系数是 $C_cH_T\varepsilon/\sqrt{\log T}$ 里的 $\varepsilon=4.55\times10^{-8}$，并非已经给出 $C_c$ 的数值或可计算的全部起始阈值。第二坐标、点值换范数及深度比例常数不能在解释数值时丢弃。

固定 $\varepsilon>0$ 时，最终控制幂次仍含半阶项。它不能推出 $\sigma>1/2$，不能把 $R\lambda$ 项的平方解释成单独的 $O(\lambda^2)$ 谱尾，也不能从一个固定预算证书推出 $d_{\bar U_1}(R)=O(R^{-\gamma})$。即使有限预算证书同时适用于所有 $R\ge0.741$，它仍只提供同一个固定误差上界。

若要证明实际正幂距离率或严格改善谱衰减指数，仍需同一真实源的一族逼近元，给出共同的预算与趋零误差关系。正文对此边界表述正确。无需数学修正；引用时应保留两项及两类余项，不把小前因子称作已证的更高渐近指数。

## 6. 验证与交付

完成正文与七项实际采用依赖的字节哈希绑定、谱投影及幂界的解析复推、同一证书预算和误差的核对、真实驱动及半窗调用域检查。首个硬缺式：声明域内无。第 31 阶数值输入按最新接受回执的有限认证范围采用，未重跑节点或原大型数值系统。

唯一新增文件为本回执；正文、前置回执和依赖保留原字节。没有提交或发布。
