# Q1 第 31 阶近似源证书给出的谱尾与半窗上界

## 对象与一般估计

沿用固定立方双频、实际混合核、未归一化的 \(d\pi=bd\,dm\) 和真实第一输出 \(y_1=P\bar U_1\)。记实际 Haar 行算子为 \(A=PP^*\)，满足 \(0\le A\le I\)。设 \(g\in\mathcal H=L^2(\pi)\) 是对同一个实际最小 Fock 源的近似，且
\[
\|g\|_{\mathcal H}\le R,\qquad \|\bar U_1-P^*g\|_{\mathcal F}\le\varepsilon .
\tag{1}
\]
记 \(\nu_1\) 为 \(y_1\) 在 \(A\) 下的谱测度，即 \(\nu_1(B)=\|E_A(B)y_1\|_{\mathcal H}^2\)。则对每个 \(0\le\lambda\le1\) 和每个整数 \(j\ge1\)，
\[
\nu_1([0,\lambda])^{1/2}\le\varepsilon\sqrt\lambda+R\lambda ,
\qquad
\|(I-A)^j y_1\|_{\mathcal H}
 \le \frac{\varepsilon}{\sqrt{2ej}}+\frac{R}{ej}.
\tag{2}
\]

证明如下。按实际源写
\(y_1=P(\bar U_1-P^*g)+Ag\)。对 \(E=E_A([0,\lambda])\)，有
\(\|EP\|^2=\|EAE\|\le\lambda\)、\(\|EA\|\le\lambda\)，故获得第一个界。对 \((I-A)^j\)，谱演算给
\[
\|(I-A)^jP\|^2\le\sup_{0\le t\le1}t(1-t)^{2j}\le(2ej)^{-1},
\qquad
\|(I-A)^j A\|\le\sup_{0\le t\le1}t(1-t)^j\le(ej)^{-1}.
\]
两次使用三角不等式得 (2)。这些估计保留同一个实际 \(P\) 与物理权重。

## 第 31 阶数据与真实对数深度半窗

[第 31 阶完整 Fock 尾推论](cobalt_attenuated_nodes_31_v01/fock_corollary_v01.md)给出满足式 (1) 的一组常数
\[
R=0.741,\qquad \varepsilon=4.55\times10^{-8}.
\tag{3}
\]
它来自该阶 \(x=1\) 的两个实际扇区、头部投影和第 33 阶起的完整奇尾。式 (2) 代入 (3) 后直接给实际低谱质量和 Haar 层的两项上界。

对原 matched row，保留真实对角驱动、每前缀零预测和单位增益。固定 \(c>0\)，取 \(L(t)=\max(1,\lfloor c\log t\rfloor)\)，令 \(E_{c,1}(T)\) 和 \(E_{c,\mathrm{vec}}(T)\) 分别为整数半窗 \([\lceil T/2\rceil,T]\) 上第一坐标绝对误差和双输出欧氏误差的最大值。记 \(H_T=\log\log T/\log\log\log T\)。则对全部充分大的整数 \(T\)，有
\[
E_{c,1}(T)\le E_{c,\mathrm{vec}}(T)
\le C_c H_T\left(\frac{4.55\times10^{-8}}{\sqrt{\log T}}
                    +\frac{0.741}{\log T}\right)
+C_c\left((\log T)^{-2}+\frac{(\log T)^2}{\sqrt T}\right).
\tag{4}
\]
其中 \(C_c\) 及起始阈值可依赖原固定系统、权重和 \(c\)。

证明沿用[已审的实际半窗接口](director_distance_to_physical_window_v01.md)。联合反射与平面交换给第二真实坐标的 Haar 层范数至多第一坐标的固定倍数。原半窗稿式 (3) 将 Haar 范数变成点值范数，因子至多 \(C M(j)\)，\(M(j)=\log j/\log\log j\)，另有 \(O(j^{-2})\)。在半窗上 \(j=L(t)=c\log T+O_c(1)\)、\(M(j)\) 与 \(H_T\) 同阶。真实逐槽比较式 (8) 保留 \(O(j/t+j^2/\sqrt t)=O_c((\log T)^2/\sqrt T)\) 的误差。代入 (2)、(3)，取固定双坐标范数与半窗最大值，即得 (4)。

## 范围与版本

式 (2) 可用于任何在原物理范数下满足 (1) 的逼近元。式 (3) 的一个固定预算证书降低了式 (4) 中半阶项的显式前因子，并保留一阶项。实际判定 \(\sigma>1/2\) 或证明全大预算正幂距离率仍需要同时让 \(\varepsilon\) 衰减的一族逼近元。新推论待同版独立复核。

| 冻结输入 | SHA-256 |
|---|---|
| [第 31 阶完整 Fock 残差界](cobalt_attenuated_nodes_31_v01/fock_corollary_v01.md) | 234970beeed13591d5a6d649e6a3797d66de3fe38fa87d2945cd2c72039d7a0f |
| [实际核的距离率接口](director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| [真实半窗接口](director_distance_to_physical_window_v01.md) | 0d75e7d8b779b1d131754042432b809498fa839231f574acd4d3f2ca99fa4c43 |
| [真实半窗接口独立回执](distance_to_physical_window_independent_review_v01.md) | 0b1e9ef8eba58c95c1e48d3b6d2b5e5cd2b6ed64528b0e1ec3adfbc55d751346 |
