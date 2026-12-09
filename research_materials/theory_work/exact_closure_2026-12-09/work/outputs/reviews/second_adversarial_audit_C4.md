# C4.1–C4.5 独立对抗审查

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。作者 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。审稿人未参与上述推导。冻结清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，实际校验 268 个冻结文件通过。

| 冻结问题 | 原合同 SHA-256 |
| --- | --- |
| C4.1 | 9da5fe8661b9d144310e4cfe8b90a3ebbef0ad9bdf0c789bdb9a184e0cef1436 |
| C4.2 | 9d07736ab67e1b1e62e49a64ea90bf025d7d03c7e251fac5d1fb0182ac0616de |
| C4.3 | 44082807862958c71bb52e701dd0f1c9bad9cbd823a31ea92c517e433e3e19d4 |
| C4.4 | 2a92d396fb2213f10222e5c24e6f7c92c27c7c14ae73e51e91aaa9d96596696a |
| C4.5 | 7aa8893dd2ce3770fc35c1d5f437c65a91d2f3d78267158481865bbdf6abefe3 |

## C4.1 一次投影及真实物理 Gap，PASS

$j=2n+1,2n+2$ 分别给 $(2n+3/4)/\rho$、$(2n+9/4)/\rho$，$n$ 从零起，首壳不包含原点。实相邻状态维数为偶数，一次角提取单独在整数 $p\ge1$ 成立。设 $R_k=(e\cdot w)(w\cdot w)^k$。乘 $w\cdot w$ 对应的 Fock 伴随是 $\Delta$，且 $\Delta R_k=4k(k+p/2)R_{k-1}$，得到权重 $4^k k!(p/2+1)_k$。独立检查 $k=1,e=e_1$，单项式平方和为 $3!+(p-1)2!=2p+4$，恰为 $4(p/2+1)$。

对一般正交于所有壳特征的 $h$，球面一次角平均作用于奇次齐次项。高斯半径矩 $\mathbb E R^{2k+2}=p2^k(p/2+1)_k$，高斯分部积分再配合多项式矩提取，给系数 $\langle h_{2k+1},R_k\rangle/\|R_k\|^2$。用 Cauchy–Schwarz 对 Fock 尾和给固定球面上一致收敛，可合法交换壳面积分。所得 $F$ 保留 $F(0)=\langle h,L_e\rangle$，且范数不增。反向提升任意可行 $F$ 为 $L_e(w)F(w\cdot w)$。这两步得到对偶上确界等式。旋转对称使每个单位读出方向的缺口相同，逐实际读出行平方求和正好乘 $\|BG^{-1/2}\pi_1\|_{\rm HS}^2$。

## C4.2 右半平面密度和严格两侧，PASS

两列正弦零点的步长均为 $2/\rho$，平移差为 $3/(2\rho)$。第二因子的额外正零点 $1/(4\rho)$ 在合法零化构造中允许。两列无重叠，$|Z_\rho(0)|=\sqrt2/4$。低密度侧用 $|Z_\rho(s)|\le e^{\pi\rho|\operatorname{Im}s|}$，在 $\pi\rho<\tau<1/2$ 上取 Cauchy 半径 $k/\tau$，与真实径向权重相乘后有几何底 $4\tau^2<1$。

超临界侧重推 Green 公式的两个符号和系数。$v(z)=\operatorname{Re}(1/z-z/R^2)$ 在右半圆环非负。以 $v\partial_n u-u\partial_n v$ 积分，内挖完整零点小圆给 $-2\pi m_z v(z)$。外圆的 $-\partial_n v=2\cos\theta/R^2$，弧长乘 $R$ 后再除 $2\pi$，为 $1/(\pi R)$。虚轴法线向左，$-\partial_n v=t^{-2}-R^{-2}$，除 $2\pi$ 后是 $1/(2\pi)$。虚轴若有零点，半圆内 $v=O(r)$、$\partial_n u=O(1/r)$，而 $u=O(1+|\log r|)$，两项弧积分都趋零。固定内圆避开原点邻域零点，贡献对 $R$ 有界。取 $R$ 避开零点模长。

沿虚轴以 $u(it)\le C+|t|/2$ 估计，两条半轴各贡献半个 $\log R$，外圆项由于 $1/R$ 因子仅 $O(1)$。原两列每列密度 $\rho/2$，合起来 $\sum_{s_j<R}(1/s_j-s_j/R^2)=\rho\log R+O(1)$，因为 $1/s_j-\rho/j$ 可绝对求和，后项总量有界。额外右侧零点只能增加非负左端。比较得 $\rho\le1/(2\pi)$。严格超临界由此排除有非零常数项的有限径向范数见证。Green 公式本身在等号处没有给唯一性。

## C4.3–C4.4 临界、真实 Gap 与全尾，分别 PASS

第一因子的负零点为 $-b_m=(3/4-2m)/\rho$。它们都是简单零点，和两列所需正零点互异。消去前 $J$ 个负零点后，可去奇点填补为整函数，$F(0)=1$。双正弦本体没有 sinc 自带的 $R^{-1}$。在 $\rho\le1/(2\pi)$，大圆界是 $C R^{-J}e^{R/2}$，故 Cauchy 半径 $2k$ 给加权系数平方上界的幂为 $d+1-2J$。$d=\lceil p/2\rceil$、$J=\lceil(d+3)/2\rceil$ 使其至多 $-2$。对 $k\ge K$ 从 $K-1$ 积分界住全尾，前 $0\le k<K$ 用共同半径 $2K$，两部分无遗漏。证书给单位物理读出平方缺口的下界 $1/U$，实际目标乘平方 HS 能量。任意 $0<\rho\le\rho_*$ 都有可用有理下界，临界例用 $7/44<1/(2\pi)$。

独立程序重算了三个参数区和六个有理样例的有限项、全尾项及倒数，也核验了两份证书与证明字节的绑定。作者检查器只读实跑一致。有限壳投影的平方残差按勾股递减至无限缺口，因而给无限缺口的上界，正下界由见证给出。零目标在三段恒为零，超临界的新结论是一次目标覆盖。[独立算术入口](second_adversarial_check.py)

## C4.5 同一静态空间的独立重启，PASS

每个 $q_j>0$ 和球面概率全支撑，使壳上任意邻域有正概率。半径严格增且趋无穷，壳并集局部有限且闭。归一化 Fock 特征连续，任一壳点的像属于特征分布支撑，特征分布支撑也包含在这些像的闭包内。逐点乘非零的归一化因子保持闭线性张成。逆白化给一对真实初状态，标签为同一个 $BG^{-1/2}w$。

实际误差乘序为 $E_N^*=P_N\cdots P_1 W_g^*$。在 $S_\rho$ 上使用已审 C0 的单位方向 i.i.d. 强收敛，同一概率一事件适用于所有目标行。也可从可分空间的可数稠密集和投影收缩得到共同事件。$S_\rho^\perp$ 保持恒等，固定 HS 初能量支配期望，无需径向矩。以首壳概率 $q_1$ 为例，前 $N$ 抽全落首壳的概率是 $q_1^N$，该事件上的误差至少为该有限壳的平方缺口。这说明全支撑本身无法给出对权重族统一趋零的均方上界。确定顺序仍应单独验有序乘积的目标强极限。引用的抽象长期 Gram 障碍仅作用于其原域。[C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)

## 实际受审版本与复算

| 路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C4.md](../theory/C4.md) | 779ef79603dfceff3d53adbbe95906943be87e00887d53ab9f9a2bb9283420a9 |
| [outputs/theory/C4_critical.md](../theory/C4_critical.md) | 84327517763442314a87df1c38654a02e15c2bf2b39b224dcdfc0d8d9f33fe46 |
| [outputs/theory/C4_dynamic_bridge.md](../theory/C4_dynamic_bridge.md) | f21efc7b987dde6b9f7b7e48222428ca61a4edda3284159951929caebf03aa72 |
| [outputs/theory/C4_established_shells.md](../theory/C4_established_shells.md) | 81f04bf2c693d18a3837880c80f0a45b17b19b4ebe464f2ddd4a4a4e78f713e6 |
| [outputs/theory/C4_irregular_regions.md](../theory/C4_irregular_regions.md) | 8e2531267769128f2cdc2953ee0f0a9297fae6a1fe8c3902119031596c6f28e1 |
| [outputs/theory/C4_radial_interface.md](../theory/C4_radial_interface.md) | 77a40257552e2170bae76d61b740af5197621df8f51eee445d7f113246bb78d0 |
| [outputs/checks/C4_certificates.py](../checks/C4_certificates.py) | 6a32bea99ec2b500d1041ef8e88c3c89386c80152bbc39d626837b3a407710c9 |
| [outputs/checks/C4_gap_certificates.json](../checks/C4_gap_certificates.json) | 5c8e4539b516e6b769a079616b67211ae5198471ceeb99b00d10678016d2d713 |
| [outputs/checks/C4_phase_partition.json](../checks/C4_phase_partition.json) | 32db06f2ec2d43a60462b0de8ce1c6e59a95af69cccde1e537a71bd454e6c163 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/reviews/second_adversarial_check.py](second_adversarial_check.py) | 7a0a6a3d135c2e2b25f044c47737628b9c4d2a8adab5bd768be587a090c458b2 |
