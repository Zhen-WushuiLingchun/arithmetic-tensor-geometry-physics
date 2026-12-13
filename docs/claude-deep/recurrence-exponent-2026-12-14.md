**结论：以上游的曲线周期逼近定理为前提，$\lim_{\varepsilon\to0}\log T(\varepsilon)/\log(1/\varepsilon)$ 存在，$N=5$ 时等于 2，$N=7$ 时等于 1。这个数是本征值生成的乘法群模去单位根后的秩，由素数 2 在本征值域里的分裂方式决定。不用上游定理，经典工具只能证明上极限分别不超过 2 和恰为 1，下极限只有 Baker 型的 $10^{-11}$ 量级。**

# 环上 Hadamard 量子行走的回归指数（$N=5$ 与 $N=7$）

Claude 深度会话（台账 L-005），2026-12-14。这是 [example-assessment-2026-12-14.md](example-assessment-2026-12-14.md) 中候选 (c) 的精确版本，独立推导，没有读 Codex 的笔记和问答记录。

证据档位：**[已证明]**（完整的初等论证，或精确的计算机代数核对，或 Lean 已通过）、**[已证明·以上游为前提]**、**[数值支持]**、**[推测]**。

---

## 1. 问题与约定

位置空间 $\mathbb C^N$（基 $|j\rangle$，$j\in\mathbb Z/N$），硬币空间 $\mathbb C^2$（基 $|0\rangle,|1\rangle$）。

$$U=S\,(1\otimes H),\qquad H=\tfrac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad S|j,0\rangle=|j+1,0\rangle,\quad S|j,1\rangle=|j-1,1\rangle .$$

把两个张量因子的次序对调，或把两个硬币态的移动方向对调，谱都不变（后者相当于 $k\to-k$），所以与任务书写的 $U=S\cdot(H\otimes I)$ 是同一个问题。

$$\varepsilon(q)=\|U^q-1\|_{\mathrm{op}},\qquad T(\varepsilon)=\min\{q\ge1:\varepsilon(q)\le\varepsilon\}.$$

记 $\|y\|_{\mathbb Z}$ 为实数 $y$ 到最近整数的距离。

## 2. 谱

对位置做离散 Fourier 变换，$|\hat k\rangle=N^{-1/2}\sum_j\omega^{jk}|j\rangle$，$\omega=e^{2\pi i/N}$。$S$ 在 $|\hat k,0\rangle$ 上乘 $\omega^{-k}$，在 $|\hat k,1\rangle$ 上乘 $\omega^{k}$。所以 $U$ 分解成 $N$ 个 $2\times2$ 块

$$U_k=\begin{pmatrix}\omega^{-k}&0\\0&\omega^{k}\end{pmatrix}H,\qquad\det U_k=-1,\qquad\operatorname{tr}U_k=-i\sqrt2\,\sin\varphi_k,\quad\varphi_k=\frac{2\pi k}{N}.$$

特征方程 $\lambda^2+i\sqrt2\sin\varphi_k\,\lambda-1=0$ 的两个根是 $e^{-i\theta_k}$ 与 $-e^{i\theta_k}$，其中

$$\sin\theta_k=\frac{\sin\varphi_k}{\sqrt2},\qquad\theta_k\in[-\tfrac\pi4,\tfrac\pi4].$$

$\theta_{-k}=-\theta_k$，$\theta_0=0$。所以 $N$ 为奇数时

$$\operatorname{spec}U=\{1,-1\}\cup\{\pm e^{\pm i\theta_k}:1\le k\le\tfrac{N-1}2\},$$

每个本征值单重。[已证明：手算；对 $N=5,7$ 另用数值对角化核对，$2N$ 个本征值与上式逐一匹配，`scratch/recurrence_n5_n7.py`]

**误差公式。** $U$ 是正规矩阵，所以 $\varepsilon(q)=\max_\lambda|\lambda^q-1|$。

- $q$ 为奇数时，本征值 $-1$ 给出 $\varepsilon(q)=2$。
- $q=2m$ 时，记 $x_k=e^{2i\theta_k}$，$\gamma_k=\theta_k/\pi$，则

$$\varepsilon(2m)=\max_k|x_k^m-1|=2\max_k\sin\bigl(\pi\|m\gamma_k\|_{\mathbb Z}\bigr),\qquad 4\max_k\|m\gamma_k\|_{\mathbb Z}\le\varepsilon(2m)\le2\pi\max_k\|m\gamma_k\|_{\mathbb Z}.$$

[已证明。$q\le4000$ 时用矩阵幂直接算谱范数，与公式的最大偏差 $5\times10^{-13}$]

**$x_k$ 满足的方程。** $\cos2\theta_k=1-2\sin^2\theta_k=\cos^2\varphi_k$，所以

$$x_k+x_k^{-1}=2\cos^2\varphi_k=1+\cos\frac{4\pi k}{N}.\tag{1}$$

于是问题变成：$x_k$ 是单位圆上的代数数，$m$ 多大时所有 $x_k^m$ 同时接近 1。

## 3. 代数数据

### 3.1 $N=5$：两个独立相位

由 (1)，$y_k=x_k+x_k^{-1}$ 取 $y_1=\tfrac{3-\sqrt5}4$，$y_2=\tfrac{3+\sqrt5}4$，是 $4y^2-6y+1=0$ 的两个根。$x_1^{\pm1},x_2^{\pm1}$ 是

$$p_5(x)=4x^4-6x^3+9x^2-6x+4$$

的四个根。$\sqrt2\,U$ 的特征多项式是 $(\mu^2-2)(\mu^8-3\mu^6+9\mu^4-12\mu^2+16)$，后一个因子等于 $4\,p_5(\mu^2/2)$。[已证明，sympy 精确计算，`scratch/qwalk5_algebra.py`]

**命题 A。** 若整数 $a,b$ 使 $x_1^ax_2^b$ 是单位根，则 $a=b=0$。等价地，$1,\gamma_1,\gamma_2$ 在 $\mathbb Q$ 上线性无关。

证明。记 $K=\mathbb Q(\sqrt5)$，$D_k=y_k^2-4$，则 $x_k=(y_k\pm\sqrt{D_k})/2$。

1. $x_k$ 不是单位根。否则 $x_k$ 与 $x_k^{-1}$ 都是代数整数，$y_k$ 也是；但 $y_k$ 的范数是 $1/4$。
2. $D_1D_2=145/16$。$145$ 在 $K$ 里不是平方，因为 $145=5\cdot29$ 和 $145\cdot5=25\cdot29$ 都不是有理数的平方。$D_k<0$ 而 $K$ 是实域，所以 $D_k$ 本身也不是平方。于是 $L=K(\sqrt{D_1},\sqrt{D_2})$ 在 $K$ 上是 4 次的，Galois 群是 $(\mathbb Z/2)^2$。
3. 取 $\tau\in\mathrm{Gal}(L/K)$，固定 $\sqrt{D_1}$，把 $\sqrt{D_2}$ 变号。它固定 $x_1$，把 $x_2$ 变成 $x_2^{-1}$。
4. 若 $x_1^ax_2^b=\zeta$ 是单位根，作用 $\tau$ 得 $x_1^ax_2^{-b}$ 也是单位根，相乘得 $x_1^{2a}$ 是单位根，由第 1 步 $a=0$。同理 $b=0$。∎

[已证明，本会话的初等论证。旁证：sympy 给出 $p_5$ 不可约、Galois 群 8 阶；PSLQ 在系数不超过 $10^6$ 的范围内找不到 $\theta_1,\theta_2,\pi$ 的整数关系]

### 3.2 $N=7$：三个相位，一个独立

由 (1)，$x_k+x_k^{-1}=1+c_k/2$，$c_k=2\cos(4\pi k/7)$ 是 $c^3+c^2-2c-1=0$ 的三个根。消去 $c$ 得 $x_k^{\pm1}$（$k=1,2,3$）是

$$p_7(x)=8x^6-20x^5+36x^4-41x^3+36x^2-20x+8$$

的六个根。

**命题 B。** 记 $\zeta=e^{2\pi i/7}$，$u=\dfrac{-3+i\sqrt7}{4}$。则

$$p_7(x)=8\prod_{a\in\{3,5,6\}}(x-\zeta^au)\prod_{a\in\{1,2,4\}}(x-\zeta^au^{-1}).$$

所以每个 $x_k^{\pm1}$ 都是 $\zeta^au^{\pm1}$ 的形式，$x_k^7=u^{\pm7}$。数值上 $x_1=\zeta^4u^{-1}$，$x_2=\zeta^6u$，$x_3=\zeta^5u$。

[已证明：用 Gauss 周期 $\zeta+\zeta^2+\zeta^4=\tfrac{-1+i\sqrt7}2$ 把两个三次乘积写成 $\mathbb Q(\sqrt{-7})$ 上的多项式，sympy 精确展开后与 $p_7$ 逐项相等，`scratch/n7_exact.py`]

$u$ 满足 $2u^2+3u+2=0$，$|u|=1$，不是代数整数，所以不是单位根。$u=\pi_2^2/2$，$\pi_2=\tfrac{1+i\sqrt7}2$ 的范数是 2。

**命题 C。** 记 $\beta=\dfrac{7\arg u}{2\pi}=\dfrac{7\arccos(-3/4)}{2\pi}=2.69481\ldots$，它是无理数。则

- $q$ 不是 14 的倍数时，$\varepsilon(q)\ge\sin(\pi/7)=0.4339$；
- $\varepsilon(14m)=|u^{7m}-1|=2\sin(\pi\|m\beta\|_{\mathbb Z})$。

证明。$q$ 为奇数时 $\varepsilon=2$。$q=2m$、$7\nmid m$ 时，取两个根 $x=\zeta^3u$ 与 $x'=\zeta u^{-1}$，$xx'=\zeta^4$。由 $|ab-1|\le|a-1|+|b-1|$（$|b|=1$），$|x^m-1|+|x'^m-1|\ge|\zeta^{4m}-1|\ge2\sin(\pi/7)$。$q=14m$ 时每个 $x_k^{7m}=u^{\pm7m}$。∎ [已证明。数值上 $q\le4000$、$14\nmid q$ 时 $\varepsilon(q)$ 的最小值是 1.2475]

### 3.3 指数由什么决定

定义 $d$ 为 $U$ 的本征值生成的乘法群模去单位根后的秩。等价的说法：

- $d+1$ 是 $1,\gamma_1,\ldots,\gamma_{(N-1)/2}$ 在 $\mathbb Q$ 上张成的空间的维数；
- $\{U^q\}$ 在幺正群里的闭包是一个紧阿贝尔群，$d$ 是它的单位连通分支（一个环面）的维数；
- $\sqrt2\,U$ 是整数矩阵且 $(\sqrt2U)(\sqrt2U)^{\mathsf T}=2$，它的本征值是 Weil 2-数，$d$ 是这组 Weil 数的 angle rank（Dupuy–Kedlaya–Zureick-Brown 的术语）。

命题 A 给出 $d(5)=2$，命题 B 给出 $d(7)=1$。

**为什么是这两个数。** 设 $L$ 是 $\mathbb Q(x_k)$ 的 Galois 闭包，$L^+$ 是它的极大实子域。$x_k$ 的所有共轭都在单位圆上（它们是 $p_N$ 的根），所以 $x_k$ 在 $L$ 的每个阿基米德位上绝对值为 1。$\mu=\sqrt2e^{i\theta_k}$ 是整数矩阵 $\sqrt2U$ 的本征值，$2x_k=\mu^2$ 与 $2x_k^{-1}=\bar\mu^2$ 都是代数整数，所以 $x_k$ 在 2 以外的素位上是单位。于是它的全部算术信息在 2 上方的素理想处的赋值里。

记 $G$ 为 $L^\times$ 中满足这两条的元素构成的群。

1. 赋值映射 $G\to\bigoplus_{\mathfrak P\mid2}\mathbb Z$ 的核里的元素在所有位上绝对值为 1，是代数整数且共轭都在单位圆上，由 Kronecker 定理是单位根。所以 $G$ 模单位根的秩不超过像的秩。
2. 对 $x\in G$ 有 $x\bar x=1$，所以 $v_{\bar{\mathfrak P}}(x)=-v_{\mathfrak P}(x)$。$L^+$ 的素理想 $\mathfrak p$ 在 $L$ 中不分裂时，上方只有一个 $\mathfrak P=\bar{\mathfrak P}$，赋值为零；分裂时两个赋值相反，只有一个自由度。
3. 所以秩不超过"$L^+$ 中 2 上方、且在 $L$ 中分裂的素理想个数"。

- $N=5$：$L^+=\mathbb Q(\sqrt5,\sqrt{29})$。2 在 $\mathbb Q(\sqrt5)$ 和 $\mathbb Q(\sqrt{29})$ 里惯性（$5\equiv29\equiv5\bmod8$），在 $\mathbb Q(\sqrt{145})$ 里分裂（$145\equiv1\bmod8$），所以 $L^+$ 里 2 上方有两个素理想。上界是 2，命题 A 说明达到。
- $N=7$：$L=\mathbb Q(\zeta_7)$，$L^+=\mathbb Q(\cos\tfrac{2\pi}7)$。2 模 7 的阶是 3，在 $L^+$ 里惯性，上方只有一个素理想，它在 $L$ 里分裂成 $(\pi_2)$ 与 $(\bar\pi_2)$ 上方的两个。上界是 1。

[已证明。分裂情况用二次域和分圆域的标准判据；$N=5$ 时 $L$ 是 CM 域、$L^+=\mathbb Q(\sqrt5,\sqrt{145})$ 这一步用到复共轭在 8 阶 Galois 群里是中心元，手算，没有另行机器核对。这一小节只用来解释，不进入第 6 节定理的证明]

## 4. 上界：Dirichlet

**$N=7$。** 对每个正整数 $Q$，存在 $1\le m\le Q$ 使 $\|m\beta\|_{\mathbb Z}<1/Q$。于是 $\varepsilon(14m)<2\pi/Q$，

$$T(\varepsilon)\le14\lceil2\pi/\varepsilon\rceil .$$

**$N=5$。** 对每个正整数 $Q$，存在 $1\le m\le Q^2$ 使 $\max_k\|m\gamma_k\|_{\mathbb Z}<1/Q$（二维 Dirichlet，抽屉原理）。于是

$$T(\varepsilon)\le2\lceil2\pi/\varepsilon\rceil^2 .$$

所以 $\limsup\log T/\log(1/\varepsilon)$ 分别不超过 1 和 2。[已证明，经典]

## 5. 下界：上游定理

### 5.1 用到的陈述

出处是 `openai-math/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean`：

- `curvePeriodField`（第 22–32 行）：$\overline{\mathbb Q}$ 上光滑、Kähler 微分秩为 1 的仿射代数 $A$ 上，沿端点为 $\overline{\mathbb Q}$-点的分段 $C^1$ 路径、对形如 $\sum f\,dg$ 的 1-形式做迭代积分，这些数在 $\overline{\mathbb Q}$ 上生成的 $\mathbb C$ 的子域。
- `irrationality_exponent`（第 60–64 行）：该域里每个无理实数 $\xi$ 的无理指数等于 2。
- `integer_subspace`（第 186 行起）：$A$ 是 $d\times d$ 复矩阵，行线性无关，元素属于该域；$S$ 是有限个素数，$B_p$ 是元素为代数数的 $p$-adic 矩阵。对每个 $\epsilon>0$，存在有限个 $\mathbb Q^d$ 的真子空间，使满足 $\prod_i|(Ax)_i|\cdot\prod_{p\in S}\prod_i|(B_px)_i|_p\le\|x\|^{-\epsilon}$ 的非零整向量 $x$ 都落在其中。

`ComparatorChallenges/CurvePeriodApproximation.json` 的待比对定理名里有 `irrationality_exponent`，`CurvePeriodSubspace.json` 里有 `integer_subspace`；两个配置允许的公理都是 `propext`、`Quot.sound`、`Classical.choice`。本机没有重放。九篇预印本的正文里没有这两条定理的证明文本，只有 `lean/docs/382.md` 第 22 行的一段说明。

**成员性。** $\log x=\int_1^xdz/z$ 与 $2\pi i=\oint dz/z$ 都是 $\mathbb G_m=\operatorname{Spec}\overline{\mathbb Q}[z,z^{-1}]$ 上 $z^{-1}dz$ 沿单位圆弧的积分，端点是代数数。所以

$$\gamma_k=\frac{\log x_k}{2\pi i},\qquad\beta=\frac{7\log u}{2\pi i}$$

都属于 `curvePeriodField`，并且是实数。[已证明，按定义核对；没有在 Lean 里写出]

### 5.2 $N=7$

$\beta$ 是该域里的无理实数，无理指数为 2。展开定义：对每个 $\delta>0$，只有有限个 $m$ 满足 $\|m\beta\|_{\mathbb Z}<m^{-1-\delta}$。

设 $\varepsilon<\sin(\pi/7)$ 且 $\varepsilon(q)\le\varepsilon$。由命题 C，$q=14m$，$4\|m\beta\|_{\mathbb Z}\le\varepsilon$。$\varepsilon$ 再小一些，可以排除那有限个例外的 $m$（它们的 $\varepsilon(14m)$ 都是正数），于是 $m^{-1-\delta}\le\varepsilon/4$，即

$$T(\varepsilon)\ge14\,(4/\varepsilon)^{1/(1+\delta)}\qquad(\varepsilon\ \text{充分小}).$$

### 5.3 $N=5$

取 $d=3$，$S=\varnothing$，三个线性型 $x_0,\ \gamma_1x_0-x_1,\ \gamma_2x_0-x_2$，系数矩阵行列式为 1。设 $\max_k\|m\gamma_k\|_{\mathbb Z}\le m^{-1/2-\delta}$，$p_k$ 是最近的整数，$x=(m,p_1,p_2)$，$\|x\|\le m$。三个线性型之积不超过 $m^{-2\delta}\le\|x\|^{-2\delta}$，所以 $x$ 落在有限个真子空间之一 $c_0x_0+c_1x_1+c_2x_2=0$ 里，系数可取整数。代入：

$$m\,(c_0+c_1\gamma_1+c_2\gamma_2)=c_1(m\gamma_1-p_1)+c_2(m\gamma_2-p_2).$$

左边括号里的数由命题 A 不为零（若 $c_1=c_2=0$，则 $c_0m=0$，矛盾）。右边绝对值不超过 $(|c_1|+|c_2|)\,m^{-1/2-\delta}$。所以 $m$ 有界。对有限个子空间都如此，于是只有有限个 $m$ 满足 $\max_k\|m\gamma_k\|_{\mathbb Z}\le m^{-1/2-\delta}$，

$$T(\varepsilon)\ge2\,(4/\varepsilon)^{1/(1/2+\delta)}\qquad(\varepsilon\ \text{充分小}).$$

## 6. 定理

> **定理。** 以 `irrationality_exponent` 与 `integer_subspace` 为前提，
> $$\lim_{\varepsilon\to0}\frac{\log T(\varepsilon)}{\log(1/\varepsilon)}=\begin{cases}2,&N=5,\\[2pt]1,&N=7.\end{cases}$$
> 更精确地，对每个 $\delta>0$，$\varepsilon$ 充分小时
> $$2\,(4/\varepsilon)^{2/(1+2\delta)}\le T_5(\varepsilon)\le2\lceil2\pi/\varepsilon\rceil^2,\qquad14\,(4/\varepsilon)^{1/(1+\delta)}\le T_7(\varepsilon)\le14\lceil2\pi/\varepsilon\rceil .$$
> "充分小"的门槛依赖 $\delta$，不可有效计算。

[已证明·以上游为前提。$N=7$ 只用 `irrationality_exponent`；$N=5$ 用 `integer_subspace` 和命题 A]

用任务最初的问法：误差缩小十倍，五格点环上等待步数乘 $10^{2+o(1)}$，七格点环上乘 $10^{1+o(1)}$。

一般形式（同样的证明）：对任何元素为代数数的幺正矩阵，$d\ge1$ 时 $\lim\log T/\log(1/\varepsilon)=d$。[已证明·以上游为前提；一般情形的细节没有逐条写出]

## 7. 与经典结果的比较

| 工具 | 给出什么 | $N=5$ | $N=7$ |
| --- | --- | --- | --- |
| 整性（Liouville 型） | $U^q\ne1$ 且 $U^q-1$ 的元素在 $2^{-q/2}\mathbb Z$ 里，故 $\varepsilon(q)\ge2^{-q/2}$ | $T\ge2\log_2(1/\varepsilon)$ | 同左 |
| Dirichlet | 上界 | $\limsup\le2$ | $\limsup\le1$ |
| 连分数理论 | 一维时最佳逼近满足 $\|m_n\beta\|>1/(2m_{n+1})$，所以有任意小的 $\varepsilon$ 使 $T\ge c/\varepsilon$ | $\limsup\ge1$（只看一个相位） | $\limsup=1$ |
| Baker–Wüstholz 1993 | $\lvert b_1\log\alpha_1+b_2\log\alpha_2\rvert\ge B^{-C}$，可有效计算 | $\liminf\ge1/C$，$C\approx2\times10^{11}$ | $\liminf\ge1/C$，$C\approx6\times10^{10}$ |
| 度量理论 | 对几乎所有相位，指数等于相位个数 | 预期 2 | 不适用（相位不独立） |
| 上游定理 | 匹配的下界 | $\lim=2$ | $\lim=1$ |

说明：

- 整性下界里的"$U^q\ne1$"有一个初等证明：模 2 之后格点和服从 $s_j'=s_{j-1}+s_{j+1}$（Rule 90），$N$ 不是 2 的幂时它不是幂零的。[已证明；$N=5$ 的情形已在 Lean 里通过，见第 9 节]
- $C$ 的数值按我记忆中的常数公式 $C(n,d)=18(n+1)!\,n^{n+1}(32d)^{n+2}\log(2nd)$ 乘以修正高度估算，取 $n=2$，$d=4$（$N=5$）或 $d=2$（$N=7$）。公式没有对照原文，量级仅供示意。[推测]
- 所以在上游定理之前，$N=7$ 的问题是"下极限是否等于 1"，即 $\beta$ 的部分商会不会长得太快；$N=5$ 的问题是上下极限是否都等于 2。两者都归结为"代数数的对数除以 $2\pi i$"的逼近指数。在我的知识范围内（截至 2026 年年中）这是公开问题，$\pi$ 本身的无理指数的最好上界约为 7.1。
- 连续时间行走 $e^{-iA\tau}$ 的频率是代数数，$N=5$ 时只有一个独立频率比 $(3-\sqrt5)/2$，$\varepsilon\cdot\tau\to4.8798$；这是 Lagrange 定理，多频率时用 Schmidt 1970 年的子空间定理。离散时间的相位是对数，才落到经典定理之外。
- Leopoldt 篇的 Corollary "Complex logarithms"（该文 `main.tex` 第 4889–4907 行）给出的对数多项式值下界是 $2^{-2^{(\log_2H)^C}}$，对线性型弱于 Baker，这里用不上。

## 8. 数值

脚本 `scratch/recurrence_n5_n7.py`（2 秒）与此前的 `scratch/qwalk5_revival.py`、`scratch/n7_probe.py`。

**暴力搜索**（矩阵幂，$q\le4000$）：

| | $T(0.5)$ | $T(0.3)$ | $T(0.1)$ | $T(0.05)$ |
| --- | --- | --- | --- | --- |
| $N=5$ | 102 | 102 | 264 | 6142 |
| $N=7$ | 140 | 182 | 504 | 826 |

$T_5(0.05)=6142$ 取自到 $2\times10^8$ 的搜索。中等精度下五格点环可以更快，渐近规律要到 $\varepsilon\lesssim0.05$ 才显出来；达到 $\varepsilon\le10^{-3}$ 需要 $T_7=11606$，$T_5=20589690$。

**$N=7$，连分数**（160 位精度，收敛分母到 60 位）：$\beta$ 的前 20 个部分商是 $2,1,2,3,1,1,1,1,2,5,11,1,1,12,2,8,16,1,1,2$，前 120 个里最大的是 855。在全部收敛分母上 $\varepsilon\cdot T\in[0.10,\,75.5]$；分母 50–60 位时 $\log T/\log(1/\varepsilon)$ 在 1.01 到 1.03 之间。

**$N=5$，格约化**（三维格的 LLL 加小系数枚举，$m$ 到 $10^{41}$）：共 95 个记录点，其中 $m\ge100$ 的点上 $\varepsilon\sqrt T\in[0.40,\,7.2]$；$m$ 为 38–41 位时 $\log T/\log(1/\varepsilon)$ 在 2.04 到 2.08 之间，向 2 收敛的速度是 $1/\log$。到 $2\times10^8$ 的暴力搜索给出的 13 个记录步数，格约化方法全部找回。

[数值支持。格约化找到的是候选的最佳逼近，不保证没有遗漏，所以它支持的是"上界紧"和"没有看到反常早的复原"，不是下界的证明]

## 9. Lean 4.36.0 + Mathlib 的可行性

**已经通过的部分。** `scratch/RecurrenceCheck.lean` 在 Lean 4.36.0 与本机已编译的 Mathlib v4.36.0 下通过，用时 18 秒，依赖的公理只有 `propext`、`Classical.choice`、`Quot.sound`（输出在 `scratch/RecurrenceCheck.out`）。它不属于讲义的 Lean 库，没有经过 lake。内容：

- `iteratedIntegral`、`curvePeriodField` 两个定义，从挑战文件原样抄录，在 4.36.0 下不用改；
- `IrrationalityExponentStatement`、`IntegerSubspaceStatement`：两条上游定理写成 `Prop`；
- `integer_subspace_archimedean`：由后者推出 $S=\varnothing$ 的特例，即 5.3 用的形式；
- `M5_mul_transpose`：五格点环的整数矩阵满足 $MM^{\mathsf T}=2$（`decide +kernel`）；
- `A5_pow_ne_zero`：Rule 90 在五格点环上对所有 $t$ 有 $A^t\ne0$（由 $A^4=A$ 归纳）。

**能完整证明、尚未写的部分。**

| 步骤 | 做法 | 估计 |
| --- | --- | --- |
| $N=7$ 的对应有限事实 | $14\times14$ 的 `decide`；$A^8=A$ | 小 |
| 由模 2 事实推出 $U^q\ne c\cdot1$ 与 $\varepsilon(q)\ge2^{-q/2}$ | 矩阵恒等式 $\bar M^t=B\,A^{t-1}\Sigma$ | 小 |
| $U$ 的谱 | 给出 Fourier 本征向量，或验证整数矩阵恒等式 $(M^2-2)\,P(M)=0$ 再证极小多项式 | 中 |
| $\varepsilon(q)=\max\lvert\lambda^q-1\rvert$ | 正规元的范数等于谱半径，Mathlib 的 C⋆-代数部分有 | 中 |
| 命题 B（$p_7$ 的分解）与 $u$ 不是单位根 | 多项式恒等式用 `ring`；非整性用极小多项式 | 中 |
| 命题 C | 三角不等式 | 小 |
| 一维 Dirichlet | Mathlib 已有 `Real.exists_int_int_abs_mul_sub_le` | 现成 |
| 二维 Dirichlet | 抽屉原理，自己写 | 中，约百行 |
| 由假设推出极限 | `rpow`、对数、滤子的常规操作 | 中，几百行 |
| 命题 A | 要在 Lean 里构造 $L/K$ 和自同构 $\tau$；或改写成不用 Galois 理论的形式 | 大 |
| 成员性 $\gamma_k,\beta\in$ `curvePeriodField` | 需要 Laurent 多项式环的光滑性、Kähler 微分秩为 1、一条显式路径和一个初等积分。Mathlib 有局部化的光滑性和多项式环的微分，具体引理名没有核对 | 大 |

**只能作为显式假设的部分。** `irrationality_exponent` 与 `integer_subspace` 的陈述。上游的解答模块依赖整个 OAI 库（Lean 4.34.1），不能直接导入。

**建议的顺序。** 先做 $N=7$：只需要 `irrationality_exponent` 一条假设，不需要命题 A，全部代数事实都在 $\mathbb Q(\sqrt{-7})$ 和 $\mathbb Q(\zeta_7)$ 里。成员性先作第二条显式假设，之后再补。$N=5$ 放在后面，命题 A 可以先作假设。

最终定理在 Lean 里的形状（示意）：

```lean
theorem recurrence_exponent_seven
    (hIrr : IrrationalityExponentStatement)
    (hmem : ((β : ℝ) : ℂ) ∈ curvePeriodField) :
    Filter.Tendsto (fun ε : ℝ => Real.log (T 7 ε) / Real.log (1 / ε))
      (nhdsWithin 0 (Set.Ioi 0)) (nhds 1)
```

## 10. 没有解决的和有风险的

1. **上游。** 两条上游定理蕴含 $\pi$ 的无理指数为 2。它们有 Comparator 配置，但本机没有重放，预印本里没有证明文本。讲义只能写成"以 Lean 陈述为前提"。
2. **不可有效。** 定理对任何给定的 $\varepsilon$ 不提供保证。数值到 $10^{-40}$ 没有看到反常，但这不是证明。
3. **$d(N)$ 的一般公式。** 第 3.3 节的解释只对 $N=5,7$ 核对了。$N\le21$ 的数值表见主文件例一；7 的倍数处出现反常（$d(14)=1$，$d(21)=8$），原因应当相同，没有证明。
4. **新颖性。** 回归时间与同时逼近的关系是旧知识。精确指数、七格点环的反常、Weil 数的读法是否见于文献，只做过一次检索，没有找到。
5. **Lean 的两块硬骨头**是成员性和命题 A，都不是一两天的工作。

## 11. 文献

- N. Konno, Y. Shimizu, M. Takei, *Periodicity for the Hadamard walk on cycles*, Interdiscip. Inform. Sci. 23 (2017) 1–8, [arXiv:1504.06396](https://arxiv.org/abs/1504.06396)。只有 $N=2,4,8$ 有周期。题录已核对。
- T. Dupuy, K. Kedlaya, D. Zureick-Brown, *Angle ranks of abelian varieties*, [arXiv:2112.02455](https://arxiv.org/abs/2112.02455)。题录已核对，内容没有逐条核对。
- A. Baker, G. Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. 442 (1993) 19–62。题录已核对，常数公式凭记忆。
- W. M. Schmidt, *Diophantine Approximation*, Lecture Notes in Math. 785。子空间定理及其对同时逼近的推论。凭记忆，待核。
- P. R. Dukes, *Quantum state revivals in quantum walks on cycles*, Results in Physics 4 (2014) 189。凭记忆，待核。
