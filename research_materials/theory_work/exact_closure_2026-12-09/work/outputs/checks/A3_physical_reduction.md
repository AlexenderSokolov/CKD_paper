# A3.1 物理归约核对

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。作者稿，待双审。原问题 SHA-256 `cc112be7f7711504ab851f079d7343ae46cdebba7d7ed007a1e4682481371942`。

## 同一物理系统

对全部 $\lambda>0$，固定 $g_*=2\log2/5$、$G=g_*I_2$、$A_1=1+\lambda$、$A_2=-\lambda$、$(x_1,x_0)=(\lambda,1)$。令 $q_t=\lambda^{t-1}$。实际伴随矩阵 $\begin{psmallmatrix}1+\lambda&-\lambda\\1&0\end{psmallmatrix}$ 将 $(\lambda,1)^\top$ 送到 $\lambda(\lambda,1)^\top$，故 $Z_t=q_t(\lambda,1)$ 并且 $Z_{t+1}=(\lambda^{t+1},\lambda^t)$ 的第二槽是 $Z_t$ 的第一槽。一次块是 $G^{1/2}Z_t$，所以 $W_g=BG^{-1/2}\pi_1$ 得到同一标签 $B Z_t=q_t((1+\lambda)\lambda-\lambda)=\lambda^{t+1}$。

## 核与更新逐项核对

令 $a_\lambda=g_*(\lambda^2+1)$。指数 Fock 的核值为 $e^{Z_t^\top GZ_s}=e^{a_\lambda q_tq_s}$，同一点为 $\kappa_t=e^{a_\lambda q_t^2}$。单位特征 $\nu_t=\phi_t/\sqrt{\kappa_t}$ 的 Gram 为 $g_{ts}=e^{-a_\lambda(q_t-q_s)^2/2}$。先预测后揭晓标签，零初值、单位增益、单轨单遍：
$$
W_{t-1}=\sum_{s<t}\frac{r_s}{\kappa_s}\phi_s^*
=\sum_{s<t}d_s\nu_s^*,\qquad d_s=\frac{r_s}{\sqrt{\kappa_s}} .
$$
在第一个表达式代入 $\phi_t$ 得 $r_t=\lambda^{t+1}-\sum_{s<t}r_s e^{a_\lambda(q_tq_s-q_s^2)}$。在第二个表达式代入 $\nu_t$ 得 $d_t=b_t-\sum_{s<t}d_s g_{ts}$，其中 $b_t=\lambda^{t+1}e^{-a_\lambda q_t^2/2}$。逐项恒等式
$$
e^{a_\lambda q_t^2/2}\,d_s\,g_{ts}
=r_s\exp\left\{\frac{a_\lambda}{2}\big(q_t^2-q_s^2-(q_t-q_s)^2\big)\right\}
=r_s e^{a_\lambda(q_tq_s-q_s^2)}
$$
核对了两种表达式的乘数和源索引。首步 $r_1=\lambda^2$，$d_1=r_1e^{-a_\lambda/2}$。$\lambda=1$ 时 $r_1=1$，后续特征、标签都与首步相同，因而 $r_t=d_t=0$（$t\ge2$）。对扩张轨道，原单位与归一化之间的因子 $e^{a_\lambda q_t^2/2}$ 随 $t$ 增长，L1 判据要保留该因子。

从 $W_g\phi_t=y_t$ 得 $E_t=E_{t-1}(I-\nu_t\nu_t^*)$。沿单位 $\nu_t$ 的 HS 能量减量是 $|E_{t-1}\nu_t|^2=d_t^2$，从而 $\sum_{t=1}^N d_t^2\le \|W_g\|_{\rm HS}^2$，其中 $\|W_g\|_{\rm HS}^2=((1+\lambda)^2+\lambda^2)/g_*$。这与 R0.3 有限式一致，此处由原更新独立推出。

## 依赖版本与复算

实际工作树 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。在包根运行 `python -B scripts/verify_package.py`，268 个冻结文件通过校验。

| 依赖 | SHA-256 |
| --- | --- |
| [冻结清单](../../PACKAGE_MANIFEST.json) | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [问题注册表](../../plan/04_QUESTION_REGISTER.json) | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| [A 任务卡 §6.1](../../tasks/A_L1_L2_ALL_REMAINING.md) | `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72` |
| [R0.3 作者稿](../baseline/L1_CANONICAL_ERRATUM.md) | `eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645` |
| [A0 E05、E06](../../inputs/round2/results/A_L1_L2/A0_errata.md) | `fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547` |

有限等式可直接按上面的指数配方复算。原问题摘要采用冻结完成检查器的规则，即对注册表对应条目按键排序、紧凑 JSON、保留 Unicode 后取 UTF-8 的 SHA-256。
