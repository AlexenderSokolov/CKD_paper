# STOP — 被推翻的候选：T2 §4(3) 的 $\kappa$ 变异度正下界

**范围（重要）.** 本文件只停止**一个**子命题：T2 §4 "要证三件事" 的第 (3) 条，
即"依赖 $\kappa_t$ 变异度的显式正下界"。T3 的**中心命题**——有限周期上
$h_t=\kappa_t y_t$ 的可实现性判据——**成立并已在 `proof.md` 完整证明**（定理 1–3、3′、4、5）。
因此本文件不是宣布 T3 失败，而是按任务要求"若命题不成立，明确写出反例并 STOP，不得强行保留"，
停止这一条**不能被证明且确实为假**的分支。

---

## 1. 被检验的命题（逐字量词）

> **$(P_3)$** 存在常数 $c>0$，只依赖
> $\rho_\kappa:=\max_t\kappa_t/\min_t\kappa_t$ 与周期 Gram 阵 $G$ 的条件数
> $\operatorname{cond}(G)$，使得对**一切**有限周期实例
> $(P,\ (\varphi_t)_{t=1}^P,\ (\kappa_t),\ (y_t=B\varphi_t))$，都有
> $$
> \frac1P\sum_{t=1}^P\frac{\|r_t\|^2}{\kappa_t}\ \ge\ c\,\|B\|_{\mathrm{op}}^2 ,
> $$
> 其中 $r_t$ 是 raw CKD 的周期稳态残差。

量词结构：$\exists c=c(\rho_\kappa,\operatorname{cond}G)>0\ \ \forall$ 实例 $\ \cdot$。

---

## 2. 显式反例（精确有理数，可复跑：`counterexamples.py` CE-02 / CE-05）

**数据.**
- 轨道：$x_{t+1}=-x_t-x_{t-1}$，$(x_0,x_1)=(1,2)$，$p_t=(x_t,x_{t-1})$，$P=T=3$；
- 核：仿射核 $K(p,q)=1+p^\top q$，$\varphi_t=(1,p_t)\in\mathbb R^3$，$d=1$；
- $p_1=(2,1),p_2=(-3,2),p_3=(1,-3)$；
- $y_t=x_{t+1}=(-3,1,2)=B\varphi_t$，$B=(0,1,-1)$；
- $\kappa_t=1+\|p_t\|^2=(6,14,11)$，**非常数**；
- $h_t=\kappa_ty_t=(-18,14,22)$。

**计算.**
- $\operatorname{rank}\Phi_P=3$（$\det=21\ne0$），故 $N_P=\{0\}$、$h\in\operatorname{ran}\mathrm{Ev}_P$；
- 定理 2 给出 $r=(0,0,0)$，故 $(P_3)$ 左端 $=\frac13(0+0+0)=0$；
- $\|B\|_{\mathrm{op}}^2=\|B\|_2^2=0^2+1^2+(-1)^2=2>0$；
- $\rho_\kappa=14/6=7/3$；$G=\begin{pmatrix}6&-3&0\\-3&14&-8\\0&-8&11\end{pmatrix}$，
  特征值 $3,7,21$，故 $\operatorname{cond}(G)=21/3=7$。

**结论.** 对**任何** $c>0$，$(P_3)$ 在该实例上要求 $0\ge 2c>0$，矛盾。
反例只用一个实例，就使"对一切实例"的量词失败，且 $\rho_\kappa=7/3$、$\operatorname{cond}(G)=7$
都是有限、温和的值，不能靠"$c$ 在该处退化为 0"规避（$c$ 只依赖这两个量，
而这两个量在该实例上固定且有限）。

---

## 3. 被推翻的确切量词

被推翻的是 $(P_3)$ 中的**全称量词**：

> $\forall$ 实例 $\bigl[\text{左端}\ge c(\rho_\kappa,\operatorname{cond}G)\|B\|^2\bigr]$

在 $c>0$ 固定后，存在一个实例使不等式反向（左端 $=0<$ 右端 $=2c$）。
等价地，**不存在**只依赖 $(\rho_\kappa,\operatorname{cond}G)$ 的**正**常数下界。
若把 $c$ 放宽为 $c\ge0$，命题空洞（$c=0$ 恒成立），没有任何内容。

**没有被推翻的：**
1. 可实现性判据 $h\in\operatorname{ran}\mathrm{Ev}_P\iff Q_\kappa B^\top=0$（定理 1，真）；
2. 实例级正下界 $\|r\|_F\ge\operatorname{dist}_F/\sigma_{\max}(M_N)$（定理 3，真）；
3. 依赖 $\kappa$ 变异度的**上界** $\operatorname{dist}_F\le\|\kappa-\bar\kappa\|_\infty\|\Phi\|_2\|B\|_F$（定理 3′(i)，真）；
4. 修正后的下界 $\|r\|_F\ge\sigma_{\min}^+(Q_\kappa)\delta_B\|B\|_F/\sigma_{\max}(M_N)$（定理 3′(ii)，真；
   $\delta_B$ 是 $B$ 在 $\operatorname{row}(Q_\kappa)$ 上的投影比例）。

---

## 4. 为什么停止而不是修补

1. **不得事后修改问题.** $(P_3)$ 的原意是"残差被 $\kappa$ 变异度从下方控制"。反例表明控制方向
   只能是**上界**：$\kappa$ 的变异越大，残差**至多**越大；但 $B$ 可以落在 $\ker Q_\kappa$ 里，
   使残差为 0，与 $\kappa$ 变化多大无关。把"下界"改成"上界"或"依赖 $\delta_B$"是**改变研究对象**，
   任务明确禁止用它换取正面结论。
2. **不得改写为加权最小二乘.** 参数递推确实是行重标度 Kaczmarz（`statement.md` §6），
   这已作为 novelty 限制记录；用它替换原对象会掩盖"预测残差"与"Kaczmarz 残差"差 $\kappa_t$ 因子
   这一实质区别。
3. **任务规定.** "若命题不成立，明确写出反例并 STOP，不得强行保留。"
   该子命题不成立，故停止；T3 的其余部分（真命题）照常交付。

---

## 5. 若要复活这一方向，最小合法修补

只能**加假设**，且必须在陈述中显式写出，不能偷偷把 $c$ 变成 $B$ 的函数：

> 若 $B\notin\ker Q_\kappa$（等价地 $h\notin\operatorname{ran}\mathrm{Ev}_P$），则
> $\|r\|_F\ge\sigma_{\min}^+(Q_\kappa)\delta_B\|B\|_F/\sigma_{\max}(M_N)>0$。

这不是"$\kappa$ 变异度的函数"，而是"$\kappa$ 加权矩在 $B$ 上的投影"的函数；
它的正性恰是定理 1 的判据。是否把它写进正文，见 `signoff_questions.md` Q4。

---

## 6. 一句话

**$(P_3)$ 假：仿射核 $9/7$ 实例（$P=3$，$\kappa=(6,14,11)$，$B=(0,1,-1)$，$r\equiv0$）
使"$c(\rho_\kappa,\operatorname{cond}G)\|B\|^2$ 正下界"对每个 $c>0$ 失败。该分支停止；
可实现性判据与非消失边界仍成立，见 `proof.md`。**
