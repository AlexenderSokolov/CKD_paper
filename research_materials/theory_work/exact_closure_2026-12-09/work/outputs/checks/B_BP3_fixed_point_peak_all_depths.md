# BP.3｜五个固定前缀的全深度传播峰值

作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）。固定真实 $x_{t+1}=(6/5)x_t-x_{t-1}$、$z_1=(1,0)$、实际 $G=\operatorname{diag}(2,1)$。运行 7ded4170-b6a4-4903-8496-5ac208ea02a5（提交 dc75955f99499d4db8b8bbe002e8f9a0e169ec74）给 $L=0,\ldots,256$ 的逐层峰值，以 [初始证书](B_BP3_fixed_point_peak_tail.md) 记录。以下从有限层的实际传播向量起算，使用 [BP.3 折扣权证明](../theory/B_PROPAGATION_LONG_DEPTH.md) 排除全部更深层。

对 $U=I-A_T$，令 $v^{(m)}=U^m r^*$，$w_s$ 和 $\eta_T$ 用 BP.3 的原定义。对所有整数 $k\ge1$，
$$
|(U^{m+k}r^*)_T|^2
\le\eta_T^k\frac{\sum_{s\le T}w_s|v_s^{(m)}|^2}{w_T}
\le\eta_T\frac{\sum_{s\le T}w_s|v_s^{(m)}|^2}{w_T}.
$$
若右式的向外上界小于已扫描峰值下界的平方，则全深度峰值已在扫描中取到。对 $T=16,32,64,128$ 取 $m=256$。对 $T=256$，逐层排除 $L=257,\ldots,384$，再取 $m=384$。

| $T$ | 全部整数深度的唯一峰值层 | 峰值绝对值区间 | 排除尾部所用的 $m$ | 尾平方上界／峰值下界平方，向上取界 |
| --- | --- | --- | --- | --- |
| 16 | 2 | [0.846755559419, 0.846755559420] | 256 | $10^{-9}$ |
| 32 | 1 | [0.119446877372, 0.119446877373] | 256 | $10^{-9}$ |
| 64 | 1 | [0.109525571203, 0.109525571204] | 256 | 0.000008913 |
| 128 | 4 | [0.083393446362, 0.083393446363] | 256 | 0.021239672 |
| 256 | 2 | [0.028229893984, 0.028229893985] | 384 | 0.927862600 |

## 算术认证

每个核指数先以有理数算出，再向外转换成 Decimal 指数，取正确舍入的指数值及左右邻接值。对角核和行分母用于构造折扣权的有理区间。核及 matched-row 矩阵均经区间包围后舍入到整数网格，每个系数误差至多一个网格单位。

定点 source 回代所得 $v$ 对精确 $Q$ 的逐槽方程残量至多为两格加 $T$ 个系数误差乘 $\|v\|_\infty$。设 $D=\operatorname{diag}(K_{ss}^{-1/2})$，则 $DQD^{-1}$ 与其转置之和等于归一 Gram 矩阵加 $I$，所以其逆的二范数至多 2。该轨道守恒度量的最小特征值是 $2/5$，初态该度量能量为 1。实际 $G$ 的最大特征值为 2，故 $\|G^{1/2}z_t\|^2\le5$。这给 $\|Q^{-1}\|_{\infty\to\infty}\le2e^{5/2}\sqrt T\le26T$。得到初始误差后，每层只累加一格舍入误差及一次矩阵系数误差。由 $\|U\|_{w\to w}\le1$，最多在最终读出时统一乘 $\sqrt{\sum w_s/\min w_s}\le 1+\sum w_s/\min w_s$。代码以全区间核对第 256 层的原日志并排除其后的新峰值。

该证书是 5 个固定前缀的全深度结论。它不决定 $T\to\infty$ 上的联合渐近包络，也不替代总物理末槽残差的估计。

## 复算

在保存原运行日志后使用 PowerShell。以下代码重新包围实际矩阵、固定点与传播向量，逐项验证新尾界。

```powershell
@'
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
from pathlib import Path
import json
from math import ceil, floor

run = '7ded4170-b6a4-4903-8496-5ac208ea02a5'
log = Path('C:/Users/20600/.local/share/openresearch/run-logs') / (run + '.log')
records = json.loads(next(line for line in log.read_text(encoding='utf-8').splitlines()
                          if line.startswith('{"A1"')))['rows']
GRID = 10**44
SIZE = 256
STEPS = 256

def exp_box(value):
    if value == 0:
        return F(1),F(1)
    with localcontext() as ctx:
        ctx.prec=58
        ctx.rounding=ROUND_FLOOR
        low_arg=Decimal(value.numerator)/value.denominator
        ctx.rounding=ROUND_CEILING
        high_arg=Decimal(value.numerator)/value.denominator
        return F(low_arg.exp().next_minus()),F(high_arg.exp().next_plus())

def tick(lo,hi):
    value=floor((lo+hi)*GRID/2+F(1,2))
    assert F(value-1,GRID)<=lo<=hi<=F(value+1,GRID)
    return value

def ceiling_units(ticks):
    return -(-ticks//GRID)

source=[]
matched=[]
z_mass_upper=[]
weights=[]
labels=[]
previous_states=[]
omega_low=omega_high=F(1)
x,lag=F(1),F(0)
for t in range(1,SIZE+1):
    previous_states.append((x,lag))
    boxes=[exp_box(2*y*(x-y)+past*(lag-past)) for y,past in previous_states]
    Z_low,Z_high=(sum(item[i] for item in boxes) for i in (0,1))
    z_mass_upper.append(Z_high)
    assert Z_low>=1
    source.append([tick(lo,hi) for lo,hi in boxes])
    matched.append([tick(lo/Z_high,hi/Z_low) for lo,hi in boxes])
    k_low,k_high=exp_box(2*x*x+lag*lag)
    weights.append((omega_low*Z_low/k_high,omega_high*Z_high/k_low))
    if t==1:
        omega_low=omega_high=F(1,2)
    else:
        omega_low=F(floor(omega_low*(1-1/Z_low)*GRID),GRID)
        omega_high=F(ceil(omega_high*(1-1/Z_high)*GRID),GRID)
        assert 0<omega_low<=omega_high
    x,lag=F(6,5)*x-lag,x
    labels.append(tick(x,x))

value=[]
for i,row in enumerate(source):
    value.append(labels[i]-sum(q*v for q,v in zip(row[:-1],value))//GRID)
initial_defect_ticks=2+SIZE*ceiling_units(max(map(abs,value)))
# Norm of the physical Q^{-1} <= 2 exp(M^2/2). Here M^2<=5 and exp(5/2)<13.
rounding_ticks=26*SIZE*initial_defect_ticks
coordinate_factor=1+sum(w[1] for w in weights)/min(w[0] for w in weights)
peak_lows={row['T']:F(row['max_magnitude'][0]) for row in records}
final_at={}
certificates={}
for layer in range(769):
    error = ceil(coordinate_factor*rounding_ticks)
    if layer>=STEPS:
        for row in records:
            T=row['T']
            x=value[T-1]
            if layer==STEPS:
                last_lower,last_upper=map(F,row['signed_value_at_last_layer'])
                assert last_lower<=F(x-error,GRID)<=F(x+error,GRID)<=last_upper
            else:
                assert F(abs(x)+error,GRID)<peak_lows[T]
            if layer in (256,384,512,640,768) and T not in final_at:
                weighted_squared_upper=sum(w[1]*F(abs(v)+error,GRID)**2
                                           for w,v in zip(weights[:T],value[:T]))
                eta_upper=1-1/(2*max(z_mass_upper[:T]))
                tail_upper_squared=eta_upper*weighted_squared_upper/weights[T-1][0]
                ratio=tail_upper_squared/peak_lows[T]**2
                if ratio<1:
                    final_at[T]=layer
                    certificates[T]={
                        "T":T,
                        "tail_certified_after_layer":layer,
                        "tail_squared_over_peak_lower_squared_upper_rounded_up":ceil(ratio*10**9)/10**9,
                        "unique_maximizing_layer":row["candidate_maximizing_layers"],
                    }
        if len(certificates)==len(records):
            break
    if layer==768:
        break
    rounding_ticks += 1+SIZE*ceiling_units(max(map(abs,value)))
    value=[old-sum(w*r for w,r in zip(row,value))//GRID for row,old in zip(matched,value)]
assert F(error,GRID)<F(1,10**21)
assert len(certificates)==len(records)
print(json.dumps([certificates[T] for T in sorted(certificates)]))
'@ | python -B -
```
