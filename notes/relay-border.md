# 一条支路只有一项时，精确制备与任意逼近差多少

2026-12-14。续 [精确阶梯](one-free-arm.md)。上一份深审的 $(2,4)$ 数值与构造促成这个问题，这里给出全维数门槛、缺口与另一族构造。先作独立复核，不声称优先权。

## 结论

设 $1\le m\le n$，$D=mn$，$\mathcal A=\mathbb C^m,\mathcal B=\mathbb C^n$。用第一道割作行列，$X=H+W\ne0$，$\operatorname{rank} H\le R$，$W(u\otimes v)=Bv\otimes Gu$，两个矩阵任意。记
$$F(X)=|\operatorname{tr}X|^2/(D\|X\|_F^2).$$
允许 $R=0$，即关掉第一支。只要 $X\ne0$，它的方向就能通过一次归一控制投影实现，允许通过率任意小。

使 $\sup F=1$ 的最小秩 $L$ 恰为
$$L(m,m)=m(m-1)/2,\qquad
L(m,n)=\sum_{a\ge0}r(m-ar)_+=\frac{mn+s(r-s)}{2}
\quad(r=n-m>0,\ s=m\bmod r).$$
凡 $R<L$ 都有 $\sup F\le1-(L-R)/D$。长方形时，若 $D-L\le R\le L$，这条上界恰是上确界，未断言更小的秩也紧。例：$m=4,n=6$ 时精确门槛 14，任意逼近 12。$m=3,n=5$ 时精确门槛 9，逼近 8，$R=7$ 的上确界 $14/15$。$m=n=3,R=2$ 只得到 $\le8/9$，足以排除逼近一，未判定 $2/3$ 猜测。$m=1$ 含方形与长方形都与精确门槛一致。

## 下界只用压缩

若有 $L$ 维子空间 $T$ 满足 $P_T W|_T=0$，则 $P_T(cX)|_T$ 的秩至多 $R$，对任何复数 $c$ 成立。$I_T$ 减去该压缩，至少有 $(L-R)_+$ 个正交单位向量原样保留，故
$$D(1-F)=\min_{c\in\mathbb C}\|I-cX\|_F^2\ge(L-R)_+.$$
等号左端是沿直线投影的勾股公式。只需要为每个 $B,G$ 分别找到一个 $T$，无须所有矩阵共用它。

**方形。** 对 $B,G^\dagger$ 同时作酉的广义 Schur 三角化。即在 $\mathcal A,\mathcal B$ 各选一组正交归一基，使两个从 $\mathcal B$ 到 $\mathcal A$ 的矩阵都是上三角。简证：若 $G^\dagger$ 奇异，选它的单位核向量 $f_1$；否则取 $(G^\dagger)^{-1}B$ 的单位特征向量。两像共线，选 $e_1$ 容纳它们（皆零时任取）。把两映射限制在 $f_1^\perp$ 再投影到 $e_1^\perp$，按维数归纳。此时 $G$ 下三角，$W$ 把 $e_i\otimes f_j$（$i>j$）送到由 $e_a\otimes f_b$（$a\le j<i\le b$）张成的空间，故严格下三角的格子就是所求 $T$。精确交换已达到此秩。

**长方形。** 取 $V\subset\ker B$，$\dim V=r$，先把 $\mathcal A\otimes V$ 的 $mr$ 个方向收进 $T$。它们全被 $W$ 杀掉。若 $r\ge m$ 已够。否则在 $(G^\dagger V)^\perp$ 中取 $m-r$ 维子空间 $U$。于是 $G U\perp V$，$W(U\otimes V^\perp)\perp\mathcal A\otimes V$，两个交叉压缩都为零。在 $U\otimes V^\perp$ 内压缩以后仍是同一问题，矩阵换成 $P_U B|_{V^\perp},\,G|_U$，维数为 $(m-r,m)$。将递归给的子空间与第一块正交直和。差值始终为 $r$，所以能取到 $r(m+(m-r)+(m-2r)+\cdots)$，停在最后一个正数。写 $m=qr+s$，该和等于 $r(q+1)(qr/2+s)$，化开即所述式子。

## 长方形构造

这里标号从零起。把行列都按每组 $r$ 个格子排列，$\ell(i)=\lfloor i/r\rfloor$。给定 $t>1$，
$$B f_j=\begin{cases}0&j<r,\\ t^{2\ell(j)-1}e_{j-r}&j\ge r,\end{cases}
\qquad G e_i=t^{-2\ell(i)}f_i.$$
因 $j<n=m+r$，$j-r$ 为合法行标。于是 $W$ 在列 $j\ge r$ 将格子 $(i,j)$ 送到 $(j-r,i)$，系数 $a_{ij}=t^{2(\ell(j)-\ell(i))-1}$。分两类。

- 若 $\ell(j)>\ell(i)$，系数至少为 $t$。目标格的行层为 $\ell(j)-1\ge\ell(i)$，列层为 $\ell(i)$，故目标绝不是这类源。目标也两两不同。因此所有大箭头组成顶点互异的配对。
- 其余格子被杀掉或系数至多 $1/t$。每行 $i$ 中这样的格子有 $r(\ell(i)+1)$ 个，不超过 $n$。把每行的 $r$ 先都算一遍，再给行号 $\ge r,2r,\ldots$ 的各加 $r$，共 $L$ 个。故大箭头有 $K=D-L$ 条。未配对的格子有 $D-2K=L-K$ 个。

以（目标、源）为序，在每对上给 $H$ 一块
$$\begin{pmatrix}1&-a\\-1/a&1\end{pmatrix}$$
（行列式零、秩一），在每个未配对方向上给一。共用 $K+(L-K)=L$ 个秩。大箭头都抵消，$H+W-I$ 中至多有 $D$ 个大小不超过 $1/t$ 的 $W$ 项和 $K$ 个同样小的反向修正，故 $\|H+W-I\|_F\le(\sqrt D+\sqrt K)/t$。不能把抵消前的 $H$ 或 $W$ 单独取极限。若 $K\le R<L$，去掉 $L-R$ 个未配对方向上的一，极限是秩 $D-(L-R)$ 的正交投影，达到上界的极限值。

## 通过率和文献范围

当 $L\le R<D-m(m+1)/2$，任一 $F\to1$ 的实验都必有 $p\to0$。否则取有正通过率下界的子列，利用两支归一化态、制备振幅、测量方向的紧性及秩约束闭性可得精确实验，矛盾。此处是单次相干投影。固定维数任意逼近和随份数增长的强逆不能相互替代。

方形压缩用经典的广义 Schur 分解（Golub–Van Loan, *Matrix Computations*, 3rd ed., Thm 7.7.1）。[Bulgaru, Rank Costs of the Tensor Swap and Its Secant Loci, v2](https://hexagonmath.org/2612.00814v2) 处理方形的精确残余秩及长方形的不动空间上界（Lemma 3.2）及其他切片的边界问题。检索 crossing / swap、rectangular、partial transpose rank one、border 和 QZ 等关键词，尚未定位同时给出以上长方形门槛与保真度界的文献。这不是新颖性的证据。前驱 [独立复核 §1.5(d)](../docs/claude-deep/one-free-arm-review-2026-12-14.md) 给 $n\ge2m$ 时已达到 $mr$ 的构造。这里的递归和权重配对还处理了 $m<n<2m$ 的所有余数。

## 复算

`checks/check_border.py` 分开核验了三件事。复数广义 Schur 或逐层取核实际构造子空间，另算奇异值，在 300 个矩阵对上检查第 $L$ 个奇异值（若有）不小于一，最大压缩残差 $1.20\times10^{-13}$。1475 个长方形的逐格配对，逐一检查两个端点都未被重用。最后在七种尺寸上，以有理数直接构造交叉矩阵，不用箭头给它赋值。核实 $H$ 的秩、迹和保真度界共 34 次。最后一个 2 乘 4 试验比较两种仪器，不作为最优性的依据。
