（占位：判决与结论写在第二阶段完成之后，此行届时替换。）

## 第一阶段：独立推导（此时未打开 `notes/chiral-shell.md`）

读过的材料只有任务说明、`chapters/applications/{modes,poles,shells}.tex`、`chapters/applications/{angle,rates}.tex`。下面每条结论后面的方括号是证据档：**已证明**（本文给出完整论证）、**已证明·依赖上游**（论证完整，但用到第六章的命题 `prop:rectangular`，它依赖 ATG 定理 8.3 与 ETG 的欧氏谱定理，本文没有重审这两条）、**数值支持**、**推测**。凭记忆引的文献都标"待核"。

### 1.0 设定与记号

- $V=\bigoplus_{h\ge0}V_h$：酉、CFT 型（$V_0=\mathbb C\mathbf 1$）、整数分次，各层有限维。$Y(a,z)=\sum_n a_{(n)}z^{-n-1}$。$a\in V_h$ 时 $a_{(n)}$ 把 $L_0$ 的本征值改变 $h-n-1$，也就是 $[z^b]Y(a,z)$ 把能量从 $e$ 改成 $e+b+h$。这与 `modes.tex` 第 89 行的式 `eq:energy-rule` 是同一条规则。
- $M$：非零 $V$ 模，$L_0$ 可对角化，本征值有下界，最小者记 $\Delta_M$，各本征空间有限维。**相对能量**指 $e=L_0-\Delta_M\ge0$。$\Delta_V=0$。
- 累计维数 $D_V(H)=\sum_{h\le H}\dim V_h$，$D_M(x)=\sum_{e\le x}\dim M_{\Delta_M+e}$，$x$ 可取实数，$x<0$ 时为零。
- $Z_W(\beta)=\operatorname{Tr}_We^{-\beta(L_0-\Delta_W)}\in[1,\infty]$，允许发散。
- $(\cdot,\cdot)$：$V$ 上的不变双线性型，归一化 $(\mathbf 1,\mathbf 1)=1$。酉性给出反线性对合 $\theta$ 与正定内积 $\langle a,b\rangle=(\theta a,b)$，$\theta$ 与全部 $L_n$ 交换。（待核：Frenkel–Huang–Lepowsky 1993 第 5 章；Li 1994；Dong–Lin 2014。）
- 记 $V_+^{\le H}=\bigoplus_{1\le h\le H}V_h$，维数 $D_V(H)-1$。

酉性在下面只用在两处：$(\cdot,\cdot)$ 非退化；等权方块定号。

### 1.1 最高极点

**引理 1** [已证明]。设 $a\in V_h$，$b\in V_{h'}$，$h,h'\ge1$，$L=h+h'-1$。在任何 $V$ 模 $M$ 上，
$$(z-w)^L\,[Y_M(a,z),Y_M(b,w)]=B(a,b)\,\delta(z,w)\,\mathrm{Id}_M,\qquad a_{(L)}b=B(a,b)\mathbf 1 .$$

*证明。* 交换子公式 $[Y_M(a,z),Y_M(b,w)]=\sum_{j\ge0}Y_M(a_{(j)}b,w)\,\partial_w^{(j)}\delta(z,w)$ 是有限和，在模上同样成立。$a_{(j)}b$ 的权是 $h+h'-1-j$：$j>L$ 时权为负，该项为零；$j=L$ 时落在 $V_0=\mathbb C\mathbf 1$，而 $Y_M(\mathbf 1,w)=\mathrm{Id}_M$。再用 $(z-w)^L\partial_w^{(j)}\delta=0$（$j<L$）与 $(z-w)^L\partial_w^{(L)}\delta=\delta$。∎

说明三点。其一，引理只用到 CFT 型，不用酉性。其二，系数 $B(a,b)$ 是 $V$ 里的数，与 $M$ 无关，所以搬到模上不用另算。其三，`poles.tex` 第 37 行的引理 `lem:highest-pole` 是它在自由费米子超代数里的版本，那里的 $C_{IJ}$ 就是 $B$，多出的符号 $(-1)^{m^2}$ 来自奇场用反交换子。

### 1.2 系数矩阵在全部后裔上可逆

**引理 2** [已证明]。$B(a,b)=(-1)^{h}\big(e^{L_{-1}}e^{L_1}a,\ b\big)$。

*证明。* 不变性 $(Y(a,z)u,v)=(u,Y(e^{zL_1}(-z^{-2})^{L_0}a,z^{-1})v)$ 中取 $u=b,v=\mathbf 1$，并用 $Y(x,z^{-1})\mathbf 1=e^{z^{-1}L_{-1}}x$：
$$\sum_n(a_{(n)}b,\mathbf 1)z^{-n-1}=(-1)^hz^{-2h}\sum_{k,l}\frac{z^{k-l}}{k!\,l!}\,(b,L_{-1}^lL_1^ka).$$
左边只有 $n=L$ 一项，等于 $B(a,b)z^{-h-h'}$。右边配对非零要求 $h-k+l=h'$，$z$ 的幂次恰是 $-h-h'$。对 $k,l$ 求和就是 $e^{L_{-1}}e^{L_1}a$ 在 $V_{h'}$ 上的分量。∎

核对：$B(\omega,\omega)=(\omega,\omega)=c/2$，与 $\omega_{(3)}\omega=L_2\omega=\tfrac c2\mathbf 1$ 相符；$B(\omega,L_{-1}\omega)=(L_{-1}\omega,L_{-1}\omega)=2c$，与 $L_3L_{-1}\omega=4L_2\omega$ 相符。两者都由 `chiral_shell_modes.py` 的 H 段用符号 $c$ 复算。

**命题 3** [已证明]。
1. 对每个 $H\ge1$，$B$ 在 $V_+^{\le H}$ 上非退化。
2. 对每个 $h\ge1$，$B$ 在 $V_h\times V_h$ 上非退化。更精确地，$(-1)^hB(\theta a,b)=\sum_{k\ge0}\langle L_1^ka,L_1^kb\rangle/(k!)^2$ 是 $V_h$ 上的正定 Hermite 型，且不小于 $\langle a,b\rangle$。
3. $B(a,b)=(-1)^{h+h'}B(b,a)$。不同权之间的矩阵元一般非零。

*证明。* 第 1 条。$e^{L_1}$ 降权，且它在 $V_0$ 上的分量为零，因为 $(\mathbf 1,L_1^ha)=(L_{-1}^h\mathbf 1,a)=0$。所以 $e^{L_1}$ 保持 $V_+^{\le H}$，按权分块是对角块为单位阵的上三角。记 $P$ 为到 $V_+^{\le H}$ 的投影，$Pe^{L_{-1}}$ 限制在 $V_+^{\le H}$ 上是对角块为单位阵的下三角。于是
$$B(a,b)=(-1)^h\big((Pe^{L_{-1}})(e^{L_1})a,\ b\big),$$
矩阵是"符号对角阵 × 幺幂下三角 × 幺幂上三角 × Gram 阵"。Gram 阵按权分块对角，酉性保证每块非退化。四个因子都可逆，行列式为 $\pm\det(\text{Gram})$。

第 2 条。等权时只剩 $k=l$ 的项，$B(a,b)=(-1)^h\sum_k(L_1^ka,L_1^kb)/(k!)^2$，把 $a$ 换成 $\theta a$ 并用 $\theta L_1=L_1\theta$。$k=0$ 项就是 $\langle a,b\rangle$。

第 3 条来自斜对称性 $a_{(n)}b=\sum_k(-1)^{n+k+1}L_{-1}^{(k)}b_{(n+k)}a$ 的真空分量。∎

这回答了问题 (1) 的可逆性部分，补四点说明。

- **全部后裔。** 命题对整个 $V_h$ 成立，没有挑准素场。两个准素场之间 $B(a,b)=(-1)^h(a,b)\delta_{hh'}$；后裔把不同权混在一起，例如 $B(\omega,L_{-1}\omega)=2c$。混合的那部分是幺幂三角阵，不影响可逆。这与第七章把 $C$ 写成 $\pm QQ^{\mathsf T}$（`poles.tex` 的"把行列式换成单位阵"一节）是同一个结构，只是对角块从 $1$ 换成了各层的 Gram 阵。
- **真正用到的是单性。** 第 1 条只用了不变型非退化。对 Virasoro 的万有真空模（不除去零模长向量），H 段算出权 $\le6$ 的行列式
  $$\det B=-\det(\text{Gram})=-\tfrac34c^{10}(2c-1)(5c+22)^4(7c+68).$$
  在 $c=\tfrac12$ 它为零，因为万有的那个代数在权 6 有零模长向量；除去以后得到 $L(\tfrac12,0)$，$B$ 才可逆。所以"在全部后裔上可逆"必须在单商上讲。酉且 CFT 型的 $V$ 自动是单的（待核出处）。
- **与第七章 $-5$ 的差别。** `shells.tex` 警告两边都删到同一能层会剩下 $-5$ 或 $21$，那是在问整数逆。在复数域上等权方块本身可逆（第 2 条）。一般的 $V$ 没有现成的整数结构，这里不讨论整数性。
- **超代数。** 奇场之间把交换子换成反交换子，其余不变。自由费米子（半整数权）属于这种情形。

### 1.3 交叉分解与两道秩

沿用 `angle.tex` 的四站记法：目标 $Y_{abcd}=\delta_{ac}\delta_{bd}$，$A,C$ 各带第一根线的标号，$B,D$ 各带第二根线的标号。

**命题 4（累计版）** [已证明]。取整数 $H\ge1$、实数 $E\ge0$、整数 $s$。第一根线的标号取 $V_+^{\le H}$ 的齐次基，第二根线的标号取 $M$ 中相对能量不超过 $E$ 的 $L_0$ 本征基，
$$d_1=D_V(H)-1,\qquad d_2=D_M(E).$$
则 $Y=X_++X_-$ 精确成立，且
$$\operatorname{rank}_{AB|CD}X_+\le 2H^2\,D_M(E+H+s),\qquad \operatorname{rank}_{AD|CB}X_-\le 2H^2\,D_M(E+H-s-1).$$

*证明。* 记 $x[b]=[z^b]Y_M(x,z)$，$u_j=(-1)^j\binom Lj$。对引理 1 取 $[z^{-s-1}w^s]$，再取矩阵元：
$$\sum_{j=0}^{L}u_j\sum_\gamma\langle\alpha|a[-s-h-h'+j]|\gamma\rangle\langle\gamma|b[s-j]|\beta\rangle
-\sum_{j=0}^{L}u_j\sum_\gamma\langle\alpha|b[s-j]|\gamma\rangle\langle\gamma|a[-s-h-h'+j]|\beta\rangle=B(a,b)\,\delta_{\alpha\beta}.$$
两个 $\gamma$ 和都是有限和。中间态的相对能量是

| 次序 | 先作用的系数 | $\gamma$ 的能量 | 范围（用 $0\le j\le h+h'-1$） |
|---|---|---|---|
| 第一种 | $b[s-j]$ | $e_\beta+h'+s-j$ | $[\,e_\beta-h+1+s,\ e_\beta+h'+s\,]$ |
| 第二种 | $a[-s-h-h'+j]$ | $e_\beta-h'-s+j$ | $[\,e_\beta-h'-s,\ e_\beta+h-1-s\,]$ |

所以上界分别是 $E+H+s$ 与 $E+H-s-1$，能量为负的项自动为零（这里用到正能）。第一项按 $(a,\alpha)\,|\,(b,\beta)$ 分解，秩标号取 $(h',j,\gamma)$：左因子 $u_j\langle\alpha|a[-s-h_a-h'+j]|\gamma\rangle$ 只看 $a,\alpha$，右因子 $\delta_{h_b,h'}\langle\gamma|b[s-j]|\beta\rangle$ 只看 $b,\beta$。$h'$ 有 $H$ 种，$j$ 至多 $2H$ 种。第二项按 $(b,\alpha)\,|\,(a,\beta)$ 分解，同样计数。最后在 $a$ 这个指标上乘 $B^{-1}$（命题 3 第 1 条）。这是单个站上的线性变换，两道割都不增秩。∎

**命题 5（定能层版）** [已证明]。取整数 $H\ge1$、$M$ 的一个相对能级 $e_0$、整数 $s$。两根线的标号分别取 $V_H$ 的基与 $M_{\Delta_M+e_0}$ 的基。则 $Y=X_++X_-$，
$$\operatorname{rank}X_+\le D_M(e_0+H+s)-D_M(e_0-H+s),\qquad \operatorname{rank}X_-\le D_M(e_0+H-s-1)-D_M(e_0-H-s-1).$$

*证明。* 现在 $h=h'=H$、$e_\alpha=e_\beta=e_0$ 都固定，给定 $\gamma$ 以后 $j$ 被能量唯一确定，秩标号只需 $\gamma$。可逆性用命题 3 第 2 条，不必像 `shells.tex` 第 45 行那样先留整张表再选行。∎

问题 (1) 点名的三件事：

- **能量零点。** 秩上界里只出现 $M$ 自己的相对能量 $L_0-\Delta_M$ 和 $V$ 的权。$c/24$ 不出现。中间态都在同一个 $M$ 里，场只把能量移动整数，所以只有能量差有意义，而零点由"负能量的项为零"这一句钉在 $\Delta_M$。
- **中间能量。** 上表。两种次序的最大值都取得到：`chiral_shell_modes.py` 的 G 段在带荷 Fock 模上逐系数验证了等式，并记录到中间态的最高能量恰为 $E+H+s$ 与 $E+H-s-1$（$s=-2,\dots,2$）。两个上界之和恒为 $2(E+H)-1$，$s$ 只在两种次序之间挪动。
- **模。** 第一根线的标号来自 $V$ 的场，第二根线和两台中继的标号都来自 $M$ 的态。所以秩上界只含 $D_M$，$D_V$ 只出现在第一根线的维数里。$M$ 的 $L_0$ 本征值不必落在同一个陪集 $\Delta_M+\mathbb Z$ 里，$E$ 取实数即可。

**一个不用几何的特例** [已证明]。取 $s=E+H$，第二种次序的中间能量恒为负，$X_-=0$。此时 $Y=X_+$，而 $\operatorname{rank}_{AB|CD}Y=d_1d_2$，于是
$$\big(D_V(H)-1\big)\,D_M(E)\le 2H^2\,D_M(2E+2H).\tag{1.1}$$
G 段验证了 $s=E+H$ 时第二种次序先作用的系数在低能态上恒为零，只用第一种次序等式仍成立。

另一个特例：第二根线只取一个最低权向量（$d_2=1$），两道割变成同一道，秩次可加给出
$$D_V(H)-1\le 4H^2\,D_M(H).\tag{1.2}$$

### 1.4 与欧氏几何一侧合并

**命题 6（有限形式）** [已证明·依赖上游]。设命题 4 中 $d_1,d_2\ge2$，记 $\tau=\log_2d_1$，$\upsilon=\log_2d_2$，$\sigma_\pm=\log_2\max(1,\text{两道秩上界})$。对每个 $c\in[-1,1]$，至少有一个符号满足
$$\sigma_\pm\ \ge\ \sqrt{\tau^2+\upsilon^2\pm2\tau\upsilon c}\ -\ 2^{3/4}\sqrt{\tau+\upsilon}.$$

*证明。* `angle.tex` 第 130 行的命题 `prop:rectangular`：若 $\kappa_\pm=\sqrt{\tau^2+\upsilon^2\pm2\tau\upsilon c}$ 都严格大于 $\sigma_\pm$，则 $F\le2^{-G_+/\Delta}+2^{-G_-/\Delta}$，$G_\pm=(\kappa_\pm-\sigma_\pm)^2/(\tau+\upsilon)$，$\Delta=\sqrt{2-2c}+\sqrt{2+2c}\le2\sqrt2$。我们的分解是精确的，$F=1$。若两个符号都不满足结论，则 $G_\pm>\Delta$，右边小于 $1$，矛盾。$c=\pm1$ 由连续性得到。∎

这里只用了强逆界在 $F=1$ 处的那一点信息，付出的代价是 $2^{3/4}\sqrt{\tau+\upsilon}$ 这个平方根量级的修正。

要去掉多项式因子和平方根修正，就取张量幂。$V^{\otimes n}$ 仍是酉、CFT 型、整数分次的顶点算子代数，$M^{\otimes n}$ 是它的模，相对能量相加。

**引理 7（每份熵）** [已证明]。设 $W$ 是 $V$ 或 $M$。$D_{W^{\otimes(n+m)}}(x+y)\ge D_{W^{\otimes n}}(x)D_{W^{\otimes m}}(y)$，所以
$$s_W(x):=\lim_{n\to\infty}\tfrac1n\ln D_{W^{\otimes n}}(nx)=\sup_n\tfrac1n\ln D_{W^{\otimes n}}(nx)\in[0,\infty]$$
存在，关于 $x$ 非减。并且对一切 $\beta>0$：
- (a) $s_W(x)\le\beta x+\ln Z_W(\beta)$；
- (b) $\ln Z_W(\beta)\le\sup_{x\ge0}\,[\,s_W(x)-\beta x\,]$。

*证明。* 极限存在是 Fekete 引理。(a) 是 Chernoff 界：能量不超过 $nx$ 的每个态在 $Z_W(\beta)^n$ 中至少贡献 $e^{-\beta nx}$。(b)：先把 $W$ 截到相对能量 $\le K$，记为 $W^{(K)}$。$n$ 份的总能量落在 $[0,nK]$，分成 $nN$ 段，每段长 $K/N$。第 $i$ 段里的态数不超过 $D_{W^{\otimes n}}(iK/N)\le e^{n s_W(x_i)}$，$x_i=iK/(nN)$，每个态的权不超过 $e^{-\beta(i-1)K/N}$。于是
$$n\ln Z_{W^{(K)}}(\beta)\le\ln(nN+1)+\beta K/N+n\sup_x[s_W(x)-\beta x].$$
除以 $n$ 令 $n\to\infty$，再令 $K\to\infty$（单调收敛）。∎

(a)(b) 合起来说 $\ln Z_W$ 与 $s_W$ 互为 Legendre 变换，$s_W(x)=\inf_\beta[\beta x+\ln Z_W(\beta)]$。下面的证明只用 (a)(b) 本身；数值核查里用这个下确界公式算 $s_W$。$Z_W$ 处处发散时 $s_W\equiv\infty$，下面的不等式按"右边无穷则左边无穷"理解。

**定理 8（熵形式）** [已证明·依赖上游]。对一切实数 $h>0$、$e\ge0$、$\xi$ 和一切 $c\in[-1,1]$，记 $t=s_V(h)$，$u=s_M(e)$，$\rho_\pm=s_M(e+h\pm\xi)$。则
$$\rho_+\ge\sqrt{t^2+u^2+2tuc}\quad\text{或}\quad\rho_-\ge\sqrt{t^2+u^2-2tuc}.\tag{1.3}$$
等价地（对 $c$ 取遍 $[-1,1]$），$(\rho_+,\rho_-)$ 落在 `rates.tex` 第 16 行式 `eq:relay-region` 的区域里：
$$\max(\rho_+,\rho_-)\ge t+u\quad\text{或}\quad\rho_+^2+\rho_-^2\ge2(t^2+u^2).$$
特别地，取 $\xi=0$、$c=0$：
$$\boxed{\ s_M(e+h)^2\ \ge\ s_V(h)^2+s_M(e)^2\ }\tag{S}$$

*证明。* 对 $V^{\otimes n},M^{\otimes n}$ 用命题 6，取 $H_n=\lfloor nh\rfloor$、$E_n=ne$、$s_n=\lfloor n\xi\rfloor$。$V$ 的权是整数，所以 $D_{V^{\otimes n}}(H_n)=D_{V^{\otimes n}}(nh)$，$\tau_n\ln2/n\to t$。同理 $\upsilon_n\ln2/n\to u$。两道秩上界的对数不超过 $\ln(2n^2h^2)+n\,s_M(e+h\pm\xi)$：第一道用 $E_n+H_n+s_n\le n(e+h+\xi)$，第二道用 $E_n+H_n-s_n-1\le n(e+h-\xi)$，再用引理 7 的上确界表示。修正项 $2^{3/4}\sqrt{\tau_n+\upsilon_n}=O(\sqrt n)$。除以 $n$ 取极限，无穷多个 $n$ 取同一符号。某根线的维数恒为一的退化情形（$t=0$ 或 $u=0$）不经过命题 6：两道割此时是同一道，秩次可加直接给出 $\max(\rho_+,\rho_-)\ge t+u$。从 (1.3) 到区域的推理与 `rates.tex` 的"先证不可能的一侧"相同。∎

(S) 说：**熵的平方对能量超可加**。$M=V$ 时就是 $s_V(e+h)^2\ge s_V(e)^2+s_V(h)^2$。

**定理 9（热形式）** [已证明·依赖上游]。对一切 $\beta>0$ 与 $0<\theta<\pi/2$，
$$\boxed{\ \ln Z_M(\beta)\ \ge\ \cos\theta\,\ln Z_V\!\Big(\frac{\beta}{\cos\theta}\Big)+\sin\theta\,\ln Z_M\!\Big(\frac{\beta}{\sin\theta}\Big)\ }\tag{T}$$
用温度写：$T=1/\beta$，$T_1=T\cos\theta$，$T_2=T\sin\theta$，$\Psi_W(T)=T\ln Z_W(1/T)$（自由能的相反数）。则
$$\Psi_M(T)\ \ge\ \Psi_V(T_1)+\Psi_M(T_2)\qquad\text{只要}\quad T^2=T_1^2+T_2^2 .$$

*证明。* 由引理 7(a)、(S) 与 $\sqrt{x^2+y^2}\ge x\cos\theta+y\sin\theta$，
$$\ln Z_M(\beta)\ge s_M(e+h)-\beta(e+h)\ge\cos\theta\Big[s_V(h)-\tfrac{\beta}{\cos\theta}h\Big]+\sin\theta\Big[s_M(e)-\tfrac{\beta}{\sin\theta}e\Big].$$
对 $h,e$ 分别取上确界，用引理 7(b)。∎

反过来，(T) 对一切 $\beta,\theta$ 成立也推出 (S)：在 $s=\inf_\beta[\beta x+\ln Z]$ 中取 $\beta_1=\beta/\cos\theta$、$\beta_2=\beta/\sin\theta$ 即可。所以 **(T) 与 (S) 等价**，(T) 没有丢掉 $\xi=0$ 那部分信息。$\xi\ne0$ 的 (1.3) 是"二者居一"，我没有找到把它线性化成配分函数不等式的办法。单看函数不等式，它不被 (S) 蕴含：把 $s^2$ 换成超可加函数 $\lfloor x\rfloor$，(1.3) 在 $e=h=1,\xi=\tfrac12$ 处不成立。这个例子里的 $s$ 不是凹的；对凹的 $s$ 二者是否等价，我没有判定。

问题 (2) 点名的几件事：

- **两个温度的系数。** 是 $\cos\theta$ 与 $\sin\theta$，即 $T_1/T$ 与 $T_2/T$，平方和为一。两个温度都比 $T$ 低。系数来自把 $\sqrt{t^2+u^2}$ 写成支撑函数，根源是圆弧。
- **张量幂上一致。** (T) 对 $\ln Z$ 是一次齐次的。把 $(V,M)$ 换成 $(V^{\otimes n},M^{\otimes n})$，两边同乘 $n$。对不同的 $(V_i,M_i)$ 作张量积，不等式逐项相加。所以张量幂既不能放大也不能破坏它，(T) 已经是正则化以后的形式。有限形式（命题 6）则不一致：它带 $O(\sqrt{\tau+\upsilon})$ 的修正和 $2H^2$ 的因子，$n$ 份的结论严格强于一份的结论除以修正。
- **能量零点。** (T) 在能量平移下不是不变的。若把两边的 $Z$ 都换成特征标 $\chi=q^{\Delta-c/24}Z$，$\Psi_V$ 多出 $c/24$，$\Psi_M$ 多出 $c/24-\Delta_M$，右边比左边多出一个 $c/24$，在低温端不等式变成 $0\ge c/24$。`chiral_shell_checks.py` 的 C 段显示，用特征标的零点时余量最小值恰为 $-c/24$（$c=\tfrac12$ 时 $-0.020833$，$c=1$ 时 $-0.041667$，$E_8$ 时 $-0.333333$）。正确的零点是真空能量为零、模减去自己的最低权。
- **谁是谁。** 右边第一项的 $Z_V$ 来自第一根线（场），第二项和左边的 $Z_M$ 来自第二根线与中继（态）。把 $V$ 换成任何带同一分次的子代数，(T) 仍成立但更弱。

### 1.5 几条推论

**推论 10。**
- (a) [已证明，不用几何] $Z_M(\beta)\ge Z_V(\beta)$ 对一切 $\beta>0$。由 (1.2) 取张量幂得 $s_V\le s_M$，再用引理 7。也是 (T) 在 $\theta\to0$ 的极限。
- (b) [已证明·依赖上游] 取 $M=V$。$g(x)=\Psi_V(\sqrt x)$ 超可加且非负，所以
  $$A_V:=\lim_{\beta\to0}\beta\ln Z_V(\beta)=\sup_{\beta>0}\beta\ln Z_V(\beta)\in[0,\infty],$$
  极限存在，$V\ne\mathbb C$ 时为正。于是 $\ln Z_V(\beta)\le A_V/\beta$，$s_V(h)\le2\sqrt{A_Vh}$，且 $s_V(h)^2/h$ 的极限存在并等于 $4A_V$。若 $V$ 另有模不变的特征标，则 $A_V=\pi^2c_{\rm eff}/6$；这一句用到外部输入，定理本身不用。
- (c) [已证明·依赖上游] $\liminf_{\beta\to0}\beta\ln Z_M(\beta)\ge A_V$：模的态数增长不慢于代数本身。
- (d) [已证明·依赖上游] 归纳：$T^2=T_0^2+T_1^2+\dots+T_k^2$ 时 $\Psi_M(T)\ge\Psi_M(T_0)+\sum_i\Psi_V(T_i)$。

有理且酉时，高温端 $\Psi_M(T)=\tfrac{\pi^2c}{6}T^2+T\ln S_{M0}-(\tfrac c{24}-\Delta_M)+\cdots$。$T^2$ 项在 (T) 两边恰好相消，余量是
$$(T_1+T_2-T)\,|\ln S_{00}|+(T-T_2)\ln d_M+\frac c{24}+\cdots,\tag{1.4}$$
三项都非负（$S_{00}\le1$，量子维数 $d_M\ge1$）。所以 (T) 在首阶饱和，次阶留下拓扑熵和 $c/24$。这是事后的一致性检验，不是证明的一部分。

### 1.6 不假设热迹收敛的增长下界

命题 4、命题 6、(1.1)、(1.2) 都是有限个能层之间的不等式，没有用到 $Z$ 收敛。

**命题 11（粗界，不用几何）** [已证明]。由 (1.1) 取 $M=V$、$E=H$：$(D_V(H)-1)D_V(H)\le2H^2D_V(4H)$。若某个 $H_0$ 满足 $D_V(H_0)>64H_0^2$，则对一切 $k\ge0$
$$\log_2D_V(4^kH_0)\ \ge\ 2^k\big(\log_2D_V(H_0)-2\log_2H_0-6\big),$$
从而 $\liminf_H\log_2D_V(H)/\sqrt H\ge(\log_2D_V(H_0)-2\log_2H_0-6)/(2\sqrt{H_0})>0$。

*证明。* 记 $x_k=\log_2D_V(4^kH_0)$。$D-1\ge D/2$ 给 $x_{k+1}\ge2x_k-2-2\log_2H_0-4k$。解这个递推，用 $\sum_{i\ge0}2^{-i-1}=1$ 与 $\sum_{i\ge0}4i\,2^{-i-1}=4$。两个相邻的 $4$ 的幂之间用单调性，损失一个因子 $2$。∎

能量乘四，比特数至少翻倍，这就是 $\sqrt H$。种子 $H_0$ 要另外提供：$c\ge1$ 时 Virasoro 后裔给 $D_V(H)\ge p(H)$（分拆数），$H_0=49$ 即可；Heisenberg 是 $H_0=35$（`chiral_shell_examples.py` 的 N 段）。得到的常数很小（$0.004$、$0.0125$，真值约 $3.5$），这条界只说明指数是 $\tfrac12$。

**命题 12（细界，用几何）** [已证明·依赖上游]。取 $s=0$、$c=0$：
$$\log_2\!\big(2H^2D_M(E+H)\big)\ \ge\ \sqrt{\log_2^2(D_V(H)-1)+\log_2^2D_M(E)}-2^{3/4}\sqrt{\log_2(D_V(H)-1)+\log_2D_M(E)}.$$
每份熵的版本没有修正项：(S)。由它，$s_V(h)^2/h$ 关于 $h$ 的极限存在（可为 $+\infty$），等于上确界，且 $s_V(2h)\ge\sqrt2\,s_V(h)$。

粗界与细界在 $E=H$ 时给出同一个指数。几何多给的是：$E\ne H$ 时界仍然是紧的（粗界给 $s(2e+2h)\ge s(e)+s(h)$，对精确的平方根律只在 $e=h$ 取等；(S) 对一切 $e,h$ 取等），以及极限存在。

**没有证明的** [推测]：单份的 $\log_2D_V(H)/\sqrt H$ 有极限。命题 12 给出带修正的近似超可加性，修正量级是 $(\log D)^{3/2}$，按 de Bruijn–Erdős 型的论证应当够，但我没有逐行写出。

这些界都是下界。从这套办法得不到增长的上界：任何使 $s^2$ 超可加的更快增长（如 $s\propto h^{2/3}$，或 Hagedorn 增长）都与 (S) 相容。

### 1.7 例子

数值在 `scratch/chiral_shell_checks.py`（C、D、E、F 段）、`chiral_shell_examples.py`（J–N 段）、`chiral_shell_minimal.py`（O 段）。(T) 在 $\beta\in[0.03,40]$、$\theta\in[0.02,\tfrac\pi2-0.02]$ 的 $70\times61$ 网格上检查。

| 例子 | (T) 的最小余量 | $\theta=\tfrac\pi4$ 高温端余量 | $s(2x)^2/2s(x)^2$ 在 $x=1024$ |
|---|---|---|---|
| 自由费米子 Fock 空间（超代数，$V=M$） | $+2\times10^{-13}$ | $0.02083=c/24$ | $1.0000$ |
| $L(\tfrac12,0)$，$M$ 取三个不可约模与 Fock 空间 | $\ge-10^{-16}$（舍入） | 与 (1.4) 吻合到六位 | $1.0071$ |
| Heisenberg（$c=1$） | $+9\times10^{-22}$ | 随 $T\ln T$ 增长（$\beta=0.05$ 时 $15.2$） | $1.0156$ |
| $A_1$ 格、$E_8$ 格 | $>0$ | $E_8$：$0.3333=c/24$ | $1.0002$（$E_8$） |
| 月光模（$c=24$） | $+10^{-33}$ | $1.0000=c/24$ | $1.0005$ |
| 极小模型 $(3,4),(4,5),(5,6)$，全部模 | 相对余量 $\ge8\times10^{-4}$ | — | — |
| 非酉极小模型 $(2,5),(3,5),(2,7)$，全部模 | 相对余量 $\ge8\times10^{-4}$ | — | — |
| 两能级玩具 $Z=1+e^{-\beta}$（$V=M$） | $-9.08$ | 失败 | $0.5000$ |

最小余量都出现在网格的低温角或 $\theta$ 的端点，那里两边都趋于零。

- **自由费米子：饱和。** $\ln Z_F(\beta)=\frac{\pi^2}{12\beta}-\frac\beta{48}+O(e^{-2\pi^2/\beta})$，所以 $\Psi_F(T)=\frac{\pi^2}{12}T^2-\frac1{48}+\cdots$。$T^2$ 项在 (T) 两边恰好相消，余量在 $\beta\le1$ 时就是 $\frac1{48}=0.02083$（J 段），而 $\Psi$ 本身在 $\beta=0.05$ 处是 $329$。熵形式里 $s(2x)^2/2s(x)^2$ 从 $x=0.25$ 的 $1.045$ 降到 $x\ge256$ 的 $1.0000$。单份的累计维数 $\log_2D(2H)/\log_2D(H)$ 在 $H=16,64,256,1024,2048$ 处是 $1.520,1.474,1.448,1.433,1.428$，趋向 $\sqrt2$。饱和的意思是：`shells.tex` 第 160 行的式 `eq:fermi-shift` 给出的可达曲线与 (S) 的边界在首阶重合。费米子是超代数，严格落在本文设定里的是它的偶部分 $L(\tfrac12,0)$ 及其模，表中第二行。
- **Heisenberg。** 成立，首阶饱和但收敛慢。$\ln Z=\frac{\pi^2}{6\beta}+\frac12\ln\frac\beta{2\pi}-\frac\beta{24}+\cdots$ 里的对数项使余量按 $T\ln T$ 增长。
- **格。** $E_8$ 的特征标模不变，$S_{00}=1$，余量趋于 $c/24=\tfrac13$，与 (1.4) 一致。
- **推论 10(a)。** $\min_\beta[\ln Z_M-\ln Z_V]$ 在所有检查过的 $M\ne V$ 上非负（L 段、O 段）。对格 $V_L$ 与陪集模 $V_{L+\lambda}$ 可以直接证：$Z_M/Z_V\ge\sum_{v\in L}e^{-\beta|v|^2/2}\cosh(\beta v\cdot\lambda)\big/\sum_{v\in L}e^{-\beta|v|^2/2}\ge1$。
- **推论 10(b)。** $\beta\ln Z_V(\beta)-\pi^2c/6$ 在全部例子上为负，上确界在 $\beta\to0$ 处达到（E 段）。
- **非酉的极小模型。** 引理 1、命题 3 第 1 条、命题 4 只用到 $V$ 单且不变型非退化。Lee–Yang 等非酉极小模型满足这些，所以 (T) 应当成立，这里 $c<0$、$c/24$ 变号，是对推导的压力测试。全部通过。这条观察说明定理 8、9 的假设可以从"酉"放宽到"单、自对偶、CFT 型"，模的 $\Delta_M$ 可以为负。[数值支持；证明在放宽后的假设下逐字成立，但我只对酉情形逐行核过]
- **两能级玩具：失败。** 把它当成完整系统，即 $V=M$、每份只有能量 $0$ 和 $1$ 两个态。$s(x)$ 是二元熵，$x\ge\tfrac12$ 后恒为 $\ln2$，于是 $s(2x)^2/2s(x)^2=\tfrac12<1$，(S) 不成立；(T) 在网格的 $42\%$ 上不成立，$\theta=\tfrac\pi4$ 时对 $\beta\le0.94$ 都不成立。这说明两点。第一，(T) 不是对任何谱都成立的恒等式，它确实排除了一些谱。第二，被排除的原因很具体：(S) 迫使每份熵无界增长（至少按 $\sqrt h$），而有限个态的系统熵有上界。在代数一侧，权为 $1$ 的那个态若有 $B\ne0$，它的场就是一条 Heisenberg 流，$a_{-n}\mathbf 1$（$n\ge1$）全都非零，两能级的截断不封闭。交叉分解用到的中间态能量一直到 $E+H+s$，截断恰好拿掉了它们。反过来，若只把玩具当作平凡代数 $V=\mathbb C$ 的模，(T) 退化为 $\Psi_M$ 单调，没有矛盾。

### 1.8 没有做的与边界

1. 上游：命题 6 以后的全部结论依赖 `prop:rectangular`，后者依赖 ATG 定理 8.3（相关界）与 ETG（欧氏谱定理）。命题 4、5、11，(1.1)、(1.2)，推论 10(a) 不依赖它们。
2. 没有给出 $\xi\ne0$ 的配分函数形式。
3. 第一根线的标号只用了 $V$ 的场。用缠结算符（模的场）作标号会遇到辫子关系而不是交换子，没有处理。
4. $L_0$ 不可对角化的模：引理 1 仍成立，秩的论证只用广义本征值的分次，应当照旧。[推测，未核]
5. 没有讨论整数性。
6. 单份 $\log_2D_V(H)/\sqrt H$ 的极限存在性未证（1.6 节）。
7. (T) 只约束实的 $\beta$，不涉及模变换；它不能代替 Cardy 公式给出 $A_V$ 的值。

### 1.9 数值核查清单

| 脚本（`docs/claude-deep/scratch/`） | 段 | 内容 | 结果 | 用时 |
|---|---|---|---|---|
| `chiral_shell_checks.py` | A | Heisenberg 权 $1..7$ 的全部 44 个态：Wick 两点函数算的 $B$ 与引理 2 的公式，1936 对 | 差为 $0$（精确有理数）；截到权 $\le h$ 的方阵都可逆；不同权之间最大矩阵元 $5544$ | 共 24 秒 |
| | B | $\sum_j(-1)^j\binom3j[L_{m-j},L_{n+j}]=\tfrac c2\delta_{m+n,0}$，与 $\Delta$ 无关 | 成立 | |
| | C | (T) 在十一个例子上；特征标零点的版本；高温余量与 (1.4) | 见 1.7；(1.4) 吻合到六位 | |
| | D | 含 $\xi$ 的区域条件，每例 3000 组随机 $(h,e,\xi)$ | CFT 例子相对余量 $\ge+6\times10^{-4}$；玩具 $-0.499$ | |
| | E | $\sup_\beta\beta\ln Z_V$ 与 $\pi^2c/6$ | 全部 $\le$，上确界在 $\beta\to0$ | |
| | F | 命题 12 的有限形式，$H\le2048$ | 成立，余量很大 | |
| `chiral_shell_modes.py` | G | 带荷 Fock 模（$a_0=0.7$）上引理 1 逐系数：6 个场 × 6 个场 × 5 个 $s$，共 180 组 | 最大误差 $2.4\times10^{-12}$；中间能量的最大值等于上界；$s=E+H$ 时第二种次序为零 | 4 秒 |
| | H | Virasoro 一般 $c$，权 $\le6$：$\det B$ 与 $\det$ Gram | 比值 $-1$；因子 $c^{10}(2c-1)(5c+22)^4(7c+68)$ | |
| | I | Heisenberg 等权方块 $(-1)^hB(\theta a,b)$，权 $1..7$ | 对称、正定，最小本征值 $\ge1$ | |
| `chiral_shell_examples.py` | J–N | 月光模、$\theta=\tfrac\pi4$ 的余量表、$Z_M\ge Z_V$、饱和比、粗界 | 见 1.7、1.6 | 25 秒 |
| `chiral_shell_minimal.py` | O | 六个极小模型的全部模（Rocha-Caridi 特征标） | 见 1.7 | 2 秒 |

A 段第一次运行时两种算法差 $11100$，原因是我把两点核里的 $\binom{n+m-1}{m-1}$ 误写成 $\binom{n+m}{m-1}$；改正后差为零。引理 2 的公式没有改过。

**第一阶段到此结束。** 结束时刻：2026-12-14 05:39:14 +0900。此前没有打开过 `notes/chiral-shell.md`，也没有读过 `docs/codex-qa-log.md` 与 `docs/claude-collab-draft-*.md`。以上文字冻结，副本在 `scratch/chiral-shell-stage1-frozen.md`；第二阶段只在下面追加。
