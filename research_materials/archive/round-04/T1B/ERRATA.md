# T1-B 勘误（按 T1REV 修正）

本目录的 `statement.md` / `proof.md` 已并入以下修正；`results.json` 与 `counterexamples.py` 未改（其结论不受影响）。

## C-01：引理 L-4 的等号情形

**原文（错误）**：由 $\|z_1\|=\|P_1z_0\|=\|z_0\|$ 得 $z_0\in\ker(I-P_1)=\operatorname{span}\{\nu_1\}$，即 $v\parallel\nu_1$。

**更正**：$\ker(I-P_1)=\nu_1^{\perp}$（$\operatorname{span}\{\nu_1\}$ 是 $\ker P_1$）。等号 $\|P_1z_0\|=\|z_0\|$ 等价于 $z_0\perp\nu_1$，故 $z_1=P_1z_0=z_0$。归纳得 $z_k=z_0$ 且 $z_0\perp\nu_k$ 对一切 $k$；又 $z_0=v\in V$，故 $z_0\in V\cap V^\perp=\{0\}$，与 $\|z_0\|=1$ 矛盾。

**结论不变**：$\rho<1$。修法与 Haller–Szwarc 2005 p.124 的经典论证同构。

## S-06：命题 6.1 的"当且仅当"

**原文**：$\Delta=\|W_g(I-P_V)\|^2\iff Q_N^*w_k\to P_{V^\perp}w_k$。

**更正**：充分方向成立；必要方向只比较范数，缺弱收敛 $Q_N^*w_k\rightharpoonup P_{V^\perp}w_k$（弱收敛 + 范数收敛 ⇒ 强收敛）。故正文只能写充分方向，或标 `conditional`。本包未构造反例，也未补该行论证（见 `OPEN_QUESTIONS.md` B5）。
