（文首的判决表在第二阶段写完后补在这里。下面先是第一阶段。）

---

# 第一阶段：独立推导

这一部分写于打开 `notes/one-free-arm.md` 之前。任务消息给了哪些提示、影响有多大，见 §1.8。

确定性分三档：**已证明**（本文给出完整的初等论证）、**数值支持**、**推测**。这一题没有上游依赖。文献凭记忆的标"待核"。

## 1.0 设定

指标 $a,c\in[m]$，$b,d\in[n]$，$D=mn$，$r_0=\min(m,n)$。四指标张量按 $AB|CD$ 展开成 $D\times D$ 矩阵，行是 $(a,b)$，列是 $(c,d)$。目标 $\hat Y=I_D/\sqrt D$。

制备 $a|0\rangle U+b|1\rangle V$，$|a|^2+|b|^2=1$，$\|U\|_F=\|V\|_F=1$。$U$ 按 $AB|CD$ 的秩至多 $R$。$V_{ab,cd}=B_{ad}G_{bc}$，$B$ 为 $m\times n$，$G$ 为 $n\times m$。

记 $T(s)=s(s+1)/2$，$K=D-R$，$s(K)$ 为满足 $T(s)\ge K$ 的最小非负整数。

## 1.1 化成一个矩阵问题

**命题 1（已证明）。** $F=1$ 时的最大成功概率是
$$p_*(R)=\frac{D}{c_*^2},\qquad c_*=\min\bigl\{\|I-W\|_F+\|W\|_F:\ W\in\mathcal W,\ \operatorname{rank}(I-W)\le R\bigr\},$$
其中 $\mathcal W$ 是所有 $W_{ab,cd}=B_{ad}G_{bc}$ 型的 $D\times D$ 矩阵。可行集为空时 $p_*=0$。

证明。控制位投到单位向量 $\chi$ 上，输出是 $uU+vV$，$u=a\bar\chi_0$，$v=b\bar\chi_1$，成功概率 $p=\|uU+vV\|^2$。由 Cauchy 不等式 $|u|+|v|\le1$；反过来任何 $|u|+|v|\le1$ 的一对都能实现（取 $|a|=|\chi_0|$，$|b|=|\chi_1|$ 时 $|u|+|v|=1$）。$F=1$ 即 $uU+vV=\lambda\hat Y$，$p=|\lambda|^2$。把等式两边除以 $\lambda$：$\hat Y=X_1+X_2$，$X_1$ 的秩至多 $R$，$X_2$ 是交叉秩一型，约束变成 $|\lambda|\,(\|X_1\|_F+\|X_2\|_F)\le1$。所以 $p_*=1/\min(\|X_1\|_F+\|X_2\|_F)^2$。令 $X_2=W/\sqrt D$，$X_1=(I-W)/\sqrt D$。可行集是闭集，代价函数趋于无穷，非空时最小值取到。$\qquad\blacksquare$

最优时 $|a|^2=|\chi_0|^2=\|I-W\|_F/(\|I-W\|_F+\|W\|_F)$。

## 1.2 $W$ 的结构

把 $W$ 看成 $\mathbb C^m\otimes\mathbb C^n$ 上的算子：
$$W(x\otimes y)=By\otimes Gx .$$
它是 $(B\otimes G)$ 复合上交换两个因子。也可以说：$W$ 对第二个因子做部分转置后秩为一，$W^{\Gamma}=|B\rangle\!\rangle\langle\!\langle \bar G^{T}|$。

**引理 2（已证明）。**

1. $\operatorname{tr}W=\operatorname{tr}(BG)$，$\|W\|_F=\|B\|_F\|G\|_F$，$W^2=BG\otimes GB$。
2. 设 $q=\max(m,n)$，$\beta_1,\dots,\beta_q$ 是 $BG$ 与 $GB$ 中 $q$ 阶的那一个的本征值（另一个的本征值是它们去掉 $|m-n|$ 个零）。则
$$z^{\,q^2-mn}\det(zI_{mn}-W)=\prod_{i=1}^{q}(z-\beta_i)\prod_{1\le i<j\le q}(z^2-\beta_i\beta_j). \tag{1}$$

证明。(1) 直接计算：$\operatorname{tr}W=\sum_{ab}B_{ab}G_{ba}$；$W^2(x\otimes y)=W(By\otimes Gx)=BGx\otimes GBy$。

(2) 先设 $m=n$。若 $B,G$ 可逆且 $BG$ 有互不相同的本征值，$BGu_i=\beta_iu_i$，则 $\{u_i\otimes Gu_j\}$ 是一组基，$W(u_i\otimes Gu_j)=\beta_j\,u_j\otimes Gu_i$。于是 $W$ 分成一阶块 $\beta_i$（$i=j$）和二阶块 $\begin{pmatrix}0&\beta_i\\\beta_j&0\end{pmatrix}$（$i<j$），后者的特征多项式是 $z^2-\beta_i\beta_j$。(1) 式两边都是 $B,G$ 的分量和 $z$ 的多项式（右边对 $\beta$ 对称），在稠密开集上相等，所以恒等。奇异的 $B$、不可对角化的 $BG$ 都包括在内。

$m\ne n$ 时把 $B,G$ 补零成 $q$ 阶方阵 $\tilde B,\tilde G$。$\tilde W(x\otimes y)=\tilde By\otimes\tilde Gx$ 在 $\mathbb C^m\otimes\mathbb C^n$ 上就是 $W$，在它的正交补上为零（$x\perp\mathbb C^m$ 时 $\tilde Gx=0$，$y\perp\mathbb C^n$ 时 $\tilde By=0$），像又落在 $\mathbb C^m\otimes\mathbb C^n$ 里。所以 $\tilde W=W\oplus0$，$\det(zI-\tilde W)=z^{q^2-mn}\det(zI-W)$。而 $\tilde B\tilde G=BG\oplus0$。$\qquad\blacksquare$

**推论 3（一的代数重数；已证明）。** 记 $N_1,N_{-1}$ 为 $\beta_i$ 中等于 $1,-1$ 的个数；对 $\beta\notin\{0,\pm1\}$ 记 $\mu_\beta$ 为它的重数。则 $W$ 的本征值 1 的代数重数是
$$a_1(W)=N_1+\#\{i<j:\beta_i\beta_j=1\}=T(N_1)+T(N_{-1}-1)+\sum_{\{\beta,\beta^{-1}\}}\mu_\beta\,\mu_{\beta^{-1}} .$$
最后一项对所有无序的互逆对求和，实的（如 $2,\tfrac12$）和非实的（如 $2i,-\tfrac i2$；$e^{i\vartheta},e^{-i\vartheta}$）都算。

证明。$z=1$ 是 $z^2-1$ 的单根，$z^{q^2-mn}$ 在 1 处不为零。$\qquad\blacksquare$

注意几何重数可以更小：$BG=\begin{pmatrix}1&1\\0&1\end{pmatrix}$、$G=I$ 时代数重数是 3，$\dim\ker(I-W)=1$。下面只用"几何重数不超过代数重数"。

**引理 4（从重数到模长和；已证明）。** 记 $A=\sum_i|\beta_i|$。若 $a_1(W)\ge K\ge1$，则 $A\ge s(K)$，并且非零的 $\beta_i$ 至少有 $s(K)$ 个。

证明。把非零本征值分组，给每组一个整数 $x_g$，使得该组对 $a_1$ 的贡献不超过 $T(x_g)$，而该组的模长和、该组的个数都不小于 $x_g$：

- 等于 1 的一组：$x=N_1$，贡献 $T(N_1)$。
- 等于 $-1$ 的一组：$x=N_{-1}$，贡献 $T(N_{-1}-1)\le T(N_{-1})$。
- 互逆对 $\{\beta,\beta^{-1}\}$，重数 $\mu,\nu\ge1$：贡献 $\mu\nu$。模长和 $\mu|\beta|+\nu/|\beta|\ge2\sqrt{\mu\nu}$，个数 $\mu+\nu\ge2\sqrt{\mu\nu}$。取 $x=\lfloor2\sqrt{\mu\nu}\rfloor$，则 $T(x)\ge T(2\sqrt{\mu\nu}-1)=2\mu\nu-\sqrt{\mu\nu}\ge\mu\nu$。

$T$ 在非负整数上超可加：$T(x)+T(y)=T(x+y)-xy\le T(x+y)$。所以 $K\le a_1\le\sum_gT(x_g)\le T(\sum_gx_g)$，由 $s(K)$ 的最小性 $\sum_gx_g\ge s(K)$。$\qquad\blacksquare$

**引理 5（Schur 加 Cauchy；已证明）。** $A\le\|B\|_F\|G\|_F=\|W\|_F$。

证明。取 $BG$ 的 Schur 基 $q_1,\dots,q_m$，$\beta_i=\langle q_i,BGq_i\rangle=\langle B^\dagger q_i,Gq_i\rangle$。于是
$$\sum_i|\beta_i|\le\sum_i\|B^\dagger q_i\|\,\|Gq_i\|\le\Bigl(\sum_i\|B^\dagger q_i\|^2\Bigr)^{1/2}\Bigl(\sum_i\|Gq_i\|^2\Bigr)^{1/2}=\|B\|_F\|G\|_F .\qquad\blacksquare$$

## 1.3 主定理：问题 (1)(2)(3)

**定理 6（已证明）。** 记 $K=D-R$，$s=s(K)$，$r_0=\min(m,n)$。

1. **可行性。** 存在 $W\in\mathcal W$ 使 $\operatorname{rank}(I-W)\le R$，当且仅当 $K\le T(r_0)$，即
$$R\ \ge\ R_{\min}:=mn-\frac{r_0(r_0+1)}2 .$$
$R<R_{\min}$ 时，$F=1$ 的成功概率只能是零。
2. **最大成功概率。** $R\ge R_{\min}$ 时
$$\boxed{\;p_*(R)=\frac{D}{\bigl(s+\sqrt{D-2s+s^2}\bigr)^2},\qquad s=s(D-R)=\Bigl\lceil\frac{\sqrt{8(D-R)+1}-1}{2}\Bigr\rceil .\;}$$
它是 $R$ 的阶梯函数：$R\in[D-T(s),\,D-T(s-1)-1]$ 上取同一个值。
3. **取等号的条件。** $K\ge1$ 时，最优的 $W$ 恰好是 $W=(P\otimes P^\dagger)\circ\text{交换}$，$P:\mathbb C^n\to\mathbb C^m$ 为秩 $s$ 的部分等距。等价地：$G=tB^\dagger$（$t>0$），且 $BG$ 是秩 $s$ 的正交投影。$K=0$ 时 $W=0$，$p_*=1$。

证明。

*上界和不可行。* 设 $W\in\mathcal W$，$\operatorname{rank}(I-W)\le R$，$K\ge1$。则 $\dim\ker(I-W)\ge K$，所以 $a_1(W)\ge K$。由引理 4，非零 $\beta_i$ 至少 $s$ 个；而非零本征值的个数不超过 $\operatorname{rank}(BG)\le r_0$。所以 $s\le r_0$，即 $K\le T(r_0)$。这是第 1 条的必要性。

再设 $w=\|W\|_F$。由引理 5 和引理 4，$w\ge A\ge s$。又
$$\|I-W\|_F^2=D-2\operatorname{Re}\operatorname{tr}(BG)+w^2\ \ge\ D-2A+w^2\ \ge\ D-2w+w^2 .$$
所以代价 $\ge\varphi(w):=w+\sqrt{(w-1)^2+D-1}$。$\varphi'(w)=1+(w-1)/\sqrt{(w-1)^2+D-1}>0$，故代价 $\ge\varphi(s)=s+\sqrt{D-2s+s^2}$。

*构造。* 取 $s\le r_0$，$P$ 为秩 $s$ 的部分等距，$B=P$，$G=P^\dagger$。$W$ 在 $\operatorname{ran}P\otimes\operatorname{ran}P^\dagger\cong\mathbb C^s\otimes\mathbb C^s$ 上是交换算子（经 $P$ 把两个 $s$ 维空间等同），在正交补上为零，是 Hermitian 的。本征值：$+1$ 有 $T(s)$ 个，$-1$ 有 $s(s-1)/2$ 个，$0$ 有 $D-s^2$ 个。所以 $\operatorname{rank}(I-W)=D-T(s)\le R$，$\|W\|_F=s$，$\|I-W\|_F^2=D-2s+s^2$。取 $s=r_0$ 得第 1 条的充分性，取 $s=s(K)$ 得第 2 条。

*取等。* 需要三处同时取等：$\operatorname{Re}\operatorname{tr}(BG)=A$，$A=w$，$w=s$。

- 第一处给出所有 $\beta_i\ge0$。
- 第二处是引理 5 取等。Cauchy 一步要求有 $t>0$ 使 $\|Gq_i\|=t\|B^\dagger q_i\|$ 对所有 $i$；内积一步要求 $Gq_i=\gamma_iB^\dagger q_i$，$|\gamma_i|=t$；又 $\beta_i=\gamma_i\|B^\dagger q_i\|^2\ge0$，所以 $\gamma_i=t$。于是 $G=tB^\dagger$，$BG=tBB^\dagger$ 半正定。
- 第三处：$A=s$ 且 $a_1\ge K>T(s-1)$。引理 4 的各组必须满足"模长和等于 $x_g$"，且没有组外的非零本征值。若有互逆对的组，它的 $x_g\ge2$，贡献 $\mu\nu=x_g^2/4\le T(x_g-1)$，于是 $a_1\le T(N_1)+\sum T(x_g-1)\le T(s-1)<K$，矛盾。所以只有"等于 1"的一组，$N_1=s$，其余本征值为零：$tBB^\dagger$ 是秩 $s$ 的正交投影。

反过来这样的 $(B,G)$ 给出同一个 $W=(P\otimes P^\dagger)\circ$交换，与 $t$ 无关。$\qquad\blacksquare$

几个特例：

| | $p_*$ |
|---|---|
| $R=D$ | $1$ |
| $R=D-1$（$s=1$，$W$ 是乘积向量上的秩一投影） | $D/(1+\sqrt{D-1})^2$ |
| $m=n=2$：$R=1,2,3,4$ | $\tfrac14,\ \tfrac14,\ 4/(1+\sqrt3)^2=0.5359,\ 1$ |
| $m=n$，$R=R_{\min}=n(n-1)/2$（$s=n$） | $n^2/\bigl(n+\sqrt{2n(n-1)}\bigr)^2$，$n\to\infty$ 时趋于 $3-2\sqrt2=0.1716$ |

**推论 7（已证明）。** 只要可行，$p_*(R)\ge3-2\sqrt2>0.17$。

证明。$\varphi$ 递增，$s\le r_0\le\sqrt D$，$\varphi(\sqrt D)=\sqrt D+\sqrt{2D-2\sqrt D}\le(1+\sqrt2)\sqrt D$。$\qquad\blacksquare$

所以这里是两分的：要么精确合成根本不可能，要么成功概率至少 17%，与维数无关。

## 1.4 问题 (2)：最小可行秩与文献对照

最小可行秩 $R_{\min}=mn-r_0(r_0+1)/2$。

- $m=n$：$R_{\min}=n(n-1)/2$。最优的 $W$ 在 $P=I$ 时就是 SWAP，$I-\mathrm{SWAP}=2\Pi_{\wedge}$，$\Pi_\wedge$ 是反对称子空间上的投影，秩 $n(n-1)/2$。一般的最优解是 $(P\otimes1)\,\mathrm{SWAP}\,(P\otimes1)^\dagger$，$P$ 为幺正。"SWAP 的残余秩"就是 $\operatorname{rank}(I-\mathrm{SWAP})$。定理 6 说：交叉秩一的一支里，没有别的选择能把残余秩压到 $n(n-1)/2$ 以下。
- $m\ne n$：只能在 $r_0\times r_0$ 的角上做交换，其余 $mn-r_0^2$ 个方向原样留给自由支。$R_{\min}=mn-T(r_0)$，例如 $(2,3)$ 时为 3，$(1,n)$ 时为 $n-1$。
- $m=n=2$，$R=1$：$I=\mathrm{SWAP}+2|\psi^-\rangle\langle\psi^-|$，$p_*=\tfrac14$。这与上一题（[one-branch-pair-review-2026-12-14.md](one-branch-pair-review-2026-12-14.md)）"两支各秩一时 $\max F=\min(m,2)\min(n,2)/(mn)$"一致：$F=1$ 恰好只在 $m,n\le2$ 时可能，而本题 $R=1$ 可行当且仅当 $mn-1\le T(r_0)$，解出来同样是 $m,n\le2$。

与文献的关系（凭记忆，待核）：

- $W^\Gamma$ 秩为一，所以 $W$ 是秩一算子的部分转置。$G=B^\dagger$ 时 $W=(|\psi\rangle\langle\psi|)^\Gamma$，$|\psi\rangle=\operatorname{vec}B$。纯态部分转置的谱是 $\{\lambda_i^2\}\cup\{\pm\lambda_i\lambda_j\}_{i<j}$（$\lambda_i$ 为 Schmidt 系数），这是计算纯态 negativity 的标准事实（Vidal–Werner 2002）。(1) 式是它对非 Hermitian 秩一算子的推广。
- Schmidt 秩 $s$ 的纯态，部分转置有 $T(s)$ 个正本征值、$s(s-1)/2$ 个负本征值。定理 6 里的三角数就是这个正本征值个数。
- $\mathrm{SWAP}=n\,(|\Phi_n\rangle\langle\Phi_n|)^\Gamma$；$I-\alpha\,\mathrm{SWAP}$ 是 Werner 态族（Werner 1989），$\alpha=1$ 的端点正比于反对称投影。
- 按"秩与部分转置的秩"给算子分类的做法见 Horodecki–Lewenstein–Vidal–Cirac 2000 一类低秩 PPT 态的文献。我不知道有文献直接问"$I$ 减去一个部分转置秩一的算子，秩最小是多少"。
- 张量秩意义上的"精确秩"文献（矩阵乘法张量、SWAP 门需要三个 CNOT、算子 Schmidt 秩等）问的是另一种秩，与这里的 $R_{\min}$ 没有直接的数值对应。SWAP 的算子 Schmidt 秩是 $n^2$，在 $AD|CB$ 展开下却是秩一，本题用的正是这个反差。

## 1.5 问题 (4)：指数增长与几何强逆

任务消息说"第三章的几何强逆"。仓库现状是：相关界在第三章，由它推出的速率区域和强逆界在第六章的 `chapters/applications/rates.tex`（命题 `prop:region`，式 `eq:relay-exponent`、`eq:joint-rate`）。下面按这个理解。

取 $m=2^{\alpha N}$，$n=2^{\beta N}$，$\alpha\le\beta$，$D=2^{(\alpha+\beta)N}$。

**(a) 门槛在指数上没有任何节省（已证明）。**
$$\frac{R_{\min}}D=1-\frac{m+1}{2n},\qquad \log_2\frac D{R_{\min}}=\begin{cases}\log_2\frac{2n}{n-1}\ \downarrow\ 1,&\alpha=\beta,\\[2pt]\approx2^{-(\beta-\alpha)N}/(2\ln2)\ \to0,&\alpha<\beta.\end{cases}$$
所以自由支的速率必须是 $\rho_+=\alpha+\beta$。交叉的秩一支最多替它省一个比特（等维时），不等维时连一个比特都省不到。

**(b) 与速率区域的关系。** `prop:region` 取 $(\rho_+,\rho_-)=(\rho,0)$：精确分解的区域是 $\rho\ge t+u$（圆弧条件 $\rho^2\ge2(t^2+u^2)$ 蕴含它），区域之外 $F\le2^{-nE+o(n)}$。本题就是 $\rho_-=0$ 这条坐标轴，$t=\alpha$，$u=\beta$。两个结果的分工：

- 强逆界只看指数，允许次线性的比特余量，但管得到近似方案：$\rho<\alpha+\beta$ 时保真度指数衰减。
- 定理 6 只管精确合成，但在边界点 $\rho=\alpha+\beta$ 上给出逐个维数的准确门槛：$R\ge D-T(\min(m,n))$。它说明"次线性余量"在这条轴上实际只有一个比特。
- 两者互不蕴含，结论相容：有限维的门槛落在渐近区域的边界上。

**(c) 成功概率不付指数代价（已证明）。** 设 $K=\kappa D$。$\alpha=\beta$ 时 $\kappa\le\tfrac12$ 可行，$s\approx\sqrt{2\kappa D}$，
$$p_*\to\frac1{\bigl(\sqrt{2\kappa}+\sqrt{1+2\kappa}\bigr)^2},\qquad \kappa=\tfrac12\ \text{时为}\ 3-2\sqrt2 .$$
$\alpha<\beta$ 时可行的 $K\le T(m)=o(D)$，$s\le m=o(\sqrt D)$，$p_*\to1$。对比 `rates.tex` 末节：圆弧上的点 $Q$ 处精确合成要付 $p\le2^{-2n/5}$ 的重复次数。这里不付，原因是自由支几乎满秩。`eq:joint-rate` 给的 $pF\le(|a|^2R_++|b|^2R_-)/D$ 在本题成立且不紧（$m=n=2$、$R=1$ 时取等，两边都是 $\tfrac14$；$m=n\to\infty$、$R=R_{\min}$ 时界是 $0.293$，实际 $0.1716$）。

**(d) 门槛以下：$F=1$ 取不到，但不是指数衰减，有时上确界就是 1。** 这一段是做数值时发现的，定理 6 不受影响。设 $m\le n$。

1. *简单下界（已证明）。* $R=R_{\min}-k$ 时取最优的 $W$（$s=m$）。$I-W$ 有 $D-m^2$ 个本征值为 1 的方向；$k\le D-m^2$ 时丢掉其中 $k$ 个，得 $F=1-k/D$。$m=n$ 时没有这种方向，改丢 $k$ 个本征值为 2 的方向，$X=I-2\Pi_k$，$F=(D-2k)^2/D^2$。所以门槛以下保真度至多按缺的秩线性下降。

2. *逼近 1 的一族（已证明）。* 记 $\zeta=\min(m,n-m)$，
$$K_b:=\zeta m+T(m-\zeta)=T(m)+\frac{\zeta(\zeta-1)}2 .$$
取 $B=[\,I_m\ |\ 0\,]$，$G=B^{T}+tZ$，$Z=\sum_{i\le\zeta}e_{m+i}e_i^{T}$。把空间分成 $H_1=\mathbb C^m\otimes\mathbb C^m$ 和 $H_2=\mathbb C^m\otimes\operatorname{span}(e_{m+1},\dots,e_n)$，则
$$I-W_t=\begin{pmatrix}I-\mathrm{SWAP}&0\\-tN&I\end{pmatrix},\qquad N(x\otimes y)=y\otimes Zx .$$
对 $v\in\operatorname{span}(e_1,\dots,e_\zeta)\otimes\mathbb C^m$（$\zeta m$ 维）有 $\|Nv\|=\|v\|$，向量 $u=(v,tNv)$ 满足 $(I-W_t)u=((I-\mathrm{SWAP})v,0)$，于是 $\|(I-W_t)u\|\le2\|u\|/\sqrt{1+t^2}$。对 $v'\in\mathrm{Sym}^2(\ker Z)$（$T(m-\zeta)$ 维），$(v',0)$ 在核里。两族向量互相正交。所以 $I-W_t$ 在一个 $K_b$ 维子空间 $\mathcal S_t$ 上范数不超过 $2/\sqrt{1+t^2}$。取 $X_1=(I-W_t)(1-\Pi_{\mathcal S_t})$，秩至多 $D-K_b$，$\|X_1+W_t-I\|_{\rm op}\le2/\sqrt{1+t^2}\to0$。
**结论：$R\ge D-K_b$ 时 $\sup F=1$。** 当 $n\ge m+2$ 且 $m\ge2$ 时 $K_b>T(m)$，于是 $D-K_b\le R<R_{\min}$ 这一段上 $F$ 可以任意接近 1，却永远取不到。$n\ge2m$ 时 $K_b=m^2$。
机制是非正规性：$W_t$ 的本征值 1 的重数始终是 $T(m)$，多出来的近似零奇异值来自范数为 $t$ 的幂零块。

3. *代价是成功概率趋零（已证明）。* 设 $R<R_{\min}$，一列方案的 $F\to1$。若代价 $\|X_1\|_F+\|W\|_F$ 有界，取收敛子列，极限给出一个精确分解，与定理 6 矛盾。所以代价趋于无穷，$p\to0$。上面那一族里 $p\approx c\,(1-F)$，$c$ 是与 $t$ 无关的常数（数值见 §1.6 G）。

4. *秩计数给出的另一头（已证明）。* 若 $D-R>m^2$，则 $F\le1-1/D$。理由：$I-X_1$ 在 $\ker X_1$ 上是恒等，至少有 $D-R$ 个奇异值不小于 1；$W$ 的秩至多 $m^2$；所以 $\|I-X_1-W\|_{\rm op}\ge1$，而 $1-F=\min_c\|I-c(X_1+W)\|_F^2/D$。

合起来，"$\sup F=1$ 的门槛" $R_b$ 满足
$$D-m^2\ \le\ R_b\ \le\ D-T(m)-\tfrac{\zeta(\zeta-1)}2\ \le\ R_{\min},$$
$n\ge2m$ 时左边两处取等，$R_b=D-m^2$。$m=n$ 时这两个界分别是 $0$ 和 $R_{\min}$，$R_b$ 的准确值我没有证；$n=3$ 的数值显示 $R=2$ 时 $\sup F\approx\tfrac23<1$，即 $R_b=R_{\min}=3$。**推测**：$m=n$ 时 $R_b=R_{\min}$。

对指数的影响：$\alpha<\beta$ 时 $D-m^2=D(1-2^{-(\beta-\alpha)N})$，指数仍是 $\alpha+\beta$；$\alpha=\beta$ 时强逆界已经保证 $R_b$ 的指数是 $2\alpha$。所以 (a)(b) 关于指数的结论对"$F\to1$"的版本同样成立。受影响的只是有限维的那句"$R<R_{\min}$ 时不可能"：它必须读成"$F$ 恰为 1 不可能"，或者读成"要 $F\to1$ 就得 $p\to0$"。强逆界没有这个问题，它本来说的就是 $F$ 被压向零。

## 1.6 数值核查

脚本在 `scratch/`：[one_free_arm_checks.py](scratch/one_free_arm_checks.py)（43 秒，A–E）、[one_free_arm_below.py](scratch/one_free_arm_below.py)（62 秒，F）、[one_free_arm_border.py](scratch/one_free_arm_border.py)（20 秒，G），各带同名 `.out`。

**A. 谱的恒等式**（七种 $(m,n)$，含长方、$B$ 有零列、$G$ 秩一，各 40 组随机复矩阵）：$W^2=BG\otimes GB$ 差 $1.2\times10^{-13}$；$\operatorname{tr}W=\operatorname{tr}BG$ 差 $3.6\times10^{-15}$；(1) 式在随机 $z$ 处相对差 $2.0\times10^{-13}$；$\sum|\beta_i|-\|B\|_F\|G\|_F$ 的最大值为 $-0.286$。

**B. 重数公式的例子**（$G=I$，$B=S\,\mathrm{diag}(\beta)S^{-1}$）：

| $\beta$ | 公式 | 数值代数重数 | 几何重数 | $\sum|\beta|$ |
|---|---|---|---|---|
| $1,1,1$ | 6 | 6 | 6 | 3 |
| $-1,-1$ | 1 | 1 | 1 | 2 |
| $-1,-1,-1$ | 3 | 3 | 3 | 3 |
| $2,\tfrac12$（实互逆对） | 1 | 1 | 1 | 2.5 |
| $e^{0.7i},e^{-0.7i}$ | 1 | 1 | 1 | 2 |
| $2i,-\tfrac i2$ | 1 | 1 | 1 | 2.5 |
| $2,\tfrac12,\tfrac12,\tfrac12,\tfrac12$ | 4 | 4 | 4 | 4 |
| $1,-1,-1,3,\tfrac13$ | 3 | 3 | 3 | 6.33 |
| $1,1,0$ | 3 | 3 | 3 | 2 |
| Jordan 块 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | 3 | 3 | 1 | — |

**C. 可行性**：对 $(B,G)$ 最小化"$I-W$ 最小的 $K$ 个奇异值的平方和"，30 个起点取最小。

| $(m,n)$ | $T(r_0)$ | $K\le T(r_0)$ | $K>T(r_0)$ |
|---|---|---|---|
| $(1,2)$ | 1 | $K=1$: $10^{-32}$ | $K=2$: 1.00 |
| $(1,3)$ | 1 | $K=1$: $10^{-31}$ | $K=2,3$: 1.00, 2.00 |
| $(2,2)$ | 3 | $K=1,2,3$: $\le10^{-18}$ | $K=4$: 3.00 |
| $(2,3)$ | 3 | $K=1,2,3$: $\le10^{-17}$ | $K=4,5$: 1.00, 2.00 |
| $(3,3)$ | 6 | $K=1,\dots,6$: $\le10^{-16}$ | $K=7,8$: 3.00, 5.00 |

可行与不可行的分界恰在 $K=T(r_0)$。

**D. 带约束的最小代价**（罚函数从 1 加到 $10^6$，60 个起点，只取残差小于 $10^{-9}$ 的点）：

| $(m,n)$ | $R$ | $K$ | $s$ | 公式 $c$ | 数值 $c$ | $p_*$ |
|---|---|---|---|---|---|---|
| $(2,2)$ | 3 | 1 | 1 | 2.732051 | 2.732050 | 0.5359 |
| $(2,2)$ | 2 | 2 | 2 | 4.000000 | 3.999996 | 0.2500 |
| $(2,2)$ | 1 | 3 | 2 | 4.000000 | 3.999999 | 0.2500 |
| $(2,3)$ | 5 | 1 | 1 | 3.236068 | 3.236067 | 0.5729 |
| $(2,3)$ | 4 | 2 | 2 | 4.449490 | 4.449486 | 0.3031 |
| $(2,3)$ | 3 | 3 | 2 | 4.449490 | 4.449488 | 0.3031 |
| $(3,3)$ | 8 | 1 | 1 | 3.828427 | 3.828427 | 0.6140 |
| $(3,3)$ | 7 | 2 | 2 | 5.000000 | 4.999996 | 0.3600 |
| $(3,3)$ | 6 | 3 | 2 | 5.000000 | 4.999999 | 0.3600 |
| $(3,3)$ | 5 | 4 | 3 | 6.464102 | 6.464096 | 0.2154 |
| $(3,3)$ | 4 | 5 | 3 | 6.464102 | 6.464099 | 0.2154 |
| $(3,3)$ | 3 | 6 | 3 | 6.464102 | 6.464100 | 0.2154 |
| $(1,3)$ | 2 | 1 | 1 | 2.414214 | 2.414213 | 0.5147 |

数值比公式低 $10^{-6}$ 量级，是罚函数松弛留下的（残差 $10^{-12}$），没有低于公式的可行点。数值最优点处 $BG$ 的本征值是 $s$ 个 1 加若干 0，$W$ 为 Hermitian（偏差 $10^{-8}$），$\|B\|\|G\|=s$，与取等条件一致。

**E. 构造**：$(m,n)\in\{(2,2),(2,3),(3,3),(3,5),(4,4),(5,7)\}$，所有 $0\le s\le r_0$，随机部分等距：$W$ 为 Hermitian，$\dim\ker(I-W)=T(s)$，代价等于 $s+\sqrt{D-2s+s^2}$，无一例外。

**F. 门槛以下的最大保真度**（[one_free_arm_below.py](scratch/one_free_arm_below.py)，两块交替投影，24 个起点取最大；62 秒）。括号里是 (d).1 的简单下界。

| $(m,n)$ | $R_{\min}$ | 各 $R<R_{\min}$ 的数值 $\max F$ |
|---|---|---|
| $(2,3)$ | 3 | $R=1$: 0.6667（0.6667）；$R=2$: 0.8333（0.8333） |
| $(3,3)$ | 3 | $R=1$: 0.4444（0.3086）；$R=2$: 0.6666（0.6049） |
| $(2,4)$ | 5 | $R=1$: 0.5000；$R=2$: 0.6250；$R=3$: 0.7500；$R=4$: **0.9997**（0.8750） |
| $(3,4)$ | 6 | $R=1$: 0.3333；$R=2$: 0.4998；$R=3$: 0.7500；$R=4$: 0.8333；$R=5$: 0.9167 |

$R=1$ 的四个值都等于上一题的 $\min(m,2)\min(n,2)/(mn)$。$R\ge R_{\min}$ 时交替投影都收敛到 1。$(2,4)$、$R=4$ 就是 (d).2 预言的情形（$D-K_b=4<R_{\min}=5$）。迭代加长到 1500 步后：$(2,4,4)$ 为 0.99990，此时 $\|W\|/\|X\|=58$；$(3,3,2)$ 为 0.66661，$\|W\|/\|X\|=18$；$(3,4,2)$ 为 0.49996，$\|W\|/\|X\|=18$；$(2,3,2)$ 为 0.833333，$\|W\|/\|X\|=0.98$；$(2,4,3)$ 为 0.750000，$\|W\|/\|X\|=1.2$。前三例的范数随迭代增长，像是上确界取不到的情形（$(3,3,2)$ 趋向 $\tfrac23$，$(3,4,2)$ 趋向 $\tfrac12$）；后两例取到。交替投影只能给下界，这一栏全是**数值支持**。

**G. 逼近 1 的那一族**（[one_free_arm_border.py](scratch/one_free_arm_border.py)，20 秒）。"小奇异值个数"指 $I-W_t$ 不超过 $2/\sqrt{1+t^2}$ 的奇异值个数，$t=10,100,1000$ 三处都相同。$F$ 和 $p$ 取在 $R=D-K_b$、$t=100$。

| $(m,n)$ | $D$ | $R_{\min}$ | $K_b$ | 小奇异值个数 | $D-K_b$ | $D-m^2$ | $F$ | $p$ | $p/(1-F)$ |
|---|---|---|---|---|---|---|---|---|---|
| $(2,3)$ | 6 | 3 | 3 | 3 | 3 | 2 | 1 | — | — |
| $(2,4)$ | 8 | 5 | 4 | 4 | 4 | 4 | 0.9999500 | $5.0\times10^{-5}$ | 1.000 |
| $(2,5)$ | 10 | 7 | 4 | 4 | 6 | 6 | 0.9999600 | $6.3\times10^{-5}$ | 1.563 |
| $(3,4)$ | 12 | 6 | 6 | 6 | 6 | 3 | 1 | — | — |
| $(3,5)$ | 15 | 9 | 7 | 7 | 8 | 6 | 0.9999733 | $6.3\times10^{-5}$ | 2.344 |
| $(3,6)$ | 18 | 12 | 9 | 9 | 9 | 9 | 0.9999334 | $5.0\times10^{-5}$ | 0.750 |
| $(4,6)$ | 24 | 14 | 11 | 11 | 13 | 8 | 0.9999833 | $7.5\times10^{-5}$ | 4.501 |
| $(4,8)$ | 32 | 22 | 16 | 16 | 16 | 16 | 0.9999250 | $5.0\times10^{-5}$ | 0.667 |

小奇异值个数与 $K_b$ 逐例相同。$K_b>T(m)$ 的六例里 $F\to1$ 而 $p\to0$，$p/(1-F)$ 在 $t=100$ 和 $t=1000$ 处相同到三位。

## 1.7 结论一览（第一阶段）

| 问题 | 结论 | 档 |
|---|---|---|
| (1) $p_*(R)$ | $D/(s+\sqrt{D-2s+s^2})^2$，$s=s(D-R)$ | 已证明；$m,n\le3$ 数值相符 |
| (2) 哪些 $R$ 不可能 | $R<mn-r_0(r_0+1)/2$；$m=n$ 时门槛是 $\operatorname{rank}(I-\mathrm{SWAP})=n(n-1)/2$ | 已证明；数值相符 |
| (3) 上界、构造、取等 | 见定理 6；最优 $W$ 是部分等距给出的"局部交换" | 已证明 |
| (4) 与几何强逆 | 门槛的指数是 $\alpha+\beta$，至多省一个比特；可行时 $p_*\ge3-2\sqrt2$ | 已证明 |
| 门槛以下 | $F=1$ 取不到；$n\ge m+2\ge4$ 时在 $D-K_b\le R<R_{\min}$ 上 $\sup F=1$，代价是 $p\to0$；$D-R>m^2$ 时 $F\le1-1/D$ | 已证明 |
| 门槛以下的最优值；$m=n$ 时 $R_b=R_{\min}$ | 见 §1.6 F | 数值支持；后一句为推测 |
| 文献对照 | 纯态部分转置的谱、Werner 态 | 凭记忆，待核 |

## 1.8 提示的影响

这一阶段受提示的影响比上一项更大。任务消息里出现了下列词句，基本勾出了证明的骨架：

- "用 $I-W$ 的核维数一类代数量检验可行性"：提示了把问题化成 $\dim\ker(I-W)\ge D-R$。
- "$\det(zI-W)$ 特征多项式""一的代数重数公式""非实互逆根对"：提示了引理 2 和推论 3 的形状。
- "从三角数到模长和的界 $A\ge s$""超可加性""$A\le\|W\|_F$ 的 Schur–Cauchy 步"：引理 4、5 和定理 6 上界的路线就是照这三个词组织的。
- "SWAP 的残余秩""$B,G$ 补成 $q=\max(m,n)$ 阶"：提示了最小可行秩的来源和长方情形的处理。

任务消息没有提到门槛以下 $F$ 可以逼近 1 的现象，§1.5 (d) 是我从数值里看到 $(2,4)$、$R=4$ 的异常值后自己推出来的。

我自己做的部分：命题 1 的化简（$|u|+|v|\le1$，代价是两个 Frobenius 范数之和）；$W(x\otimes y)=By\otimes Gx$ 和分块求谱；引理 4 里互逆对取整的处理；$\varphi$ 的单调性和最终公式；取等条件的完整刻画；推论 7；§1.5 的全部内容；全部数值。公式 $p_*=D/(s+\sqrt{D-2s+s^2})^2$ 和门槛 $mn-T(r_0)$ 是我推出来的，任务消息里没有给。

第一阶段全程没有打开 `notes/one-free-arm.md`，也没有读 `docs/codex-qa-log.md` 和 `docs/claude-collab-draft-*.md`。

**第一阶段到此结束。** 结束时刻见下一行，由写入时的系统时钟给出；此刻的全文另存一份在 `scratch/one-free-arm-stage1-frozen.md`，之后不再改动。

第一阶段结束时刻：2026-12-14 05:03:33 +0900。
