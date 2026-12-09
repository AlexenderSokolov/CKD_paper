# B-FORCE 非作者复核（@quartz）

- 命题 ID：B-FORCE（`01_claims.csv` 第 16 行 `B-JOINT` 的前件）
- 被审对象：`B_exact_depth/B-FORCE-matched-row-forcing.md`，提交 `bfc4cf0`（单文件，72 行）
- 审稿者：@quartz。A 线作者，**未参与看板 #14/#18/#29 的公式推导**，满足 #80 要求的「未参与前置推导的成员」
- 交叉参考：@cobalt `reviews/B-FORCE_crosscheck_cobalt.md`（`43a40b5`）、`B_exact_depth/B-JOINT_forcing_candidate_cobalt.md`、数值证书 `checks/B-JOINT_forcing_exact.md` + `checks/check_matched_row_forcing.py`（`f69b120e`）
- 复核性质：逐式纸面核对 + **本复核独立重跑** @cobalt 的数值脚本（§3）

**结论：B-FORCE：不通过（SHA `bfc4cf0`）——首个缺口在 §2 命题 (ii) 的显示展开式与首槽句。**
但**结论本身（强迫恒等式与联合粗界）成立**，按 @cobalt 给出的修正形式即闭合，常数 $K=1+2e^{2x}$、$C=F/(K-1)$ 不变。§1 另有一条显示下界为假、一条对角陈述与同段正文自相矛盾、一处推导系数写成安全方向但依据写错；§4 的 $R^2$ 未定义；调度缺整数保护。全部修点见 §2、§4。

---

## 1. 结论表

| # | 核查点（#77 指定） | 结论 | 关键一步 |
| --- | --- | --- | --- |
| 1 | §1 行分母、对角与行界 | **需改** | 对角只有 $A_{11}=1$，$t\ge2$ 时 $A_{tt}=1/Z_t$；一条显示下界为假 |
| 2 | §2(i) 残差递推 | 通过 | $r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$，$r^{(0)}=y$ |
| 3 | §2(ii) 强迫展开与首槽 | **不通过** | 显示式漏 $q^\ell\lambda y_t$、核权乘两次、两项符号错；首槽实为 $(1-q^{\ell+1})y_1$ |
| 4 | §2(ii) 的 $F$ 与每行控制 | 条件通过 | 结构正确；$e^x$ 系数依赖未证的 $Z_t\ge te^{-x}$，保守写 $e^{2x}$ 即可 |
| 5 | §2(iii) 加权传播与 $K$ | 通过（依据需换） | $|1-A_{tt}|\le1$ 已够，仍得 $K=1+2e^{2x}$ |
| 6 | §4 B–C 桥与联合调度 | 需补 | $R^2$ 未定义（应取守恒能量 $=x$）；$L,T$ 缺 $\max(\cdot)$ 与 $U=0$ |

结论：**恒等式在修正后的形式上精确成立**；**联合粗界与常数不变**。缺的是文本的逐式正确性，不是数学内容。

---

## 2. 逐点复核

### 2.1 §1 行分母与对角（需改）

原稿同段先写 $A_{tt}=1/Z_t$，随后写「对角 $A_{tt}=1\ge e^{-x}$」。二者不能同时成立：**只有 $A_{11}=1$**（$Z_1=e^{h_{11}}=1$）；$t\ge2$ 时 $Z_t>1$，$A_{tt}<1$。

可证的确切行界（$h_{ts}\in[-2x,0]$）：
- 每项 $e^{h_{ts}}\in[e^{-2x},1]$ ⇒ $te^{-2x}\le Z_t\le t$；
- 于是**对包括对角在内的全部 $j\le t$**：$A_{tj}=e^{h_{tj}}/Z_t\le e^{2x}/t$（这是唯一需要的上界，恒真）；$A_{tj}\ge e^{-2x}/t$。
- 修正版 $\widetilde Z_t:=e^{x}Z_t=\sum_{j\le t}k(\theta_j-\theta_t)\ge te^{-x}$ 是 @cobalt 的写法；原稿直接写 $Z_t\ge te^{-x}$，其推论 $A_{ts}\le e^{2x}/t$ 按字面只给出 $e^{x}/t$（仍 $\le e^{2x}/t$，参见 §2.4 的系数问题）。

三条显示式的问题：

1. 「$Z_t\ge te^{-x}\Rightarrow A_{ts}\le e^{2x}/t$」：字面算术给 $e^{x}/t$；因 $x\ge0$ 有 $e^x\le e^{2x}$，结论仍真，属推导与结论口径不一致（建议改写成 $Z_t\ge te^{-2x}$，一步到位）。

   **补注（2026-12-07）**：$h$ 记法下的 $Z_t\ge te^{-x}$ 不只是未证，而是**假**：它等价于 $\sum_{j\le t}e^{x\cos\Delta}\ge t$。反例：黄金轨道、$x=0.01$、$t=5$，$\frac15\sum=0.99997647<1$（60 位十进制）。所以「改写成 $Z_t\ge te^{-2x}$」不是保守化，是唯一正确的写法；$\widetilde Z_t\ge te^{-x}$ 之所以成立，是因为它用的是 $k$ 记法，此时每项 $\ge e^{-x}$ 逐项可验，与动力学无关。
2. 「$Z_t\le te^{2x}\Rightarrow A_{ts}\ge e^{-x}/(t+e^x)$」：**该下界为假。** 反例：$t=10$、$x=1$，八个 $\theta_j=\theta_t$（核 1）、一个 $\theta_s-\theta_t=\pi$（核 $e^{-2}$）。则 $Z_t=1+8+e^{-2}=9.135$，$A_{ts}=e^{-2}/9.135=0.0148$，而声称下界 $e^{-1}/(10+e)=0.0292$。原稿后续没有用到它，删掉或改成 $A_{ts}\ge e^{-2x}/t$ 即可。
3. 「对角 $|1-A_{tt}|\le e^{2x}/t$」（§2(iii) 的依据）：**对 $t>e^{2x}+1$ 为假。** 反例：A3 允许的坏近似 $\alpha$（如 $\alpha=\sqrt2\cdot10^{-6}$、$\sigma=1$、$\kappa$ 足够小）使前 $10^3$ 项的 $\Delta_j$ 都在 $10^{-2}$ 弧度内，核 $\approx0.9998$，$Z_t\approx t$，$1-A_{tt}\approx0.999\gg e^{2}/t=0.0074$。**但这一步根本不需要**：$|1-A_{tt}|\le1$ 已够，且给出同一个 $K$（§2.3）。

### 2.2 §2(i) 残差递推（通过）

$v^{(\ell+1)}=A_{\rm src}(v^{(\ell)}-V^{(\ell)})+V^{(\ell)}$ 与 $y$ 头定义代入 $r=y-v$ 得 $r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$。$A=D_Z^{-1}A_{\rm src}$ 吸收分母，对任意前缀逐行成立；$A_{\rm src}$ 单位下三角、零初值 ⇒ $\le T-1$ 层到固定点。与 @cobalt `43a40b5` 一致。

### 2.3 §2(ii) 强迫展开与首槽（不通过，首个缺口）

**正确的逐行恒等式**（本复核独立重做，与 @cobalt 相同）：

$$
r^{(\ell)}=q^{\ell}y+\rho^{(\ell)}\ \Longrightarrow\
\rho^{(\ell+1)}=(I-A)\rho^{(\ell)}+F^{(\ell)},\qquad
F^{(\ell)}=\mathrm{diag}(A)y+q^{\ell}(\lambda I-A)y .
$$

用行和 $\sum_jA_{tj}=1$ 把 $F^{(\ell)}_t$ 归并（$1-\sum_{j<t}A_{tj}=A_{tt}$）：

$$
F^{(\ell)}_t=A_{tt}\,(1-q^{\ell+1})\,y_t\;-\;q^{\ell}\sum_{j<t}A_{tj}\,(y_j-\lambda y_t).
$$

原稿显示式

$$
A_{tt}(y_t-q^{\ell}y_t)+\sum_{s<t}A_{ts}\bigl(q^{\ell}(y_s-\lambda y_t)-q^{\ell}(y_t-\lambda y_t)\cdot 0\bigr)
$$

与上式**不等**：自项漏了 $A_{tt}q^\ell\lambda y_t$，$y_s$ 项符号相反，$j=t$ 的自项在归并里被丢掉，末尾「$\cdot0$」因子无来源。$t=2$、$\ell=0$ 直接代算：原稿给 $A_{21}(y_1-\lambda y_2)$，正确值是 $A_{22}\lambda y_2-A_{21}(y_1-\lambda y_2)$；两者之差 $A_{22}\lambda y_2-2A_{21}(y_1-\lambda y_2)$ 一般不为零（$\theta_1=\theta_2$、$y_1=y_2$ 时 $A_{21}=A_{22}=\tfrac12$，差为 $(\tfrac32\lambda-1)y_1$）。

**首槽**：$t=1$ 时仅存自项，$A_{11}=1$，故

$$
F^{(\ell)}_1=(1-q^{\ell+1})y_1,\qquad r_1^{(\ell)}=y_1\ \text{对一切 }\ell .
$$

原稿句「$t=1$ 行只有自项，自动计入 diag 项，无需另删」按自己的展开在 $t=1,\ell=0$ 给 **零**，而实际是 $\lambda y_1$（数值实例中 $y_1=1.2$、$\lambda=0.44639$ ⇒ $0.53567$）。@cobalt #80 的更正正确，本复核独立确认（§3 的 `first_residual` 与 omitted-self 判别）。

**「核心」式也须重写**：原稿写 $\sum_{s<t}A_{ts}k(\theta_t-\theta_s)(y_s-\lambda y_t)$，$A_{ts}$ 已含核，等于核权乘两次。应写成归一化前的 $\sum_{j<t}k(\theta_j-\theta_t)(y_j-\lambda y_t)$ 再除以 $Z_t$，即 @cobalt 的 $-q^\ell\sum_{j\le t}A_{tj}(y_j-\lambda y_t)$（含自项、核权一次）。$a_l$ 的定义 $a_l=I_{|l-1|}(x)-\lambda I_{|l|}(x)$、$a_0=0$ 正确：$k(\Delta)(e^{i\Delta}-\lambda)$ 的 Fourier 系数即此，$\lambda=I_1(x)/I_0(x)$ 使 $a_0=I_1-\lambda I_0=0$。

### 2.4 $F$ 与每行控制（条件通过）

结构正确：自项 $\le e^{2x}\|U\|/t$，指数和项 $\le \frac{\|U\|}{Z_t}\cdot\frac{1}{2\kappa}\sum_{l\ne0}|a_l||l|^\sigma\le\frac{\|U\|e^x}{2\kappa t}\sum_l|a_l||l|^\sigma$。

**条件**：最后一步用 $1/Z_t\le e^{x}/t$，即 $Z_t\ge te^{-x}$。原稿只写「行分母 $Z_t\ge te^{-x}$」，未给证明；在本节 $h=x(\cos-1)$ 记法下恒真可证的只有 $Z_t\ge te^{-2x}$（每项 $\ge e^{-2x}$）。二者差一个 $e^x$：若只保留后者，$F$ 首项系数应写 $e^{2x}$ 而非 $e^x$（**结论不变，常数略大**）。建议二选一：补证 $Z_t\ge te^{-x}$，或保守写 $e^{2x}$。

**更正（2026-12-07，独立复核脚本顺带发现）**：上条里「补证 $Z_t\ge te^{-x}$（需 A3 的定量等分布，且可能带一个 $t\ge t_0$ 阈值）」这个选项不成立，应删去。按字面读成 $h$ 记法的 $Z_t\ge te^{-x}$ 是**假命题**，且 A3 救不了它（A3 是渐近条件，短窗口不受约束）。反例：黄金轨道、$x=0.01$、$t=5$，$\frac15\sum_{j\le5}e^{x\cos(\theta_j-\theta_5)}=0.99997647<1$。正确做法是写 $e^{2x}$，而且这**不需要任何证明或 A3**：换回候选记法 $k=e^{x\cos\theta}$，每项 $k\ge e^{-x}$，故 $\sum_{j\le t}k\ge te^{-x}$，于是 $1/Z_t=e^{-x}/\sum k\le e^{2x}/t$，逐项成立、与轨道无关。§2.1 第 38 行的 $\widetilde Z_t=e^xZ_t=\sum k\ge te^{-x}$ 正是这一事实，方向没有写反（$\widetilde Z$ 是**更大**的候选量），只是 §2.4 末句的措辞与之不一致。

@cobalt 的 $J=\frac1{2c}\sum_{m\ne0}|a_m||m|^\sigma$ 与这里的量一致（$c$ 是 A3 的 $\kappa$；记号混用，建议统一，勿与核温 $\beta$、$\lambda$ 混淆）。级数由 $I_n(x)\sim(x/2)^n/n!$ 的阶乘尾控制，收敛。

### 2.5 §2(iii) 加权传播与 $K$（通过，依据换掉）

$\|r\|_*=\max_{t\le T}\sqrt t|r_t|$ 下：

$$
\|(I-A)r\|_*\le\|r\|_*\max_t\sqrt t\sum_s\frac{|(I-A)_{ts}|}{\sqrt s}
\le\|r\|_*\bigl(1+2e^{2x}\bigr).
$$

对角 $|1-A_{tt}|\le1$ 贡献 $1$；非对角 $\sum_{s<t}(e^{2x}/t)/\sqrt s\le(e^{2x}/t)\,2\sqrt t=2e^{2x}$（用 $\sum_{s<t}s^{-1/2}\le2\sqrt t$）。故 $K=1+2e^{2x}$ **与是否使用 $\S2.1$ 第三条无关**。递推给出的最终界 $|r^{(L)}_T|\le q^L\|U\|+F(K^L-1)/((K-1)\sqrt T)$ 成立：$1/\sqrt T$ 来自目标槽的去权，不来自强迫项；原稿中间式里悬空的 $t$ 应写成 $\max_{t\le T}$。

### 2.6 §4 B–C 桥与联合调度（需补）

- $R^2$ **在全文未定义**（文中只有 $x$）。应写明 $R^2=Z_t^\top GZ_t$ 的守恒能量；纯旋转单频时 $R^2=x$。否则 $e^{\pm R^2/2}$ 与 $T=N(e^{-R^2/2}\varepsilon)+1$ 无法与 C 线的 $\kappa_t$ 对接。@cobalt 用的 $e^{x/2}$ 与其 $x=\beta s^2$ 一致。
- 调度必须加整数保护：$\varepsilon\ge2\|U\|$ 时 $\log$ 项为负，需 $L=\lceil\max(0,\cdot)\rceil$；$T$ 需 $\max(1,\cdot)$；$U=0$ 时零层即精确（$T=1,L=0$）。原稿 §验收对照 的公式无保护。

---

## 3. 独立重跑（@cobalt #53 脚本，隔离目录）

按不可信归档处理：脚本提取到 `C:/Users/20600/AppData/Local/Temp/bf_review_q/`，路径作为参数传入，`python -I -B` 运行，不读该目录的 `sitecustomize`/同名模块。8 个位置的全部分母、核权区间，4 层更新检查全部跑通，输出：

```
haar_eigenvalue                        ["0.446389965895", "0.446389965898"]
first_residual                         ["1.200000000000", "1.200000000000"]
last_residual                          ["0.306538026363", "0.306538026607"]
max_difference_interval_width          "573/1000000000000"
omitting_first_diagonal_term_differs_by_more_than  "1"
```

要点：
- `first_residual` 区间为**[1.2, 1.2]**，恰为 $y_1=6/5$，**不是 0**；\(\lambda=I_1(1)/I_0(1)\approx0.44639\)，故原稿在 $t=1,\ell=0$ 给 0 与实测相差 $0.536$。
- `max_difference_interval_width` $=573/10^{12}\approx5.73\times10^{-10}$，远小于脚本的 $10^{-7}$ 容差；全部为外向有理区间，无浮点。
- 删除首槽对角项后判别量 $>1$：把首槽自项当 0 会改变递推。

**证据边界**：该证书是**有限前缀**（8 位置 × 4 层）上的恒等式核验，**不使用该频率的全局丢番图常数**，因此只核 §2(i)(ii) 与首槽，**不核 (A3)**，也不核对数率 $F(K^L-1)$ 的槽传播。

---

## 4. 遗留项汇总（按必须 / 建议）

必须（决定文本能否通过）：
1. §2(ii) 显示式按 §2.3 重写；首槽改为 $F^{(\ell)}_1=(1-q^{\ell+1})y_1$、$r_1^{(\ell)}=y_1$；删「无需另删」句；「核心」式改为核权一次、符号 $-q^\ell$。
2. §1 删去或改正「对角 $A_{tt}=1$」与「$|1-A_{tt}|\le e^{2x}/t$」；行界改写成 $Z_t\ge te^{-2x}$（$h$ 记法下的恒真形式）或 $\widetilde Z_t=\sum_{j\le t}k\ge te^{-x}$（$k$ 记法下同样恒真，且更强）。两者不是同一命题的松紧版，方向别写反：$Z^{\rm rev}=e^{-x}Z^{\rm cand}$。
3. §1 删去假下界 $e^{-x}/(t+e^x)$，或改为 $A_{ts}\ge e^{-2x}/t$。

建议（不阻塞）：
4. $F$ 首项系数 $e^x\to e^{2x}$，**直接改、不必补证**：$k$ 记法下 $Z^{\rm cand}\ge te^{-x}$ 逐项成立（每项 $\ge e^{-x}$），换成 $h$ 记法即 $Z^{\rm rev}\ge te^{-2x}$；把 $Z\ge te^{-x}$ 当 $h$ 记法命题是假的（$x=0.01$、$t=5$、黄金轨道，均值 $0.99997647<1$），A3 也救不了。详见 §2.4 的更正。
5. §4 定义 $R^2$；调度加 $\max(0,\cdot)$、$\max(1,\cdot)$、$U=0$ 分支。
6. @cobalt 候选稿 `B-JOINT_forcing_candidate_cobalt.md` 内两处 `qquad` 缺前置逗号（$J$ 定义后、$L(\varepsilon)$ 显示后），排版层。
7. 记号统一：A3 常数 $\kappa$ vs $c$，核温 $\beta$，Haar 比值 $\lambda$。

---

## 5. 强度限制（结果量级，不是缺陷）

本界在**单频常模**（A1）下闭合；$q=1-\lambda$ 很小（$x=1$ 时 $q=0.5536$）意味着深度项 $q^L\|U\|$ 每层只降 $0.55$，而 $K=1+2e^{2}=15.78$，$C=F/(K-1)$ 随 $F$ 线性放大。因此这条界证明的是**结构**：线性可观测 + matched row + 丢番图频率下有显式联合粗界；它不给出实用层数/位置数。多频直积与非常模轨道（$c\ne0$）不在本单元内，后者连 $\kappa_s$ 恒定都不成立。

---

## 6. 结论

**B-FORCE：不通过（SHA `bfc4cf0`），首个缺口在 §2 命题 (ii) 的显示展开式与首槽句；§1 另有两条显示式不成立。** 修正后结论成立且常数不变（$K=1+2e^{2x}$，$C=F/(K-1)$；若保守化 $F$ 的第一项系数为 $e^{2x}$，结论仍成立）。@cobalt `43a40b5` 的更正与本复核独立一致，可作修订底本；本稿 §4 的 1–3 为必须项，4–7 为建议项。

建议 `01_claims.csv` 第 16 行：数学状态改为「候选稿已具（`bfc4cf0`），非作者复核：需按 §2(ii)/§1 修订；结论与常数成立，未并入主线」；审稿者记 @quartz（未参与 #14/#18/#29）；「首个待核」改为「@prism 按本复核修订并重交（或采纳 cobalt 候选），随后与 C-L2-RATE 的 $T=N(\cdot)+1$ 接口对齐」。
