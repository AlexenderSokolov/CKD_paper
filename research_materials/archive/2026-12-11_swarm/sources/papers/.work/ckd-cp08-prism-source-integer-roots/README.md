# D1 固定二周期 source 的整数零点认证

固定反相二周期 $x_{t+1}=x_{t-1}$、$(x_0,x_1)=(1,-1)$、$G=(\log2)I_2/4$。同一系统在所有前缀使用相同的 $q=1/2$。从零预测和单位增益出发，末槽只使用 $T-1$ 个过去标签。原冻结输入为 `6004e0199e28be877ad0c91f58640f66c2473783`。有理递推对照复用 `011ef92e0a26a7b971dee55ca14b30db904d6870` 的原精确程序。

令 $n=T-1=2m+\epsilon$、$\epsilon\in\{0,1\}$，并写 $r^{(L)}_T=(-1)^n s_{n,L}$。真实 source 递推给

$$
s_{n,L}=[z^n]\frac{1}{1-z}\sum_{\ell=0}^L
          \left(\frac{z/2-z^2}{1-z^2}\right)^\ell .
$$

在第 $\ell$ 项展开分子，系数中的二项式为 $\binom{m+\ell+\lfloor(\epsilon-\ell-h)/2\rfloor}{\ell}$。负系数下标只会使二项式上参数落到 $[0,\ell-1]$，因此这一表达式对所有 $m\ge0$ 成立。令 $P_{\epsilon,L}(m)=2^L L!s_{n,L}$。其首项系数为 $(-1)^L$，且有整数系数递推

$$
P_{\epsilon,L}=2L P_{\epsilon,L-1}
+\sum_{h=0}^L (-2)^h\binom Lh
 \prod_{u=0}^{L-1}\left(m+L+\left\lfloor\frac{\epsilon-L-h}{2}\right\rfloor-u\right).
$$

乘以首项符号使多项式首一。首一多项式的全部非负整数根至多为 $B=1+\max_{j<L}|[m^j]P|$，这是由几何和直接导出的 Cauchy 界。若某素数上无模根，即排除全部整数。否则选择一个模根全为单根的素数 $p$。对模 $M=p^k$ 的根 $u$，下一位 $d$ 唯一满足

$$
d\equiv-\frac{P(u)}{M} P'(u)^{-1}\pmod p,
\qquad u_{\mathrm{new}}=u+dM .
$$

逐位提升到模数大于 $B$，再精确代入剩余代表。若前 12 个素数均无法使用，取原多项式的无重根部分后选素数，保留全部根。日志逐个记录模根与提升上界。这对每个已证实的层数和奇偶分支覆盖任意大 $T$。

主检查范围为 $3\le L\le128$ 的 252 个奇偶多项式。以 $L=1,2$ 的已知零点校准根认证，并在前 20 个物理槽对照每层多项式和真实递推。更深层的无限域仍待判断。从仓库根运行 `python -B .work/ckd-cp08-prism-source-integer-roots/check_integer_roots.py`。
