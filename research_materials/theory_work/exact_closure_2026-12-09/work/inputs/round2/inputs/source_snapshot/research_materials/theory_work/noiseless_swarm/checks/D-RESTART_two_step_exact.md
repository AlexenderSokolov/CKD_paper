# 均匀圆盘重启的前两步矩

取 $d=1$、$B=(0,-1)$、$G=I_2$、$R_0=1$。每条观测都从独立的均匀单位圆盘初态 $(x_t,x_{t-1})$ 取得真实标签 $Y=-x_{t-1}$。使用原 source 更新和同一完整目标 $W_g$。本算例检验一次目标经过协方差是否仍沿原方向，以及前两步均方误差的关系。

记 $g=W_g^*1$，则 $\|g\|=1$。对独立初态 $U,V$，令 $\nu_u=\phi(u)e^{-\|u\|^2/2}$、$b(u)=\langle g,\nu_u\rangle$、$k(u,v)=\langle\nu_u,\nu_v\rangle$。记 $\mathsf C_\mu=\mathbb E[\nu_U\otimes\nu_U]$ 和 $A_N=\mathbb E\|W_N-W_g\|_{\mathrm{HS}}^2$。从初始残差 $g$ 投影一次会损失 $b(U)^2$，第二次损失 $(b(V)-b(U)k(U,V))^2$。依次展开得

$$
\begin{aligned}
c&=\mathbb E[b(U)^2],\
t&=\mathbb E[b(U)b(V)k(U,V)]=\langle g,\mathsf C_\mu^2 g\rangle,\
j&=\mathbb E[b(U)^2k(U,V)^2],\
A_1&=1-c,\qquad A_2=1-2c+2t-j.
\end{aligned}
$$

$t-c^2=\|\mathsf C_\mu g-cg\|^2$ 衡量协方差作用后落在原目标方向之外的平方范数。同一初值的 $A_0=1$，所以 $A_1^2-A_2$ 给出把单步残差比例直接套用两次时的差值。

## 连续分布的积分

平方半径 $s=\|U\|^2$ 与 $z=\|V\|^2$ 独立均匀于 $[0,1]$，方向独立均匀于单位圆。设方向夹角为 $\theta$，对保留夹角的整体旋转取平均时，$U_2V_2$ 的平均为 $\sqrt{sz}\cos\theta/2$，$U_2^2$ 的平均为 $s/2$。写 $M_k(a)=\int_0^1 s^k e^{-as}\,ds$。将 $e^{x\cos\theta}=e^{(x/2)e^{i\theta}}e^{(x/2)e^{-i\theta}}$ 展开并取角平均，得到

$$
c=\frac12 M_1(1),\qquad
t=\sum_{k\ge0}\frac{M_{k+1}(1)^2}{2^{2k+2}k!(k+1)!},\qquad
j=\sum_{k\ge0}\frac{M_{k+1}(2)M_k(1)}{2(k!)^2}.
$$

其中 $t$ 的角平均来自 $\sqrt{sz}\cos\theta\,e^{\sqrt{sz}\cos\theta}/2$，径向指数为 $e^{-s-z}$。$j$ 的角平均来自 $s e^{2\sqrt{sz}\cos\theta}/2$，径向指数为 $e^{-2s-z}$。一次更新的独立积分校验为 $A_1=1/2+e^{-1}$。

## 精确包络与复现

对 $e^{-as}$ 的 20 阶、21 阶 Taylor 多项式乘以 $s^k$ 并逐项积分，得到 $M_k(a)$ 的有理数上下界。Taylor 余项的符号给出两侧的方向。两个正项级数各计算前八项。用 $M_k(a)\le1$，尾项系数的相邻比在 $t$ 和 $j$ 中分别至多为 $1/8$ 和 $1/4$，所以首个省略系数乘相应的几何级数即为尾界。

[核验脚本](check_restart_moments_exact.py)用 Python 标准库分数完成所有不等式，输出时用整数运算把区间端点向外取整。日志给出 $A_1$、$A_2$、$t-c^2$ 和 $A_1^2-A_2$ 的包络，适用范围是这个连续重启分布下的前两次更新。

从仓库根目录运行 [run_restart_moments_exact.sh](run_restart_moments_exact.sh)，Windows 可直接执行

```powershell
python -B research_materials/theory_work/noiseless_swarm/checks/check_restart_moments_exact.py
```
