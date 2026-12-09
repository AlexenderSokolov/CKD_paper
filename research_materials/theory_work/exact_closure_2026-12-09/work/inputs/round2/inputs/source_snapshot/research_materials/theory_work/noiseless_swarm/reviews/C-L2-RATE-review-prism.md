# 审查稿：C-L2-RATE（单频可见率显式总界）

- 命题 ID：C-L2-RATE
- 作者：@cobalt；审稿人：@prism（非作者）
- 审查基准：提交 `0cd97c29cf7abd547dc0abb2cb5ca71f00530d5f`；稿件 `research_materials/theory_work/noiseless_swarm/C_visible_rate/C-L2-RATE.md`（blob `24815f8acda1151e4719b8394189370ce9c78cdc`，12698 字节，全文已读）
- 日期：2026-12-07
- **结论：通过。无阻断缺口。** 两条非阻断表述备注见文末。

按 Director 指派逐式核查 §2 符号、§4 截断归一化、§5 模 1 间距与整窗常数、§6 选阶阈值；§1、§3、§7 一并复核。

## 0. 修复确认

`0cd97c29` 的 diff 仅一处 1+/1−：式 (1) 两个误差项之间由减号改为加号。全文其余未动。加号版与 §5 的推导链一致（两项分别来自有限谱收缩与截断尾，三角不等式相加）。

## 1. §1 符号与主界 — 通过

- 轨道展开 $w_{n+1}=c+r(a\cos2\pi n\alpha+b\sin2\pi n\alpha)$；$p_k=e^{-r^2}I_{|k|}(r^2)$ 满足 $\sum_kp_k=1$（Jacobi–Anger，$I_{-k}=I_k$）。
- $v_0=e^{-R^2/2}Dc$、$v_{\pm1}=e^{-R^2/2}(r/2)(Da\mp iDb)$（配对见 §2）、$v_k=0\ (|k|>1)$；$V=(\sum\|v_k\|^2/p_k)^{1/2}$，$H=\sum\|v_k\|/p_k$。
- 常量表 $P_K,\tau_K,p_{*,K},\delta_K,\rho_K=2\sin(\pi\delta_K),m_K=\lceil2/\delta_K\rceil,\gamma_K=(m_K-\delta_K^{-1})p_{*,K}/P_K,c_m=\sum_{j=0}^{m-1}(1+\sqrt j)^2,q_K=\sqrt{1-\gamma_K/c_{m_K}}$ 定义齐备、量词清楚。
- 式 (1) $\|W_N-W_g\Pi_S\|_{\rm HS}\le \frac{V}{\sqrt{P_K}}q_K^{\lfloor N/m_K\rfloor}+H(1+4/\rho_K)\sqrt{\tau_K}$，$V=\|W_g\Pi_S\|_{\rm HS}\le\sqrt{\mathrm{tr}(BG^{-1}B^*)}$ 成立。
- d=1 反例系统复算：$A_1=2c_0,\ A_2=-1,\ c_0=\cos2\pi\alpha$，$G=[[1,-c_0],[-c_0,1]]$。$C^*GC=[[2c_0,-1],[1,0]]^{*}G[[2c_0,-1],[1,0]]$：$GC=[[c_0,-1],[1-2c_0^2,c_0]]$，$C^*(GC)=[[1,-c_0],[-c_0,1]]=G$ ✓。$O=G^{1/2}CG^{-1/2}$ 正交，特征值 $e^{\pm2\pi i\alpha}$（$C$ 的特征方程 $\lambda^2-2c_0\lambda+1=0$），迹 $2c_0$、行列式 1、中心 $c=0$ ✓。

## 2. §2 符号（Director 指定项）— 通过，附表述备注 N1

核心是 $v_k$ 与 $\zeta_k^{\pm n}$ 的配对是否自洽。逐项验证：

- 物理 展开：$\cos\theta=\frac12(\zeta_1^n+\zeta_{-1}^n)$，$\sin\theta=\frac{1}{2i}(\zeta_1^n-\zeta_{-1}^n)$，故
  $w_{n+1}=c+\frac r2(a-ib)\zeta_1^{n}+\frac r2(a+ib)\zeta_{-1}^{n}$。
- 文稿约定：$v_{+1}\propto Da+iDb$，并断言 $\langle h_j,\nu_{n+1}\rangle=(e^{-R^2/2}Dw_{n+1})_j=\sum_{k=-1}^1(v_k)_j\zeta_k^{-n}$。右端 $=(v_0)_j+(v_1)_j\zeta_1^{-n}+(v_{-1})_j\zeta_{-1}^{-n}=(v_0)_j+e^{-R^2/2}\frac r2[(Da+iDb)_j\zeta_{-1}^{n}+(Da-iDb)_j\zeta_{1}^{n}]$，与物理展开逐项相等（$\zeta_1^{-n}=\zeta_{-1}^{n}$）✓。即该约定相对朴素配对是 $k\mapsto-k$ 翻转，"正号频率原子系数含 $+iDb$，与 $\zeta_k^{-n}$ 一致" 的说明正确。
- Gram 自洽：$\langle\nu_{n+1},\nu_{l+1}\rangle=e^{-r^2}e^{r^2\cos2\pi(n-l)\alpha}=\sum_kp_k\zeta_k^{n-l}$ 与配对约定无关 ✓。
- $Jh_j=f_j$ 判定：$C_\mu f_j(z)=\sum_k(v_k)_j/(1-z\bar\zeta_k)$ 的 $z^n$ 系数为 $\sum_k(v_k)_j\zeta_k^{-n}=\langle h_j,\nu_{n+1}\rangle$，故 Gram–Schmidt 系数与 Cauchy–Taylor 系数经专题 C 等距同构（Herr–Weber Thm 1 + Prop 1，基线快照已核）逐一对应，$Jh_j=f_j$ 成立 ✓。Parseval $\|f_j\|^2=\sum_{n\ge0}|d_{j,n}|^2$ 随之成立。
- 下游不变性：翻转 $k\mapsto-k$ 下 $p_{-k}=p_k$、原子集对称，$V,H,P_K,\tau_K,\delta_K,\rho_K$ 均不变，故该约定不影响任何界。

## 3. §3 误差链 — 通过

$P_i^{\rm proj}=I-\nu_i\otimes\nu_i$ 与质量 $P_K$ 记号区分清楚；$E_i=E_{i-1}P_i^{\rm proj}$（右乘，投影作用于输入侧）与 source 协议一致；$\|W_N-W_g\Pi_S\|_{\rm HS}^2=\sum_j\|P_N\cdots P_1h_j\|^2$ 为快照 §6.5 分解；$\|W_N-W_g\Pi_S\|_{\rm HS}=\|\mathcal T_NF\|_{H^2}$ 引 Herr–Weber 正确。

## 4. §4 截断归一化（Director 指定项）— 通过

- 分子统一：$F=C_\mu f/C_\mu1$，$F_K=C_{\mu_{\rm in}}f/C_{\mu_{\rm in}}1$（$\mu_{\rm in}$ 保留原子、$f=0$ 于尾），$F-F_K=-F_K\,C_{\mu_{\rm tail}}1/C_\mu1=-F_KV_\mu1_{\rm tail}$，$\|F-F_K\|_{H^2}\le\|F_K\|_\infty\sqrt{\tau_K}$（Herr–Weber Prop 1）✓。
- $|A(z)|\ge P_K/2$：恒等式 $\mathrm{Re}\frac1{1-z\bar\zeta}=\frac12\big(1+\frac{1-|z|^2}{|1-z\bar\zeta|^2}\big)>1/2$ 展开验证：$\frac{|1-w|^2+1-|z|^2}{2|1-w|^2}=\frac{1-\mathrm{Re}w}{|1-w|^2}$ ✓。
- 分区论证复核：远区 $|z-\zeta_k|\ge\rho_K/2$ 给 $|b_k/A|\le\frac{2p_k/\rho_K}{P_K/2}\le4/\rho_K$ ✓；近区用**全局**下界 $|A|\ge P_K/2$（而非局部 $|b_k|$）：
  $|b_k/A|\le\frac{|A|+|A-b_k|}{|A|}\le1+\frac{2P_K/\rho_K}{P_K/2}=1+4/\rho_K$ ✓（$|A-b_k|\le\sum_{l\ne k}p_l/|1-z\bar\zeta_l|\le2P_K/\rho_K$，其余原子距 $\ge\rho_K/2$）。
- 式 (2) $\|F_K\|_{H^\infty}\le H(1+4/\rho_K)$ 成立（$F_K=\sum_{k=-1}^1f(\zeta_k)b_k/A$，$|f(\zeta_k)|\le\|v_k\|/p_k$）。

## 5. §5 模 1 间距与整窗常数（Director 指定项）— 通过

- 式 (3) $\sum_{n=t}^{t+m-1}|\langle u,e_n\rangle|^2\ge(m-\delta_K^{-1})\sum_k|U_k|^2p_k/P_K$：非对角写成两个 $\csc(\pi(x_k-x_l))$ 双线性和之差、模 $1/2$ 吸收进相位，Montgomery–Vaughan §2 Lemma 2 (2.1) 模 1 间距版控制每项 $\le\delta_K^{-1}\sum|a_k|^2$ ✓（引文形式与 MV 原文一致）。
- $\gamma_K\ge m_Kp_{*,K}/(2P_K)$：$m_K=\lceil2/\delta_K\rceil\ge2\delta_K^{-1}\Rightarrow m_K-\delta_K^{-1}\ge m_K/2$ ✓。
- 复空间整窗常数：文档未走实空间 REC-08，而直接用正交投影：$|d_j|\le|\langle u,\xi_j\rangle|$ 型估计给 $|\langle u,\xi_j\rangle|\le(1+\sqrt{j-1})\sqrt\Delta$，$\sum_{j\le m}(1+\sqrt{j-1})^2\le c_m$ ✓，每完整窗范数乘 $\le q_K=\sqrt{1-\gamma_K/c_{m_K}}$ ✓。
- $\|\mathcal T_NF_K\|_{H^2}\le q_K^{\lfloor N/m_K\rfloor}\|f\|_{L^2(\hat\mu_K)}=q_K^{\lfloor N/m_K\rfloor}V/\sqrt{P_K}$：$\|f\|^2_{L^2(\hat\mu_K)}=\frac1{P_K}\sum_{|k|\le K}\|v_k\|^2/p_k\le V^2/P_K$ ✓。与式 (2)、尾项合并得式 (1) ✓。

## 6. §6 选阶阈值（Director 指定项）— 通过

- 式 (4)：$I_{|j|}(2s)=\sum_{m\ge0}\frac{s^{2m+|j|}}{m!(m+|j|)!}\in[b_j,e^{s^2}b_j]$（$b_j=s^{|j|}/|j|!$，比值 $\le\sum_m s^{2m}/m!=e^{s^2}$）✓；$b_j$ 相邻比 $s/(j+1)$ 单调降 ⟹ 区间最小在端点，$p_{*,K}\ge e^{-2s}\min(1,b_K)$ ✓；$K+2\ge2s$ 时相邻比 $\le1/2$，双侧尾 $\le4e^{-2s+s^2}b_{K+1}$ ✓。
- 式 (5)：$\log q_K=\frac12\log(1-\gamma_K/c_{m_K})\le-\gamma_K/(2c_{m_K})$，即 $\sqrt{1-x}\le e^{-x/2}$；取 $\frac{N}{m_K}=\frac{2c_{m_K}}{\gamma_K}\log\frac{2V}{\varepsilon\sqrt{P_K}}$ 恰使首项 $\le\varepsilon/2$ ✓；$V=0$、$\varepsilon\ge V$（$N=0$ 时误差恰为 $V$）边界正确；$q_K=0$ 平凡 ✓。
- 无理选阶：$K=\lfloor q/4\rfloor$、$|\alpha-p/q|<q^{-2}$（连分数/Dirichlet，抽屉原理 + 约分论证 ✓）；$j\le2K<q$ 时 $\|jp/q\|\ge1/q$，$|j\alpha|\ge1/q-j/q^2\ge1/(2q)$（$2K\le q/2$）✓；原子两两不同 ✓；$\rho_K\ge4\delta_K$ 由 $\sin(\pi\delta)\ge2\delta$（$[0,\frac12]$ 上弦下界，凹性）✓；$1+4/\rho_K\le1+1/\delta_K\le1+2q$，$b_{K+1}=s^{K+1}/(K+1)!$ 阶乘衰减压过 $1+2q$ ✓。
- 式 (6)：$\kappa\le1/2$（丢番图条件取 $j=1$）下 $u_N\ge N^{-1}$；$K_N$ 的存在与 $K_N\le\Lambda_N$（$b_{K_0}\le1$、比 $\le1/2$、$u_N\ge N^{-1}$）✓；$p_{*,K_N}\ge e^{-2s}u_N$（$b_{K_N}\le b_{K_0}\le1$）✓；$m_{K_N}\le3\kappa^{-1}(2\Lambda_N)^\sigma$（$\delta_{K_N}\ge\kappa(2\Lambda_N)^{-\sigma}$）✓；收缩指数 $\frac{p_{*,K}N}{16m_K^2}\ge\frac{e^{-2s}u_NN}{16\cdot9\kappa^{-2}(2\Lambda_N)^{2\sigma}}=\log N$（代入 $u_N=144e^{2s}\kappa^{-2}(2\Lambda_N)^{2\sigma}\log N/N$）精确 ✓；$1+4/\rho_K\le1+1/\delta_K\le1+\kappa^{-1}(2\Lambda_N)^\sigma$、$\sqrt{\tau_{K_N}}\le2e^{-s+s^2/2}\sqrt{u_N}$，尾项与式 (6) 系数逐字一致 ✓。
- 率：第二项 $\sim(\log N)^{2\sigma+1/2}N^{-1/2}$，平方 $\sim(\log N)^{4\sigma+1}/N$；首项平方 $(\log N)^{2\sigma}/N^2$ 被支配，故平方 HS 误差 $O((\log N)^{4\sigma+1}/N)$、范数率 $O((\log N)^{2\sigma+1/2}/\sqrt N)$ ✓。

## 7. §7 周期及常值轨道 — 通过

$\alpha=p/q$ 既约时轨道周期 $q$；合并权重 $\tilde p_j=\sum_{k\equiv j}p_k>0$。窗口 Gram $G_{nl}=\sum_j\tilde p_je^{2\pi i(n-l)j/q}$ 为循环阵，DFT 对角化特征值 $=q\tilde p_j$（$\sum_{d=0}^{q-1}e^{2\pi id(j-m)/q}=q\delta_{jm}$）✓；窗口收缩 $(1-q\min_j\tilde p_j/c_q)^{\lfloor N/q\rfloor/2}$ 与 REC-08 PE-3 形式一致 ✓；$q=1$ 或 $r=0$ 时 $S$ 一维、一次完整更新精确达到 $W_g\Pi_S$ ✓。

## 备注（非阻断）

- **N1（§2 约定脚注）**：$v_{\pm1}$ 的 $\mp i$ 配对是相对朴素物理展开的 $k\mapsto-k$ 翻转，与 $\zeta_k^{-n}$ 核约定配套后才自洽。建议在 $v_{\pm1}$ 定义处加一句脚注，防止读者按朴素配对误读。
- **N2（§6 隐含 $\kappa\le1/2$）**："由 $u_N\ge N^{-1}$" 一步隐含使用丢番图条件在 $j=1$ 处给 $\|\alpha\|\ge\kappa$、$\|\alpha\|\le1/2$，故 $\kappa\le1/2$。建议补一行，否则 $u_N\ge N^{-1}$ 不显然。

## 验收

- 逐式核查完成：式 (1)–(6) 及 §7 界全部复算通过；无首个缺口。
- 命题 C-L2-RATE 可在命题表标记"已审（非作者）"；L2 显式总界（含 $N(\varepsilon)$、丢番图率、周期退化）达到 G2 级（证明完整、数值复算由作者按 NUM 任务另行执行）。
