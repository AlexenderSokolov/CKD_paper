# BP.3 联合失谐固定层子定理对抗审稿

- 对抗审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_571d1e08-03b9-45c8-b927-e8bd49a2360d。本会话未参与受审命题推导。
- 判定：NEEDS_REVISION
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- BP.3 · `3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B_PROPAGATION_JOINT_DETUNING_FIXED_DEPTH.md` | `c95481fdfee0e3234846ba49a565a61409fe30b3ce0bd975047ce87845d2e7ca` |
| `outputs/theory/B_PROPAGATION_JOINT_DETUNING_FIRST_LAYER.md` | `7d078823647343f7b04dcdccd361d7685cdc3c4d2b32157cb858bf364a26798a` |
| `outputs/theory/B_PROPAGATION_PERIODIC_RAMP_LIMIT.md` | `c9a129f648f80b87a7a11ea3805a030e016fe04185dfa23eef135d86d03cf2fe` |
| `outputs/theory/B_SOURCE_MATCHEDROW.md` | `0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b` |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |

## 判定和冻结范围

**指定实际度量下的联合失谐固定层子定理通过。** BP.3 原合同还包含真实 source 的有效全尾门槛、随前缀变化的求解深度及与短深度界的物理接桥，机器回执对父题保留非通过。本文审查原 Fock 核和实际前缀行作用于四阶角色失谐商的算子响应。

## 真实路径、读出和因果行

第一层稿的 $\lambda_p$ 满足 $|(2p-1)+2ip(p-1)|^2=(2p^2-2p+1)^2$，且 $p>1$ 时实部虚部均正。写 $\lambda_p=e^{i\alpha_p}$，$\beta_p=\arcsin(\Re\lambda_p)$，由 $\Re\lambda_p=p^{-1}+O(p^{-2})$ 得 $\beta_p=p^{-1}+O(p^{-2})$。每个固定 $c>0$ 可取整数 $p(m)$ 为 $m/c$ 的相邻取整，并在有限小 $m$ 时选 $p>1$，于是 $p/m\to1/c$、$m\beta_p\to c$。$c=0$ 可取 $p=m^2$。这些路径对 $m\equiv0\pmod4$ 成立，包括 $c=\pi/2$。系统系数 $A_1=2\cos\alpha_p,A_2=-1$ 和真实读出 $B_p=(2\cos\alpha_p,-1)$ 随路径改变；每个系统仍用同一个实际 $G=\operatorname{diag}(2,1)$、同一 Fock 核和初态 $(1,0)$。

从 $x_t=\sin(t\alpha_p)/\sin\alpha_p$ 得
$$
z_t=\bigl(\cos((t-1)\alpha_p)+\cot\alpha_p\sin((t-1)\alpha_p),
          \sin((t-1)\alpha_p)/\sin\alpha_p\bigr).
$$
在 $t\le m+R$（$R$ 固定），相位替换误差至多 $(1+R/m)|m\beta_p-c|$，坐标其余误差为 $O(p^{-1})$。因此以 $u_t=(t-1)/m$、$r_t=(t-1)\bmod4$ 记，真实状态与 $z_{r_t}(u_t)$ 的逼近一致。该坐标逼近并未改用一个依赖 $p$ 的实际度量；核指数从同一个物理 $G$ 和实际来源列自核计算。

试验输入 $b_{p,t}$ 等于 $\sum_{k=0}^{t-2}e^{-4ik\beta_p}$，$t=1$ 为空和。除以 $m$ 后是步长 $1/m$ 的指数部分和，统一趋向 $g_c(u)=\int_0^u e^{-4icw}dw$，且 $|b_{p,t}|/m\le u_t$。试验响应用因果有限 $Q$ 和原 $A=D^{-1}Q$，$D=\operatorname{diag}Z_t$。从定义直接得 $v_{m,0}=0$、$v_{m,j+1}=(I-A)v_{m,j}+D^{-1}b_p$，因为 $(I-U)Q^{-1}=D^{-1}$。这里没有把 $b_p$ 作为实际 AR(2) 的物理标签揭晓。

## 固定层极限与边界

定义连续分母 $D_r(u)=\sum_k\int_0^u q_{rk}(u,v)dv$。真实因果行按 $(s-1)\bmod4$ 分组，每组网格步长为 $4/m$，故 $Z_t/m\to D_{r_t}(u_t)/4$，同样的 $1/4$ 出现在邻接分子的求和。对 $u_t\ge\epsilon$ 用查询参数和历史参数的共同模连续性控制所有部分和，得到一致逼近。有限实际轨道的状态在统一紧集，各核权有共同正下界，于是 $Z_t\gtrsim t$，连续 $D_r(u)\gtrsim u$。从而 $|b_{p,t}/Z_t|$ 在全部网格一致有界，$\|I-A\|_\infty\le2$ 给每个固定层的一致有界性。

在 $u=0$，置 $v=us$，$g_c(u)/u=\int_0^1e^{-4icus}ds\to1$。故 $h_{c,r}(0)=4/\sum_k q_{rk}(0,0)$，$\mathcal A_c f$ 的延拓把查询的四相位权应用于 $f_k(0)$。归纳可在 $[0,1]$ 得连续 $V_j$。这是连续极限方程的端点定义。有限前缀的 $t=1$ 始终给试验响应零，故实际网格的收敛只能在给定 $\epsilon>0$ 的缩放内点使用。

对查询 $t\ge\epsilon m$，切去 $s<\delta m$ 的有界历史，实际和连续两侧各损失至多 $C_j\delta/\epsilon$。其余槽可用上一层的内点一致收敛和连续函数的统一 Riemann 和。先取 $m\to\infty$ 再取 $\delta\downarrow0$，固定层归纳闭合。对 $t=m+r$、固定 $r\ge0$，同一归纳在主网格上成立，新增有限个来源权相对分母只有 $O(r/m)$，终相位为 $(r-1)\bmod4$；$r=0$ 对应相位 3。这里的层常数来自每步最多因子 2 和有限层历史截断，其估计随层变化。证明量词是每个固定整数 $j$，以及由此得到的每个固定有限层集合，任意随 $m$ 增长的层数须另行证明。

## 对两个端点的攻击

- **$c=0$。** 核不依赖缩放时间，$g_0(u)=u$，故 $h_0$ 在每一相位上恒为 $4/\sum_kq_{rk}(0,0)$。$V_0=0$，归纳所有 $V_j$ 都与缩放时间无关，连续算子退化为固定四相位 Haar 矩阵。折到轴偶向量后，$A_H=\operatorname{diag}(M\mathbf1)^{-1}M$，且 $A_H r_\infty=h_0$。因此 $V_j=(I-(I-A_H)^j)r_\infty$，与精确四周期稿的轴响应逐层相合。这里允许 $\beta_p>0$ 且 $m\beta_p\to0$；该一致性只用于固定层，固定精确四周期的全深度估计不能自动推广到这一近周期路径。
- **$c=\pi/2$。** $g_c(1)=0$，所以试验第一层在所有终相位为零。对 $0<v<1$，$\Im g_c(v)=-\sin^2(\pi v)/\pi<0$，故正核权使 $\Im V_{2,r}(1)=-(\mathcal A_c\Im h_c)_r(1)>0$。复算正文下界：单位圆白化态满足 $e^{-4}\le q_{rk}\le e^{1/2}<2$。下界由 Cauchy--Schwarz，且上界由 $z_r^\top Gz_k-z_k^\top Gz_k=z_r^\top Gz_r/4-\|z_k-z_r/2\|_G^2$。在 $1/4\le v\le3/4$，$-\Im g_c(v)\ge1/(2\pi)$，$D_k(v)\le8v\le8$，故 $-\Im h_{c,k}(v)\ge1/(4\pi)$。四个来源相位各积分长度 $1/2$，外分母 $D_r(1)\le8$，合得 $e^{-4}/(16\pi)$。严格正号及常数均成立。
- **实际标签误差的反检查。** 真实标签极限是 $Y_k(v)=-\sin(k\pi/2-cv)$，它来自同一实际 $B_p$ 和实际状态。对 $c=\pi/2$、$T=m+1$，$Y_0(1)=1$。真实 matched row 一层末槽残差为 $y_T-(Ay)_T+A_{TT}y_T$，其极限 $1-(\mathcal A_cY)_0(1)$ 严格为正：$Y\le1$ 且在正测度的来源区间严格小于 1，所有核权为正。故在这一实际终相位，试验首层零值甚至与真实一层残差严格非零同时成立。

## 诊断的证据边界

运行 99aba1d6-518f-49ac-96ac-db2b9b526ed8 的完整日志及提交 c3f29394332d592c40a6578c2d87a2a1ebcc49ca 已核。该运行对连续 Volterra 算子在 24、48、96 阶网格迭代 256 层，记录六个缩放失谐的有限诊断。$c=\pi/2$ 的两轴扫描峰值和层位与稿件相符，$c=0.5$ 的第一轴扫描峰在第 68 层；最高两阶网格记录的最大差是 $2.2648549702353193\times10^{-13}$。这些数值是所扫区间的浮点观察，网格差不是严格求积误差，也未覆盖更深层或有限物理前缀的联合深度误差。固定层极限和 $c=\pi/2$ 的第二层严格下界均由解析估计给出。
