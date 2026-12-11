Here is the result of "fetch" for the Page with URL https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd as of 2026-12-06T11:46:27.097Z:
<page url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd" icon="🧩">
<ancestor-path>
<parent-page url="https://app.notion.com/p/425b41f6f152818f9012e01466082755" title="章节与专题"/>
<ancestor-2-page url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f" title="CKD 研究总纲"/>
</ancestor-path>
<properties>
{"title":"06｜预测与算子恢复"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"🧩"}</iconMetadata>
<content>
<mention url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f">CKD 研究总纲</mention> · 上一章：<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">05｜Attention 实现、深度与整体保证</mention> · 后续：<mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">07｜实验结果与证据</mention> · 完整实例：<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">专题 B｜实例与反例详算</mention>

从前缀读出正确的下一状态，只检验了一个查询。把同一前缀对应的在线算子冻结，再改变查询方向，才能区分轨迹预测、可见空间恢复和完整参数恢复。本章沿二阶 CKD 的 source 固定点建立这三者与恢复率的关系。

<table-of-contents />

## 6.1 从一次预测写出整个算子的误差

给定二阶轨迹，$z_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$。用特征 $\phi_t=\phi(z_t)\in\mathcal H$ 表示输入，设 $\kappa_t=\|\phi_t\|^2>0$。设 $N$ 表示已经观察标签并完成的更新次数。全章采用无噪 source 固定点的在线表示，在线增益 $\omega_t=1$，从 $W_0=0$ 开始，并选定一个精确实现所有标签的 Hilbert–Schmidt 算子 $W_g:\mathcal H\to\mathbb R^d$，即 $y_t=W_g\phi_t$。在<b>看到标签前</b>作预测 $v_t^*=W_{t-1}\phi_t$，看到标签后把这次残差加回算子：

$$
r_t=y_t-v_t^*=E_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*,\qquad E_t=W_g-W_t .
$$

设 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$。代入上一式有 $E_t=E_{t-1}P_t$。这个投影把 $E_t\phi_t$ 精确清零，其他方向的误差随方向夹角而改变。对每个输出坐标用一次勾股定理，再对时间求和，就得到

$$
\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2 .
$$

<b>预测结论。</b> 若 $\sup_t\kappa_t<\infty$，则左边控制一个收敛的非负平方和，因而 $r_t\to0$。<b>恢复结论要另证。</b> 右边只使 $\|E_N\|_{\rm HS}^2$ 单调趋于某个 $\Delta\ge0$；指定算子恢复恰好要求 $\Delta=0$。用更新后的 $W_t\phi_t=y_t$ 作预测成绩会把每步投影自带的零误差误记成预测能力。固定点及预算的完整推导分别见 <mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜问题设定与 CKD 方法</mention>、<mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">03｜预测预算与一致性</mention>。

令 $S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$，$\Pi_S$ 为其正交投影。下表的 L1–L4 是对同一个已指定特征与目标提出的四个问题。Transformer 的计算深度 $L$ 另由第 5 章控制。

| 层级 | 冻结或比较的量 | 目前可以得到什么 | 条件与边界 |
| --- | --- | --- | --- |
| L1 轨迹预测 | 更新前的 $r_t=y_t-W_{t-1}\phi_t$ | 已建立 source 预算；M1、M2、R1 及训练评测已有轨迹预测结果 | 这里的无噪全时域表示与自核上界给出 $r_t\to0$ |
| L2 可见空间恢复 | $\lVert(W_N-W_g)\Pi_S\rVert_{\rm HS}$ | 周期收缩、目标相关判据、守恒指数可见极限已核验；共同尺度线性族有首窗驱动的逐系统几何率 | 训练网络有限探针测量的是功能响应，尚未给出同一特征算子的完整恢复 |
| L3 指定完整 $W_g$ 恢复 | $\lVert W_N-W_g\rVert_{\rm HS}$ | §6.3–6.5 把静态不可见误差与有序更新留下的误差分开；R1 有动态失败实例 | 在 L2 成立时还须 $W_g\Pi_{S^\perp}=0$；物理参数唯一性要按特征及结构单独判定 |
| L4 完整算子的定量恢复率 | 随新标签数 $N$ 变化的完整 HS 误差上界（本节单遍 $M=N$） | 完整有限维目标覆盖时有窗口几何率；共同尺度线性族的首窗量给出可计算的逐系统常数 | 族统一率还需统一最弱方向覆盖；一般非周期指数目标的定量率仍开放 |

对无结构线性 AR(2)，取 $\phi_t=z_t$，$W_g=B=[A_1\ A_2]$。无噪数据张满 $\mathbb R^{2d}$ 便唯一确定 $B$，而指定的单遍更新能否到达它取决于投影次序。在 RKHS 内，无结构先验的轨迹标签只唯一确定 $W_g$ 在 $S$ 上的限制。形式化构造的 $W_N$ 也不能直接从训练所得的网络参数 $\theta$ 读出。

```mermaid
flowchart TD
A["在当前特征上预测"] --> B["新标签到来前的残差"]
    B --> C["预算控制逐步残差的平方和"]
    C -->|"自核有界"| D["未来一步误差趋零"]
    B --> E["沿当前方向更新算子"]
    E --> F["I02 冻结算子并测试其他方向"]
    F --> G["仍有误差：Fig12"]
    F --> H["覆盖足够：可在指定空间恢复"]
```

## 6.2 Fig12 的反例怎样同时做到预测准确、参数恢复失败

用<b>无噪标量 AR(2)、线性特征 </b><b>$\phi_t=z_t$</b><b> 和零初始化的单遍 source 更新</b>。取 $(x_0,x_1)=(3/10,1)$，令 $x_{t+1}=(6/5)x_t-(1/5)x_{t-1}$，线性特征下指定表示等于物理参数行 $W_g=B=(6/5,-1/5)$。这个选择有两个作用。其一，前两个输入已经线性无关，所以两个无噪方程可唯一解出参数。其二，轨迹有闭式 $x_t=47/40-(7/8)5^{-t}$，以后进入的 $z_t$ 越来越接近 $(1,1)$ 方向。继续采样会不断检验两个系数的和，对两者之差的检验却越来越弱。

具体地，令 $v=(1,1)^\top/\sqrt2$、$w=(1,-1)^\top/\sqrt2$，以 $\vartheta_t$ 记 $z_t$ 相对 $v$ 的角度。每更新一次，二维误差行沿 $z_t$ 的法向；再更新一次，误差长度乘以 $\cos(\vartheta_{t+1}-\vartheta_t)$。闭式轨迹使转角平方可和，每一项余弦都严格为正，故首步残留非零，后续余弦乘积也严格为正。若首步已恢复目标，或前缀内出现正交的相邻方向，这一正下界便不成立。对本例有

$$
r_t\longrightarrow0,\qquad
E_t=W_g-W_t\longrightarrow\lambda w^\top,\qquad \lambda>0.
$$

$\|z_t\|$ 有界，故第一式也直接来自第 6.1 节。两式合起来排除了一个常见推论：即使无噪、模型完全正确、前两输入已满秩，新位置的预测趋准也不足以保证这个单遍算法恢复系数。这个实例针对具体算法、初值和轨迹；在同一批数据上联立求解可以恢复 $W_g$。这里的 Fig12 是项目的恢复诊断，原论文中研究 raw 归一化失败的 Fig.1 是另一条轨迹。

如果冻结大前缀上的 $W_N$ 重新预测早期输入，$E_Nz_1\to\lambda w^\top z_1=7\lambda/(10\sqrt2)>0$。继续在轨迹尾部测试和重测早期输入，使用同一组系数也会给出不同结果。闭式计算和数值检验见下方推导及 <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">07｜实验结果与证据</mention>。

<toggle heading="h3">
REC-01｜闭式、边界与满秩

令 $c=47/40,b=7/8,\rho=1/5$。$x_t=c-b\rho^t$ 满足

$$
x_0=c-b=3/10,\qquad x_1=c-b/5=1.
$$

并且

$$
(1+\rho)(c-b\rho^t)-\rho(c-b\rho^{t-1})
=c-b\rho^{t+1},
$$

所以它满足所给递推，初值唯一性给出闭式。由 $0<\rho<1$，$x_t$ 严格递增，且

$$
0<3/10\le x_t<c,\qquad
x_t-x_{t-1}=\frac7{10}5^{-(t-1)}.
$$

于是 $\kappa_t=x_t^2+x_{t-1}^2$ 严格递增，首值 $1+9/100=109/100$，上界为 $2c^2=2209/800$。精确可实现性是递推本身：

$$
W_gz_t=(6/5)x_t-(1/5)x_{t-1}=x_{t+1}=y_t.
$$

最后，

$$
z_1=(1,3/10)^\top,\qquad z_2=(57/50,1)^\top,
$$

$$
\det[z_1\ z_2]
=1-\frac3{10}\frac{57}{50}=\frac{329}{500}\ne0.
$$

若两个参数行在这两点上给相同标签，其差乘这个可逆矩阵为零，因此参数行相同。这给出无噪线性模型中的批处理可辨识性。
</toggle>

<toggle heading="h3">
REC-02｜转角、投影乘积与正极限

记 $n_t=\|z_t\|$、$\nu_t=z_t/n_t=k_tv+s_tw$、$k_t=\cos\vartheta_t$、$s_t=\sin\vartheta_t$，并设 $\alpha_t=z_t^\top v$、$\beta_t=z_t^\top w$、$\delta_t=\vartheta_{t+1}-\vartheta_t$。由轨迹闭式，

$$
\alpha_t=\frac{x_t+x_{t-1}}{\sqrt2},\qquad
\beta_t=\frac{x_t-x_{t-1}}{\sqrt2}
=\frac7{10\sqrt2}5^{-(t-1)}.
$$

$\alpha_t$ 严格增大而 $\beta_t$ 严格减小，所以 $\vartheta_t=\arctan(\beta_t/\alpha_t)$ 严格递减到0。又

$$
0<\vartheta_t\le\tan\vartheta_t
=\frac{\beta_t}{\alpha_t}
\le\frac7{13}5^{-(t-1)}.
$$

因此

$$
\lvert\delta_t\rvert<\vartheta_t,\qquad
\sum_{t\ge1}\delta_t^2
\le\frac{49}{169}\sum_{t\ge1}25^{-(t-1)}
=\frac{1225}{4056}<\infty.
$$

每次更新后 $E_t\nu_t=0$。在二维，令 $\xi_t$ 为 $\nu_t$ 的一个单位法向，则 $P_t=\xi_t\xi_t^\top$；$E_t$ 是沿 $\xi_t^\top$ 的行向量。把它再右投影到 $\nu_{t+1}^\perp$，长度恰乘

$$
\lvert \xi_t^\top\xi_{t+1}\rvert
=\lvert \nu_t^\top \nu_{t+1}\rvert
=\cos\delta_t.
$$

最后一式为正，因为 $\lvert\delta_t\rvert<\pi/4$。归纳得到有限乘积式。首步的精确值在 REC-03 计算，为 $\lVert E_1\rVert_2=28\sqrt{109}/545$。

为证明无穷乘积严格正，令 $a_t=1-\cos\delta_t$。有

$$
0\le a_t\le\delta_t^2/2,\qquad
a_t<1-\frac{\sqrt2}{2}<\frac12.
$$

故 $\sum_ta_t<\infty$。在 $0\le a\le1/2$ 上，$-\log(1-a)\le2a$，所以 $\sum_t-\log(\cos\delta_t)<\infty$。部分乘积单调不增且被正数

$$
\exp\!\left(-2\sum_ta_t\right)
$$

从下方控制，故极限存在且严格正。证明完毕。

乘积中的余弦可直接由数据计算：

$$
\cos\delta_t
=\frac{z_{t+1}^\top z_t}{\sqrt{\kappa_{t+1}\kappa_t}}
=\frac{x_{t+1}x_t+x_tx_{t-1}}
{\sqrt{\kappa_{t+1}\kappa_t}}.
$$

这给出可直接由轨迹计算的精确乘积表示。
</toggle>

<toggle heading="h3">
REC-03｜首步、正下界、单调性与夹逼

令 $a_t=E_tv$、$b_t=E_tw$，故 $E_t=a_tv^\top+b_tw^\top$。使用上一展开项中的 $k_t,s_t,n_t$。由 $E_t=E_{t-1}P_t$，

$$
\begin{aligned}
a_t&=s_t^2a_{t-1}-k_ts_tb_{t-1},\\
b_t&=k_t^2b_{t-1}-k_ts_ta_{t-1}.
\end{aligned}
$$

初值为 $a_0=1/\sqrt2$、$b_0=7/(5\sqrt2)$；首方向满足

$$
k_1^2=169/218,\quad k_1s_1=91/218,\quad s_1^2=49/218.
$$

逐项代入得到

$$
a_1=-\frac{196}{545\sqrt2},\qquad
b_1=\frac{364}{545\sqrt2},\qquad
\lVert E_1\rVert_2=\frac{28\sqrt{109}}{545}.
$$

下面证明该下界对后续 $b_t$ 持续成立。记 $\rho=1/5$。由 $\beta_t=\rho\beta_{t-1}$、$n_t$ 严格递增，

$$
\frac{s_t}{s_{t-1}}=\rho\frac{n_{t-1}}{n_t}<\rho,
\qquad k_t\ge k_1.
$$

下面归纳证明

$$
a_t<0,\qquad b_t\ge b_1,\qquad
\lvert a_t\rvert\ge k_ts_tb_1.
$$

首步前两条已由精确值得到，第三条等价于

$$
k_1s_1(b_0-b_1)\ge s_1^2a_0.
$$

代入 $b_0-b_1=399/(545\sqrt2)$，只需 $91\cdot399/545\ge49$，成立。假设三个结论对 $t-1$ 成立，则递推式使 $a_t$ 的两项都为负，并给出 $\lvert a_t\rvert\ge k_ts_tb_1$。同时

$$
\begin{aligned}
b_t-b_1
&\ge k_t^2b_1+k_ts_tk_{t-1}s_{t-1}b_1-b_1\\
&=s_tb_1(k_tk_{t-1}s_{t-1}-s_t)\\
&\ge s_ts_{t-1}b_1(k_1^2-\rho)>0,
\end{aligned}
$$

因为 $k_1^2=169/218>1/5$。归纳完成，从而得到全程严格正的下界。

为得到 $b_t$ 严格递增，使用

$$
b_{t+1}-b_t
=-s_{t+1}^2b_t+k_{t+1}s_{t+1}\lvert a_t\rvert
\ge s_{t+1}s_t(k_1^2b_1-\rho b_t).
$$

投影能量非增给出 $b_t\le\lVert E_t\rVert_2\le\lVert E_0\rVert_2=\sqrt{37}/5$。而精确常数满足

$$
(k_1^2b_1)^2=\frac{473027282}{3528954025}
>\frac{37}{625}
=(\rho\lVert E_0\rVert_2)^2.
$$

故上式严格为正。$b_t$ 递增且有界，因此有极限。

再由坐标递推和 Cauchy–Schwarz，

$$
\lvert a_t\rvert
\le s_t\lVert E_{t-1}\rVert_2
\le\frac{7\sqrt{37}}{65}\,5^{-(t-1)}.
$$

所以 $a_t\to0$。结合 $\lVert E_t\rVert_2^2=a_t^2+b_t^2$，得 $b_t\to\lambda$，且行向量极限是 $\lambda w^\top$。

最后，

$$
\lVert E_t\rVert_2-b_t
=\frac{a_t^2}{\lVert E_t\rVert_2+b_t}
\le\frac{a_t^2}{2b_1}
\le11.4\,25^{-t}.
$$

其中最后一个常数来自

$$
\frac{25}{2b_1}\left(\frac{7\sqrt{37}}{65}\right)^2<11.4.
$$

因为 $b_t\uparrow\lambda$、$\lVert E_t\rVert_2\downarrow\lambda$，上述两数是可计算的上下夹逼。以精确有理坐标计算到 $t=60$，区间宽度至多 $11.4\,25^{-60}$。

高精度证书给出 $\lambda=0.487148824464937867947365430250639933\ldots$。其无穷乘积与上下夹逼确定正极限，有限位小数为计算结果。
</toggle>

$364/(545\sqrt2)$ 是 $b_t=|E_tw|$ 的可达到下界，在首步取等；作为 $\lVert E_t\rVert_2$ 的界，它是非锐的。误差范数的下确界为 $\lambda$，每个有限 $t$ 都大于 $\lambda$。极限 $\lambda w^\top$ 保持 $1\times2$ 行向量的维度。

轨迹的闭式确定了转角，余弦乘积确定正极限，误差坐标给出夹逼。下面的实测量化了换一个查询或改变更新次序带来的差别。<mention url="https://app.notion.com/p/425b41f6f15281559938c0c70b8d4574">R01 B｜算子恢复反例</mention> · <mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差与固定深度</mention> · <mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">专题 B｜实例与反例详算</mention>

<b>R1 的预测、冻结系数和重放。</b> 20 个标量参数点均有根 $1$ 与 $\rho$。揭晓 399 个标签后，最大的自然下一步绝对误差为 $4.78\times10^{-11}$，冻结系数的谱误差为 0.121461–2.010443，同历史 OLS 的最大系数误差为 $5.99\times10^{-13}$。对上述锚点，保持同一快照再更新 32 次：早期两方向交替后误差为 0.022693，早期两方向分块后为 0.390121，末期两方向交替后仍约为 0.487149。早期两种次序用到相同样本多重集、相同更新数及相同最后方向；早期与末期的对照还改变了方向本身。这里随时间消失的是次模态，状态趋于非零常数。[R1 恢复与重放结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)

## 6.3 重复访问一组输入，单遍算法会恢复哪个算子

令 $\mathcal P_N=P_1\cdots P_N$ 表示按时间右乘的投影积，故 $E_N=W_g\mathcal P_N$。若从第一步起，每 $P$ 步重复同一组特征，轨道空间为有限维 $S=\operatorname{span}\{\phi_1,\ldots,\phi_P\}$。一个周期的乘积 $\mathcal P_{\rm cyc}=P_1\cdots P_P$ 在 $S^\perp$ 上为恒等。在 $S$ 上，能穿过每次投影而完全不损失长度的向量必须同时垂直所有 $\phi_j$，只能是零。有限维紧性给出 $\rho=\|\mathcal P_{\rm cyc}|_S\|_{\rm op}<1$。时间走过 $k$ 个整周期，可见空间中的误差至多保留比例 $\rho^k$。因此

$$
\|\mathcal P_N-\Pi_{S^\perp}\|_{\rm op}\le\rho^{\lfloor N/P\rfloor},\qquad
W_N\longrightarrow W_g\Pi_S,\qquad
\Delta=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2.
$$

$W_g\Pi_S$ 是与全部标签相容的最小 HS 范数延拓。理由是任何其他相容算子与它在 $S$ 上相同，额外的 $S^\perp$ 部分只会增加平方范数。<b>恢复指定的完整 </b><b>$W_g$</b> 当且仅当 $W_g\Pi_{S^\perp}=0$，等价于 $\operatorname{ran}(W_g^*)\subseteq S$。这取决于目标用到哪些特征方向。即使输入的物理坐标已满秩，换成指数核特征后也要重新确定 $S$。若在前 $n$ 步后才进入周期，用尾部张成空间 $S_{\rm tail}$ 和相应起始误差，得 $E_N\to E_n\Pi_{S_{\rm tail}^\perp}$。

<toggle heading="h3">
REC-04｜周期收缩与投影顺序

每个 $P_t$ 在 $S^\perp$ 上为恒等，并保持 $S$ 不变。因此 $\mathcal P_{\rm cyc}$ 在 $S^\perp$ 上为恒等，在 $S$ 上为压缩。

为证明 $S$ 上严格压缩，先看反向乘积

$$
D=P_PP_{P-1}\cdots P_1=\mathcal P_{\rm cyc}^*.
$$

若某个单位 $v\in S$ 满足 $\lVert Dv\rVert=1$，令 $h_0=v$、$h_j=P_jh_{j-1}$。因为每一步都是正交投影，

$$
1=\lVert h_P\rVert\le\lVert h_{P-1}\rVert\le\cdots\le\lVert h_0\rVert=1,
$$

所以每一步都取等。投影的等号条件是

$$
\lVert P_jh\rVert=\lVert h\rVert
\quad\Longleftrightarrow\quad
h\perp\nu_j.
$$

故先有 $h_1=h_0$、$v\perp\nu_1$；再逐步得到 $h_j=v$ 且 $v\perp\nu_j$ 对每个 $j$ 成立。于是 $v\in S\cap S^\perp=\{0\}$，与单位长度矛盾。

由于 $S$ 有限维，单位球紧，算子范数可以取到，因此 $\lVert D|_S\rVert<1$。$\mathcal P_{\rm cyc}$ 与 $D$ 在 $S$ 上互为伴随，故范数相同，得到 $\rho<1$。这也将列向量的逐步左乘与 $\mathcal P_N$ 的时间乘序对应起来。

写 $N=kP+r$，$0\le r<P$。由从头周期性，

$$
\mathcal P_N=\mathcal P_{\rm cyc}^{k}P_1\cdots P_r.
$$

在 $S^\perp$ 上它就是恒等；在 $S$ 上的范数不超过 $\rho^k$。相对于正交分解 $\mathcal H=S\oplus S^\perp$，这正是所述算子范数界。

最后，

$$
\lVert W_g\mathcal P_N-W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}
\le\lVert W_g\rVert_{\mathrm{HS}}
\lVert \mathcal P_N-\Pi_{S^\perp}\rVert_{\mathrm{op}}
\longrightarrow0.
$$

因为 $W_N=W_g-W_g\mathcal P_N$，得到 $W_N\to W_g\Pi_S$。证明完毕。
</toggle>

<toggle heading="h3">
REC-05｜恢复判据、目标值域与缺口下界

缺口公式来自 REC-04 的 HS 收敛与范数连续性。该范数为零，当且仅当 $W_g\Pi_{S^\perp}=0$，亦即 $S^\perp\subseteq\ker W_g$。又

$$
(\ker W_g)^\perp=\overline{\operatorname{ran}(W_g^*)}.
$$

这里的输出有限维，$W_g^*$ 的值域有限维且闭。对上述包含关系取正交补，即得到 $\operatorname{ran}(W_g^*)\subseteq S$。

对于 <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">04｜二阶共享几何与统一预算</mention> 的表示 $W_g=BR_\tau^{-1}\pi_1$，令 $\iota_1$ 为一次块的嵌入，并定义

$$
M=R_\tau^{-1}B^\top BR_\tau^{-1},
\qquad
C_S=\pi_1\Pi_S\iota_1.
$$

二者均为 $2d\times2d$ 矩阵，$M\succeq0$，$0\preceq C_S\preceq I_{2d}$。由有限秩循环迹，

$$
\begin{aligned}
\Delta
&=\operatorname{tr}(\Pi_{S^\perp}W_g^*W_g\Pi_{S^\perp})\\
&=\operatorname{tr}(M\,\pi_1\Pi_{S^\perp}\iota_1)\\
&=\operatorname{tr}\big(M(I_{2d}-C_S)\big).
\end{aligned}
$$

设 $c_S=\lVert \Pi_S|_{H_1}\rVert_{\mathrm{op}}$，则 $c_S^2=\lambda_{\max}(C_S)$，从而

$$
\Delta\ge(1-c_S^2)\operatorname{tr}M
=(1-c_S^2)\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

由于 $H_1$ 有限维，$c_S$ 在其单位球上取到。因此 $c_S=1$ 当且仅当存在单位 $w\in H_1$ 使 $\lVert \Pi_S w\rVert=1$，而正交投影取等当且仅当 $w\in S$。故

$$
c_S<1\quad\Longleftrightarrow\quad S\cap H_1=\{0\}.
$$

这给出本节极限条件下的空间分离与定量缺口。
</toggle>

<toggle heading="h3">
完整说明：恢复所需的值域与一次块的区别

$B:\mathbb R^{2d}\to\mathbb R^d$ 行满秩 $d$，核有 $d$ 维；因此 $M$ 是秩 $d$ 的 $2d\times2d$ 半正定矩阵。

恢复判据考察 $d$ 维的 $\operatorname{ran}(W_g^*)$ 与 $S$ 的包含关系。在抽象有限维例子 $\mathcal H=H_1=\mathbb R^2$、$W_g=(1,0)$、$S=\operatorname{span}\{e_1\}$ 中，

$$
W_g(I-\Pi_S)=0,\qquad
\operatorname{ran}(W_g^*)\subseteq S,\qquad
H_1\not\subseteq S.
$$

这个例子说明目标所用的值域已经被观察到，即使整个一次块尚未包含在 $S$ 中，仍可恢复该目标。
</toggle>

## 6.4 指数核为何保留轨迹以外的表示误差

共享度量 $G=R^2\succ0$，$R=G^{1/2}$，令 $K(z,q)=\exp(z^\top Gq)$。在对称 Fock 空间，特征各块按次数正交，$\phi(z)=\bigoplus_{m\ge0}(Rz)^{\otimes m}/\sqrt{m!}$。线性动力学只需要一次块 $H_1$，物理系数 $b$ 对应一次块向量 $R^{-1}b$。对第四章的族，$W_g=BR^{-1}\pi_1$ 把一次块投影 $\pi_1$ 转回物理坐标，再应用 $B=[\tau(Q-I_d)\ \ Q]$。同一轨迹的观测却是包含所有次数的完整向量 $\phi(z_t)$。

REC-06 在对称 Fock 表示中给出两种分离机制。对<b>有限个点</b>，其特征线性组合对应有限指数和，在整个输入空间上无法等于非零一次函数。对<b>同一非零能量壳上的点</b>，取 $q(z)=z^\top Gz-s^2$，其中 $s^2=z_1^\top Gz_1>0$。给定非零一次函数 $\ell_b(z)=b^\top z$，多项式 $q\ell_b$ 在所有轨迹点取零，它的表示向量属于 $S^\perp$；它与 $\ell_b$ 的内积却等于 $q(0)b^\top G^{-1}b\ne0$。所以两种情形均有 $S\cap H_1=\{0\}$。第二种证明同样适用于沿轨迹消失且 $q(0)\ne0$、次数至多为二的多项式；零能量轨迹单独给出 $S=\operatorname{span}\{\phi(0)\}$。

这里指定的非零线性目标表示满足 $\operatorname{ran}(W_g^*)\subseteq H_1$。令 $c_S=\|\Pi_S|_{H_1}\|_{\rm op}$，则 $H_1$ 有限维与分离条件给出 $c_S<1$。至少有 $(1-c_S^2)\|W_g\|_{\rm HS}^2$ 的误差能量落在 $S^\perp$，任何从零开始、仅沿这条轨迹更新的 source 迭代都无法消去它。严格正定指数核下，有限周期的 $P$ 个相异点给出 $\dim S=P$。周期轨迹还可算出实际总缺口；一般非周期轨迹可能在 $S$ 内另有剩余量。本节各内积均采用对称 Fock 空间中的欧氏 $R$ 坐标。[R04 理论与勘误](https://github.com/AlexenderSokolov/CKD_paper/tree/02698c446bd0357e2626da279e547ed02c96d21f/research_materials/archive/round-04/T1B)

<toggle heading="h3">
完整核心论证：有限指数和不能表示非零线性函数

设 $v\in S\cap H_1$，写 $v=\sum_{i=1}^{P}c_i\phi(z_i)$。作为函数，

$$
\langle v,\phi(q)\rangle
=\sum_{i=1}^{P}c_i e^{z_i^\top Gq}
=b^\top q
$$

对所有 $q$ 成立，其中 $b$ 对应一次块中的线性函数。

选择方向 $h$，使所有非零 $Gz_i$ 在 $h$ 上的投影非零且两两不同；排除有限个超平面即可做到。沿 $q=sh$，得到有限指数和等于一次多项式。对 $s$ 求两次导数：

$$
\sum_i c_i\lambda_i^2e^{\lambda_is}=0,
\qquad \lambda_i=z_i^\top Gh.
$$

不同指数的函数线性无关：在 $s=0$ 连续求导，可得到 Vandermonde 线性系统。因此所有 $\lambda_i\ne0$ 的 $c_i$ 为零。若点集中包含原点，剩下的至多是一个常数项。回到原来的多维函数恒等式，常数函数等于 $b^\top q$ 对所有 $q$ 成立，只能 $b=0$ 且该常数为零。故 $v=0$。

重复点先合并；原点对应常数项。证明使用点积指数核的函数结构，在线性核中全部特征本身位于一次块。
</toggle>

<toggle heading="h3">
REC-06｜在欧氏 R 坐标中构造正交多项式

任取非零 $b\in\mathbb R^{2d}$，考察一次函数 $\ell_b(z)=b^\top z$。构造

$$
f(z)=q(z)\ell_b(z).
$$

它是次数不超过3的多项式，因而在此指数 RKHS 中有有限个非零齐次特征块。又因 $q(z_t)=0$，

$$
f(z_t)=0\quad\text{对每个 }t,
$$

所以 f 的表示向量与全部 $\phi(z_t)$ 正交，属于 $S^\perp$。

展开 q 在原点的齐次部分。f 的一次项恰为

$$
q(0)b^\top z.
$$

在欧氏 $R$ 坐标中，$\ell_b$ 的一次块为 $R^{-1}b$，f 的一次块为 $q(0)R^{-1}b$。不同齐次块正交，因此

$$
\langle\ell_b,f\rangle_{\mathcal H}
=q(0)\lVert R^{-1}b\rVert^2
=q(0)b^\top G^{-1}b\ne0.
$$

若 $\ell_b$ 的表示向量属于 $S$，它与 $f\in S^\perp$ 的内积必须为零，矛盾。因此没有任何非零一次块属于 $S$，即 $S\cap H_1=\{0\}$。
</toggle>

## 6.5 非周期访问时，怎样把不可见和未学完的部分拆开

每个 $P_t$ 都保持 $S$ 不变，在 $S^\perp$ 上恒等。因为 $E_N=W_g\mathcal P_N$ 且 $\mathcal P_N\Pi_{S^\perp}=\Pi_{S^\perp}$，对定义域的正交分解直接得到每个有限前缀都成立的等式：

$$
\|E_N\|_{\rm HS}^2=\underbrace{\|W_g\Pi_{S^\perp}\|_{\rm HS}^2}_{\text{轨迹无法辨识的延拓}}
+\underbrace{\|W_g\mathcal P_N\Pi_S\|_{\rm HS}^2}_{\text{轨迹空间内仍未消去的误差}} .
$$

<b>第一个量固定，第二个量由访问顺序决定。</b> 满秩 Fig12 例子的第一项为零，第二项趋于 $\lambda^2>0$。因此仅凭特征闭张成就可以确定静态下界，求总缺口还要研究在 $S$ 内的有序投影积。

```mermaid
flowchart TD
A["指定算子的平方误差"] --> B["在观测空间的正交补上"]
    A --> C["在观测空间 S 内"]
    B --> D["保持初始误差，定义静态下界"]
    C --> E["完整周期反复访问"]
    C --> F["一般非周期访问"]
    E --> G["可见部分耗尽"]
    F -->|"检验目标值域上的伴随乘积"| G
    F -->|"慢转等反例"| H["可见部分还能留下误差"]
    D --> I["与可见部分相加得到总缺口"]
    G --> I
    H --> I
```

<toggle heading="h3">
REC-07｜静态下界取等的充要条件

假设 $\mathcal H$ 为实 Hilbert 空间，输出为 $\mathbb R^d$，$\kappa_t>0$，无噪且 $W_g$ 精确实现标签，$W_0=0$，并使用 source 固定点的单位正交投影更新。$S$ 是全部访问特征的闭张成。令 $(e_j)_{j=1}^d$ 为输出正交基。由于 $\mathcal P_N$ 和 $\mathcal P_N^*$ 在 $S^\perp$ 上恒等并保持 $S$，对 $h=W_g^*e_j$ 有

$$
\mathcal P_N^*h=\Pi_{S^\perp}h+\mathcal P_N^*\Pi_S h,\qquad
\Pi_{S^\perp}h\perp \mathcal P_N^*\Pi_S h .
$$

取平方范数，再对 $j$ 求和。由 $\|W_g\mathcal P_N\|_{\rm HS}^2=\sum_j\|\mathcal P_N^*W_g^*e_j\|^2$ 得

$$
\|E_N\|_{\rm HS}^2-\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
=\sum_{j=1}^{d}\|(\mathcal P_N^*-\Pi_{S^\perp})W_g^*e_j\|^2.
$$

左边有极限。等于零的极限恰好意味着右边每个非负项趋于零，有限线性组合遂给出 $\mathcal P_N^*h\to \Pi_{S^\perp}h$ 对每个 $h\in\operatorname{ran}W_g^*$ 成立。反之，若对该值域有此强收敛，有限和趋于零。故<b>静态下界取等，当且仅当伴随投影积在指定目标的伴随值域上如此收敛</b>。这里利用了固定的正交分量，可直接推出向量范数收敛。给一条具体非周期轨迹，仍需检验这个条件才能算总缺口。
</toggle>

<b>守恒轨道上的可见极限。</b> 固定 $Q$、$|\tau|<1$、无阻尼 $a=1$ 与非零初态，取 $G_\tau$ 的点积指数核、有限维输出、$W_0=0$、精确标签与完整 source 投影。白化后 $R C R^{-1}$ 正交；其在各阶对称张量块上的作用诱导酉算子。归一化特征沿同一酉轨道演化，序列平稳，谱测度为纯点测度。Kwapień–Mycielski 的平稳序列有效性定理在该序列的闭张成 $S$ 上给出 $\mathcal P_N^*h\to0$；在 $S^\perp$ 上每步恒等。逐输出行求和，得到 $W_N\to W_g\Pi_S$（HS 范数）。这给出该守恒轨道的 L2 极限；L3 仍要求 $W_g\Pi_{S^\perp}=0$。这条推导沿用正交轨道的一阶证明机制，未给出一般有限历史速率。[Kwapień–Mycielski](https://doi.org/10.4064/sm148-1-7) · [Sander–Peyré，定理 3 与附录 A.6](https://arxiv.org/html/2410.03011v2)

<b>一般非周期方向。</b> CE-04 是抽象二维单位方向，张满全平面而每次转角不断减半，有严格正的余弦乘积，故额外缺口有解析证明。CE-03 用一般点列 $z_t=(1,2^{-t})$ 和指数核，目标是一次块的首坐标泛函。这里静态平方缺口 $1-e^{-1}$ 可解析求出；有限截断计算给出的约 $0.7071718$ 是有限阶 Fock 截断加有限步数的尾值。两条点列均未假设来自二阶轨迹的相邻状态拼接。

<toggle heading="h3">
完整反例：可见空间已满时的正误差极限

取 $\mathcal H=\mathbb R^2$、$\kappa_t=1$、

$$
\nu_t=(\cos\vartheta_t,\sin\vartheta_t)^\top,\qquad
\vartheta_1=0,\qquad
\vartheta_{t+1}-\vartheta_t=2^{-(t+1)},
$$

并取 $W_g=e_2^\top,W_0=0,y_t=W_g\nu_t$。$\nu_1,\nu_2$ 线性无关，故 $S=\mathbb R^2$，投影缺口 $\lVert W_g\Pi_{S^\perp}\rVert^2=0$。

首步误差仍为 $e_2^\top$。二维投影乘积给出

$$
\lVert E_N\rVert^2
=\prod_{t=1}^{N-1}\cos^2(2^{-(t+1)})
\longrightarrow
\prod_{j\ge2}\cos^2(2^{-j})>0.
$$

角增量平方可和，按 REC-02 的对数乘积论证，极限严格正。因此，即使 $S$ 已满且静态投影缺口为零，单遍投影仍可留下正误差。这是一般非周期公式需要额外条件的解析反例。
</toggle>

<toggle heading="h3">
完整计算：CE-03 的解析投影与数值协议

考虑一般点列

$$
z_t=(1,2^{-t}),\qquad G=I_2,\qquad K(z,q)=e^{z^\top q},
$$

目标为第一坐标函数 $y_t=1$。这是一般输入点列，目标算子表示第一坐标函数。它采用独立于 AR(2) 相邻状态与共享几何族的输入设定。

令 $g$ 是表示第一坐标函数的一次块单位向量，$z_\infty=(1,0)$。核特征连续，所以 $\phi(z_\infty)\in S$。又

$$
\langle g,\phi(z_t)\rangle=1,\qquad
\left\langle\frac{\phi(z_\infty)}e,\phi(z_t)\right\rangle=1.
$$

故 $g-\phi(z_\infty)/e\in S^\perp$，而 $\phi(z_\infty)/e\in S$。这给出解析投影：

$$
\Pi_S g=\frac{\phi(z_\infty)}e,\qquad
\lVert \Pi_S g\rVert^2=\frac1e,\qquad
\lVert W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}^2=1-\frac1e.
$$

在总阶数 $J_{\rm cut}=10,12,14,16$ 的截断 Fock 特征上各计算 $N=400$ 次单遍更新，报告尾部误差能量约为 $0.7071718$，而 $1-1/e\approx0.6321206$。总缺口尾值是有限截断、有限时间的数值证据；$1-1/e$ 是上述解析投影量。脚本截断特征后仍用完整自核 $\kappa_t=e^{1+4^{-t}}$ 作分母；完整自核与截断特征的平方范数有差异，因此预算两侧采用浮点容差核对；无限维总缺口的确定还需要截断尾项和有限时间误差证书。具体协议见 <mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">专题 B｜实例与反例详算</mention> 的 CASE-GAP-CE03。

对不可观察方向可以直接核对：对任何 $w\in S^\perp$，每个 $P_t$ 都满足 $P_tw=w$，故

$$
\mathcal P_Nw=\mathcal P_N^*w=w.
$$

同时从零初始化得到的 $W_N$ 在 $S^\perp$ 上恒为零。因此 $S^\perp$ 上的作用保持不变，超过静态投影缺口的部分来自 $S$ 内尚未被算法消除的误差。
</toggle>

## 6.6 持续激励何时给出可量化的恢复速度

现在研究有限维空间 $\mathbb R^r$ 内的单位特征方向 $\nu_t=\phi_t/\|\phi_t\|$。若要应用于某个子空间，应在该空间内构造实际的投影递推，例如它包含全部使用的方向。仅有原始特征在所选坐标上的投影张满，仍需检查其余坐标是否与递推耦合。令 $P_t=I-\nu_t\nu_t^\top$，从 $t$ 起取 $m\ge1$ 次更新（$m$ 为整数），定义窗口 Gram 矩阵（采用和而非平均）及作用在列向量上的有序乘积：

$$
\Gamma_{t,m}=\sum_{s=t}^{t+m-1}\nu_s\nu_s^\top,\qquad
\mathcal R_{t,m}=P_{t+m-1}\cdots P_t,\qquad
E_{t+m-1}=E_{t-1}\mathcal R_{t,m}^\top .
$$

<b>窗口持续激励（PE-3）</b> 指存在同一组 $m,\mu>0$，使每个起点都有 $\Gamma_{t,m}\succeq\mu I_r$。它保证任何单位方向在该窗口上都累积到至少 $\mu$ 的平方内积。与之等价的<b>窗口投影积收缩（PE-5）</b> 指存在同一组 $m,\gamma$，$0<\gamma\le1$，使每个窗口都满足 $\|\mathcal R_{t,m}\|_2\le1-\gamma$。于是精确投影误差在每个不重叠窗口都至少缩小一次；若 PE-3 成立，则

$$
\|E_N\|_{\rm HS}\le q^{\lfloor N/m\rfloor}\|E_0\|_{\rm HS},\qquad
q=\sqrt{1-\mu/c_m^{\rm aux}}<1,\qquad
c_m^{\rm aux}=\sum_{j=0}^{m-1}(1+\sqrt j)^2\le2m^2.
$$

前向估计比较两种能量：原始向量在窗口全部方向上的平方内积之和，由逐步投影真正损失的能量控制。反向可从窗口投影损失推回 Gram 下界，同一个 $m$ 下可取 $\mu=(2\gamma-\gamma^2)/4$，证明在第 6.8 节。两边都是对所有起点的统一保证，窗口长度 $m$ 相同。$m<r$ 时有限窗口有公共法向，条件必不成立；完整无限维 RKHS 上任何有限窗口也一样。

<toggle heading="h3">
REC-08｜由窗口 Gram 下界推出收缩与几何恢复

固定任一窗口，简记 $\Gamma=\Gamma_{t,m}$、$\mathcal R=\mathcal R_{t,m}$，把其方向记作 $\nu_1,\ldots,\nu_m$。对任意单位向量 $v$，令

$$
h_0=v,\quad h_j=P_jh_{j-1},\quad d_j=\nu_j^\top h_{j-1}.
$$

逐步投影给出

$$
h_j=h_{j-1}-d_j\nu_j,\qquad
\lVert h_{j-1}\rVert^2-\lVert h_j\rVert^2=d_j^2.
$$

记

$$
\delta=1-\lVert\mathcal R v\rVert^2=\sum_{j=1}^{m}d_j^2.
$$

于是 $\lvert d_j\rvert\le\sqrt\delta$，且

$$
\lVert v-h_{j-1}\rVert
\le\sum_{i<j}\lvert d_i\rvert
\le\sqrt{j-1}\sqrt\delta.
$$

由 $v^\top \nu_j=d_j+(v-h_{j-1})^\top \nu_j$，

$$
\lvert v^\top \nu_j\rvert
\le(1+\sqrt{j-1})\sqrt\delta.
$$

平方后求和，

$$
v^\top \Gamma v=\sum_{j=1}^{m}(v^\top \nu_j)^2
\le c_m^{\mathrm{aux}}\,\delta.
$$

PE-3 又给 $v^\top \Gamma v\ge\mu$，故 $\delta\ge\mu/c_m^{\mathrm{aux}}$，即

$$
\lVert\mathcal R v\rVert^2\le1-\mu/c_m^{\mathrm{aux}}.
$$

对全部单位向量 $v$ 取上确界，得到 $q$。常数可用初等界核对：

$$
(1+\sqrt j)^2\le2(1+j),
\qquad
c_m^{\mathrm{aux}}\le m(m+1)\le2m^2.
$$

最后把时间分成长度 $m$ 的连续块。对每块，右乘矩阵是相应 $\mathcal R^\top$，范数至多 $q$；余下不足 $m$ 步的投影范数至多1。归纳即得

$$
\lVert E_t\rVert_2\le q^{\lfloor t/m\rfloor}\lVert E_0\rVert_2.
$$

同一范数估计逐输出行适用于有限输出矩阵。结合精确投影误差递推，便得到所述恢复界。证明完毕。
</toggle>

<toggle heading="h3">
完整证明：PE-5 推出窗口 Gram 下界

固定窗口与任意单位向量 $v$，仍用上述 $h_j,d_j$，并记

$$
\epsilon=v^\top \Gamma v=\sum_{j=1}^{m}(v^\top \nu_j)^2.
$$

每个 $\lvert v^\top \nu_j\rvert\le\sqrt\epsilon$。由

$$
h_{j-1}=v-\sum_{i<j}d_i\nu_i,
$$

有

$$
d_j=v^\top \nu_j-\sum_{i<j}d_i\,\nu_i^\top \nu_j,
\qquad
\lvert d_j\rvert\le\sqrt\epsilon+\sum_{i<j}\lvert d_i\rvert.
$$

令 $D_j=\sum_{i=1}^{j}\lvert d_i\rvert$。则 $D_1\le\sqrt\epsilon$，且

$$
D_j\le2D_{j-1}+\sqrt\epsilon.
$$

归纳得到 $D_m\le(2^m-1)\sqrt\epsilon$。另一方面，

$$
v-\mathcal R v=\sum_{j=1}^{m}d_j\nu_j,
$$

因此

$$
\gamma
\le1-\lVert\mathcal R v\rVert
\le\lVert v-\mathcal R v\rVert
\le D_m
\le(2^m-1)\sqrt\epsilon.
$$

首个不等式用了 PE-5。于是

$$
v^\top \Gamma v=\epsilon\ge\frac{\gamma^2}{(2^m-1)^2}.
$$

任意单位向量 $v$ 均满足该式，故得到矩阵下界，且 $m$ 与原假设相同，常数不依赖窗口起点。证明完毕。
</toggle>

<toggle heading="h3">
完整说明：窗口维度、平均 Gram 与 AR 应用条件

若 $m<r$，$m$ 个方向有非零公共正交补，投影积在该方向上是恒等，Gram 也在该方向上为零。因此全空间的 PE-3/PE-5 需要 $m\ge r$。无限维完整 RKHS 的有限窗口 Gram 也具有非零正交补；本节应用于有限维对象或指定的有限维子空间。

记 $\Gamma_T=\sum_{s=1}^T\nu_s\nu_s^\top$。PE-3 推出 PE-2，把前 $T$ 个位置分成 $\lfloor T/m\rfloor$ 个完整窗口和一个余段，余段 Gram 半正定，故

$$
\Gamma_T\succeq\lfloor T/m\rfloor\mu I_r,
\qquad
\liminf_T\lambda_{\min}(\Gamma_T/T)\ge\mu/m>0.
$$

用于 AR 参数恢复时，条件为：无噪精确可实现、与特征范数匹配的 source 归一化、完整在线增益 $\omega_t=1$ 的正交投影、目标参数对应所选有限维特征，以及实际轨道满足 PE。轨道条件还取决于初值，例如特殊初值可能只激励一条方向。
</toggle>

<b>同模阻尼共享族的线性特例。</b> 取固定 $Q\in O(d)$、$|\tau|<1$、已知 $a>0$ 和非零初态，令 $A_1=a\tau(Q-I)$、$A_2=a^2Q$。伴随矩阵有 $C_a=aD C_1D^{-1}$，其中 $D=\operatorname{diag}(aI,I)$，$G_\tau^{1/2}C_1G_\tau^{-1/2}$ 正交。对线性特征 $\phi_t=z_t$ 逐点单位化后，共同的 $a^{t-1}$ 在方向中消去。在正交坐标内取张满访问空间的一个初始有限窗口；其后同长度的每个窗口都是该窗口的整体旋转。固定可逆坐标变换与逐点归一化保持窗口在可见空间上的严格正下界，故 §6.6 给出该轨道的几何恢复率。结论使用无噪、精确算术、完整 source 投影；常数依赖系统和初态。只有覆盖整个物理参数空间，或目标的不可见分量为零，才得到指定完整算子的恢复。该线性特例和 §6.5 的指数特征结论使用不同的特征空间。[共享族的生成定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

## 6.7 平均满秩为什么不能代替反复访问

记 $\Gamma_T=\sum_{s=1}^{T}\nu_s\nu_s^\top$。另一种条件 PE-2 检查长期平均 Gram，要求 $\liminf_{T\to\infty}\lambda_{\min}(T^{-1}\sum_{s\le T}\nu_s\nu_s^\top)>0$。一致窗口下界推出这个条件，把前缀分成长度 $m$ 的窗口即可。反方向和“恢复必需 PE”都可用二维方向序列检验。

| 如何安排方向 | 覆盖条件 | 单遍投影的实际结果 |
| --- | --- | --- |
| 第 $k$ 块用 $8^k$ 个等间距方向转完整一圈。后期每步转得极慢 | 历史平均 Gram 有正下界；任意固定长度的晚期窗口几乎共线 | 取 $W_g=e_2^\top,W_0=0$。角增量平方可和，误差留有正下界。平均覆盖不足以保证恢复 |
| 第 $k$ 块先在 $e_1$ 驻留 $k$ 步，再在 $\nu_k=((k-1)/k,\sqrt{2k-1}/k)^\top$ 驻留 $k$ 步 | 反复出现整窗共线，长期平均 Gram 的最小特征值也可趋零 | 第 $k$ 块之后误差范数至多为块前的 $(k-1)/k$ 倍，累乘趋零。全部初始误差均恢复；统一 PE 是充分条件 |

```mermaid
flowchart TD
A["PE-3：每一窗口 Gram 下界"] <-->|"同一窗口长度"| B["PE-5：每一窗口收缩"]
    A --> C["PE-2：长期平均覆盖"]
    B --> D["I02 统一几何速度恢复"]
    E["慢转整圈"] --> C
    E --> F["仍留正误差"]
    G["长驻留，累计切换"] --> H["三种 PE 均失效"]
    G --> I["依然渐近恢复"]
```

这两个例子处理抽象特征序列。要声称某个二阶动力学或其 Transformer 输入满足同样性质，还须验证序列能写成相邻状态对，归一化与投影匹配，而且实际初值确实访问了需要的方向。[PE 推导与原始检查](https://github.com/AlexenderSokolov/CKD_paper/tree/02698c446bd0357e2626da279e547ed02c96d21f/research_materials/archive/round-04/T1A)

<toggle heading="h3">
REC-09｜平均下界、窗口退化与不恢复

对每个 $N>2$，整圈方向满足

$$
\sum_{j=0}^{N-1}\nu_j\nu_j^\top=\frac N2I_2.
$$

证明可用 $\cos^2\vartheta=(1+\cos2\vartheta)/2$、$\sin^2\vartheta=(1-\cos2\vartheta)/2$、$\sin\vartheta\cos\vartheta=\sin2\vartheta/2$，以及 $N$ 次单位根的几何级数和为零。

若 $T$ 落在第 $k$ 块，先前完整块已经贡献

$$
\Gamma_T\succeq\frac12\sum_{j<k}N_j\,I_2.
$$

而 $T\le\sum_{j\le k}N_j$，故

$$
\liminf_T\lambda_{\min}(\Gamma_T/T)
\ge\lim_{k\to\infty}
\frac{\sum_{j<k}8^j}{2\sum_{j\le k}8^j}
=\frac1{16}>0.
$$

因此 PE-2 成立。

固定任意窗口长度 $m$。取足够大的 $k$，并在第 $k$ 块内选一个完整窗口。其 $m$ 个方向只跨越宽度 $2\pi(m-1)/N_k$ 的小弧。取弧中点的法向 $v$，

$$
\lambda_{\min}(\Gamma_{t,m})
\le v^\top \Gamma_{t,m}v
\le m\sin^2\!\left(\frac{\pi(m-1)}{N_k}\right)
\longrightarrow0.
$$

故不存在统一 $\mu>0$，PE-3 失败，PE-5 也失败。

最后，取初始误差<b>明确为</b> $E_0=e_2^\top$，首方向为 $\nu_1=e_1$。将方向角连续展开，在每个完整块内及其通向下一块的边界，每个角增量为 $2\pi/N_k$。二维右乘投影公式给出

$$
\lVert E_t\rVert_2
=\prod_{s<t}\cos\delta_s,
\qquad
\sum_s\delta_s^2
=4\pi^2\sum_{k\ge1}8^{-k}
=\frac{4\pi^2}{7}.
$$

每个增量至多 $\pi/4$，且 $-\log\cos x\le x^2$ 在该区间成立，所以

$$
\lVert E_t\rVert_2\ge e^{-4\pi^2/7}>0.
$$

因此存在精确可实现投影问题，PE-2 成立却不恢复。若需要具体标签，可取 $W_g=e_2^\top,W_0=0,y_t=W_g\nu_t$，即可实现这个误差初值。

初始误差选择 $E_0=e_2^\top$ 给出这个存在反例；沿第一观测方向的初始误差则会被首个投影消去。
</toggle>

<toggle heading="h3">
完整核对：长驻留破坏 PE，累计投影仍归零

任意固定 $m$ 都可放进某个长度至少 $m$ 的全 $e_1$ 驻留段。在该窗口，

$$
\Gamma_{t,m}=me_1e_1^\top,\qquad
\lambda_{\min}(\Gamma_{t,m})=0,\qquad
\lVert\mathcal R_{t,m}\rVert_2=1.
$$

所以 PE-3、PE-5 失败。

由于同一方向的正交投影幂等，第 $k$ 块的右乘矩阵为 $M_k=P_{e_1}P_{\nu_k}$。二维公式给出

$$
\lVert M_k\rVert_2=\lvert e_1^\top \nu_k\rvert=\frac{k-1}{k}.
$$

因此在第 $K$ 块结束时，对任意初始误差，

$$
\lVert E\rVert_2
\le\lVert E_0\rVert_2\prod_{k=2}^{K}\frac{k-1}{k}
=\frac{\lVert E_0\rVert_2}{K}\longrightarrow0.
$$

块内每一步也不增大误差，故整个序列恢复，而不仅是块端点子列。

PE-2 也失败。在第 $K$ 块结束时，$e_2$ 方向的累计 Gram 贡献为

$$
\sum_{k=2}^{K}k\,\frac{2k-1}{k^2}
=\sum_{k=2}^{K}(2-1/k)\le2K,
$$

总步数为 $\sum_{k=2}^{K}2k=K(K+1)-2$。故沿这些前缀，

$$
\lambda_{\min}(\Gamma_T/T)
\le\frac{e_2^\top \Gamma_T e_2}{T}
\le\frac{2K}{K(K+1)-2}\longrightarrow0.
$$

从而 PE-2 的正 liminf 也不成立。恢复成立而三种条件均失败，证明它们不是恢复的必要条件。
</toggle>

## 6.8 窗口收缩给出的反向界

§6.6 的直接递推给出较松的下界 $\gamma^2/(2^m-1)^2$。利用实单位向量的三角 Gram 结构，可把同一未归一化窗口 Gram 和的下界提高到 $(2\gamma-\gamma^2)/4$。

三角 Gram 逆范数不超过 2 的界可由 Haller–Szwarc 的结果推出。下面把它与当前窗口投影的能量恒等式相接。[Haller–Szwarc，§2 Proposition 1](https://www.math.uni.wroc.pl/~szwarc/ps/rainis.pdf) · <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention>

<toggle heading="h3">
REC-10｜由窗口收缩推出统一 Gram 下界

固定任意长度 $m$ 的窗口。写 $U=[\nu_1\cdots \nu_m]$，各列均为实单位向量。令 $T_{\rm aux}$ 为单位上三角矩阵，其严格上三角元为 $(T_{\rm aux})_{ij}=\nu_i^\top \nu_j$。对角元和非对角元逐项比较便有

$$
T_{\rm aux}+T_{\rm aux}^\top=I_m+U^\top U\succeq I_m.
$$

故对所有实向量 $x$，$2\|T_{\rm aux}x\|\|x\|\ge2x^\top T_{\rm aux}x\ge\|x\|^2$。这给出 $\sigma_{\min}(T_{\rm aux})\ge1/2$ 与 $\|T_{\rm aux}^{-1}\|_2\le2$，常数独立于窗口长度和起点。

沿用同一窗口的方向，定义

$$
a_j=P_1\cdots P_{j-1}\nu_j,\qquad
A_{\rm aux}=[a_1\cdots a_m],
$$

其中 $a_1=\nu_1$。

由投影积的望远镜展开，

$$
I-P_1\cdots P_{j-1}
=\sum_{i<j}(P_1\cdots P_{i-1}\nu_i)\nu_i^\top
=\sum_{i<j}a_i\nu_i^\top.
$$

作用于 $\nu_j$，得到 $\nu_j=a_j+\sum_{i<j}(\nu_i^\top \nu_j)a_i$，故

$$
U=A_{\rm aux}T_{\rm aux},\qquad
\Gamma=UU^\top=A_{\rm aux}T_{\rm aux}T_{\rm aux}^\top A_{\rm aux}^\top.
$$

对任意初向量 $v$，本章前面的投影能量恒等式给出

$$
v^\top(I-\mathcal R^\top\mathcal R)v
=\sum_j(v^\top a_j)^2,
$$

所以 $I-\mathcal R^\top\mathcal R=A_{\rm aux}A_{\rm aux}^\top$。于是

$$
\Gamma\succeq\lambda_{\min}(T_{\rm aux}T_{\rm aux}^\top)
(I-\mathcal R^\top\mathcal R).
$$

以上结构式与 $\sigma_{\min}(T_{\rm aux})\ge1/2$ 给出 $\Gamma\succeq(I-\mathcal R^\top\mathcal R)/4$。若 $\|\mathcal R\|_2\le1-\gamma$，则 $\mathcal R^\top\mathcal R\preceq(1-\gamma)^2 I_r$，从而

$$
\Gamma\succeq\frac{1-(1-\gamma)^2}{4}I_r=\frac{2\gamma-\gamma^2}{4}I_r .
$$

在每个窗口重复这一推导即得 PE-3。若改用窗口平均 Gram 矩阵，下界相应除以 $m$。该结果给的是统一下界，最优常数另需分析。
</toggle>

<b>从解析算子到训练模型。</b> 显式 CKD 可以直接冻结 $W_N$，在早期和独立方向上计算误差。一般训练网络 $f_\theta$ 的读出由上下文和查询共同决定。冻结同一段上下文，独立查询每个方向，才能把有限查询的预测误差与指定线性算子的谱误差作有条件的比较。该测量需要说明查询张成的空间、最小奇异值及读出是否确为线性。

<b>证明与结论状态。</b> REC-06 的同坐标 Fock 分离及定量静态下界、REC-07 的静态下界取等条件、REC-10 的窗口反向界，以及共同尺度线性率与守恒指数可见极限，均已补齐相应推导和独立核验。四周期进一步给出新初态的物理查询差及全 N≥4 的有限证书。一般点列 CE-03 的静态项已有解析证明，其无限维动态总缺口仍待认证；一般非周期指数目标的定量率也保持开放。论文采用与命题编排由作者决定。<mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">结论与证明索引</mention>

<toggle heading="h3">
证明与实验来源

- 物理参数、表示与更新目标见 <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜固定点的目标机制</mention>、<mention url="https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499">R02 C｜预算与尺度</mention>。
- 周期与非周期缺口见 <mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与 RKHS</mention>；持续激励见 <mention url="https://app.notion.com/p/425b41f6f15281e093eadfe2b0db8125">R02 D｜PE 初始推导</mention>、<mention url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">R04 T1A｜PE 与投影积</mention>、<mention url="https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e">R03 A｜证明修正与边界</mention>。
- [论文主结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [伴随矩阵几何](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [完整研究材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [证明附录](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)
</toggle>

## 6.9 共同尺度线性族：首个窗口给出后续恢复率

对 $A_1=a\tau(Q-I)$、$A_2=a^2Q$、$a>0$、$Q\in O(d)$、$|\tau|<1$ 和非零初态，采用线性特征 $\phi_t=z_t$、无噪精确 source。伴随矩阵可写成 $C_a=aMOM^{-1}$，其中 O 正交、M 为固定可逆矩阵。于是 $z_t=a^{t-1}MO^{t-1}u$；幅度 $a^{t-1}$ 在方向归一化中消去。

令 $r=\dim S$，首个白化 Krylov 窗口为 $\mathcal C=[u,Ou,\ldots,O^{r-1}u]$，最小非零奇异值为 σ。每个后续长度 r 的窗口都是这个窗口的正交旋转。因而所有归一化方向窗口的 Gram 和在 S 上至少为 $\mu I_S$，可取

$$
\mu=\frac{\sigma^2}{\kappa_2(M)^2\|u\|^2}>0,\qquad
q=\sqrt{1-\frac{\mu}{r(r+1)/2}}<1.
$$

由窗口投影积得

$$
\|(W_N-B)\Pi_S\|_{\rm HS}
\le q^{\lfloor N/r\rfloor}\|B\Pi_S\|_{\rm HS},\qquad
W_N\longrightarrow B\Pi_S.
$$

这是逐系统、逐初态的 L2 几何率。对本共同尺度族的实际物理矩阵 B，完整恢复还要求状态对覆盖整个 $\mathbb R^{2d}$；有此条件时同式给 L4。若允许初态逼近低秩方向，σ 可以趋零，不能据此得到整个参数族的一致速度。已知 a、τ 并在正交矩阵 Q 中做结构辨识，是另一种信息条件。

守恒指数特征的结果则保持第 6.5 节的 $W_N\to W_g\Pi_S$ 可见极限。非零能量壳上，指定一次块目标的静态平方缺口至少占目标平方范数的 $s^4/[s^4+2(2d+2)]$。相同物理任务采用不同特征与更新时，可以选出不同的完整延拓。

[首窗常数、完整物理覆盖与指数静态缺口的证明](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/05_operator_recovery.md)

## 6.10 冻结同一历史后，新初态会得到什么预测

取合法二阶系统 $x_{t+1}=-x_{t-1}$。历史状态对依次为 $(1,0),(0,1),(-1,0),(0,-1)$，周期重复。完成 N 次标签更新后冻结估计，查询同一系统的新初态 $z^\pm=(0,\pm u)$，查询只求值、没有追加标签。

真实两臂预测的半差是 −u。线性 source 和同历史无噪 OLS 看过前两个独立标签后即给出这个值。指数核 $e^{z^\top q}$ 的 source 极限半差为

$$
D_\infty(u)=-\frac{\sinh u}{\sinh1}.
$$

| 查询半径 u | 物理半差 | 指数 CKD 极限半差 | 所检验的方向 |
| --- | --- | --- | --- |
| 0.5 | −0.5 | 约 −0.443409 | 能量壳内的新初态 |
| 1 | −1 | −1 | 已观察的两个支撑点 |
| 1.5 | −1.5 | 约 −1.811842 | 能量壳外的新初态 |

已有严格证书对每个整数 N≥4 保证 $D_N(0.5)+0.5>0.039$、$D_N(1.5)+1.5<-0.066$。这是两臂半差的界。它把静态表示缺口变成了同一真实系统上的可观察预测差：重复原历史的四个状态，指数更新持续选择不同于物理线性规律的跨初态延拓。

R1 同时给出另一种现象：最初两行的物理信息已经足够，单遍更新却没有用全。ρ=0.2、N=32 时，矩阵误差约 0.487149；重放最早两行 32 次后降到约 0.022693，而自然尾部误差从约 $4.14\times10^{-23}$ 增至约 0.002462。恢复矩阵与改善某个当前方向的预测，需要各自的评分。

[冻结查询证明、全前缀证书与重放原始表](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/01_recovery_queries.md)

## 6.11 两个缺口决定四层目标的位置

以下新增结果采用第 1 章统一的固定目标、无噪 source、单位在线增益、零初值和精确算术。将原有分解写成

$$
\|E_N\|_{\rm HS}^2
=\underbrace{\|W_g\Pi_{S^\perp}\|_{\rm HS}^2}_{\Delta_{\rm stat}}
+\underbrace{\|E_N\Pi_S\|_{\rm HS}^2}_{\Delta_{\rm dyn}(N)}.
$$

L2 问第二项能否消失；L3 还要求第一项为零；L4 要对同一个完整误差给出明确的 $N$ 依赖。单壳守恒轨道即使得到很快的 L2 率，正静态缺口也仍然存在。守恒单轨率与独立重启 L4 在计划中分别验收。

```mermaid
flowchart TD
  O["固定核、目标与观测协议"] --> S["观测是否覆盖目标方向"]
  O --> D["访问顺序能否消去可见误差"]
  S --> SG["静态缺口 Δstat"]
  D --> DG["动态误差 Δdyn(N)"]
  DG --> L2["L2：可见恢复及其速率"]
  SG --> F["L3：两项都趋零"]
  DG --> F
  F --> R["L4：同一完整误差的定量率"]
  L2 -->|控制自核尺度| P["L1：沿自然查询读出预测"]
```

自然预测残差满足 $\|r_t\|\le\|E_{t-1}\Pi_S\|_{\rm HS}\sqrt{\kappa_t}$。因此从 L2 读出绝对 L1 还须控制自核尺度；自核统一有界是一个充分条件。

## 6.12 C1：有限平方路径变化导致动态误差停留

令 $w_t=Rz_t$。归一化指数特征满足

$$
\langle\nu_t,\nu_{t-1}\rangle
=\exp\left(-\frac12\|w_t-w_{t-1}\|^2\right).
$$

对所有 $N\ge1$ 有

$$
\|E_N\Pi_S\|_{\rm HS}
\ge\|E_1\Pi_S\|_{\rm HS}
\exp\left(-\frac12\sum_{t=2}^N\|w_t-w_{t-1}\|^2\right).
$$

因此，平方路径变化总和有限且 $E_1\Pi_S\ne0$ 时，单遍 L2 失败。$r_2\ne0$ 是便于检查的充分条件。Gemini 的正式公式已经写出这一条件；本轮保留其引理，把摘要中的过宽概括改为条件化陈述。

<toggle heading="h3">
C1 推导、稳定系统推论与原始反例

逐输出行令 $h_t=\Pi_SE_t^*e_j$。因 $h_{t-1}\perp\nu_{t-1}$，写 $\nu_t=c_t\nu_{t-1}+q_t$、$q_t\perp\nu_{t-1}$，得到

$$
\|h_t\|^2=\|h_{t-1}\|^2-|\langle h_{t-1},q_t\rangle|^2
\ge c_t^2\|h_{t-1}\|^2.
$$

对输出行求和并逐步相乘即得下界。该相邻投影机制可与 [Kwapień–Mycielski（2001），§1](https://doi.org/10.4064/sm148-1-7) 对照。

对纯线性物理目标 $\widetilde Bw$，若 $w_t\to0$ 且至少一个实际标签非零，首步可见误差必非零。否则首次拟合已在全部轨道上精确成立：

$$
\widetilde Bw_t=\widetilde Bw_1 e^{w_1\cdot w_t-\|w_1\|^2}.
$$

令 $t\to\infty$ 得 $\widetilde Bw_1=0$，继而全部标签为零，矛盾。固定有限维 Schur 稳定系统有指数衰减的矩阵幂，因而平方路径变化有限。所以其存在非零输出的轨道在此指数核与单遍更新下均有 L2 障碍。此推论不保证静态缺口为零，也不判断相对 L1。

原 C1 取 $x_{t+1}=-a^2x_{t-1}$、$0<a<1$、$x_0=0,x_1=s>0$，核为 $e^{z\cdot q}$。状态对交替落在两条坐标轴，趋向原点。由 $\phi(0)\in S$ 及两轴差商

$$
\frac{\phi(ru)-\phi(0)}r\longrightarrow\iota_1u
$$

可得 $H_1\subset S$，故该特例的静态缺口确实为零。另一方面，$W_1=0$、$\|E_1\|=a^2$，且

$$
\sum_{t\ge2}\|z_t-z_{t-1}\|^2
=\frac{s^2(3+a^4)}{1-a^4},\qquad
\|E_N\|_{\rm HS}\ge
a^2\exp\left[-\frac{s^2(3+a^4)}{2(1-a^4)}\right]>0.
$$

有界自核和预测预算仍给出绝对 L1；同历史的线性特征 source 两步恢复 $B=(0,-a^2)$。这一组结果把信息几何、算法访问顺序和特征选择清楚分开。原候选完整材料见 [C1–C3 证明原件](https://chatgpt.com/library?file_id=libfile_cab8c7185f7c8191a5c00f8dfbc29dc0&account_id=personal)。
</toggle>

## 6.13 C3：有限壳的精确缺口与无限壳边界

取 $n=2d$、固定非零一次目标 $h_b(w)=b\cdot w$。对相异正半径 $r_1,\ldots,r_m$，令 $S_{\rm full}$ 为这些完整球面的特征闭张成。定义

$$
\mathsf G_{ij}=\sum_{k=0}^{\infty}
\frac{(r_ir_j)^{2k}}{4^k k!(n/2+1)_k}
=\Gamma(n/2+1)\left(\frac{r_ir_j}{2}\right)^{-n/2}I_{n/2}(r_ir_j).
$$

这里 $\mathsf G$ 是径向 Gram，区别于状态度量 $G$；$(c)_k$ 为升阶乘。有限壳精确缺口为

$$
\delta_m=1-\mathbf1^\top\mathsf G^{-1}\mathbf1>0,\qquad
\|W_g\Pi_{S_{\rm full}^\perp}\|_{\rm HS}^2
=\delta_m\|W_g\|_{\rm HS}^2.
$$

观测只覆盖这些壳的一部分时，右侧是下界。每个壳上物理方向满秩，不等于完整球面的无限维特征空间。Gemini 的有限壳原式已正确区分了此处的等式与不等式；其重启和无限壳章节仍需遵守同一条件。

<toggle heading="h3">
有限壳公式：规范、Gram 与严格正性

记 $p_k(w)=(b\cdot w)(w\cdot w)^k$。Fock 多项式内积下，乘 $w\cdot w$ 的伴随为 Laplacian，且 $\Delta p_k=4k(k+n/2)p_{k-1}$，所以

$$
\|p_k\|^2=\|b\|^2d_k,\qquad d_k=4^k k!(n/2+1)_k.
$$

不同次数正交。用单位球面归一化面积测度 $\sigma$ 定义

$$
\psi_{i,b}=\frac n{r_i}\int(b\cdot u)\phi(r_i u)\,d\sigma(u).
$$

球面矩展开给出 $\psi_{i,b}(w)=(b\cdot w)\sum_k r_i^{2k}(w\cdot w)^k/d_k$，于是 $\langle\psi_{i,b},h_b\rangle=\|b\|^2$、$\langle\psi_{i,b},\psi_{j,b}\rangle=\|b\|^2\mathsf G_{ij}$。半径相异时，前 $m$ 个幂次形成 Vandermonde，故 $\mathsf G$ 严格正定。Bessel 识别采用 [NIST DLMF §10.25.2](https://dlmf.nist.gov/10.25.E2) 的级数规范。

为说明有限 Gram 矩阵确实给出完整球面的投影，令 $\mathcal T_b=\overline{\operatorname{span}}\{p_k:k\ge0\}$。由再生性质和各 $p_k$ 的正交性，对任意单位方向 $u$，

$$
\Pi_{\mathcal T_b}\phi(r_i u)
=\sum_{k\ge0}\frac{p_k(r_i u)}{\|b\|^2d_k}p_k
=\frac{r_i(b\cdot u)}{\|b\|^2}\psi_{i,b}.
$$

球面特征连续，前述积分是其有限和的范数极限，因此 $\psi_{i,b}\in S_{\rm full}$。令 $U_b=\operatorname{span}\{\psi_{i,b}:1\le i\le m\}$，则 $U_b\subset S_{\rm full}\cap\mathcal T_b$。因为 $h_b\in\mathcal T_b$，向量 $h_b-\Pi_{U_b}h_b$ 属于 $\mathcal T_b$ 且与 $U_b$ 正交；上式使它与每个球面特征都正交，故属于 $S_{\rm full}^\perp$。于是 $\Pi_{S_{\rm full}}h_b=\Pi_{U_b}h_b$，有限 Gram 投影公式给出 $\delta_m$。

严格正性也能直接看出：取 $q(s)=\prod_{j=1}^m(s-r_j^2)$，则 $(b\cdot w)q(w\cdot w)$ 在全部观测球面消失，但其一次系数为 $q(0)b\ne0$。所以一次目标仍有不可见分量。额外加入原点不改变这个结论。
</toggle>

无限壳需要另查半径集合，不能由“壳数无穷”直接推出可恢复。

| 壳的设计 | 本轮可采用的静态结论 | 条件 |
| --- | --- | --- |
| Bessel 正零点半径 $r_j=j_{n/2,j}/\sqrt a$，$a>0$ | 存在有限范数零化函数，非零一次目标缺口为正 | 完整球面或其任意子集均成立 |
| 等差平方半径 $r_j^2=j/\rho$，$0<\rho<1/(2\pi)$ | sinc 构造给正缺口 | 原核固定为 $e^{w\cdot v}$ |
| 精确临界序列 $r_j^2=2\pi j$，$j\ge1$ | 本轮补充构造给正缺口 | 有限负零点消去，完整证明如下 |
| 等差平方半径且 $\rho>1/(2\pi)$ | 一次目标静态缺口为零 | 必须有完整球面闭张成；使用严格小于 $\pi$ 的 Carlson 指数型条件 |
| 一般不规则半径或稀疏方向 | 完整分类仍开放 | 各壳方向覆盖及径向零集分别分析 |

<toggle heading="h3">
无限壳的构造、超临界唯一性与本轮临界补证

径向范数的统一式为

$$
\|(b\cdot w)F(w\cdot w)\|^2
=\|b\|^2\sum_{k\ge0}|a_k|^2d_k,
\qquad F(s)=\sum_{k\ge0}a_ks^k.
$$

Bessel 例取 $F_a(s)=\sum_{k\ge0}(-as/4)^k/[k!(n/2+1)_k]$。它在所列正零点半径上消失，$F_a(0)=1$，径向范数平方为 $\Gamma(n/2+1)(a/2)^{-n/2}I_{n/2}(a)<\infty$，其倒数就是归一化缺口的一个正下界。[J 的级数与零点](https://dlmf.nist.gov/10.2.E2) · [正实零点条件](https://dlmf.nist.gov/10.21.i)

在等差平方半径的严格次临界一侧，$F(s)=\sin(\pi\rho s)/(\pi\rho s)$ 的系数代入上式可和。严格超临界一侧，任何有限径向范数函数满足 $|F(s)|\le\|F\|_{\rm rad}e^{|s|/2}$。若在全部 $j/\rho$ 上为零，则 $F((z+1)/\rho)$ 在非负整数处为零，指数型至多 $1/(2\rho)<\pi$。[Carlson 定理的作者说明](https://people.maths.ox.ac.uk/pila/carlson.pdf) 给出恒零。对完整球面的一次角分量逐坐标使用此结论，得到 $H_1\subset S_{\rm full}$，所以一次目标静态缺口为零。这一结论本身不提供在线访问的 L2 收敛。

<b>临界序列的补充推导。</b> 这是本轮重推并独立核对的结果，范围仅为 $r_j^2=2\pi j$、$j\ge1$；不归到任一报告的已证成果中。取整数 $J>n/4$，定义

$$
F_J(s)=\frac{\sin(s/2)}{s/2}
\prod_{j=1}^{J}\left(1+\frac{s}{2\pi j}\right)^{-1}.
$$

分母消去的是 sinc 的有限个负零点，所有奇点可去；$F_J$ 仍为整函数，$F_J(0)=1$，且 $F_J(2\pi j)=0$ 对全部正整数成立。对大圆 $|s|=R\ge4\pi J$，

$$
\max_{|s|=R}|F_J(s)|\le C_JR^{-J-1}e^{R/2}.
$$

写 $F_J(s)=\sum a_ks^k$。对充分大的 $k$，Cauchy 估计取 $R=2k$，再用 Stirling 上下界，得到

$$
|a_k|\le C'_J\frac{2^{-k}}{k!}k^{-J-1/2},\qquad
|a_k|^2d_k=O(k^{n/2-2J-1}).
$$

有限多个小 $k$ 不影响可和性。因 $J>n/4$，级数可和。故 $Q_b(w)=(b\cdot w)F_J(w\cdot w)$ 属于 Fock 空间，在全部临界球面及原点消失，而 $\langle Q_b,h_b\rangle=\|b\|^2$。投影 Cauchy–Schwarz 给出

$$
\frac{\|\Pi_{S^\perp}h_b\|^2}{\|b\|^2}
\ge\left(\sum_{k\ge0}|a_k|^2d_k\right)^{-1}>0.
$$

因此，这个特定等差正壳序列的临界等号可以归入正缺口一侧。第二报告关于“Carlson 本身不处理等号”的提醒仍正确；此处用的是另一个直接构造。一般不规则半径的临界问题继续保留。
</toggle>

## 6.14 同一系统独立重启：一项真正的完整恢复推论

固定同一未知物理矩阵 $B$ 和同一个非退化指数核 $K(z,q)=e^{z^\top Gq}$，其中 $G\succ0$；$W_g$ 为第 1 章指定的一次特征块延拓。每次独立同分布抽取初始状态对 $Z_i=(x_1^{(i)},x_0^{(i)})$，只取该次真实下一状态 $Y_i=BZ_i$，得到一条合法无噪样本；按样本顺序执行原 source 更新。共同重启分布的支撑包含 $\mathbb R^{2d}$ 的一个非空开集。

则

$$
\|W_N-W_g\|_{\rm HS}\longrightarrow0
\quad\text{几乎必然}.
$$

<toggle heading="h3">
完整 L3 的证明与协议边界

归一化特征 $\nu(Z_i)$ 独立同分布且为单位向量。若 Fock 向量与其分布支撑全部正交，则对应解析函数在状态分布支撑上为零，进而在一个实开集上为零。实解析唯一性及整延拓迫使它恒零，因此归一化特征支撑线性稠密于整个 Fock 空间。

[Kwapień–Mycielski（2001），定理 1](https://doi.org/10.4064/sm148-1-7) 对可分 Hilbert 空间中的这类独立同分布单位向量直接给出几乎必然有效性。作用于每个指定目标的伴随输出行，误差都强收敛到零；输出维数有限，故行平方范数之和即 HS 平方误差趋零。

每次重启增加一个新标签 $N$，同时需要新的初态准备成本。不同重启来自同一 $B$；跨段不造转移。每次只取一条转移使独立性准确成立。多步相关轨迹块、仅遍历而非独立的重启协议，需要另行定理。
</toggle>

这条推论给出指数 CKD 的正面 L3 条件。真正 L4 仍须在同一分布、同一 $W_g$ 下证明定量率。无限维协方差严格正不意味着存在统一正谱隙；也不能把有限维 Lin–Zhou 速率直接移过来。

## 6.15 后续恢复率与最小修改的准确任务

| 路线 | 已有支点 | 下一步必须交付 |
| --- | --- | --- |
| 守恒单轨的逐目标 L2 率 | 平稳纯点谱、可见收敛；Clark 表示与截断恒等式 | 单频、固定物理目标的可计算非渐近界；谱质量、频距和截断常数完整 |
| 独立重启的完整 L4 | §6.14 的完整 L3 推论 | 对明确重启分布证明 $\mathbb E\|E_N\|_{\rm HS}^2\le R_{\rm full}(N)$，并验证本目标的源条件 |
| 有限窗重放 | 有限维循环投影 | 只直接恢复 $W_g\Pi_{S_n}$；要接近无限轨道目标，另控制窗口增长的逼近项 |
| 发散轨道 | Riesz 尾与目标相关尾能量下界路线 | 对指定物理目标、含有限前缀的正下界，不能由“不是对所有目标有效”推出该目标失败 |

重放增加计算，独立重启增加观测信息，改变增益或限制到一次特征块则改变算法或先验。三种操作分别计数、分别评价，原始恢复目标保持显式。

## 本章问题定位

| 问题 | 所在位置 | 已有结果 | 当前边界与安排 |
| --- | --- | --- | --- |
| 单遍 L2 | §6.1–6.5、§6.10–6.12 | 分解、守恒可见极限、C1 动态下界与 Schur 稳定推论 | WP2：指定目标的发散族见证和条件分类 |
| 静态 L3 | §6.11、§6.13 | 有限壳精确式、无限壳反例、等差平方半径及临界补证 | WP3：规范化已证壳族；一般不规则壳保持开放 |
| 完整 L3 协议 | §6.14 | 开集支撑 i.i.d. 单行重启的完整 HS 收敛证明 | WP4：封存最小协议；相关块另证 |
| 定量 L2 与完整 L4 | §6.6–6.9、§6.15 | 已有线性率；Clark 可见率路线；完整重启 L4 尚待闭合 | WP6 与 WP7 分别验收，不能互相替代 |
| 应用功能证据 | 第 5、7 章 | 普通 Transformer 的部分响应对应 | 作为应用保留，不代替四层理论 |

具体产出与完成标准见 <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention>。
</content>
</page>
