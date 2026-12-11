# 固定根式端点的有理素数支撑限制

设 $K=\mathbb Q(\sqrt2,\sqrt3)$。对任意非零代数整数 $u=m+a\sqrt2+b\sqrt3+d\sqrt6\in\mathcal O_K$，记
$$
\pi(u)=m+a\sqrt2+b\sqrt3,\qquad
M(u)=\max_{\sigma:K\hookrightarrow\mathbb R}|\sigma(u)|.
$$
固定有限个有理素数构成的集合 $S$。本稿先考虑范数的全部素因子都在 $S$ 中，且 $\pi(u)\in\mathbb Z+\mathbb Z\sqrt2+\mathbb Z\sqrt3$ 的代数整数。字母 $M(u)$ 表示共轭的最大模，原 CKD 标签尺度仍记 $M_N$。

**命题。** 取正整数 $g\mid\gcd(m,a,b)$，令 $e=\pi(u)/g$、$H=\max(|a|,|b|)/g\ge1$。在一列满足 $H\to\infty$、$H^2|e|=O(1)$ 的这样的构造中，
$$
\frac{\log H}{\log M(u)}\longrightarrow0,\qquad
\frac{\log g}{\log M(u)}\longrightarrow1.
\tag{1}
$$
因此直接投影 $g=1$ 及 $g\le C M(u)^{1-\delta}$（固定 $\delta>0$）都不能产生这种序列。这里 $e$ 就是原三生成元模中的待估小线性式。投影后若另行更改整数常数项，需要对更改后的来源重新核验素数支撑。

## 共轭和与退化坐标

记 $\sigma_2$、$\sigma_3$ 为改变对应根式符号的自同构。由基 $1,\sqrt2,\sqrt3,\sqrt6$ 上的符号变化得到
$$
4\pi(u)=3u+\sigma_2u+\sigma_3u-\sigma_2\sigma_3u.
\tag{2}
$$
在基坐标 $(m,a,b,d)$ 上，四项的整数对角系数分别为 $(3,3,3,3)$、$(1,-1,1,-1)$、$(1,1,-1,-1)$、$(-1,1,1,-1)$。包含第一项的真子和在每个坐标保留非零系数，因为另外至多两项的每个系数模为 1。后三项的全和为 $(1,1,1,-3)$，每一单项也无零坐标。后三项的两两求和分别为
$$
(2,0,0,-2),\quad (0,0,2,-2),\quad (0,2,0,-2).
$$
四个基元素在有理数域线性独立，所以真子和为零时，只有这三种两项和可留非零坐标，且都要求 $d=0$，并再要求 $m,b,a$ 中相应的一个为零。完整和的对角系数为 $(4,4,4,0)$。$H\ge1$ 保证完整和非零。

## 无穷高度上的下界

四项均为代数整数。因为 $\mathrm N_{K/\mathbb Q}(u)$ 的素因子在 $S$ 中，它们是 $K$ 中以 $S\cup\{3\}$ 上方的素理想为共同支撑的整数 S-单位。设无非空子和消失。对任意 $0<\eta<1$，整数 S-单位和的下界给 $|4\pi(u)|\ge c_{S,\eta}XY^{-\eta}$，其中 $X$ 是给定实嵌入中的四项最大模，$Y$ 是遍历这四项及所有嵌入的最大模。此处 $X\ge M(u)$，$Y=3M(u)$，因为四个共轭各出现一次，其中一项乘以 3。因此
$$
|\pi(u)|\ge c'_{S,\eta}M(u)^{1-\eta}.
\tag{3}
$$
采用的是非空子和均非零的定理表述。 [Evertse，定理 2](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5) · [Ouaknine–Worrell，定理 4.1](https://arxiv.org/pdf/1309.1914#page=7)

若有真子和消失，则约分后的 $e$ 有某个整数系数 $m/g,a/g,b/g$ 为零。若缺少一个根式，乘其二次共轭得非零整数。对 $|e|<1$，另一因子的绝对值至多为 $1+2\sqrt3 H$。若缺少常数项，则把一个根式改号后，两因子乘积为非零整数 $2(a/g)^2-3(b/g)^2$，另一因子的模至多为 $(\sqrt2+\sqrt3)H$。对 $|e|\ge1$ 下界直接成立。因而这三个分支都有 $|e|\ge c/H$，在 $H\to\infty$、$H^2|e|$ 有界的序列中最终不出现。

设 $H^2|e|\le C$。由 (3)，最终对每个固定 $\eta>0$ 有
$$
g\ge c''_{S,\eta,C}H^2M(u)^{1-\eta}.
$$
从四个共轭反解 $a,b$ 可得 $gH=\max(|a|,|b|)\le M(u)$。例如 $4a\sqrt2=u-\sigma_2u+\sigma_3u-\sigma_2\sigma_3u$。因此 $M(u)\to\infty$、$H^3\le C_{S,\eta,C}M(u)^\eta$ 及 $g\le M(u)$。取对数后令 $\eta\downarrow0$，得到 (1)。

## 与原固定系统的关系

给定任何趋于无穷的候选高度序列，取 $e=m+a\sqrt2+b\sqrt3$ 为原小线性式，$m$ 用原最近整数选择，整数平移及第二坐标换号沿用[已审端点归约](../../../../continuation_20261209/Aarithmetic_run06/endpoint_pell_reduction_v01.md)。若 $H^2|e|$ 有界，则 $|\mathrm N_{K/\mathbb Q}(e)|$ 的最大素因子必须趋于无穷，约定绝对范数为 1 时最大素因子为 1。否则存在无穷子列落在共同的有限素数支撑上，可取 $u=e$、$g=1$，与命题矛盾。这个必要条件包括任何见证 $\lambda_d=0$ 的序列。

[脚本](checks/check_projection_subsums.py) 与[终态日志](checks/terminal_log.txt) 记录四项和的 15 个非空子集及三个退化真子和。无穷结论使用式 (3) 和逐个退化子空间上的二次范数界。原端点的符号仍待判定，(1) 留下公共整除因子接近 $M(u)$ 的原始化构造，以及素数支撑随高度变化的构造。
