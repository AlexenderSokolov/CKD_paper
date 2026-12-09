# BP.3 四相位联合失谐固定层逐式审查

**指定实际度量下的固定层子项 PASS。BP.3 父题回执 NEEDS_REVISION。** 审稿人 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，角色 equation_audit，独立于作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）的此次推导。实读 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c，冻结注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，268 项校验通过。BP.3 题哈希为 3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe。

| 实际输入 | SHA-256 |
| --- | --- |
| [B 卡 §6.3](../../tasks/B_DEPTH_ALL_REMAINING.md) | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |
| [固定层作者稿](../theory/B_PROPAGATION_JOINT_DETUNING_FIXED_DEPTH.md) | c95481fdfee0e3234846ba49a565a61409fe30b3ce0bd975047ce87845d2e7ca |
| [第一层稿](../theory/B_PROPAGATION_JOINT_DETUNING_FIRST_LAYER.md) | 7d078823647343f7b04dcdccd361d7685cdc3c4d2b32157cb858bf364a26798a |
| [实际度量核](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [末槽强迫算子](../theory/B_PROPAGATION_FORCING_VARIATION.md) | 5877a1d557677052f45705999ee4791a1382c2d9b9f51d1298a08be0bd51032a |

## 实际因果行与积分的归一

令 $\lambda_p=e^{i\alpha_p}$，$A_1=2\cos\alpha_p$、$A_2=-1$、$x_0=0$、$x_1=1$。在每条轨道上参数固定，$x_t=\sin(t\alpha_p)/\sin\alpha_p$、$z_t=(x_t,x_{t-1})$。由首层稿的参数式有 $\beta_p=2\arctan(1/(2p-1))$，故 $p\beta_p\to1$。令 $m$ 沿 4 的倍数，先固定有限 $c\ge0$，选 $m\beta_p\to c$。以 $u_t=(t-1)/m$、$k_t=(t-1)\bmod4$ 记相位。写 $\gamma_t=(t-1)\alpha_p$，则 $z_t=(\cos\gamma_t+\cot\alpha_p\sin\gamma_t,\sin\gamma_t/\sin\alpha_p)$。对每个固定 $R$，在 $1\le t\le m+R$ 上共同误差至多 $C_R(|\beta_p|+|m\beta_p-c|)$，可用 $z_{k_t}(u_t)$ 替代实际状态求极限。

对固定 $G=\operatorname{diag}(2,1)$，实际核比 $q_{ts}=\exp(z_t^\top G z_s-z_s^\top Gz_s)$。$Q_{ts}=\mathbf1_{s\le t}q_{ts}$，$Z_t=\sum_{s\le t}q_{ts}$，$A=D^{-1}Q$、$U=I-A$、$D=\operatorname{diag}(Z_t)$。状态在固定有界集，真实核有共同正下界 $q_*$ 和有限上界 $q^*$，且 $Z_t\ge q_*t$。极限核为稿中 $q_{rk}(u,v)$，对 $t,s\le m+R$ 的逼近一致。每个来源相位的步长为 $4/m$。对连续四分量 $f$，逐相位 Riemann 和给
\[
\frac1m\sum_{s\le t}q_{ts}f_{k_s}(u_s)
 -\frac14\sum_{k=0}^3\int_0^{u_t}q_{k_tk}(u_t,v)f_k(v)\,dv=o(1).
\]
一致性来自共同模连续性在长度 $4/m$ 的区间上控制积分偏差，且每个相位的端点长度误差为 $O(m^{-1})$。因此以 $f=1$ 得 $Z_t/m$ 的对应公式。分母中的 $1/4$ 在 $\mathcal A_c$ 中约掉，在 $h_c$ 中给分子因子 $4$。对 $u>0$，令 $v=us$ 可将积分各除以 $u$。另有 $g_c(u)/u=\int_0^1 e^{-4icu s}\,ds$ 连续延到零，故 $h_c$ 与 $\mathcal A_c f$ 在零可连续延拓，$\|\mathcal A_c\|_\infty\le1$。

## 层间一致性和小前缀

对固定有限真实前缀，$(I-U)Q^{-1}=D^{-1}$，所以 $v_{m,j+1}=v_{m,j}-A v_{m,j}+D^{-1}b_p$，从 $v_{m,0}=0$ 起步。因 $\lambda_p^4=e^{-4i\beta_p}$，$b_{p,t}=\sum_{l=0}^{t-2}e^{-4il\beta_p}$。除以 $m$ 后，在 $t\le m+R$ 上一致趋于 $\int_0^{u_t} e^{-4icv}\,dv=g_c(u_t)$。几何和的模至多 $t-1$，故 $|b_{p,t}/Z_t|\le1/q_*$，包括最早各槽。又因 $A$ 为非负行随机阵，每个固定 $j$ 有 $\|v_{m,j}\|_\infty\le(2^j-1)/q_*$。连续层由相同范数递推有固定 $j$ 的共同界。第一层比值在 $t\ge\epsilon m$ 一致收敛至 $h_c$，因为 $Z_t/m\ge q_*\epsilon$。

设归纳结论已对层 $j$ 和任意正截点成立。将 $A v_{m,j}$ 与 $\mathcal A_c V_j$ 比较。对 $t\ge\epsilon m$，先去掉 $s<\delta m$ 的真实来源，贡献至多 $C_j(\delta+m^{-1})/\epsilon$。连续积分中 $v<\delta$ 的贡献也至多 $C_j\delta/\epsilon$，用到分母至少 $4e^{-4}u_t$ 且大 $m$ 时 $u_t\ge\epsilon/2$。剩余实际输入与上一层连续输入的一致差趋零，区域内的实际归一行质量至多 1。按固定截点 $\delta$ 分组的 Riemann 和仍有共同模连续性，截点对齐只差有限个网格项。故先令 $m\to\infty$ 得层误差上极限至多 $C_j\delta/\epsilon$，再令 $\delta\downarrow0$。加上上一层在查询槽的一致差和第一层输入差，完成 $V_{j+1}=V_j-\mathcal A_c V_j+h_c$ 的归纳。

为包含 $m+r$，可把连续递推暂定义至 $u=2$，把每层归纳同时做到 $m+R$，其中 $R\ge r$ 固定。超过 $m$ 的有限个来源在归一行中贡献 $O_R(m^{-1})$，不会累计成额外积分项。$u_{m+r}\to1$，$k_{m+r}=(r-1)\bmod4$，故由连续性得稿中末槽值。估计在深度先固定后成立。

## 二层严格正虚部

令 $c=\pi/2$，有 $g_c(1)=0$，而 $\operatorname{Im}g_c(v)=-\sin^2(\pi v)/\pi$。由 $V_1=h_c$、$V_2=2h_c-\mathcal A_c h_c$，末槽
\[
\operatorname{Im}V_{2,r}(1)=
\frac{\sum_k\int_0^1q_{rk}(1,v)\,[-\operatorname{Im}h_{c,k}(v)]\,dv}
     {\sum_k\int_0^1q_{rk}(1,v)\,dv}.
\]
对单位圆状态，用 $|z^\top Gz'|\le2$ 和 $(z')^\top G z'\le2$ 得 $q_{rk}\ge e^{-4}$。配方
$z^\top Gz'-(z')^\top Gz'=z^\top Gz/4-(z'-z/2)^\top G(z'-z/2)$
给 $q_{rk}\le e^{1/2}<2$。在 $1/4\le v\le3/4$，$\sin^2(\pi v)\ge1/2$，并有 $h_c$ 的分母至多 $8v\le8$，故 $-\operatorname{Im}h_{c,k}(v)\ge1/(4\pi)$。外层分母也至多 8，四个来源各积分半个单位区间，遂得每个相位 $\operatorname{Im}V_{2,r}(1)\ge e^{-4}/(16\pi)>0$。

## 数值诊断和原合同范围

读了运行 <run id="99aba1d6-518f-49ac-96ac-db2b9b526ed8" /> 的完整日志，SHA-256 为 99096cf247c2de92bce80d0ec00d4d7a5cad71c7d166cedc7325afe86e09cc81。运行提交 c3f29394332d592c40a6578c2d87a2a1ebcc49ca 使用 <file path="experiments/ckd_exact_closure_20261207/bp3_volterra_detuning_limit.py" />，对连续算子采用 24、48、96 阶网格和 1 至 256 层。最高两阶比较的是所记录末端响应，最大差约 $2.2649\times10^{-13}$。$c=\pi/2$ 的两个轴分别在第 9、11 层见到约 3.66967、4.63300 的峰值，$c=0.5$ 第一轴的观测峰值为第 68 层。这些量只有浮点诊断的证据强度。二层符号与固定层联合极限由前面的解析推导给出。

本稿覆盖指定 $G$、四阶失谐商和每个先固定的深度。允许层数随 $m$ 增长时，首个缺式是对 $v_{m,j}-V_j$ 的增长层数一致控制。父题另外要求真实物理 source 误差的有效 $T_0$ 门槛，以及与短层包络接桥的长层全尾。本回执的 PASS 限于上述子项。
