# A3.5 参数边界和读出量词的独立逐式审查

**A3.5 — PASS。** 冻结 §6.5 的真实先预测后更新协议、衰减端点、常值、零标签、扩张首修正零点、周期及 Schur 对照、抽象读出量词均成立。原问题 SHA-256 为 `54b42cf99a10604893e181abff7074f22177c57e7594248e50fded8c03d01cb6`。审稿人为 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色为 `equation_audit`。新增稿作者为 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`，所依赖的衰减或最大链证明作者含 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。审稿人未参与上述推导。注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A3.md](../theory/A3.md)，SHA-256 `5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588`
- [A3_growth.md](../theory/A3_growth.md)，SHA-256 `fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0`
- [A3_expanding_raw.md](../checks/A3_expanding_raw.md)，SHA-256 `e709a051a4aaca11c224a20466a667e932d28a827ba3de406a9cf3ecf0972fbc`
- [A3_expanding_root_isolation.md](../theory/A3_expanding_root_isolation.md)，SHA-256 `ba701080ca2493b2438aee45ef57e42b5c4e3a5548d57fc036c7862590b7e6d6`
- [A3_boundaries_and_contracts.md](../theory/A3_boundaries_and_contracts.md)，SHA-256 `1bbd21018f8b6617bc4a480321ca3c4632777b4068886ea6765714a54f62d16e`
- [A3_decay_and_boundary.md](../theory/A3_decay_and_boundary.md)，SHA-256 `cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1`

## 物理轨道和边界

固定 $G=g_*I_2$，由 $x_t=\lambda^t$ 及真实 $B=[1+\lambda\ \ -\lambda]$ 得 $y_t=\lambda^{t+1}$。更新只用已揭晓的 $y_t$，因此评估残差为 $r_t=y_t-W_{t-1}\phi_t$。对于有无穷多个非零标签的轨道，相对极限沿其全部非零指标，绝对误差仍对全部时刻有定义。

- $0<\lambda<1$ 时，由衰减尾界除以 $\lambda^{t+1}$ 得对所有 $t\ge2$ 的统一上界 $(1-\lambda)\sqrt{(1+a)e^a}/\lambda$。左趋 $1$ 时该界趋零，标签小于 1，故绝对误差也一致趋零。固定衰减参数的相对极限为 $(1-\lambda)C_\lambda/\lambda^3>0$。
- $\lambda=1$ 时，重复的实际特征和标签都固定。第一个残差为 1，第一次更新后精确拟合，后续预测残差全零。有限递推在 $1$ 两侧连续。逐式求导，$a(q_tq_1-q_1^2)$ 在 1 的导数为 $a_1(t-1)$，其余历史指数导数与零残差相乘。对 $t\ge2$ 有 $r_t'(1)=(t+1)-\sum_{s<t}r_s'(1)-a_1(t-1)$，由 $r_1'(1)=2$ 归纳得 $r_t'(1)=1-a_1$。同阶式也成立于带符号相对残差。右侧时间与参数的联合极限仍开放。
- 从正参数趋于 $0$ 时，将 $s=1$ 的精确项从 $C_\lambda$ 分出，以 $q_s\le\lambda$ 和 $\sum_{s\ge2}|r_s|\le J_\lambda$ 将余项除以 $\lambda^2$ 后界在 $a\lambda J_\lambda/\lambda^2=O(\lambda)$。故 $\lambda L_{\rm rel}\to1-g_*e^{-g_*}>0$。绝对残差的全时上界 $\max(\lambda^2,J_\lambda)$ 趋零。延拓点的状态从 $(0,1)$ 到 $(0,0)$，$B=[1\ \ 0]$ 对两个状态均给零标签，零初始化遂使所有残差为零，相对渐近指标无适用指标。
- 扩张时 $r_2=0$ 等价于递增的 $a(\lambda)$ 与递减的 $\int_0^1[1+u(\lambda-1)]^{-1}du$ 相等。两端行为给唯一根。独立有理点值复算用相邻指数差的原定义及交错指数式，在 $709/500$、$71/50$ 分别给 $-1/100<u_2<0$、$0<u_2<1/100$。作者有理闭区间证书的有限段复算通过，配合独立复核的全尾界给整段 $u_\infty>69/1000$。在首修正零点依然有 $|r_t|\asymp e^{S_t}$，除以 $y_t$ 后也趋于无穷。扩张成败表使用已有的衔接零集及并列交替常数，精确根数的覆盖见相邻审稿记录。

## 周期、稳定性与量词

对 $A_1=0,A_2=1$ 和 $(x_1,x_0)=(1,-1)$，标签为 $x_{t-1}$，两特征在实际 Fock 空间所张平面内的归一化内积为 $e^{-4g_*}$。该平面中两个补投影的乘积范数等于两条垂线夹角余弦的绝对值。重复两步使该平面上的误差至少按这个因子几何收缩，输入范数固定为 $e^{g_*}$，绝对和相对残差均趋零。一般固定 Schur 伴随矩阵保证状态有界和 $\sup_t\kappa_t<\infty$，由 $\sum_t\|r_t\|^2/\kappa_t\le\|W_g\|_{\rm HS}^2$ 得绝对残差平方可和。相对残差需要标签分母的独立控制。

固定特征，误差右乘 $P_t$，故 $r_t^W=W P_1\cdots P_{t-1}\phi_t=Wv_t$。任意固定秩一读出给弱收敛必要性，有限个输出坐标给充分性。HS 单位球上上确界不超过 $\|v_t\|$，沿 $v_t$ 的秩一读出取等，因而对应强趋零。真实 AR(2) 的量词限于生成轨道与读出相配的 $B$。合读主稿和专门边界稿时，边界稿首页给出全父域和剩余区段，冻结主入口仍是 A3.1 归约。A3.5 的独立边界验收保留 A3.4 的父域进度。
