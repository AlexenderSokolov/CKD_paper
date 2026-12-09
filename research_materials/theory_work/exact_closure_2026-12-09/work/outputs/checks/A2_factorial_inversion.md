# A2.1 附页｜阶乘阈值与显式生效整数

作者 @quartz。原问题 SHA-256 为 7062f1ed3fd2d0d560fa58ca131964d51a793198010d309815a420af46bac4f8。符号沿用 [A2.1 正文](../theory/A2_single_frequency_upper.md)。

## 生效点

令 \(K_0=\lceil6s_+\rceil+1\)、\(\beta=s_-^{K_0}/K_0!\)，并令
$$
h_0=\min\{h\in\mathbb Z:h\ge3,\ s_+^4 h^2\le2^{h+2}\}.
$$
\(2^{h+2}/h^2\) 对整数 \(h\ge3\) 严格递增，因为相邻比为 \(2h^2/(h+1)^2>1\)。其相邻比趋 \(2\)，所以集合非空。

取一个整数 \(n_0\ge\max(2^{h_0},\,2(2J+1))\)，满足两条有理比较
$$
C_u(8n_0)^{2J}n_0\le\beta\,2^{n_0-1},
\qquad
6\varkappa_0^{-1}(8n_0)^J\le2^{n_0-1}.
\tag{A}
$$
可从下界开始，将测试整数加倍直至通过，也可逐一搜索。对任意正整数 \(p\)，序列 \(n^p/2^{n-1}\) 在 \(n\ge2p\) 的相邻比至多 \(e^{1/2}/2<1\)，故趋零且单调。分别取 \(p=2J+1\) 和 \(p=J\)，证明 (A) 的搜索终止且两条比较在后续整数上继续成立。

设 \(N_0=2^{n_0-1}+1\)。当 \(N\ge N_0\)，\(n=\lceil\log_2N\rceil\ge n_0\)、\(h=\lfloor\log_2 n\rfloor\ge h_0\)，且 \(2^{n-1}<N\le2^n\)。对整数 \(N\ge2\)，\(n\) 正是 \(N-1\) 的二进制位数，随后对 \(n\) 取位数减一得到 \(h\)。因此幂边界上无需计算浮点对数。对 \(h\ge3\)，\(L=2\lceil2n/h\rceil\le4n\)。由 (A) 及 \(J\ge\sigma\)，
$$
1/N<u_N=C_u(2L)^{2\sigma} n/N\le\beta\le b_{K_0},\qquad
N\ge 6\varkappa_0^{-1}(2L)^\sigma .
$$

## 截断阶数

记 \(a=L/2=\lceil2n/h\rceil\)。由 \(n\ge2^h\) 和 \(s^4h^2\le2^{h+2}\) 得
$$
a\ \ge\ \frac{2^{h+1}}{h}\ \ge\ s^2\,2^{h/2}.
$$
\(a\ge1\) 且 \(a\ge s\)。用 \(L!\ge a^a\)（最后 \(a\) 个因子均至少为 \(a\)），
$$
b_L\le(s^2/a)^a\le2^{-ha/2}\le2^{-n}\le1/N<u_N.
$$
如果 \(L\le K_0\)，由于 \(L\ge s\)，从 \(L\) 到 \(K_0\) 的相邻比小于 1，得到 \(b_{K_0}\le b_L<u_N\)，与上节矛盾。因此 \(K_0<L\)。

\(\log(K_0!)\ge\int_1^{K_0}\log x\,dx\) 给出 \(K_0!\ge(K_0/e)^{K_0}\)。因为 \(K_0>6s\) 且 \(e<3\)，\(b_{K_0}<1\)。在所有 \(k\ge K_0\)，比值 \(b_{k+1}/b_k=s/(k+1)\le1/2\)。于是 \(K_N\) 存在且满足
$$
K_0\le K_N<L,\qquad
u_N\le b_{K_N}\le1,\qquad
b_{K_N+1}<u_N,\qquad K_N+2\ge2s.
$$
等号 \(b_{K_N}=u_N\) 属于保留端。下一个阶数严格在阈值以下。这两个方向分别给最小保留质量的下界与整个无限尾的上界。

## 对数尺度

\(h\ge\frac12\log_2 n\)，从而 \(L\le8n/\log_2 n+2\le10n/\log_2 n\)，其中 \(n/\log_2 n\ge1\)。又因 \(n\le2\log_2N\)，\(n\ge\log_2N>\log N\)，得
$$
L\le20\,\frac{\log N}{\log\log N}\quad(N\ge N_0).
$$
\(\log\log N>0\) 在本页的 \(N_0\) 处已得到保证。正文在较小整数上直接使用投影范数界。
