# B3.6 多项式小除数子域：逐式审稿回执

**判定：子域 PASS；冻结父题 PARTIAL。** 对每个固定的原有限频 AR(2) 系统，在其实际相位闭包的非平凡商角色满足稿件多项式小除数条件时，真实 matched-row 末槽残差沿任意整数联合路径 $T,L\to\infty$ 趋零。实际 $G$ 可有非守恒交叉块。常数可依赖固定系统、标签和小除数常数。

- 逐式审稿人：`chat_12722761-078f-5751-32cb-bc648aa6d6e9`（`openai/gpt-6.2-sol`）；未参与受审稿或所核接口的推导、写作和修改。
- [受审稿](../theory/B3_mixed_metric_polynomial_divisors.md) SHA-256：`882a3af4de2f98132d0d49b3b3aa43bff373fdcc0d93228db86343bdbc47d94a`。范围限于此稿和下列调用接口，不含 #545/#546。
- [冻结注册表 B3.6](../../plan/04_QUESTION_REGISTER.json#L907) 条目 SHA-256：`692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。

## 1. 真半阶源及闭包计数

**稿 §1，配合 [B2.3 §§3–4](../theory/B_METRIC_ORBIT.md#3-分母详细平衡及谱)。** 用未归一化的平衡测度 $d\xi^2m_H$，即有 $P^*g=\int \xi^2 g\Phi\,dm_H$、$PP^*=\mathcal A$、$0\preceq P^*P\preceq I$。这里 $d$ 与特征均来自实际 $G$；守恒坐标只用于参数化轨道。对标量输出 $y=\ell^\top w$，创建向量的第 $n\ge1$ 阶为 $n\,\mathrm{Sym}(\ell\otimes w^{\otimes(n-1)})/\sqrt{n!}$。与查询特征配对得到 $y(\theta)K_G(\theta,\varphi)$，积分乘 $\xi_\varphi^2$ 后正好是 $d(\theta)y(\theta)$。因此 $Pa_y=y$ 是有界 Fock 向量的真实读出。对谱变量 $\lambda\in[0,1]$，$|1+p\lambda|\gtrsim1+R\lambda$ 在 $\Re p\ge-1/2$ 一致；$\sqrt R\|F_p\|=o(1)$ 来自 $R\lambda/(1+R\lambda)^2$ 的支配收敛。$pP^*F_p\to a_*=U^*u_y$ 同理由 $\lambda>0$ 上的乘子 $p\lambda/(1+p\lambda)$ 给出；所需的是 $u_y\perp\ker\mathcal A$，可由选择保证。投影到实际商角色不会扩大第 $n$ 阶的 $nd_*$ 支持；截去 Fock 阶数先得到阶乘尾，再作 Fourier 投影只损失固定多项式。常值轨道可直接取 $d_*\ge1$。

**稿 §§1–2。** $H=\overline{\langle\alpha\rangle}$ 使 $\chi_u(\alpha)=1$ 当且仅当 $u=0$，且两角色旋转值相同当且仅当它们是同一商类。负一模式用一个环境圆坐标的两点限制表示，阶数有限的角色也按同一规则归类；非平凡有限阶角色仍参与计数。$\#\{|u|\le K\}\le \#\{h:|h|_1\le K\}=O((1+K)^m)$，无需关系格饱和。移位盒内差角色长度至多 $2K$；盒内非平凡角色到 $1$ 的弦距下界用 $K+|v|$。把 $1$ 加入角距计数、剔除平凡项后，排序第 $j$ 的圆周距离至少 $c'j(1+K+|v|)^{-\sigma}$；逆距平方和因此只付出 $(1+K+|v|)^{2\sigma}$。Cauchy–Schwarz 后的指数是 $\sigma$，没有额外的盒基数因子。解析乘子按商类合并依然绝对可和，因为 $|[h]|\le |h|_1$；有限分量、共振或无活动频率均不会留下漏扣的 Haar 均值。用固定核的去均值部分控制行平均项，得到稿第 25 行强迫界；取 $K=\lceil C_2\mathscr W(R)\rceil$，阶乘余项可压到 $O(R^{-2})$。

真实历史 Gram 的对角是 $N$，非对角几何和是 $O((1+K)^\sigma)$，行列绝对和至多 $C(1+K)^{m+\sigma}$；任意连续区间的起始相位只带来模一因子。$K=\lceil C_3\log T\rceil$ 时，恢复有界的 $d^{-1}$ 和一致 $O(T^{-2})$ 的点值尾，即得稿第 31–34 行。固定比例外壳用的是全部历史的 $N=T-1$，无需局部相位截断。

## 2. 低弧及复轮廓

**稿 §3 第 38 行；[一般度量强迫稿 (8)–(10)](../theory/B3_matchedrow_general_metric_forcing.md#3-跳过逐层求和的-resolvent-接口)、[残差稳定稿 §2](../theory/B3_matchedrow_residual_stability.md#2-直接对真实残差做层-resolvent)、[内移稿 §2](../theory/B3_nonconformal_normal_rate.md#2-真实层系数的变形轮廓)。** 令 $N=I-\mathcal A$、$M=I-A$，采样为 $J$。两 resolvent 作差后中间项为 $w(MJ-JN)=w(J\mathcal A-AJ)$，两侧各乘 $1+p$，合成系数 $p(1+p)$；$dw/w=dp/[p(1+p)]$ 正好抵消它。归一化递推保留 $Z_t$、移位次序及真实末槽。有限矩阵极点 $-Z_t\le-1$，理想 resolvent 在变形半平面解析；固定 $T$ 时 $U_T(p)=O_T(B(p)/R)$，远端闭合积分由 $B(p)=O(R^{-s})$ 消失，且变形不跨 $p=0$。

在 $p=-1/2+iv$ 上，首段真实步的强迫能量累计给 $C(1+|v|)B(v)$；晚历史乘积指数 $3/4$ 来自实际 $S=\int P_\theta/d\,dm_H\preceq I$ 和滑窗均值。固定滑窗一致性可对 $P_\theta/d$ 的绝对可和商 Fourier 级数逐角色求平均，含有限分量；$Z_t=t d(\theta_t)+O(1)$ 则由同一固定核的几何和给出。故低段积分用
$$
 C T^{-1}\int_{|v|\le K_0\sqrt T}(1+|v|)^{1-s}
 \max\{1,(T/(1+v^2))^{3/4}\}\,dv=O(T^{-s/2}),\qquad 0<s<1/2 .
$$
连接线长度 $O(V^2/D)$、因果能量给 $|U_T|\lesssim T^{-1/2}B(p)$，贡献 $O(T^{-1/4}\mathscr W(V)^\sigma)$ 或更小。$D=\max(T,L)$ 使两段均有 $|w|^{-L}\le e$。长弧 $V\le R\le R_0$ 每壳弧长 $O(R)$，同一能量估计给总量 $C\varepsilon(V)\sqrt{R_0/T}\mathscr W(R_0)^\sigma=o(1)$。固定 $\sigma>0$ 时最终 $V<R_0<\kappa T$。

## 3. 过渡壳的耗散及余项

**稿第 40–42 行；[两阶平均稿 §§1–4](../theory/B3_nonconformal_weak_source_rate.md)、[二进稿 (1)–(3)](../theory/B3_nonconformal_transition_dyadic.md#1-同槽项的精确消去)、[有序读出稿 (1)–(5)](../theory/B3_nonconformal_ordered_readout.md)、[可变轮廓稿 §§2–3](../theory/B3_nonconformal_variable_contour.md)。** 固定 $K_*$，$D\le C_{K_*}T\log T$；在过渡壳有 $2\Re p+1=\tau R^2$，而 $\tau R_0^2\gtrsim T/(\mathscr W(T)^{4\sigma}\log T)\to\infty$。故 $q=\bar p/T$ 的实部非负，冻结步的耗散分子至少 $|q|^2=h^2$，实际步在整段亦收缩。$J,J_2$ 的双线性解析延拓及两次减去 Haar 均值后的余项可逐非平凡商角色除以小除数；缩条带吸收固定多项式。这给出继承的二阶共轭及 $K^*MK\preceq M-ch^2S+Ch^3I$（此处 $K,M$ 是平均算子及共轭度量）。Fock 截断秩 $O((1+n)^{d_w})$，由阶乘尾及 $n=O(\log(1/\delta))$，$[\delta,2\delta]$ 可取距谱 $\gtrsim\delta^2$ 的切点。低谱末槽范数为 $O(\delta^{1/4})$，因为对低谱单位向量，盒内点值界为 $C(1+n)^{m/2}\sqrt\delta$，盒外一致尾为 $O(\delta)$。

取 $\delta=h^{1/16}$ 及 $N=\lceil A h^{-2}\delta^{-1}\log(1/h)\rceil$。由 $h\ge \mathscr W(T)^{-2\sigma}$，$N$ 至多为固定对数幂。高谱在该窗口衰减，低谱贡献 $O(h^{1/64})$；共轭实际乘积与冻结乘积的差至多 $C(Nh^3+hN(N+1)/T)=O(h^{1/64})$，其中末项和 $N/T$ 均可用固定对数幂除以 $T$ 控制。由收缩继续向过去推进，得到 $T^{-1}|\sum_{t<T}\langle v_t,a_*\rangle|\lesssim h^{1/64}$。

有序消去使用更新后的同槽 $v_t$：$\langle v_t,P_t b\rangle=(Z_t/p)\langle v_{t+1}-v_t,b\rangle$。代入 $Z_t/d(\theta_t)=t+e_t$、$e_t=O(1)$ 并离散分部求和，$a+pP^*F_p=a_*$ 正好合并 Haar 项。恢复分母 $|Z_T+p|\gtrsim T$ 后，每壳主项 $O(h^{1/64})$，总和 $O(\kappa^{1/64})$。末槽点值每壳至多 $C((1+\log T)^{m/2}/\sqrt R+T^{-2})$。行和误差用 $\sum_t\|\Delta v_t\|\lesssim\sqrt T$、$\|a\|\le C$ 得分子 $O(\sqrt T/R)$；原行平均项也为此阶。此处两项都保留 $1/R$，恢复分母后每壳是 $O(T^{-1/2})$。前缀端点及直接项可用 $O(R^{-1/4}+R^{-1})$ 的分子界：把固定条带的指数系数界与 $C\|F_p\|=O(R^{-1/2})$ 的逐系数界取几何平均，再除小除数。它们每壳带 $R/T$。故 $O(1+\log\mathscr W(T))$ 个壳的余项一致趋零，无需给弱源谱余量乘上壳数。

固定 $\kappa>0$ 的外壳保留完整分母 $|Z_T+p|\gtrsim T+R$。实际槽质量给同槽分子 $O((T/R)^{3/2}\sup_{|p|\ge\kappa T}\sqrt{|p|}\|F_p\|+T^{-3/2}T/R)$，上确界限于该半平面。Haar 项用 $P^*$ 作用于固定三角多项式来逼近 $a_*$；角色分离 $H$ 上的点，故其在平衡空间稠密。对固定近似函数作去均值分部求和，误差分子为 $O_{\kappa,h_0}(\sqrt T/R)$；另两项分别是 $T/R$ 乘谱极限误差和逼近误差。端点仍由 $R^{-1/4}$ 控制。乘壳长后各权重可几何求和，即使 $D$ 达 $K_*T\log T$ 也不须按壳数乘一个无速率小量。先固定 $\kappa$ 和近似函数取 $T\to\infty$，再消去逼近误差并令 $\kappa\downarrow0$，得到 $L\le K_*T\log T$ 的一致 Duhamel 误差。

## 4. 实际固定点与深尾接桥

**稿第 44 行；[真实递推 (1)、(11)](../theory/B3_matchedrow_joint.md)、[临界权稿 (A)、(B) 与 §4](../theory/B_PROPAGATION_CRITICAL_TAIL.md)、[有限前缀深尾 (5)](../theory/B_PROPAGATION_LONG_DEPTH.md#3-物理换算和可计算-l_0)。** 真实残差是 $r^{(L)}=r^*+M^L(y-r^*)$，$Qr^*=y$；因此中等深度确需分别控制 $r_T^*$、$(M^Lr^*)_T$ 与 $M^L y$。在线正交投影的能量差可求和，给 $\widetilde r^*\in\ell^2$ 和 $r_T^*\to0$；相似变换的物理末槽乘子有界。多项式条件蕴含临界权假设 (A)：对环境 $h\notin\Lambda$ 有 $|[h]|\le |h|_1$，指数权可和。由该稿的一致幂界，固定有限截断 $f$ 的精确预像 $\widetilde Q^{-1}(Zf)\in\ell^2$；末行平滑为 $O(T^{-1/2})$，余部由 $\ell^2$ 尾控制，故 $\sup_L|(M^Lr^*)_T|\to0$。理想层由 $y=\mathcal A^{1/2}u_y$ 得 $L^2$ 衰减，对固定角色盒先取极限、再用统一解析尾去盒，故在实际相位点上一致趋零。

深尾直接估计实际有限前缀的 $(M^L(y-r^*))_T$。若 $K_*>4q_{\max}(C_0+1/2)$，则在 $L\ge K_*T\log T$ 时上界为 $C T^{C_0+1/2-K_* /(4q_{\max})}=o(1)$；加回实际 $r_T^*$。中等深度的证明允许先选任意固定 $K_*$，故两段用同一个常数覆盖全部整数路径。指数深尾与临界权各自估计的对象不同，二者在上述物理恒等式中分别匹配。

## 父题充分／必要配对

本稿给的是固定多项式小除数子域的充分性：在相同真实系统、协议和物理末槽上，对所有联合发散路径成立。$K_*T\log T$ 是两种证明估计的接缝；这里没有推出达到给定物理容差的同域必要深度或匹配速率。原 B3.6 的完整冻结系统域、同精度量词下的充分／必要配对及 B2/B3/BP 父覆盖仍应单列为 **PARTIAL**。本次逐式复核在受审子域无阻断项。
