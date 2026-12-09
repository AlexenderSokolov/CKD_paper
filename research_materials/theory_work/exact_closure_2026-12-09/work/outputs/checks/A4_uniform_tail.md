# A4.2 一致无穷尾与 A4.3 精确证书

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。作者稿，待双审。A4.2 原问题 SHA-256 `b2addb1fd643136a6201a79b8a41a196a6fd26526b4258acea9d94d903cad386`。A4.3 原问题 SHA-256 `61b01112d561a88669ca3d354385e7c45f22e69003fbbaf758689229e1722407`。

## 区间一致的 Gram 尾

固定实际度量 $G=g_*I_2$、$g_*=2\log2/5$，取 $I=[L,U]=[199/100,201/100]$。沿 [A3.1](../theory/A3.md) 记 $q_i=\lambda^{i-1}$、$\beta(\lambda)=(\lambda^2+1)/5$。平方 Gram 相关为
$$
|g_{i1}|^2=2^{-h_i(\lambda)},\qquad h_i(\lambda)=2\beta(\lambda)(q_i-1)^2.
$$
对 $\lambda\in I$、$i\ge3$，$q_i\ge L^2$。首指数有下界
$$
h_3(\lambda)\ge2\beta(L)(L^2-1)^2
=\frac{43461348588801}{2500000000000}>17.
$$
由平方差因式分解，对每个 $i\ge3$，
$$
\begin{aligned}
h_{i+1}(\lambda)-h_i(\lambda)
&=2\beta(\lambda)(\lambda-1)q_i\big((\lambda+1)q_i-2\big)\\
&\ge2\beta(L)(L-1)L^2\big((L+1)L^2-2\big)
=\frac{1913628929655118401}{25000000000000000}>17 .
\end{aligned}
$$
每个因子均为正，且至少为在 $\lambda=L$、$q_i=L^2$ 取到的因子，特别是 $(L+1)L^2-2>0$。于是 $h_i(\lambda)\ge17(i-2)$，得
$$
\sup_{\lambda\in I}\sum_{i=3}^{\infty}|g_{i1}|^2
\le\sum_{k=1}^\infty 2^{-17k}=\frac1{131071}.
$$

由 $\log2=2\int_0^{1/3}(1-u^2)^{-1}\,du>2/3$ 得 $g_*>4/15$。积分等式来自原函数 $\log((1+u)/(1-u))$。物理目标的平方 HS 范数满足
$$
\sup_{\lambda\in I}\|W_g\|_{\rm HS}^2
\le \frac{15}{4}\big((1+U)^2+U^2\big)
=\frac{196503}{4000}<50 .
$$

## 全部 $N\ge2$ 的可见缺口

归一化残差 $d_i=E_{i-1}\nu_i$。正交投影递推 $E_i=E_{i-1}(I-\nu_i\nu_i^*)$ 给出 $\sum_{i=1}^N d_i^2\le\|W_g\|_{\rm HS}^2$。因此
$$
|E_N\nu_1-s_2(\lambda)|=
\left|\sum_{i=3}^N d_i g_{i1}\right|
\le \left(\sum_{i=3}^N d_i^2\right)^{1/2}
\left(\sum_{i=3}^N |g_{i1}|^2\right)^{1/2}
\le\sqrt{50/131071}<\frac1{50}.
$$
最后一步用 $125000<131071$。$N=2$ 时和为空。由 [首缺陷证书](A4_prefix_formula.md)，对同一 $I$，(A4-T) 左侧严格大于
$$
\frac{352505541}{1760000000}-\frac1{50}
=\frac{317305541}{1760000000}>\frac9{50}.
$$
$\nu_1\in S_\lambda$ 且范数为 $1$，所以 $(W_g\Pi_{S_\lambda}-W_N)\nu_1=E_N\nu_1$。由此 $D_N\ge|E_N\nu_1|>9/50$。该见证控制 L2 的可见 HS 误差。原单位 L1 当步残差为 $r_t=\sqrt{\kappa_t}E_{t-1}\nu_t$，其渐近判据属于 A3 的其他子题。

## 有理复算

[区间证书](A4_interval_certificate.json) 保存端点包围和依赖哈希，算术全程使用整数和有理数。下面的 PowerShell 命令从包根运行内嵌的 Python 复算。全区间、全 $N$ 的依据为上面的单调性与几何级数证明。

~~~powershell
@'
from pathlib import Path
doc = Path("outputs/checks/A4_uniform_tail.md").read_text(encoding="utf-8")
code = doc.split("~~~python\n", 1)[1].split("\n~~~", 1)[0]
exec(compile(code, "A4_interval_verifier", "exec"))
'@ | python -B -
~~~

~~~python
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

root = Path.cwd()
cert = json.loads((root / "outputs/checks/A4_interval_certificate.json").read_text(encoding="utf-8"))
left, right = map(Q, cert["endpoints"])
assert (left, right, cert["first_N"]) == (Q(199, 100), Q(201, 100), 2)
assert 1 < left < 2 < right
pinned = {
    "PACKAGE_MANIFEST.json": cert["frozen_inputs"]["package_manifest_sha256"],
    "plan/04_QUESTION_REGISTER.json": cert["frozen_inputs"]["register_sha256"],
    "tasks/A_L1_L2_ALL_REMAINING.md": cert["frozen_inputs"]["task_card_sha256"],
}
for name, digest in {**pinned, **cert["dependencies"]}.items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name

register = json.loads((root / "plan/04_QUESTION_REGISTER.json").read_text(encoding="utf-8"))
assert set(cert["question_sha256"]) == {"A4.1", "A4.2", "A4.3"}
for question in register["questions"]:
    if question["id"] in cert["question_sha256"]:
        raw = json.dumps(question, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        assert hashlib.sha256(raw).hexdigest() == cert["question_sha256"][question["id"]]

def beta(x):
    return (x * x + 1) / 5

anchor_q = Q(2)
assert beta(anchor_q) == 1
b1, b2, g21 = anchor_q**2 / 2, anchor_q**3 / 2**4, Q(1, 2)
d1, d2 = b1, b2 - b1 * g21
assert cert["anchor_at_2"] == {"d1": str(d1), "d2": str(d2), "s2": str(-d2 * g21)}

first = beta(right) * (1 + 2 * (right - 1)**2)
second = beta(left) * (left**2 + (left - 1)**2)
p15, p10 = Q(22, 21), Q(59, 55)
assert first < 3 + Q(1, 15) and second > 5 - Q(1, 10)
assert p15**15 > 2 and p10**10 > 2
s2_lower = left**2 / (8 * p15) - right**3 * p10 / 32
assert s2_lower > Q(1, 5)

q3 = left**2
initial = 2 * beta(left) * (q3 - 1)**2
increment = 2 * beta(left) * (left - 1) * q3 * ((left + 1) * q3 - 2)
common = 17
assert initial > common and increment > common
series_upper = Q(1, 2**common - 1)

# The strict log lower bound follows from the integral in the proof.
log2_lower = Q(2, 3)
from_log = ((1 + right)**2 + right**2) / (Q(2, 5) * log2_lower)
budget = Q(50)
assert from_log < budget
squared = budget * series_upper
correction = Q(1, 50)
assert squared < correction**2
margin = s2_lower - correction
assert margin > Q(9, 50)

values = {
    "prefix_first_exponent_right": first,
    "prefix_first_exponent_upper": Q(46, 15),
    "prefix_second_exponent_left": second,
    "prefix_second_exponent_lower": Q(49, 10),
    "pow2_1_15_upper": p15,
    "pow2_1_10_upper": p10,
    "s2_lower": s2_lower,
    "tail_initial_exponent_left": initial,
    "tail_exponent_increment_left": increment,
    "common_tail_exponent_and_increment_lower": common,
    "log2_lower": log2_lower,
    "target_hs_square_upper_from_log": from_log,
    "target_hs_square_upper": budget,
    "tail_gram_square_sum_upper": series_upper,
    "tail_correction_squared_upper": squared,
    "tail_correction_abs_upper": correction,
    "final_margin_lower": margin,
    "c": Q(9, 50),
}
assert cert["certified_values"] == {key: str(value) for key, value in values.items()}
print("A4 exact certificate passed: [199/100, 201/100], N >= 2, c = 9/50")
~~~
