# BP.3｜固定前缀传播峰值的扫描后认证

作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）。输入为固定实递推 $x_{t+1}=(6/5)x_t-x_{t-1}$、$z_1=(1,0)$、实际 $G=\operatorname{diag}(2,1)$。沿用 [BP.3 折扣收缩稿 §2–3](../theory/B_PROPAGATION_LONG_DEPTH.md)（SHA-256 6c6a70ba8d1a63c56878e34fa697fc27e945de853d686723250fdffecb6b115a）。运行 7ded4170-b6a4-4903-8496-5ac208ea02a5，提交 dc75955f99499d4db8b8bbe002e8f9a0e169ec74，给出 $L=0,\ldots,256$ 的逐层外包围。

设 $K_{ss}=K_G(z_s,z_s)$。原 source 投影能量恒等式给 $\sum_{s\le T}|r_s^*|^2/K_{ss}\le\|W_g\|_{\rm HS}^2=43/25$。以 BP.3 的折扣权 $w_s=\omega_s Z_s/K_{ss}$，可直接用上述预算上界传播初值
$$
\frac{\sum_{s\le T}w_s|r_s^*|^2}{w_T}
\le C_T=\frac{43}{25}\frac{\max_{s\le T}(\omega_s Z_s)}{w_T}.
$$
若 $Z^+\ge\max_{s\le T} Z_s$，则平方收缩系数不大于 $e^{-1/(2Z^+)}$。因此所有 $L\ge L^+$ 的末槽平方不超过 $C_T e^{-L/(2Z^+)}$。给定有限扫描峰值下界 $m_T>0$，使用经向外包围的 $C_T^+\ge C_T$ 计算 $L^+=\max(0,\lfloor 2Z^+\log(C_T^+/m_T^2)\rfloor+1)$，计算时对整个正表达式向上取界。本实例各对数都为正。

| $T$ | $L=0,\ldots,256$ 的唯一峰值层 | 峰值绝对值包围 | $L^+$ | 已认证范围 |
| --- | --- | --- | --- | --- |
| 16 | 2 | [0.846755559419, 0.846755559420] | 195 | 全深度 |
| 32 | 1 | [0.119446877372, 0.119446877373] | 622 | 0–256 |
| 64 | 1 | [0.109525571203, 0.109525571204] | 1344 | 0–256 |
| 128 | 4 | [0.083393446362, 0.083393446363] | 3014 | 0–256 |
| 256 | 2 | [0.028229893984, 0.028229893985] | 7438 | 0–256 |

后四项在第 257 层到各自 $L^+-1$ 之间尚有缺口。峰值指求解分解中的 $[(I-A_T)^L r^*]_T$，与总残差和传播 $y-r^*$ 所得的求解误差各有不同对象。有限前缀对照不决定 $T$ 的渐近包络。

## 复算

保存该运行的原始日志后，在 PowerShell 中执行下列代码。指数和对数使用 Decimal 的正确舍入结果及邻接值外包围。轨道、行分母和折扣权的比较使用有理数。浮点转换只用于显示余量。

```powershell
@'
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
from pathlib import Path
import json
from math import ceil, floor

run = '7ded4170-b6a4-4903-8496-5ac208ea02a5'
path = Path('C:/Users/20600/.local/share/openresearch/run-logs') / (run + '.log')
rows = json.loads(next(line for line in path.read_text(encoding='utf-8').splitlines()
                       if line.startswith('{"A1"')))['rows']
grid = 10**32

def basic_box(value):
    with localcontext() as ctx:
        ctx.prec=45
        ctx.rounding=ROUND_FLOOR
        x_low=Decimal(value.numerator)/value.denominator
        ctx.rounding=ROUND_CEILING
        x_high=Decimal(value.numerator)/value.denominator
        lower=F(x_low.exp().next_minus())
        upper=F(x_high.exp().next_plus())
    return F(floor(lower*grid),grid),F(ceil(upper*grid),grid)

def upper_ln(value):
    with localcontext() as ctx:
        ctx.prec=45
        ctx.rounding=ROUND_CEILING
        upper=Decimal(value.numerator)/value.denominator
        return F(upper.ln().next_plus())

peaks = {r['T']:F(r['max_magnitude'][0]) for r in rows}
source_states=[]
x,lag=F(1),F(0)
omega_low=omega_high=F(1)
Z_max=F(0)
budget_multiplier=F(0)
cert=[]
for t in range(1,max(peaks)+1):
    source_states.append((x,lag))
    enclosure=[basic_box(2*y*(x-y)+past*(lag-past)) if (y,past)!=(x,lag) else (F(1),F(1))
               for y,past in source_states]
    Z_low,Z_high=(sum(box[k] for box in enclosure) for k in (0,1))
    assert 1<=Z_low<=Z_high
    Z_max=max(Z_max,Z_high)
    budget_multiplier=max(budget_multiplier,Z_high*omega_high)
    if t in peaks:
        kappa_high=basic_box(2*x*x+lag*lag)[1]
        w_low=omega_low*Z_low/kappa_high
        prefactor_upper=F(43,25)*budget_multiplier/w_low
        # eta <= exp(-1/(2 Z_max)); all integer depths at or above cutoff are excluded.
        cutoff=max(0, floor(2*Z_max*upper_ln(prefactor_upper/peaks[t]**2))+1)
        margin=peaks[t]**2-prefactor_upper*basic_box(-F(257)/(2*Z_max))[1]
        covered=margin>0
        assert covered==(cutoff<=257)
        assert floor(2*Z_max*upper_ln(prefactor_upper/peaks[t]**2)) < cutoff
        cert.append({'T':t,'peak_verified_all_layers':covered,'safe_tail_start':cutoff,
                     'peak_layer_candidates':next(r['candidate_maximizing_layers'] for r in rows if r['T']==t),
                     'margin_at_layer_257_approx':float(margin)})
    if t==1:
        omega_low=omega_high=F(1,2)
    else:
        omega_low=F(floor(omega_low*(1-1/Z_low)*grid),grid)
        omega_high=F(ceil(omega_high*(1-1/Z_high)*grid),grid)
        assert 0<omega_low<=omega_high
    x,lag=F(6,5)*x-lag,x
print(json.dumps(cert))
'@ | python -B -
```

