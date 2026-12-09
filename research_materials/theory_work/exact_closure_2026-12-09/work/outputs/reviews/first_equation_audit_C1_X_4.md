# C1.X.4 逐式审查回执

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。首达证书作者 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6`；登记入口的 Director 为 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。审稿人在实际会话环境中确认身份，未参与推导、编程或入口整理。

**真实首达子目标 PASS，原合同保持 PARTIAL。** 本记录绑定 [C1.X.4 原问题](../../plan/04_QUESTION_REGISTER.json) SHA-256 `ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e`。完整问题含 [C 卡 `5](../../tasks/C_L3_L4_ALL_REMAINING.md) 的四层同域效率对照。因此整题 JSON 为 NEEDS_REVISION，并将原合同覆盖标为 false。缺口在证据覆盖，局部相邻步数学证书成立。

| 题目 | 实读产物 | SHA-256 |
| --- | --- | --- |
| C1.X.4 | [outputs/theory/C1_efficiency_gap.md](../../outputs/theory/C1_efficiency_gap.md) | `9c94c7ac1454cb2ce1dfb3f39cb97571bb2b946aed7ac880ab2b5fdf9bdbda78` |
| C1.X.4 | [outputs/theory/C1_actual_error.md](../../outputs/theory/C1_actual_error.md) | `9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d` |
| C1.X.4 | [outputs/checks/C1_true_first_hit.py](../../outputs/checks/C1_true_first_hit.py) | `f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6` |
| C1.X.4 | [outputs/checks/C1_true_first_hit.json](../../outputs/checks/C1_true_first_hit.json) | `6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf` |
| C1.X.4 | [outputs/checks/C1_true_first_hit_real_check.py](../../outputs/checks/C1_true_first_hit_real_check.py) | `f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75` |
| C1.X.4 | [inputs/round2/results/C_L3_L4/C1_FINITE_N.md](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md) | `350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085` |
| C1.X.4 | [inputs/round2/results/C_L3_L4/c1_certificate.json](../../inputs/round2/results/C_L3_L4/c1_certificate.json) | `dd496dab8c660aa9daf328967a753ec060055c56db994d9070da667636385e3b` |
| C1.X.4 | [inputs/round2/results/checks/c1_independent_certificate_check.json](../../inputs/round2/results/checks/c1_independent_certificate_check.json) | `c8615854ec9cbf3f166b9068829cee212087ecca4e03c26dfd75081106cce930` |

## 相邻步证书

每一步是一次独立单位盘重启，先预测再读取唯一标签 $x_1=-x_{-1}$，用单位增益更新。轨道由真实标量 AR(2) 定义，$G=I_2$、$a_0=1$。逐路径 $E_n^*=P_{w_n}E_{n-1}^*$ 给实际能量非增，故前一个允许整数严格超阈值便排除所有更早整数。

用总次数 $M=16$，$\delta^2=1/335927015424000$。有限迹 $b_n$ 由原归一化特征的低阶压缩递推算出，角频积分和格点递推均取外向端点。低阶回流导致的平方差绝对值至多 $n(n-1)\delta^2$，高阶平方在 $[0,n^2\delta^2]$ 内。前一步取有限迹下端再扣除回流项，通过步取有限迹上端再加回流及高阶项。完整推导与两套有限矩见[逐式主回执](first_equation_audit.md)。

| 均方阈值 | 前一步真实均方区间 | 通过步真实均方区间 | 确认首达 |
| --- | --- | --- | ---: |
| $1/2$ | $a_3\in[0.585737166048,0.585737166049]$ | $a_4\in[0.483846180484,0.483846180485]$ | 4 |
| $1/4$ | $a_7\in[0.287849897054,0.287849897055]$ | $a_8\in[0.247272149034,0.247272149036]$ | 8 |

证书的 $10^{32}$ 格点有理端点维持严格分离，窗口 $3\to4$ 的外向取整前的尾修正分别为 $[-6,15]\delta^2$、$[-12,28]\delta^2$，$7\to8$ 则为 $[-42,91]\delta^2$、$[-56,120]\delta^2$。实坐标包含在角频有限迹区间内，即便用独立的较松望远镜界 $4n/10^7$ 也能分离四条阈值不等式。两程序均已在包根用 `python -B` 跑通，角频程序使用 `--check`，据式检验的有理余量才给出数学结论。注册入口摘要的四个区间、首达数及 RMS $1/2$ 对应 $t=1/4$ 均吻合。

## 首个仍缺的证据

同一个单位盘、同一个目标和均方阈值下，旧有限菜单的认证充分整数是 349,290,431 和 5,629,989,288。其与真实首达之比为 87,322,607.75 和 703,748,661。四层比较首先缺 $t=1/2$ 的旧全连续包络首个整数证书，使用原合法连续域和同一组旧 $m=0,1,2$ 锚点，须同时分离前一整数。还缺 $t=1/4$ 的对应旧连续整数、两项新 C2 充分整数，以及几何小球、目标差分、负矩累计、标量递推与取整的同口径归因。这个回执仅审核真实首达子目标。
