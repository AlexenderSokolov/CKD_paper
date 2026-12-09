# A2.3-pointwise 固定单频的匹配上包络

**PASS。** 对原题所要求构造的一个固定真实非退化频率，取事先登记的 $\alpha_0=\sqrt2-1\in\mathcal A_{1/4,1}$。上界 $D_N^2=O(M_N^2/N)$ 对每个充分大的整数成立，而同一轨道沿一列无界整数达到 $\gtrsim M_N^2/N$。冻结卡明确接受无界子序列的点态匹配。

原题 SHA-256 `fa1073d2ca156be9e07e292b894ed8f7beadd2b3958d2000bfb0c5ff63e04282`。新上包络作者 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6`，端点下界作者 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`；pointwise 账本另列 `chat_0d5643c9-f354-4eee-b085-c30986c72233`。本次审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，冻结注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A2.md](../theory/A2.md)，SHA-256 `a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20`
- [A2_fixed_frequency_lower_bound.md](../checks/A2_fixed_frequency_lower_bound.md)，SHA-256 `dfc303d7e051373d0b6c9a45ff3c57d069578bedb956e18e4edf0ddea8bb7141`
- [A_LOCAL_HARDY_PHYSICAL_LOWER.md](../theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md)，SHA-256 `6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1`
- [A_LOCAL_HARDY_ENDPOINT.md](../theory/A_LOCAL_HARDY_ENDPOINT.md)，SHA-256 `5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536`
- [A2_single_frequency_endpoint_upper.md](../theory/A2_single_frequency_endpoint_upper.md)，SHA-256 `fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4`
- [A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md)，SHA-256 `c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6`

冻结 [单频 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 的实际 SHA-256 为 `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2`。非作者旧审只用于追溯版本，本记录重新推导硬边界估计。注册 A2.md 仍是同一稳定主入口，固定下界量词表及新上包络由绑定附件合读。

## 完整 Hardy 函数与有限谱导数

真实圆轨道使用同一实际 $G=I_4$、相邻状态、零初值、先预测后揭晓标签和单位源增益。令 $n=t-1$，复合实标签为 $e^{-1}\zeta_1^{n+2}$，两坐标的实际 Hardy 系数均为实数，因此其复合模平方保留两行误差之和。目标角色为 $\zeta_{-1}$。冻结 Hardy 等距给 $D_N^2=\|\mathcal T_NF\|_2^2$，其中 $F=B/A$、$B=e^{-1}\zeta_1^2/(1-z\zeta_1)$、$A=\sum_jp_j/(1-z\bar\zeta_j)$。

有限分母保留全部物理极点所在目标角色。盘内实部至少 $p_0/2$，圆周无极点处实部等于保留质量的一半。目标简单极点在比值中可消去，有限比值在闭盘邻域内解析。索引 $|j|\le K$ 的小弧相互分离，弦距下界为常数乘 $K^{-\sigma}$。近第 $l$ 个保留原子写 $F_K=b_l/p_l+\widetilde B_l/A_K$。$\widetilde B_l$ 的唯一近极点相消，余额和导数分别至多 $CK^\sigma$、$CK^{2\sigma}$，背景 $A$ 同样如此。设 $A_K=P/2+iY$，则 $Y'=-\sum_jp_j\csc^2((t-\theta_j)/2)/4<0$。自身一项等于 $p_l/4+(Y-Y_{\rm bg})^2/p_l$，推出 $-Y'\lesssim(K^{2\sigma}+Y^2)/p_l$。在小弧的两侧以 $Y$ 作积分变量，一次消去平方导数中的因子，得到每弧贡献至多
$$
\frac{CK^{2\sigma}}{p_l}\int_\mathbb R\frac{K^{2\sigma}+y^2}{((P/2)^2+y^2)^2}\,dy
\lesssim K^{4\sigma}/p_l .
$$
$P\ge p_0$ 保持积分常数一致。分子导数项利用不交小弧的总弧长只贡献 $O(K^{4\sigma})$。补弧直接界为 $O(K^{6\sigma})$。由于 $\sum_{|l|\le K}p_l^{-1}\lesssim p_K^{-1}$ 且阶乘质量压过 $K^{2\sigma}$，全导数平方积分至多 $CK^{4\sigma}/p_K$。Parseval 给第 $N$ 阶起的尾范数至多 $CK^{2\sigma}/(N\sqrt{p_K})$。

## 单原子模型与完整谱尾

分开加入两个同阶正负原子。对当前新增点 $\xi$，记 $A_*=A_I(\xi)$、$B_*=B(\xi)$、$h=p/A_*$、$q=(1+h)^{-1}$。冻结旧背景的增量精确为
$$
R_\xi(z)=-\frac{B_*p}{A_*^2(1+h)}(1-qz\bar\xi)^{-1},\quad
1-|q|^2=\frac{p(2\Re A_*+p)}{|A_*|^2|1+h|^2}.
$$
系数几何和给模型尾平方 $|B_*|^2p|q|^{2N}/[|A_*|^2(2\Re A_*+p)]$。利用 $u(1-u)^N\le1/(N+1)$ 及 $|B_*|\lesssim j^\sigma$，得 $Cj^{2\sigma}\min(p_j,(N+1)^{-1})$。独立用有理复数核验 27 个冻结背景取值等式及 36 个系数尾等式。

在新增点的 $\sqrt p$ 小弧上，旧背景与真实分子的变化均至多 $Cj^{2\sigma}|t|$。四个分式实部下界统一正，故直接比较两增量产生 $O(j^{3\sigma}|t|)$。一侧积分到 $\sqrt p$ 后的 $L^2$ 误差为 $O(j^{3\sigma}p^{3/4})$。补弧用 $|G|+|R|\lesssim j^\sigma p/|t|$，同得 $O(j^{3\sigma}p^{3/4})$。由 $N=0$ 的尾界及阶乘质量，全增量在 $H^2$ 绝对可和。紧子盘的旧 Cauchy 和一致收敛，故该 $H^2$ 极限等于完整实际 $B/A$。本论证只在有限有理函数上用圆周逐点估计。

取最大 $K$ 满足 $p_K\ge K^{2\sigma}/N$，其后继严格低于阈值。两个阶乘比较给 $K\asymp M_N$，有限尾上界化为 $CK^\sigma/\sqrt N$。由 $p_{j+1}/p_j\le1/(j+1)$，在再走固定 $b>2\sigma$ 步后质量低于 $1/N$。中间固定数量的原子用模型的 $1/(N+1)$ 分支，其余用质量分支及加权几何和，得到同一尾范数阶。误差尾至多 $CK^{3\sigma}p_{K+1}^{3/4}\le CK^{9\sigma/2}N^{-3/4}=o(K^\sigma/\sqrt N)$。总尾平方因此 $O_{\kappa,\sigma}(M_N^{2\sigma}/N)$，常数和起效点对各先固定的类一致。原候选 $M_N^{4\sigma}\log N/N$ 在这些类上都被更小的全大整数上界排除。

## 固定物理频率的匹配峰值

固定 $\alpha_0=\sqrt2-1$。最近整数的二次范数给 $\|h\alpha_0\|\ge1/(4|h|)$。取 Pell 序列 $(1+\sqrt2)^n=m_n+q_n\sqrt2$，有 $\|q_n\alpha_0\|\asymp q_n^{-1}$。尾原子从真实物理极点 $e=-1$ 平移 $q=q_n$，弦距 $d\asymp q^{-1}$。有限背景中该极点贡献为 $p_e/(1-\xi\bar\zeta_e)$；近盒内其余角色用实际算术分离，远盒用多项式分母损失乘完整阶乘尾，故其余背景是 $O(1)$。真实 $|B_*|$ 与背景模均为 $\asymp d^{-1}$，背景实部仍为保留质量的一半。由此冻结径向模型的尺度 $\Delta=|1+p/H|-1\asymp p d^2$。

在半径 $1-\Delta$、模型极点的相位附近，小弧误差由有限背景的 Lipschitz 界和盒外尾 $\tau_{2q}/\Delta$ 控到 $o(1)$。高通检验 $w^N(\Delta/(1-rw))^2$ 的低阶系数为零，$L^1$ 至多 $\Delta$，平方 $H^2$ 至多 $2\Delta$。小弧外的 $L^2$ 范数为 $O(\Delta^{5/4})$。精确模型配对的模在 $N\le1/\Delta$ 时至少 $c p d$，逼近误差是 $o(\Delta)$，故真实尾平方至少 $c'p$。取严格递增子列 $N_q=\lfloor1/\Delta\rfloor$，得 $N_q D_{N_q}^2\gtrsim q^2$，且由 $p\asymp1/(q-1)!$ 有 $q\asymp M_{N_q}$。固定频率、始态、度量和物理读出全程相同，仅 $N$ 和证明所用的尾原子改变。

## 冻结量词

点态合同要求构造或固定一个真实频率，卡片的下界量词为 $\exists\alpha\,\exists c\,\exists N_j\uparrow\infty$。固定下界附件在新上界之前已登记同一 $(1/4,1)$ 类和 $\alpha_0$。该具体频率的点态上包络已定为有限正的归一化上极限，原候选在同一域被排除。全大整数逐点同阶下界仍未获得，卡片允许把上包络与其匹配子序列作为点态结论。注册入口的量词说明与新旧附件合读，附件中较早的“待匹配”状态文字由当前实际版本结论补全。族最坏问题另按其完整量词出回执。
