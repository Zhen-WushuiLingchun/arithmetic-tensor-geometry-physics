# 误差换通过率的斜率（短札记，待独立审读）

沿用 [实验与记号](relay-border.md)，固定 $n\ge2m\ge4$，$r=n-m$，$R=mr$。单次控制投影且两支各归一，$p_\varepsilon$ 为 $F\ge1-\varepsilon$ 时的最大通过率。候选结果为
$$\lim_{\varepsilon\downarrow0}p_\varepsilon/\varepsilon=n^2/[4(m^2-1)].$$

**上界。** 将 $X=H+W$ 缩放到最接近 $I$，写 $X=I+E$，$\delta=\|E\|_F=\sqrt{D(1-F)}$，$\|X\|_F^2=DF$。按 $B$ 核内的 $r$ 维空间及其正交补分块（补在前），$W=[C,0;Y,0]$，其中 $C=(B_0\otimes G_0)S,Y=(B_0\otimes G_1)S$，$B_0$ 方形，$G_1$ 有 $r$ 行，$S$ 交换两格。$H$ 右下块 $I+E_{22}$ 已用完 $mr$ 个秩，故 Schur 补为零，$I-C=-PY+Z$，$P=E_{12}(I+E_{22})^{-1}$，$Z=PE_{21}-E_{11}$，$\|P\|_F,\|Z\|_F\le\eta=\delta/(1-\delta)$。当 $\eta<1$，$B_0$ 必单射（否则在第二格放核向量），$G_1$ 也单射（否则在第一格放单位核向量 $u$，选单位 $v$ 使 $B_0v\perp u$），两者均由等式在该单位乘积向量上矛盾而得。

取奇异基 $B_0 v_j=b_j e_j,\ G_1 u_i=g_i f_i$。将等式作用到 $u_i\otimes v_j$，除 $b_jg_i$，在 $i,j$ 上取平方和根。右边至多 $\eta+\eta\sqrt{A}$，其中 $A=\sum(b_jg_i)^{-2}$，因为 $e_j\otimes f_i$ 正交归一。左边平方至少
$$L=\sum_{i,j}(1-|\langle e_j,u_i\rangle|^2/m)/(b_jg_i)^2.$$
确实，对每个 $i$，将 $u_i\otimes v_j/b_j$ 在 $j$ 上排起来，用 $e_j\otimes w$ 一起拟合。最优的 $w$ 为 $\sum_j\langle e_j,u_i\rangle v_j/(mb_j)$，用 $G_0u_i$ 不会更好。故 $(1-\eta/\sqrt{1-1/m})\sqrt L\le\eta$。$L$ 中的分子权重行列和同为 $m-1/m$。对 $1/(xy)$ 用加权 Jensen，$x=b_j^2,y=g_i^2$，得 $L\|Y\|_F^2\ge m^2(m^2-1)$。从而 $\delta\|W\|_F\ge m\sqrt{m^2-1}(1-o(1))$。由三角不等式及 $p\le DF/(\|H\|_F+\|W\|_F)^2$ 即得上界。

**取极限。** 分成三块，前两块各 $m^2$ 维。$W$ 只第一块列非零，为 $(S/m,tS,0)^T$。令 $A_0=I-S/m$，$H=[A_0,-A_0S/t;-tS,I]\oplus I_{m(r-m)}$，上块行可由下块行得到（上块行是下块行左乘 $-A_0S/t$），秩正好 $mr$。$H+W$ 相对 $I$ 只多一块 $-A_0S/t$，故 $1-F=(m^2-1)/(Dt^2+m^2-1)$。给定小正误差让它取等，$\|H\|_F,\|W\|_F\sim mt$，按模长平方根分光即达斜率。$(2,4)$ 的极限为 $4/3$，对照 $C=S$ 时的一。见 `checks/check_border.py` 06g。与精确阶梯同样不主张优先权。

## 可以直接用于运行次数的有限界

写 $k=m^2-1,\ g=m\sqrt{k},\ c=\sqrt{1-1/m},\ b=\sqrt{D\varepsilon}$。若 $b<1$ 且
$$C(b)=2g[1-b(1+1/c)]-b\sqrt D>0,$$
则 $\delta\le b,\ \eta<c$。用上文的两条乘积界和 $\|W\|_F\le\|H\|_F+\sqrt D$ 得
$$C(b)\le C(\delta)\le\delta(\|H\|_F+\|W\|_F).$$
给构造取 $v=1/t$，$v^2=D\varepsilon/[k(1-\varepsilon)]$。在这个范围内有
$$
\frac{(D+kv^2)^2}{k(\sqrt{(D-1)v^2+m^2+kv^4}+\sqrt{v^2+m^2})^2}
\le \frac{p_\varepsilon}{\varepsilon}\le\frac{D^2}{C(b)^2}.
$$
两端在 $v,b\to0$ 时都有极限 $D^2/(4m^2k)$。下界只需 $0<\varepsilon<1$。上界给出任意实验必须付出的代价，下界给出能达到的概率。若换成等待次数，先取倒数再交换两端。

[Lean](../lean/ATGNotes/Slope.lean) 的 `balanced` 从正数和非负权重的两个边缘和证明乘积界，`cost` 和 `rate` 在范数不等式为输入时证明上界，`squeeze` 证明给定两边估计后的序列极限。奇异向量拟合、Schur 补给出的范数不等式和可实现性仍用纸面证明。[配对计数](../lean/ATGNotes/PairCount.lean) 单独覆盖前篇长方形构造的整除与余数。
