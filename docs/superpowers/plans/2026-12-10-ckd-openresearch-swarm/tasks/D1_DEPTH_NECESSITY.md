# D1：增长前缀下的必要深度、首达与精度边界

**原题：** B3.4、B3.6。**原子项：** NECESSITY-GROWTH；继承 S-TAIL-FIXED。先读 `00_COMMON.md`。

## 要配对的对象

对同一固定系统、实际 $G$、物理目标、前缀、容差和原路径，配对充分层数与必要层数。区分：

| 对象 | 定义 |
|---|---|
| 规定层 | 原给定 $L(T)$ 的实际误差 |
| 首达 | $D_T(\epsilon)=\min\{L:\|r_T^{(L)}\|\le\epsilon\}$ |
| 全尾 | $n_T(\epsilon)=\min\{l:\sup_{j\ge l}\|r_T^{(j)}\|\le\epsilon\}$ |
| 固定点层面 | $r_T^*$ 与容差的大小关系 |

首达可早于全尾，实际误差随层数可能振荡。原物理残差保留固定点误差。

## 已得 source 全尾定理

固定非恒定轨道、非恒零物理输出、任意实际 $G$ 与算术。当
\[
|\log\epsilon_T|=o(T),\qquad \|r_T^*\|=o(\epsilon_T)
\]
时，正鞍点测试 $J_l$ 给出
\[
n_T(\epsilon_T)=\min\{l\in I_T:J_l\le\epsilon_T\}+O(1),
\quad n_T/T\to c_*.
\]
核心接口为
\[
\max(\|g_T(l)\|,\|g_T(l+1)\|)
\asymp\sup_{j\ge l}\|g_T(j)\|\asymp J_l,\qquad
r_T^{(l)}=r_T^*+(-1)^lg_T(l).
\]
固定正容差包含在内。若压力与其导数的两项 discrepancy 都为 $O(1)$，则
\[
n_T(\epsilon)=
\begin{cases}
c_*T-(k+1)\log T/(2t)+O(1),& k\ \text{偶},\\
c_*T-(k+2)\log T/(2t)+(\log\log T)/t+O(1),& k\ \text{奇}.
\end{cases}
\]
$t>0$ 是压力优化点，$k$ 是物理入口阶数，$I_T$ 取源稿定义。次指数逆除数足以保证两项有界 discrepancy；首阶比例不需该额外假设。常值轨道按其自身分支处理。

## 已得 matched row 首达及固定前缀分类

每个固定 $\epsilon>0$，$D_T(\epsilon)$ 最终有界。令
\[
f_L=(I-A_{\rm Haar})^Ly,\qquad
U_K=\max_\theta\min_{0\le L\le K}\|f_L(\theta)\|.
\]
已有
\[
\min\{K:U_K\le\epsilon\}
\le\limsup_TD_T(\epsilon)
\le\min\{K:U_K<\epsilon\}.
\]
避开可数等号集时两端相同；等号夹界可跨多个整数。每个固定前缀的物理指数多项式、固定点 floor 与重特征值分类已审。

source 永久精确终止层为 $\max(0,T-s)$，首个非零物理标签 $s\in\{1,2\}$；孤立提前相等另行保留。

## 第一处缺口与执行

1. 制作“算法 × 精度 × 首达/规定层/全尾 × 原路径”的覆盖表。
2. 处理未覆盖的首达、临界单层、等号及缩小容差分支。
3. 重点显式处理容差仅与 $\|r_T^*\|$ 同阶、以及其附近抵消的情形。
4. 从 S1、Q1、P1 引入已审结论，给相同对象上的必要与充分配对。
5. 原题所有分支完整覆盖后，主控才关闭父题。

固定正容差 matched row 首达、source 已审全尾定理继续继承。若提出超出原题的新精度域，明确标记为可选扩展。

## 双审重点

$O(1)$ 定位不代表精确有限整数答案。相邻层差须有一致展开，不能直接相减两个无关联误差项。保留首标记 $y_i-r_i^*$；解析零阶无法一般由有限精度扫描决定。零输出、常值、等号和 floor 分支逐项检查。

## 起始原件

- `C/run08/tail/finite_depth_v01.md`，式 (1)–(5) 和同版审稿。
- `C/Bdepth_firsthit/physical_first_hit_v02.md` 及容差章节。
- `C/integration/BMATCHED_FIRST_HIT_ACCEPTANCE_v01.json`。
- `C/Bpropagation_run06/fixed_prefix_depth_classification_v01.md`。
- `C/integration/B_MATCHED_FIXED_PREFIX_ACCEPTANCE_v01.json`。
- `C/Bnecessary/physical_termination_v01.md`。
- 原 B 任务卡 §7.4、§7.6。

**任务完成：** 剩余原深度与匹配义务获得完整分类和双审，旧定理与新域共同覆盖原问题。
