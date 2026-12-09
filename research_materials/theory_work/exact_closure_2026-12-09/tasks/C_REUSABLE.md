# C 线交接｜已验收的独立重启、均方速率与球壳结果

**C 线冻结登记 21 项全部已验收。** 其中 17 项为 `PROVED`，3 项为 `CLASSIFIED`，1 项为 `INTEGRATED`。最后一项是 C4.0 的历史结果整合。整个项目的阶段状态为 51/62，11 个开放项在 C 线之外。遇到旧手稿中的“待审”或“下包络开放”，按下列最终证据读取。状态入口是 `work/outputs/CLOSURE_LEDGER.json` 和 `work/outputs/FINAL_REPORT.md`。时间顺序查 `work/outputs/RESUME.md`，主要定理查 `work/outputs/canonical/04_L3_FULL_RECOVERY.md` 和 `work/outputs/canonical/05_L4_RATES_AND_COMPLEXITY.md`。

## 同一个物理问题与误差单位

每次独立重启抽取一对相邻状态 $z$，白化为 $w=G^{1/2}z$，真实二阶系统以 $B=[A_1\ A_2]$ 给出一个标签 $Bz$。固定实际 $G\succ0$，$p=2d$。用原零初值、单位增益、无噪声的 source 更新一次。$N$ 同时计重启、标签和更新。归一化特征 $\nu(w)=e^{-\|w\|^2/2}\bigoplus_{r\ge0}w^{\otimes r}/\sqrt{r!}$，物理读出 $W_g=BG^{-1/2}\pi_1$。取 $P_w=I-\nu(w)\otimes\nu(w)$，真实二阶矩与误差为

$$
Q_N=\mathbb E[(W_g-W_N)^*(W_g-W_N)],\qquad Q_{N+1}=\mathbb E[P_w Q_N P_w],\qquad a_N=\operatorname{tr}Q_N.
$$

$a_0=\operatorname{tr}(BG^{-1}B^\top)$。$a_N$ 是完整目标的期望平方 HS 误差，绝对 RMS 是 $\sqrt{a_N}$。均方容差直接取 $t$，RMS 容差 $\varepsilon$ 取 $t=\varepsilon^2$。投影收缩使 $a_N$ 非增；$t\ge a_0$ 时首达为 0，$B=0$ 时恒零。均值算子 $(I-\mathsf C)^N$ 只给 Jensen 下界，其中 $\mathsf C=\mathbb E[\nu\otimes\nu]$。C0 对固定分布已给共同概率一事件上的 $W_N\to W_g\Pi_S$ 及均方收敛，$S$ 是特征支撑的闭张成。完整恢复的充要条件为 $\operatorname{ran}W_g^*\subseteq S$。C0 基线绑定见 `work/outputs/BASELINE.md`。

## C1.X.1–.4 与 C2.4｜单位盘的四个数字口径

固定标量 $A_1=0,A_2=-1,G=I_2$，白化对独立均匀抽自单位盘，标签 $-x_{t-1}$，$a_0=1$。旧菜单含 56 条认证分支。旧连续优化保持公式和 $U_0=1,U_1=0.86787945,U_2=0.71356243$，在整个 $0<\gamma<1/3$ 上含全部分支。两档最小实数长度均在内点取得，证书对前一整数排除了全域。C2 新包络把原包络与实际第 4、8 步的认证上端逐点取小。

| 阈值 | 旧菜单首充分整数 | 旧连续首充分整数 | C2 新包络首充分整数 | 实际首达 $\min\{N:a_N\le t\}$ |
| --- | ---: | ---: | ---: | ---: |
| $a_N\le1/2$ | 349,290,431 | 349,270,773 | 4 | **4** |
| $a_N\le1/4$，即 RMS $\le1/2$ | 5,629,989,288 | 5,611,171,495 | 8 | **8** |

| 阈值 | 实际前一步区间 | 实际首达步区间 |
| --- | --- | --- |
| $1/2$ | $a_3\in[0.585737166048,0.585737166049]$ | $a_4\in[0.483846180484,0.483846180485]$ |
| $1/4$ | $a_7\in[0.287849897054,0.287849897055]$ | $a_8\in[0.247272149034,0.247272149036]$ |

实际首达由有限迹的有理外向区间、无限尾的双向传播界和单调性共同给出。另一版本只将 $U_2$ 收紧到 $0.713562426230$，其两档连续首充分整数分别是 349,270,770 与 5,611,171,493。两档真实短步锚点带来的改善也不能外推到其它容差。

**直接入口**　`work/outputs/theory/C1_efficiency_gap.md` 给四层及松弛来源，`work/outputs/theory/C1_continuous_envelope.md` 给全域优化，`work/outputs/theory/C1_actual_error.md` 和 `work/outputs/theory/C1_true_error_bounds.md` 给无限维误差控制，`work/outputs/theory/C2_constants_finite_N.md` 给新锚点。历史角频证书的注册表哈希字段漏了两个字符，独立保存的 `work/outputs/checks/C1_register_binding_correction.json` 绑定原证书和正确注册表；保留原证书字节。

## C2.1、.2、.3-old、.3-finite、.3-limit、.6｜固定均匀球的端点与真实紧性

对每个固定偶数 $p\ge2$、$R_0>0$ 和均匀白化闭球，令 $a=2/(p+2)$。所有有限 $k\ge2$ 的归一化中心差分达到 $O_k(t^{2k})$ 余项，节点留在球内，一次目标的低谱质量有全谱段上界 $J_k\lambda^{b_k}$，$b_k=2ka/(2k+1)$。真实均方全 $N$ 纯幂上界覆盖旧端点 $2a/3$、每个 $b_k$（用下一阶）、极限 $a$，以及更高的 $(1+a)/2$。各参数和证明依赖见 `work/outputs/theory/C2_differences.md`、`work/outputs/theory/C2_spectral_tail.md`、`work/outputs/theory/C2_endpoints.md`。固定系统可取任一 $0<\gamma<1$，严格端点 1 的结论来自下述真实过程。

球的旋转对称性与二阶转移线性给 $a_N=a_0 h_{p,R_0}(N)$。设 $a_0>0$，$M_N=\log N/\log\log N$，$(\lambda_j,v_j)$ 为物理单位一次方向 $g$ 所在的一次角分量的无限径向协方差特征对，$q_j=|\langle g,v_j\rangle|^2$。对全体足够大整数，

$$
\frac{a_N}{a_0}=\left(1+O_{p,R_0}(1/\log M_N)\right)\sum_j q_j e^{-2N\lambda_j},\qquad
c_{p,R_0}\frac{M_N^{p-1}\log M_N}{N}\le\frac{a_N}{a_0}\le C_{p,R_0}\frac{M_N^{p+1}}{N}.
$$

取 $j$ 满足 $\lambda_j\ge1/N>\lambda_{j+1}$，谱和与 $j^{p+1}(\lambda_je^{-2N\lambda_j}+\lambda_{j+1})$ 同阶，给出两包络之间各步的尺度。上包络沿 $N=\lceil1/\lambda_j\rceil$ 达到，下包络沿 $N=\lceil2\log j/\lambda_j\rceil$ 达到。真实均方纯幂指数上确界为 1，$O(1/N)$ 不成立。比较常数及起效整数依赖固定的 $p,R_0$。

**决定性文件**　`work/outputs/checks/C2_pointwise_radial_lower_envelope.md` 是完整数学证明。应与 `work/outputs/theory/C2_pointwise_radial_envelope.md`、`work/outputs/reviews/tenth_equation_audit_C2_6_true_envelopes.md`、`work/outputs/reviews/tenth_adversarial_audit_C2_6_true_envelopes.md` 合读。注册主入口 `work/outputs/theory/C2_sharpness.md` 保留较早字节，只做到指数；Jensen 下包络子稿只匹配一阶均值的谷点。证明真实均方的谷点还使用了非交换二阶注入控制。累计首项另见 `work/outputs/theory/C2_cumulative_leading_term.md`。C2.R-SPECTRAL 是可替代方法，注册表中没有待补的 C2.5。

## C3.1–.4｜有统一质量和轴界的椭球污染族

给定 $p$、$\eta_0>0$、$0<s_-\le s_+<\infty$ 和目标能量上界 $A_0$。令 $\Omega=L\mathbb B_p$，奇异值均在 $[s_-,s_+]$；$\mu=\eta U_\Omega+(1-\eta)\nu_\Omega$，$\eta\in[\eta_0,1]$，污染概率可任意集中在闭椭球内，允许有原子；$a_0\le A_0$。全支撑每一点（含边界）有小球质量 $\mu(B(w,h))\ge\eta_0(h/(2s_+))^p$，$0<h\le s_+$。对每个固定 $0<\gamma<1$，样本与目标的负矩及真实递推给全族、全整数

$$
a_N\le A_0H_\gamma(1+N/\gamma)^{-\gamma},\quad H_\gamma=J_\gamma+(K_\gamma-2)_+ .
$$

给定 $0<t<A_0$，$\lceil\gamma[(A_0H_\gamma/t)^{1/\gamma}-1]\rceil$ 次即充分。每个固定分布还有共同概率一事件上的完整恢复。删除统一主分量质量、允许正轴趋零，或去掉目标能量上界，分别有原模型中的退化见证。质量退化反例为固定 $N$ 后令 $\eta\downarrow0$，$a_N\ge (1-\eta)^Na_0$。有限证书中的两个例子是原点污染单位盘和轴长 $1,1/2$ 的均匀椭圆，证书中的大整数只认证其共用保守包络。见 `work/outputs/theory/C3_distribution_family.md`、`work/outputs/theory/C3_spectral_conditions.md`、`work/outputs/theory/C3.md`、`work/outputs/theory/C3_boundaries.md`。

## C4.0–.5｜交替偏移完整球壳及动态接桥

固定 $r_j^2=[j+(-1)^j/4]/\rho$，$j\ge1,\rho>0$，$S_\rho$ 是全部完整球壳特征的闭张成。对于同一非零物理一次目标，平方静态缺口 $D^2=\|W_g\Pi_{S_\rho^\perp}\|_{\rm HS}^2$ 的相图如下。

| 条件 | 结果 | 证据 |
| --- | --- | --- |
| $0<\rho<1/(2\pi)$ | $D^2>0$ | 双正弦径向零化见证，有限径向范数 |
| $\rho=1/(2\pi)$ | **$D^2>0$** | 保留全部所需正零点，消去有限个简单负零点，使全尾可和 |
| $\rho>1/(2\pi)$ | $D^2=0$ | 右半平面 Green 恒等式与正零点密度给唯一性 |

零目标在全部三段缺口为零。若每壳权重 $q_j>0$、$\sum q_j=1$，且条件角分布在壳上全支撑，则独立逐行重启满足 $W_N\to W_g\Pi_{S_\rho}$ 几乎必然且均方，$a_N\to D^2$。对一般确定访问顺序或任意壳权重的统一速率，需另有动态假设。本相图回答的是一次物理目标。历史等差正壳、有限壳、Bessel 壳及坐标轴结果的适用条件分别在 `work/outputs/theory/C4_established_shells.md` 和 `work/outputs/theory/C4_established_shells_addendum.md`；新壳族的证明见 `work/outputs/theory/C4_radial_interface.md`、`work/outputs/theory/C4_irregular_regions.md`、`work/outputs/theory/C4_critical.md`、`work/outputs/theory/C4.md`、`work/outputs/theory/C4_dynamic_bridge.md`。

## 新环境可复算的范围与本次实查

**原执行端**对每题分别存有逐式、对抗两种 PASS 回执。**本次移植**在 Python 3.12.16 核对了 21 个冻结问题哈希、结论状态与合同，逐字节核对账本直接指定的 65 个不同文件。42 条逐题签署绑定对应 18 个不同回执文件，审稿角色、两名不同非作者、所需证据哈希、审稿正文哈希均对应。以下四个有限检查已在本次实跑并各自退出 0。新的移植核对没有重审这些数学定理。

| 在交接包根运行 | 此次核到的内容 |
| --- | --- |
| `python -B work/outputs/checks/C1_true_first_hit_real_check.py` | 重新计算 $N=0,\ldots,8$ 的 9 个实坐标有限迹盒，含在保存的角频盒内；核尾界和两档前后步 |
| `python -B work/outputs/checks/C2_finite_N_certificate.py` | 从原真误差证书读短步锚点，复算旧域长度严格大于 8，核实新保证 4、8 |
| `python -B work/outputs/checks/C3_finite_N_certificate.py` | 两个实际分布共用的有理负矩常数及所用保守包络充分整数 |
| `python -B work/outputs/checks/C4_certificates.py` | 两份相图与缺口证书的字节、六组有理全尾例、所绑定四篇主稿哈希 |

包内的 [C_PORTABILITY_CHECKS.json](../audit/C_PORTABILITY_CHECKS.json) 保存四个命令的完整 stdout、stderr、退出码和入口脚本 SHA-256，并给出 21 个题目到最终两种回执与所需文件的机器索引。C2 的旧域共同长度下界为 $1088256/117649>8$。C3 两例共用 $\gamma=1/2,t=1/4$ 的 $H$ 上界为 $3030763958388294844313$，相应保守包络首整数为 $73484241371723886420743169822624455267535752$。C4 的参数例为 $p=2,4,8$ 配有理下界 $r=1/8,7/44$。

这些检查使用标准库，保留 `work/` 全部相对目录和原始字节即可；不要使用 Python 的 `-O`，其中若干检查使用 `assert`。若特定数字将用于修稿，原复算表还给出 `python -B work/outputs/checks/C1_true_first_hit.py --check`、`python -B work/outputs/checks/check_C1_continuous.py --check`、`python -B work/outputs/checks/check_C1_continuous_independent.py`。前两条须保留 `--check`，省略会写证书。后二者认证连续全域而非有限网格；这两份实现均为同一数学作者所写，非作者复核另查账本回执。本次沿用全域证书和签署，没有重跑连续优化或历史队列。若需检查 C2.1，使用 `python -B work/outputs/checks/check_C2_weights_and_remainders.py --check`，程序还会检查冻结任务卡和注册表等输入。

历史实验另行保存了运行命令、当时提交及日志。部分历史脚本用 NumPy 或 mpmath，原机完整仓库、运行环境与后端缓存未归档；旧日志里的 Windows 路径属于出处。按 `work/outputs/closeout/RUN_REPRODUCTION.md` 定位对应提交的脚本与记录，不能通过复跑有限代理替代 C2.6 的全整数证明。做 A/B 后续研究或 I0 整编可直接采用上述已签字节。只对改变的定理条件、证明或证据重新审签。

**合同对照中的文档事项。** 21 个正式登记题均有同题、同版本的归档结论，两档真首达及其物理口径一致。原 C 卡 §10.1 还列了集中式文件名，包括 C 总接口、分线审稿及单份独立复核 JSON；源包采用按题账本、分批审稿与多个检查器，缺少若干同名集中入口。卡片允许合并，但最终整编仍应显式映射其稳定锚点，可用 `work/outputs/integration/I0_COVERAGE.md` 或本页定位。C2.6 的径向谱材料也分在径向主稿与最终补充证明。历史稿页首状态、旧证书注册字段及集中入口的差异应随交接说明保留；本次没有改动受审原件，也没有把这些归档核对作为论文采用或 I0 终验。
