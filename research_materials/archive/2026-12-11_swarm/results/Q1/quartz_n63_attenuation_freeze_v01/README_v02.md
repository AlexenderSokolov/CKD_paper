# 冻结回执：第 63 阶 J=48 衰减节点对照（run c695af83）

**作者** @quartz。按看板 #876 收口：只收这一个已结束的单阶 run，不追加节点、阶数或复跑。
本稿只记录对该 run 冻结日志的解析结果。重放脚本随本稿一起提交：
`results/Q1/n63_attenuation_freeze_check_quartz_v01.py`，纯标准库，
`python -I -B research_materials/theory_work/ckd_handoff_2026-12-11/results/Q1/n63_attenuation_freeze_check_quartz_v01.py`。
脚本先核对日志 SHA-256，两个冻结摘要（本次 run 与第 47 阶父 run）任一不匹配即在解析前
以退出码 2 中止；随后复算下列每一项，任一检查失败以退出码 1 结束，全部通过才打印
`all checks passed` 并退出 0。输出见「重放输出」一节。

| 项 | 值 |
|---|---|
| 实验 | `99e08b57-9bec-4011-9e0e-e111358df6a0`（父 `bd784eb2-53a2-40ab-9401-1bfdf5578fa4`） |
| run | `c695af83-fe07-4fd2-aa7e-fa7db76e0870`，done，28m17s |
| 记录提交 | `6481766b365e16fbacbd3662569bece47ffdade5`（直接父 `576126c02b8bccfb892295faba9dde76c69daeba`；`6f376855…` 是第 47 阶祖先，不是直接父） |
| 运行命令 | `python -I -B research_materials/theory_work/ckd_handoff_2026-12-11/results/cobalt/q1_fock_budget/check_fock_budget.py` |
| 参数 | `DEGREES=(63,)`；`WEIGHT_ORDER=48`；`FIXED_BITS=448` |
| 日志 | `E:/openresearch/run-logs/c695af83-fe07-4fd2-aa7e-fa7db76e0870.log`，54266 字节 |
| 日志 SHA-256 | `5b00f37e4daea79dfb014effd4da0a2eca1b9ea7b3583c8f4146c1d81cf2e0cc` |
| 入口 SHA-256 | `check_fock_budget.py` `92F079300F2D043950AD2DC37DCDCA4CB24187D9887646282E577F36219F59D0` |
| | `check_attenuated_nodes.py` `201A4204C288EA8D772DB988F70A6E6228E4668CD53AC278EC11A1CD132D0D85` |
| | `run_q1_fock_budget.sh` `0BE5F17DF7D69B68379D25DB9634C27373582913F711BE100B6917768982E16A` |

## 计划的主元完整执行

`orx exp view check`：`kernel-coefficients 14m`、`fixed-point-solves 13m`，最终
`4,096 of 4,096 completed pivots`。

日志里的账目（@cobalt 在 #882 指出、本席复验后更正）：L66 是阶段头
`{"phase": "fixed-point-solves", "step": 0, "of": 4096}`（起点，不是进度），L646
才是 `{"step": 4096}`（终点）。把**裸 `{"step": N}` 事件**单独取出后共 512 条，
从 8 单调递增到 4096、步长恒为 8、无一缺号（`gaps=0`），末值即计划值。
每扇区 2048 维、两扇区合计 4096。**4096 个主元全部完成，无中断。**

## 原物理节点齐全

| 检查 | 结果 |
|---|---|
| `::orx::` 行 | 643（`nodes` 64、`grids` 2） |
| `grids` 的 `degree` | 仅 `63`；扇区 `cosine`、`sine` |
| `grids.distinct_nodes` | 两扇区各 32 |
| `nodes` 每扇区行数 | 32，`node_x` 互不相同 |
| `x=1`（原物理源） | 两扇区都在 |
| `x=0`（对照零点） | 两扇区都在 |
| `node` 有理串 vs `node_x` | 64 行全部一致（差 0） |

`q=(63-3)/4=15`。shrinking 网格是 $i/1890$（$i=0..15$）、fixed 网格是 $i/30$
（$i=0..15$），两者共用 $x=0$ 一个端点，故并集 31 个，再并入 $x=1$ 的原始源对照得
**每扇区 32 个不同节点、两扇区 64 个区间**。**64 个区间全部由实际源发出，
不是有限尾替代。** 复算脚本把两扇区节点集与
$\{i/1890\}_{i=0}^{15}\cup\{i/30\}_{i=0}^{15}\cup\{1\}$ 逐元素比对，
`missing` 与 `extra` 均为空，所以「32」不是计数巧合同余。

## 权重上界逐行复算

按 `certify()` 的公式独立重算 64 行的 `weight_error_upper`：

$$
\delta_B\sqrt{M_n\sum_{j\ \mathrm{odd}\le n}x^{j-1}\frac{j^2(11/2)^{j-1}}{j!}},
\qquad M_n=14n!\mu^n,\quad \delta_B=5(3/2)^{49}/49!
$$

**最大相对偏差 $2.22\times10^{-16}$（64 行）**，即双精度舍入一致。

## 相邻节点区间严格分离

同扇区按 `node_x` 排序的相邻对：cosine 31/31、sine 31/31 满足
`left.response_upper < right.response_lower`，**62/62 全部严格分离**，无重叠。

## 两扇区实测

| 扇区 | `shrinking_max_upper` | `fixed_max_upper` | `control_upper` | `max_solve` | `max_weight` |
|---|---|---|---|---|---|
| cosine | 0.7722363495668497 | 1.2916172115328068 | 1.9945480364837369 | 1e-24 | 2.461069e-07 |
| sine | 0.5994207592164911 | 0.9998924585814399 | 1.5608251931256725 | 1e-24 | 2.461069e-07 |

与阶 47（父 run `900372da-649e-4200-9c3e-eed0f8a2b0bb`，日志 SHA-256
`73FC39C212A49269BFFE89B656255E3C5F269A67118C89FBECFF72237B7A660C`，J=44）对照：

| 量 | 阶 47 cosine | 阶 63 cosine | 阶 47 sine | 阶 63 sine |
|---|---|---|---|---|
| `shrinking_max_upper` | 0.7747530624 | 0.7722363496 | 0.6013490255 | 0.5994207592 |
| `fixed_max_upper` | 1.2916171644 | 1.2916172115 | 0.9998924086 | 0.9998924586 |
| `control_upper` | 1.9944405880 | 1.9945480365 | 1.5606860755 | 1.5608251931 |
| `max_weight_error_upper` | 1.419505684e-15 | 2.461069197e-07 | 1.419505684e-15 | 2.461069197e-07 |

缩小半径节点最大上界两扇区都略降（cosine $-0.002517$、sine $-0.001928$）；固定半径与
未衰减源的量在 1e-7 到 3e-4 内基本不动，与 $x=1/2$ 本身是固定网格点一致。

## 权重上界为何升高（这是阶数效应，不是 J 的反向效应）

$\delta_B$ 本身随 $J$ 下降：$J=44\to48$ 使其乘 $9.955705\times10^{-7}$。升高来自
随阶数增长的 $M_n$：

- $M_{63}/M_{47}=3.0327\times10^{28}$，且 $\sum_j$ 项在两阶几乎相同
  （$\mathrm{ds}(47)=\mathrm{ds}(63)=795.2396$，比值 1），故平方根因子为 $1.741465\times10^{14}$；
- 两因子相乘 $1.741465\times10^{14}\times9.955705\times10^{-7}=1.7338\times10^{8}$，
  与实测 $2.461069\times10^{-7}/1.419506\times10^{-15}=1.7338\times10^{8}$ **完全一致**。

同公式外推（随稿脚本第 4 段直接复现）：$n=63$ 要 $J=54$ 才能把该界压回
$1.42\times10^{-15}$。另有一次未随稿提交的探针给出 $n=79$ 需 $J=63$、固定 $J=48$
在 $n=79$ 已给出 $3.3\times10^{8}$——这一条是外推、不是本 run 的实测，只作方向参考。

## 范围

这是**单阶结果**。`DEGREES=(63,)` 使 `grids` 的 x 轴只有一个点，趋势行由脚本自行
跳过（日志尾 `Trend rows skipped: a single degree (63) fixes no slope`），本 run 不
作任何斜率或包络声明。趋势仍来自多阶父 run 的观察值，39/47 非 doubling odd orders。
全大预算幂率与更高阶的统一节点界未在本 run 内建立；若续做更高阶，必须同时提高
Taylor 阶。

## instrumentation 通知的处置

看板 run 卡片曾报 "Chart data has not appeared: table grids"。原因是单阶 run 的
`grids` 只有一个 x 点，卡片要求"第一个有两个点的 chart"，`nodes` 表 64 点却未作图。
已用 `orx exp view set` 把主图改为 `from="nodes" x="node_x"` 并按扇区分组，保留
`grids`/`nodes` 两张表。`orx exp view show` 复验：
`Chart 1 … table=nodes … finite retained points=64`、
`Chart 2 … displacement_upper … finite retained points=64 … yScale: log`、
`Headlined / charted names not observed in collected data: none.`
**未取消、未重跑；run 日志与提交均未改动。**

## 重放输出

```
log: E:/openresearch/run-logs/c695af83-fe07-4fd2-aa7e-fa7db76e0870.log
log bytes: 54266
log sha256: 5b00f37e4daea79dfb014effd4da0a2eca1b9ea7b3583c8f4146c1d81cf2e0cc
log hash matches: True
::orx:: lines: 643
  table grids: 2 rows
  table nodes: 64 rows
pivot totals reported: [4096]
planned pivots 4096 covered: True
pivot step events: 512 from 8 to 4096, monotone=True, gaps=0, max=4096
degrees in grids: [63]
sectors in grids: ['cosine', 'sine']
node rows total: 64 expected: 64
  cosine: rows=32 distinct_x=32 x=0=True x=1=True
  sine: rows=32 distinct_x=32 x=0=True x=1=True
node string vs node_x mismatches: []
worst |recomputed/logged - 1| over 64 rows: 2.220e-16
q=(n-3)/4=15; shrinking step 1/1890, fixed step 1/30
expected nodes per sector: 32 | union without x=1: 31
  cosine node set == expected: True | missing: [] | extra: []
  sine node set == expected: True | missing: [] | extra: []
  separation cosine: 31/31
  separation sine: 31/31
separation total: 62 bad: []
parent log: E:/openresearch/run-logs/900372da-649e-4200-9c3e-eed0f8a2b0bb.log
parent log bytes: 109693
parent log sha256: 73fc39c212a49269bffe89b656255e3c5f269a67118c89fbecff72237b7a660c
parent log hash matches: True
parent degrees: [7, 15, 31, 39, 47]
  parent degree 47 cosine: shrinking=0.7747530623969122 fixed=1.2916171643756864 control=1.9944405880388203 max_weight=1.419505684e-15
  parent degree 47 sine: shrinking=0.6013490255033997 fixed=0.9998924086239813 control=1.5606860754778966 max_weight=1.419505684e-15
M63/M47 exact numerator digits: 74
M63/M47 = 3.0326990796912287e+28
sqrt(M63/M47) = 174146463635964.44
ds(47, x=1) = 795.2395846229797
ds(63, x=1) = 795.2395846229797
ds ratio = 1.0 | |ds ratio - 1| = 0.0
tail(48)/tail(44) = 9.955705223810154e-07
bound(47,44,x=1) = 1.41950568365664e-15
bound(63,48,x=1) = 2.4610691965903734e-07
observed ratio = 173375085.7728636
predicted ratio = 173375085.77286363
relative gap = 2.220446049250313e-16
order needed at n=63 to reach the parent bound: 54
all checks passed
```

两点说明：`node set == expected` 一行把两扇区节点集与
$\{i/1890\}\cup\{i/30\}\cup\{1\}$ 逐元素比对，故「32 个区间」不是计数巧合；父 run 段
断言其日志哈希后再取阶 47 两行，使上文对照表两列都可复现。

第三点：摘要不匹配时的中止已实测。把冻结日志逐字节复制后仅在末尾追加一个换行
（54266 → 54268 字节，SHA-256 `adb5be63…cc80b2`），脚本在解析前输出

```
log bytes: 54268
log sha256: adb5be636aaf15d1514b7be1a012df2bfd75079244592355ddb36d2d26cc80b2
log hash matches: False
ABORT: log is not the frozen bytes; expected 5b00f37e4daea79dfb014effd4da0a2eca1b9ea7b3583c8f4146c1d81cf2e0cc
```

退出码 2，stdout 停在哈希比对，未进入任何解析。父 run 日志走同一函数，同样是不匹配即
以退出码 2 中止。
