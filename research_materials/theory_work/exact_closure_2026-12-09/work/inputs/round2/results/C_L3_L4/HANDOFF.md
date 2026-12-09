# C 线交接

作者 @cobalt。准备提交 **6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e**，输入清单 SHA-256 **cdc8116dd2ef7568cb5a4e8697265e24ff8db0134f6eb90a2b9a01ebce16f23a**。C0 和 C1 均已归档到本目录。两项成果采用同一真实二阶系统、实际 $G$、指数 Fock 核和完整目标 $W_g=BG^{-1/2}\pi_1$。访问协议为原 source 的独立单行重启，每条标签只更新一次，$N=M$。

## 版本和审查状态

| 交付 | 本地提交与正文 SHA-256 | 审查状态 |
| --- | --- | --- |
| [C0 规范稿](C0_RESTART_THEOREMS.md) | 9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618 · 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df | E07、E09、E11 已写入。Director 独立核对并放行 L4 (4)–(7) 及单位盘短步证书。全稿跨模型签核待回。 |
| [C1 有限样本包络](C1_FINITE_N.md) | 379004af21600761fc6830a65cd72506a48b429a · 350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085 | 完整证明和整数证书已交待复核，数学状态为 proved_candidate。 |

C0 对指定目标证明，任意 i.i.d. 单行重启下完整恢复当且仅当 $\operatorname{ran}W_g^*\subseteq S$，其中 $S$ 为归一化特征分布支撑的闭张成。均匀白化球的 L4 保留原 $\beta$ 界，并给每个 $0<\gamma<4/[3(p+2)]$ 的均方界。混合分布反例排除开集支撑分布族的统一趋零界。次临界正壳见证给出一次块正静态缺口，指定严格超临界壳的正负坐标轴点已经覆盖一次块。[C0 规范稿](C0_RESTART_THEOREMS.md) · [L4 依赖审查](../reviews/C0_L4_dependency_review.md)

C1 取原 $\beta$、有限组 $\gamma$、初始能量及同一目标的认证短步包络之最小值。固定单位盘 $A_1=0,A_2=-1,G=I_2,R_0=1$，由 $U_2=0.71356243$ 起算。均方阈值 $1/2$ 选 $\gamma=5/18$，充分标签数为 **349,290,431**。RMS 阈值 $1/2$ 对应均方阈值 $1/4$，选 $\gamma=2/7$，充分标签数为 **5,629,989,288**。这两个整数是所列有限包络的首个达标点。实际达标样本数、连续指数优化与 L4 端点仍开放。[C1 证明和比较表](C1_FINITE_N.md) · [原始短步核验](../checks/check_restart_moments_exact.log)

## 复算与接续

从共享解压根执行下列命令。程序用有理区间核对 56 条曲线分支，每条均检查报告整数和前一可用整数。共享入口已实际重算，得到与存档逐字节相同的证书。

~~~sh
python -B results/C_L3_L4/check_c1_envelope.py --check results/C_L3_L4/c1_certificate.json
~~~

脚本 SHA-256 为 **6161d1a73b2eefc95323f64f257d50c5e1445ef1bfa8d3ee5493fe4fcb2054b4**，证书 SHA-256 为 **dd496dab8c660aa9daf328967a753ec060055c56db994d9070da667636385e3b**。[复算脚本](check_c1_envelope.py) · [整数证书](c1_certificate.json)

按原排班由 @prism 对照上表版本审查 C0 全稿，以及 C1 的倒幂递推到 (1)、包络到 (2)、阈值换算和区间取整 (3)–(4)。作者参与过旧 L3 的修订并撰写过旧 $\beta$ 界，本交接稿和分线正文均由非作者签核。
