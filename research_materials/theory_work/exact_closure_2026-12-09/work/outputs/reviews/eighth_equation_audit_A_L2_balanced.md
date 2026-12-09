# A-L2.3 平衡质量带的全整数物理下界

**局部 PASS，原题仍为 PARTIAL。** 固定 A1 轨道对每个充分大的整数 $N$ 都有 $D_N^2\ge c\log N/[N(\log\log N)^9]$。同一个真实系统属于固定参数组 $\mathcal P$ 且 $V>0$，因此以它除以 $V^2$ 后给 $\mathcal R_{\mathcal P}(N)$ 相同尺度的下界。两类量词的纯 $O(1/N)$ 上界均被排除，匹配对数修正仍开放。

原题 SHA-256 `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。新增附页作者 `chat_0d5643c9-f354-4eee-b085-c30986c72233`。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，与作者独立。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md)，SHA-256 `b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5`
- [A_L2_physical_lower_bounds.md](../checks/A_L2_physical_lower_bounds.md)，SHA-256 `6731020883af4334d51341f2fbcebbe54bf9b87f647bfd39a5892191889b6f52`
- [A_L2_balanced_mass_lower_bound.md](../checks/A_L2_balanced_mass_lower_bound.md)，SHA-256 `db192c711e5a9f4a3e7c0b47ef697ff4a87c0baf4c3dc3e594a1bca955473e0a`

沿用已核验的 [A1 物理谱、目标和尾接口](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)，实际 SHA-256 `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`。两个白化半径为 1，同一实际守恒 $G$ 和真实读出不变。

## 每个质量尺度的算术计数

$e^{-2}b_m^2=c_m$ 严格下降至零，相邻比 $4(m+1)^2$。取 $c_{m_0+1}<s\le c_{m_0}$ 时，$\log(1/s)=2m_0\log m_0+O(m_0)$。削去 $m_0/(\log m_0)^{15}$ 个壳，每壳中心的对数超额至多 $O(m_0/(\log m_0)^{14})$，包含最后一步 $O(\log m_0)$ 的量。对 $l=(m+j,m-j)$，第 $a$ 步的对数损失是 $\log((m+a)/(m-a+1))$，由 $(2a-1)/(m+a)$ 的下界求和得 $j^2/(2m)$。首个达到给定超额的 $j_0$ 因此至多 $O(m_0/(\log m_0)^7)$，远小于 $m/2$。增量上界 $4(j+1)/m$ 从 $\log(1+x)\le x$ 得出，在 $j_0+\lfloor\eta(\log m_0)^7\rfloor$ 前可统一用 $O((\log m_0)^{-7})$。选固定充分小的 $\eta$ 使累计超额小于 $1/2$。两阶 Bessel 校正由 $\log(I_n(1)/b_n)\le1/[4(n+1)]$ 得 $O(1/m_0)$。故每个壳选的整块候选实际质量都在 $[s/e,es]$，适用于任一充分小实数 $s$。

令 $T=\lfloor\eta(\log m_0)^7\rfloor$，$\omega=\alpha_1-\alpha_2$。将 $T+1$ 个倍数放入 $T$ 格，得整数 $1\le q\le T$ 和 $|\omega-a/q|\le1/(qT)$。约分后误差上界仍成立且 $\|q\omega\|\le1/T$，冻结算术下界给 $q\ge(\kappa T)^{1/3}$。任一长度 $q$ 的块从实际首相位锚定，其余与互素等距网格各点的距离至多 $1/T$。将排除弧各端外扩 $1/T$，长度 $u$ 的弧最多删除 $qu+2q/T+1\le qu+3$ 点。所有弧的总长至多 $98/4096<1/8$，个数为 $(2L+1)^2$，$L=\lfloor\log(2m_0)\rfloor$，故删点至多 $q/8+3(2L+1)^2<q/2$，这里 $(\log m_0)^{7/3}$ 严格压过 $(\log m_0)^2$。全部整块覆盖至少 $T/2$，故每壳至少 $T/4$ 个合格点。壳间总阶不同，去重无损，合计至少 $c\,m_0/(\log m_0)^8$。

## 原 Hardy 尾的逐点变化与 Gram

真实分子 $B_1=e^{-1}(2\cos\theta_1-z)/(1-2z\cos\theta_1+z^2)$ 在盘内模有正下界。小盒分离使两真实极点与合格角有固定距离，并使其背景分母贡献至多 $49/(2\epsilon_0)$。盒外剔除自身后，以完整 Bessel 阶乘尾乘 $O(m_0^3)(1+\|k\|_\infty)^3$ 求和，得 $o(1)$。$\Re A\ge1/2$ 令原完整 $F_1=B_1/A$ 在合格角的固定邻域及 $\rho\ge1/2$ 一致有界。径向两点在相同原子的自项分别为 $1$ 和 $1/\gamma$，后者的背景实部非负。取固定充分小 $\gamma$，两点的值之差模有统一正下界 $c_*$。

平滑窗 $2K_{2N}-K_N$ 的乘子在 $n\le N$ 为 1，在 $N<n<2N$ 为 $2-n/N$，随后为零，故补差 $H_N$ 的 Hardy 范数由实际误差尾 $D_N$ 上界。由 Fejér Fourier 权对小角求导得 $O(M^2)$，乘宽 $M^{-1}$ 得 $O(M)$。大角从商式给 $O(|\theta|^{-2}+M^{-1}|\theta|^{-3})$，积分同阶，固定正角距处为 $O(1)$。卷积近区用 $F_1$ 的局部有界性，远区用径向 $L^1$ 范数不超过 $V$。角导数换复导数只需除以 $\rho\ge1/2$，得到 $CN$，因此可在 $s=\xi/N$ 一次给足够小的固定 $\xi$，所有径向点对的低阶变化 $\le CNp_l\le Ce\xi$。每对至少一点满足 $|H_N(z(l))|\ge c_*/4$，且 $1-|z(l)|^2\gtrsim N^{-1}$。

在不同格点上，真实模 1 距离 $\gtrsim m_0^{-3}$，半径乘积最终大于 $1/2$。归一化 Hardy 取值核的对角为 1，非对角分子为 $O(N^{-1})$，分母至少常数乘角距，故非对角为 $O(m_0^3/N)$。总数至多 $O(m_0^2)$，绝对行和最终至多 2。由 Gram 范数界把至少 $c/N$ 的各点归一化取值平方求和，得到 $D_N^2\gtrsim m_0/[N(\log m_0)^8]$。代入 $m_0\asymp\log N/\log\log N$ 即得到九次 $\log\log N$ 分母。所选原子可随 $N$ 变，轨道和物理目标固定。上述质量选取对 $s=\xi/N$ 的每个充分大的整数 $N$ 有效。

## 原合同首个缺口

现有统一上界为 $N^{-1}\log N\,(\log N/\log\log N)^{13}$（指定组的 $\sigma=3$），新的全整数下界虽然排除了纯 $N^{-1}$ 上界，仍保留点态和同一族的对数阶间隙。本稿通过的范围限于这项全整数下界及其族内推论。
