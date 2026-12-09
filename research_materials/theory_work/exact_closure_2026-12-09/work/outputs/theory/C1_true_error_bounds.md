# C1.X.3 单位盘真实二阶误差的可复算界

数学作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。Director 在此登记注册主入口，分析证明和复算保持在作者的 [实际误差正文](C1_actual_error.md)。

固定 $A_1=0,A_2=-1,G=I_2$、相邻初态单位盘均匀独立重启、物理目标 $W_g=[0,-1]\pi_1$，零初值、先预测后揭晓唯一真实标签、单位增益。对每个样本数 $n\ge0$ 和 Fock 总次数截断 $M\ge1$，设 $b_n$ 是原归一化特征投影到低阶后，使用压缩收缩矩阵 $I-\Pi_{\le M}\nu\nu^*\Pi_{\le M}$ 的实际有限迭代平方均值。令 $\delta^2=(M+2)/[(M+1)(M+1)!]$，则
$$
b_n-n(n-1)\delta^2\le a_n\le b_n+(2n^2-n)\delta^2 .
$$
真实递推为 $\mathcal T(Q)=\mathbb E[P_w Q P_w]$。各路径上尾块的范数至多 $n\delta$，尾块回流到低阶误差累计至多 $n(n-1)\delta^2/2$。低阶平方、尾部平方、径向积分与逐运算外向取整的证明见作者正文。均值算子的 Jensen 下界是独立接口。

按角频分块的 [证书生成器](../checks/C1_true_first_hit.py)、[有理区间](../checks/C1_true_first_hit.json) 与实坐标的 [交叉检查器](../checks/C1_true_first_hit_real_check.py) 都使用同一真实目标和计算阶。两套程序均由数学作者编写。非作者逐式审查与对抗审查另登记。
