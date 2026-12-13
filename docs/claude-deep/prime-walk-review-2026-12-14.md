# 复核 `notes/prime-walk.md`（提交 6172cca）

**结论：这份推导成立，可以写进第九章。** 四处点名检查全部通过，没有发现错误。需要改的只有三处小地方：第 12 行左半的不等式只对偶数步成立，应写明；第 27 行"选一个阶为奇数的素理想"省了一句理由；Steiner–Tzanakis 的"定理 1"这个编号我没有对到原文。

2026-12-14。Claude 深度会话（台账 L-005）。分两阶段完成：第一阶段不看笔记独立推导，04:23:09 结束并冻结；第二阶段读笔记逐节比对。

## 判决表

| 项 | 判决 | 档 | 依据 |
|---|---|---|---|
| **点名一** 范数等式 $N_{K/\mathbb Q}(6+h_k)=P_p$ | 成立 | 已证明 | 第一阶段独立得到同一等式（§1.2 步骤三）；94 个奇素数 $p\le500$ 精确核对 |
| **点名一** Ljunggren 方程那一步 | 成立 | 已证明（引用经典定理） | $b^p=H_p+P_p\sqrt2$，$H_p^2+1=2P_p^2$，推理无误；引用的定理内容用对了。书目已核，定理编号未核（§2.6） |
| **点名二** 分离判别式 | 成立，省了一句 | 已证明 | 选出的素理想确实不出现在其他判别式里（§2.2）。缺的一句：范数的 $\ell$ 指数为奇数时，为何有素理想使阶为奇数 |
| **点名三** 七格有理族：169、$v_{13}=1$、$b'\equiv5$ | 成立 | 已证明 | 手算和 $j=0,\dots,199$ 精确核对；与我的 $b(N)\equiv78\pmod{169}$ 一致（§2.3） |
| **点名四** 所有硬币初态的概率指数 | 成立，一处需限定 | 夹逼已证明；指数依赖上游 | 第 12 行左半 $D^2/p^2\le L$ 对奇数步不成立（$p=3$ 有反例），结论不受影响（§2.1） |
| **点名四** $2p$ 推论 | 成立 | 已证明 | $U_{k+p}=-U_k$、偶步原点块相同、奇步为零，均已核对（§2.2） |
| §2 非单位根 | 成立 | 已证明 | 与 Konno–Shimizu–Takei 的周期性定理一致 |
| §2 七格的 $B_k$ 恒等式 | 成立 | 已证明 | 在 $\mathbb Q[x]/\Phi_7$ 中符号核对，三条全为零 |
| §4 有限精度 | 成立 | 已证明 | 第 44 行的不等式比我第一阶段的界更好 |
| 总结论：算符指数 $(p-1)/2$，七格为 1；概率指数 $(p-1)/4$、$\tfrac12$、$\tfrac32$ | 成立 | 秩已证明；指数依赖上游 | 指数经第五章 `prop:unitary`，它依赖引用定理 `in:subspace`（Comparator 陈述，本地未重放） |
| 指数的数值 | — | 数值支持 | $\tfrac12$ 和 $1$ 的三例与预期相符；$\tfrac32$ 的数值范围太短，不构成独立支持 |

"已证明"指我逐步手推并用符号或数值核对了写出来的证明，没有做 Lean 形式化。

## 给第九章的修改建议

1. 第 12 行的显示式前写明"$q$ 为偶数时"。常数可以改成 $2D^2/p^2$：取 $(0,k)$ 和 $(0,-k)$ 两项即可。
2. 第 27 行补一句：$v_\ell(N_{K/\mathbb Q}x)=\sum_{\mathfrak q\mid\ell}f_{\mathfrak q}v_{\mathfrak q}(x)$，和为奇数则有一项为奇数。并说明变号是在 $K$ 上做的：$\mu_k\in K(\sqrt{D_k})$，$D_k=(h_k-2)(h_k+6)$。
3. 文献写全：Ljunggren 1942 是原始出处；Steiner–Tzanakis, J. Number Theory 37 (1991) 123–132；Cohn 那篇只需保留"也见"。定理编号写进正文前对一下原文。
4. 正文里分开写两层：秩的结论不依赖上游；概率指数依赖 `prop:unitary`。
5. 可选的加强，都在第一阶段证了（§1.3、§1.5）：
   - 七格解锁不靠 169 这族。任何 $7\nmid8N+1$ 且 $169N^3+94N^2+17N+1$ 非平方的 $N$ 都行，最小的是 $N=1$，$a=4/9$。
   - 对每个奇素数 $p$，秩不满的 $a$ 是可数集，又在 $(0,1)$ 中稠密。指数的跳变不是 $a=\tfrac12$ 独有的。
   - 交叉尺度：与 Hadamard 硬币相差 $\eta$ 时，在 $\delta\gtrsim50\,\eta$ 的范围内，扰动硬币在容差 $4\delta$ 下的达标步数不晚于 Hadamard 硬币在容差 $\delta$ 下的步数（§2.4；不等式已证明，系数 50 来自数值）。

## 第一阶段有没有受提示影响

有，限于问题 (2)(3) 的路线。任务消息在布置第一阶段时已经写出 Pell 数、范数等式、Ljunggren 方程、"靠素理想做独立变号"和 169 这族参数，所以定理 A 的步骤三、五、七和定理 B 的证书不能算独立发现。问题 (1)(4)(5) 的全部内容，以及 2 上方赋值、互素性、七格用 2 上方素理想卡秩这几步，没有受提示影响。细目在 §1.8。第一阶段全程没有打开笔记。

---

# 第一阶段：独立推导

这一部分写于打开 `notes/prime-walk.md` 之前。任务消息本身给了哪些提示、对这一阶段有多大影响，见 §1.8。

确定性分三档：**已证明**（本文给出完整论证，或只引用已发表的经典定理）、**数值支持**、**推测**。凡用到第五章命题 `prop:unitary` 的结论另标"依赖上游"，那条命题依赖引用定理 `in:subspace`（系列的 Comparator 陈述，本地未重放）。

## 1.0 记号与谱

$p$ 为奇素数，$n=(p-1)/2$，$\omega=e^{2\pi i/p}$，$\theta_k=2\pi k/p$，$c_j=2\cos(2\pi j/p)$。数域 $K=\mathbb Q(c_1)$（次数 $n$），$M=\mathbb Q(\omega)$。

整步算符 $U=S\,(1\otimes C(a))$。在动量基下 $U=\bigoplus_{k\in\mathbb Z/p}U_k$，

$$U_k=\mathrm{diag}(\omega^{-k},\omega^{k})\,C(a)=-i\sin\varphi_k+\cos\varphi_k\;\hat n_k\!\cdot\!\sigma,\qquad \sin\varphi_k=\sqrt a\,\sin\theta_k,\ \ \varphi_k\in(-\tfrac\pi2,\tfrac\pi2),$$

$$\cos\varphi_k\,\hat n_k=\bigl(\sqrt{1-a}\cos\theta_k,\ \sqrt{1-a}\sin\theta_k,\ \sqrt a\cos\theta_k\bigr).$$

（移位方向换一下只是 $k\to-k$。）$\det U_k=-1$，$\operatorname{tr}U_k=-2i\sin\varphi_k$，所以 $U_k$ 的本征值为 $e^{-i\varphi_k}$ 和 $-e^{i\varphi_k}$。全谱：

$$\pm1\ (k=0),\qquad \pm e^{\pm i\varphi_k}\ \ (k=1,\dots,n),\ \text{四个值各出现一次}.$$

记 $y_k=e^{2i\varphi_k}$，则 $y_k+y_k^{-1}=2-4a\sin^2\theta_k=2-a\,(2-c_{2k})$。$k\mapsto 2k$ 是 $\{\pm1,\dots,\pm n\}$ 上的置换，所以按 $j$ 重新编号：

$$y_j+y_j^{-1}=2-a\,(2-c_j),\qquad j=1,\dots,n. \tag{1}$$

本征值生成的乘法群模去挠元后的秩记作 $r$。它等于 $\langle y_1,\dots,y_n\rangle$ 模挠的秩（平方和乘 $\pm1$ 不改变秩）。

## 1.1 问题 (1)：与初态无关，$L$ 与 $\|U^q-I\|$ 的关系，奇数步

**命题 1（已证明）。** 对任意步数 $q$，回到原点的概率与硬币初态无关；混态、与辅助系统纠缠的初态也一样。

证明。原点处的 $2\times2$ 块为 $A_q=\langle0|U^q|0\rangle=\frac1p\sum_kU_k^q$，回归概率是 $\|A_qv\|^2$。每个 $U_k$ 的行列式都是 $-1$，故 $U_k^q\sigma_z^{\,q}\in SU(2)$。$SU(2)$ 的实线性组合都形如 $Q=\begin{pmatrix}\alpha&\beta\\-\bar\beta&\bar\alpha\end{pmatrix}$，满足 $Q^\dagger Q=(|\alpha|^2+|\beta|^2)I$。于是 $A_q\sigma_z^{\,q}$ 是这种形状，$A_q^\dagger A_q=R(q)\,I$。对任意密度矩阵 $\rho$，$\operatorname{tr}(A_q\rho A_q^\dagger)=R(q)$。$\qquad\blacksquare$

只用到"各动量块的行列式相同"，所以对任意二维幺正硬币、任意格数、直线上都成立。三维硬币不成立（§1.7 的对照例）。以下记 $L_a(q)=1-R(q)$。

**闭式（已证明，直接展开）。** 令 $t_k=\sqrt{(1-a)/a}\,\tan\varphi_k=\sqrt{1-a}\,\sin\theta_k/\cos\varphi_k$，则 $0<|t_k|<1$。

- 偶数步 $q=2m$，记 $\psi_k=2m\varphi_k$，$S=\sum_{k=1}^n\sin^2(\psi_k/2)$：
$$L_a(2m)=\frac{8pS-16S^2-\bigl(2\sum_k t_k\sin\psi_k\bigr)^2}{p^2}. \tag{2}$$
- 奇数步：
$$R(q)=\frac{w_q^2}{p^2},\qquad w_q=\sin\frac{q\pi}2+2\sum_{k=1}^n\sin\!\bigl(q(\tfrac\pi2+\varphi_k)\bigr)\frac{\cos\theta_k}{\cos\varphi_k}. \tag{3}$$

推导：$-iU_k=\cos\chi_k-i\sin\chi_k\,\hat n_k\!\cdot\!\sigma$，$\chi_k=\frac\pi2+\varphi_k$，于是 $U_k^q=i^q(\cos q\chi_k-i\sin q\chi_k\,\hat n_k\!\cdot\!\sigma)$。把 $k$ 与 $-k$ 配对：$\chi_{-k}=\pi-\chi_k$，$\hat n$ 的 $x,z$ 分量为偶、$y$ 分量为奇。偶数步余下数量项和 $\sigma_y$ 项，奇数步余下 $C(a)$ 的倍数。

**命题 2（已证明）。** 记 $\varepsilon_q=\|U^q-I\|_{\rm op}$。

1. 对一切 $q$：$L_a(q)\le\varepsilon_q^2$。
2. 偶数步：$L_a(q)\ge 8S/p^2\ge 2\varepsilon_q^2/p^2$。
3. 奇数步：$\varepsilon_q=2$，并且
$$L_a(q)\ \ge\ c_{\rm odd}(p,a):=1-\Bigl(\frac{1+2\sum_k|\cos\theta_k|/\cos\varphi_k}{p}\Bigr)^2>0 .$$

证明。(1) $L=\|(1-P_0)U^q\psi\|^2=\|(1-P_0)(U^q-I)\psi\|^2\le\varepsilon_q^2$。

(2) 记 $\sigma_k=\sin^2(\psi_k/2)$，$T=\sum t_k^2<n$。由 $|\sin\psi_k|=2\sqrt{\sigma_k(1-\sigma_k)}$ 和 Cauchy–Schwarz，$\bigl(2\sum t_k\sin\psi_k\bigr)^2\le16\,T\,(S-\sum\sigma_k^2)$。又 $\sum\sigma_k^2\ge S^2/n$，$S\le n$。代入 (2)：
$$p^2L\ \ge\ 8S(p-2T)-16S^2\bigl(1-\tfrac Tn\bigr)\ \ge\ 8S(p-2T)-16S(n-T)=8S .$$
$U^{2m}$ 的本征值是 $1,e^{\pm i\psi_k}$，所以 $\varepsilon_q^2=4\max_k\sigma_k\le4S$。

(3) $U$ 有本征值 $-1$（$k=0$），奇数次幂仍是 $-1$，故 $\varepsilon_q=2$。由 (3) 式，$|w_q|\le1+2\sum|\cos\theta_k|/\cos\varphi_k$，而 $\cos^2\varphi_k=1-a\sin^2\theta_k>\cos^2\theta_k$（用到 $a<1$ 和 $\sin\theta_k\ne0$），所以每一项严格小于一，$|w_q|<p$。$\qquad\blacksquare$

所以**奇数步回不到原点附近**：丢失概率有与 $q$ 无关的正下界。例如 $c_{\rm odd}(3,\tfrac12)=0.4300$，$c_{\rm odd}(7,\tfrac12)=0.4890$。

**推论 3（指数减半；依赖上游）。** 记 $N_\delta=\min\{q\ge1:L_a(q)\le\delta\}$，$T_U(\varepsilon)$ 如第五章。当 $\delta<c_{\rm odd}$ 时
$$T_U\bigl(p\sqrt{\delta/2}\bigr)\ \le\ N_\delta\ \le\ T_U\bigl(\sqrt\delta\bigr).$$
若 $a$ 为代数数，则 $U$ 的分量为代数数，`prop:unitary` 给出 $\ln T_U(\varepsilon)/\ln(1/\varepsilon)\to r$，于是
$$\lim_{\delta\to0}\frac{\ln N_\delta}{\ln(1/\delta)}=\frac r2 .$$
概率指数是算符等待指数的一半，对所有硬币初态同一个值。夹逼不等式本身是已证明的，只有"$T_U$ 的指数等于 $r$"这一步依赖上游。$r=0$ 时 $U$ 有有限阶，$N_\delta$ 有界（例：$p=3$，$a=\tfrac13$ 时 $U^{12}=I$）。

## 1.2 问题 (2)：$a=\tfrac12$ 时的秩

此时 (1) 式成为 $2y_j^2-(2+c_j)\,y_j+2=0$。

**定理 A。** 设 $a=\tfrac12$，$p$ 为奇素数。

1. $k\ne0$ 的本征值 $\pm e^{\pm i\varphi_k}$ 都不是代数整数，更不是单位根。（已证明）
2. 若 $p\ne7$，则 $r=(p-1)/2$，达到最大可能值。（已证明，引用 Ljunggren 定理）
3. 若 $p=7$，则 $r=1$。这是唯一使秩下降的奇素数。（已证明；旧文档 [recurrence-exponent-2026-12-14.md](recurrence-exponent-2026-12-14.md) 已有）

于是算符等待指数为 $(p-1)/2$（$p\ne7$）和 $1$（$p=7$），概率指数为 $(p-1)/4$ 和 $\tfrac12$（这一句依赖上游）。

**证明。**

*步骤一：2 上方的赋值。* 取含 $y_j$ 的数域里任一个 2 上方的素理想 $\mathfrak P$。$c_j=\omega^j+\omega^{-j}=\omega^{-j}(1-\omega^{4j})/(1-\omega^{2j})$ 是单位，所以 $v_{\mathfrak P}(y_j+y_j^{-1})=v_{\mathfrak P}\bigl((2+c_j)/2\bigr)=-v_{\mathfrak P}(2)<0$。若 $v_{\mathfrak P}(y_j)=0$，左边赋值非负，矛盾。故
$$v_{\mathfrak P}(y_j)=\pm v_{\mathfrak P}(2)\neq0 .$$
$y_j$ 与 $y_j^{-1}$ 之一在 $\mathfrak P$ 处赋值为负，另一个是它的共轭，所以都不是代数整数。$e^{i\varphi_k}$ 的平方是某个 $y_j^{\pm1}$，结论 1 成立。

*步骤二：判别式。* $(y_j-y_j^{-1})^2=\tfrac14(c_j-2)(c_j+6)$。而 $c_j-2=\eta_j^2$，$\eta_j=\omega^{j(p+1)/2}-\omega^{-j(p+1)/2}\in M$。所以
$$y_j^{\pm1}=\frac{(2+c_j)\pm\eta_j\,s_j}{4},\qquad s_j^2=6+c_j .$$
全部 $y_j$ 落在 $M(s_1,\dots,s_n)$ 里。

*步骤三：范数是 Pell 数。* 令 $\alpha=1+\sqrt2$，$\beta=1-\sqrt2$，$P_m=(\alpha^m-\beta^m)/(\alpha-\beta)$。由 $\alpha\beta=-1$、$\alpha^2+\beta^2=6$，
$$(\alpha-\omega^j\beta)(\alpha-\omega^{-j}\beta)=6+c_j,\qquad N_{K/\mathbb Q}(6+c_1)=\prod_{j=1}^n(6+c_j)=\prod_{j=1}^{p-1}(\alpha-\omega^j\beta)=\frac{\alpha^p-\beta^p}{\alpha-\beta}=P_p .$$

*步骤四：各共轭的理想两两互素。* 对 $i\not\equiv\pm j$，
$c_i-c_j=(\omega^{(i+j)/2}-\omega^{-(i+j)/2})(\omega^{(i-j)/2}-\omega^{-(i-j)/2})$，是 $(1-\omega)^2$ 乘单位，所以 $(c_i-c_j)=\mathfrak p$，$K$ 中 $p$ 上方唯一的素理想。同时整除 $6+c_i$ 和 $6+c_j$ 的素理想只能是 $\mathfrak p$；但 $c_j\equiv2\pmod{\mathfrak p}$，$6+c_j\equiv8$，$p$ 为奇数时 $\mathfrak p\nmid 8$。所以 $(6+c_1),\dots,(6+c_n)$ 两两互素，且都与 $\mathfrak p$ 互素。

*步骤五：$P_p$ 不是平方时，平方类独立。* 若 $P_p$ 不是完全平方，理想 $(6+c_1)$ 不是理想的平方（否则范数是平方），故有 $K$ 的素理想 $\mathfrak q$ 使 $v_{\mathfrak q}(6+c_1)$ 为奇数。取 $\tau_j\in\mathrm{Gal}(K/\mathbb Q)$ 把 $c_1$ 送到 $c_j$，$\mathfrak q_j=\tau_j\mathfrak q$。由步骤四，$v_{\mathfrak q_j}(6+c_i)$ 在 $i=j$ 时为奇数，$i\ne j$ 时为零，$\mathfrak q_j\ne\mathfrak p$。于是对任一非空子集 $J$ 和 $j_0\in J$：
$$v_{\mathfrak q_{j_0}}\Bigl(\prod_{j\in J}(6+c_j)\Bigr)\ \text{为奇数},\qquad v_{\mathfrak q_{j_0}}\Bigl((c_1-2)\prod_{j\in J}(6+c_j)\Bigr)\ \text{为奇数}.$$
$M=K(\eta_1)$，$\eta_1^2=c_1-2$。$K$ 的元素在 $M$ 中是平方，当且仅当它本身或它乘 $c_1-2$ 在 $K$ 中是平方。上面两个都不是。所以 $6+c_1,\dots,6+c_n$ 在 $M^\times/(M^\times)^2$ 中线性无关。

*步骤六：从平方类独立到秩。* 由 Kummer 理论，$\mathrm{Gal}(M(s_1,\dots,s_n)/M)\cong(\mathbb Z/2)^n$，有 $\sigma_j$ 只把 $s_j$ 变号。按步骤二，$\sigma_j(y_j)=y_j^{-1}$，$\sigma_j(y_i)=y_i$（$i\ne j$）。设 $\prod_iy_i^{m_i}=\varpi$ 为单位根。作用 $\sigma_j$ 后相除，得 $y_j^{2m_j}$ 为单位根。由步骤一，$m_j=0$。所以 $r=n$。

*步骤七：$P_p$ 何时是平方。* 记 $H_m=(\alpha^m+\beta^m)/2$，则 $H_m^2-2P_m^2=(-1)^m$。$m$ 为奇数且 $P_m=Y^2$ 时，$H_m^2+1=2Y^4$。Ljunggren（1942）证明 $X^2+1=2Y^4$ 的正整数解只有 $(1,1)$ 和 $(239,13)$，对应 $P_1=1$，$P_7=169$。所以奇素数中只有 $p=7$ 使 $P_p$ 为平方，结论 2 成立。（文献出处凭记忆，待核：W. Ljunggren, Avh. Norske Vid. Akad. Oslo 1942；较短的证明见 Steiner–Tzanakis, J. Number Theory 37 (1991)。）

*步骤八：$p=7$。* 记 $c=c_1$，有 $c^3+c^2-2c-1=0$，直接展开得
$$6+c=(3+c-c^2)^2 .$$
所以三个 $s_j$ 都在 $K$ 里，$y_j\in M=\mathbb Q(\omega_7)$。2 模 7 的阶是 3，在 $M$ 中分裂成两个素理想 $\mathfrak P,\bar{\mathfrak P}$，被复共轭互换。$|y_j|=1$ 给出 $v_{\bar{\mathfrak P}}(y_j)=-v_{\mathfrak P}(y_j)$。$y_j$ 在 2 以外的素理想处都是单位（它和它的逆满足首项为 2、其余系数为整数的方程），所有共轭的绝对值都是一。因此 $g\mapsto v_{\mathfrak P}(g)$ 在 $\langle y_1,y_2,y_3\rangle$ 上的核由"处处是单位、所有共轭绝对值为一"的元素组成，按 Kronecker 定理它们是单位根。故 $r\le1$，再由步骤一 $r=1$。显式地，$y_j=\omega^{e}u^{\pm1}$，$u=(-3+i\sqrt7)/4$。$\qquad\blacksquare$

**备注（已证明）。** 步骤八的论证对一般 $p$ 给出 $r=\operatorname{rank}\bigl(v_{\mathfrak P}(y_j)\bigr)_{\mathfrak P\mid2,\;j}$。秩下降必须靠 2 上方的素理想"不够多"，$p=7$ 时所有 $y_j$ 掉进 $M$，那里只有一对。

## 1.3 问题 (3)：七格上的有理硬币 $a=4N/(8N+1)$

代入 (1)：$(8N+1)\,y^2-(8N+2+4Nc_j)\,y+(8N+1)=0$，并且
$$(y_j-y_j^{-1})^2=\frac{16\,N\,(c_j-2)\,\beta_j}{(8N+1)^2},\qquad \beta_j:=N(6+c_j)+1 .$$
所以 $y_j\in M\bigl(\sqrt{N\beta_j}\bigr)$。用 $c$ 的极小多项式 $t^3+t^2-2t-1$ 算范数：
$$b(N):=N_{K/\mathbb Q}(\beta_1)=169N^3+94N^2+17N+1 .$$

**定理 B。** 设 $p=7$，$N$ 为正整数，$7\nmid 8N+1$，且 $b(N)$ 不是完全平方。则 $a=4N/(8N+1)$ 时 $r=3$。（已证明）

特别地，$N=169(7j+1)-1$（$j\ge0$）满足条件：$N\equiv0\pmod7$ 故 $8N+1\equiv1$；$N\equiv-1\pmod{169}$ 故 $b(N)\equiv94-17+1=78=6\cdot13\pmod{169}$，$v_{13}(b(N))=1$，不是平方。此时算符等待指数为 3，**局部概率指数为 $3/2$**（指数这一句依赖上游）。$N\to\infty$ 时 $a=\tfrac12-\tfrac1{2(8N+1)}\to\tfrac12$，而 $a=\tfrac12$ 处概率指数是 $\tfrac12$。

证明。*不是单位根：* 取素数 $\ell\mid 8N+1$，$\ell\ne7$，$\ell$ 为奇数。模 $\ell$ 有 $4N\equiv-\tfrac12$，中间系数 $8N+2+4Nc_j\equiv(2-c_j)/2$，而 $(2-c_j)$ 只含 7 上方的素理想，所以它在 $\ell$ 上方是单位。于是 $v(y_j+y_j^{-1})<0$，$v(y_j)\ne0$。

*互素：* $\beta_i-\beta_j=N(c_i-c_j)$，公共素因子整除 $N$ 或等于 $\mathfrak p_7$。但 $\beta_j\equiv1\pmod N$，$\beta_j\equiv8N+1\pmod{\mathfrak p_7}$，后者由假设不被 7 整除。所以 $\beta_1,\beta_2,\beta_3$ 两两互素，且与 $N$、与 $\mathfrak p_7$ 互素。

*平方类独立：* $b(N)$ 非平方，故有 $\mathfrak q$ 使 $v_{\mathfrak q}(\beta_1)$ 为奇数；它的共轭 $\mathfrak q_j$ 只出现在 $\beta_j$ 里，不整除 $N$，不等于 $\mathfrak p_7$。七个非平凡乘积 $N\beta_j$、$\beta_i\beta_j$（乘了 $N^2$）、$N\beta_1\beta_2\beta_3$（乘了 $N^2$）各在某个 $\mathfrak q_j$ 处赋值为奇数，乘上 $c_1-2$ 后仍然如此。所以三个类 $N\beta_j$ 在 $M^\times/(M^\times)^2$ 中独立。其余同定理 A 的步骤六。$\qquad\blacksquare$

题目给的族里，13 在 $K$ 中完全分裂（$13\equiv-1\pmod7$），$v_{13}(b)=1$ 说明 13 上方恰有一个素理想以一次幂整除 $\beta_1$，可以直接取作 $\mathfrak q$。条件"$N\equiv0\pmod7$"的作用是保证 $7\nmid8N+1$，它在"不是单位根"和"互素"两处都用到。

定理 B 的条件比题目的族宽得多：$N=1$（$a=4/9$，$b=281$）已经满足。$N\le2\cdot10^6$ 内 $b(N)$ 没有平方值（数值）。

## 1.4 问题 (4)：$2p$ 格

**命题 4（已证明）。** 把格数从 $p$ 换成 $2p$：

1. 谱作为集合不变（每个本征值的重数加倍），所以 $\|U^q-I\|$、$T_U(\varepsilon)$、秩 $r$ 完全相同。
2. 偶数步的回归概率逐步相等：$L^{(2p)}_a(q)=L^{(p)}_a(q)$。
3. 奇数步的回归概率在 $2p$ 格上恰为零（$L=1$），在 $p$ 格上非零但有界离开一。

证明。(1) $2p$ 格的动量为 $\theta=\pi k/p$。$k$ 为偶数时就是 $p$ 格的动量。$k=p+2k'$ 时 $\sin\theta=-\sin(2\pi k'/p)$，$\varphi\to-\varphi_{k'}$，本征值 $e^{i\varphi_{k'}},-e^{-i\varphi_{k'}}$ 仍在原来的集合里。(2)(3) 环上的回归振幅是直线上振幅对 $y\equiv0\pmod{格数}$ 求和。直线上 $q$ 步后只到达 $y\equiv q\pmod 2$。$q$ 为偶数时，"$y$ 为偶数且 $p\mid y$"与"$2p\mid y$"等价，两个和相同。$q$ 为奇数时，$2p\mid y$ 与 $y$ 为奇数矛盾。$\qquad\blacksquare$

所以定理 A、B 和推论 3 对 $2p$ 格原样成立：$a=\tfrac12$ 时 $r=(p-1)/2$（$p\ne7$），14 格时 $r=1$；$\delta<c_{\rm odd}$ 时两种环的 $N_\delta$ 相等。区别只在奇数步，$2p$ 格上那是奇偶性造成的严格禁戒。

## 1.5 问题 (5)：有限精度

记 $\sqrt a=\cos\alpha$，$C(a)$ 是角度为 $\alpha$ 的反射，$\|C(a)-C(a')\|=2|\sin\frac{\alpha-\alpha'}2|\le|\alpha-\alpha'|$；在 $a=\tfrac12$ 附近 $|\Delta\alpha|\approx|\Delta a|$。

**命题 5（已证明）。** 固定 $p$。

1. 对每个固定的 $q$，$a\mapsto L_a(q)$ 连续（实解析），且
$$L_{a'}(q)\ \le\ \Bigl(p\sqrt{L_a(q)/2}+q\,|\alpha-\alpha'|\Bigr)^2\quad(q\ \text{偶}).$$
2. 固定 $\delta$，$a\mapsto N_\delta(a)$ 取整数值，是分段常数函数。若 $\delta$ 不等于任何 $L_{a_0}(q)$（$q\le N_\delta(a_0)$），则 $N_\delta$ 在 $a_0$ 的一个邻域内为常数。它在整个区间上不连续，跳变处是某个 $L_a(q)$ 恰好穿过 $\delta$ 的地方。
3. 固定 $\delta$ 和 $a_0$，记 $q_0=N_\delta(a_0)$。只要 $|\alpha-\alpha_0|\le p\sqrt{\delta/2}\,/q_0$，就有 $N_{2p^2\delta}(a)\le q_0$。

证明。(1) $\|U_{a'}^q-I\|\le\|U_a^q-I\|+q\|U_a-U_{a'}\|$，再用命题 2 的两个方向。(2) 有限多个连续函数的严格不等式在小邻域内保持。(3) 是 (1) 的特例。$\qquad\blacksquare$

**命题 6（已证明）。** 对每个奇素数 $p$，使 $r<n$ 的 $a\in(0,1)$ 构成可数集，并且在 $(0,1)$ 中稠密。

证明。可数：对非零整向量 $m$ 和单位根 $\varpi$，$F_m(a)=\prod_jy_j(a)^{m_j}$ 在 $(0,1)$ 上实解析，$a\to0$ 时趋于 1。若 $F_m$ 为常数，则恒等于 1，与定理 A（$p\ne7$，$a=\tfrac12$）或定理 B（$p=7$）给出的满秩点矛盾。所以 $F_m=\varpi$ 的解是孤立的。稠密：取有理数 $s$，令 $a=(2-2\cos2\pi s)/(2-c_1)$，只要落在 $(0,1)$ 内，$y_1$ 就是单位根，$r\le n-1$；这样的 $a$ 稠密。$\qquad\blacksquare$

**怎样解读指数的跳变。**

- 指数是 $\delta\to0$ 的极限量，由 $a$ 的算术性质决定。它作为 $a$ 的函数在稠密集上不连续（命题 6），$a=\tfrac12$、$p=7$ 只是其中下降得最深的一点。"先令 $\delta\to0$"与"再令 $a\to\tfrac12$"两个极限不可交换。
- 任何固定精度 $\delta$ 下可观测的是 $N_\delta(a)$，它在 $a=\tfrac12$ 附近局部不变（命题 5.2）。命题 5.3 说：与 Hadamard 硬币相差 $\eta$ 的硬币，在 $\delta\gtrsim C\eta$ 的范围内沿用 Hadamard 硬币的回归时刻，只损失常数因子 $2p^2$。这里用了 $p=7$ 时 $N_\delta(\tfrac12)\asymp\delta^{-1/2}$。
- 于是七格上 $a_N=4N/(8N+1)$ 的行为分两段：$\delta\gg\eta=\tfrac1{2(8N+1)}$ 时按指数 $\tfrac12$ 走，$\delta\ll\eta$ 时渐近按指数 $\tfrac32$ 走。跳变出现在交叉尺度 $\delta^*\sim C\eta$ 之下，离 $\tfrac12$ 越近就推得越远。
- 对有限精度的实验，这个指数不是可测量；它描述的是把硬币当作精确代数数时的理想极限。

交叉尺度的数值（§1.7 E）：$\eta=3.7\times10^{-4}$ 时两条曲线在 $\delta=10^{-1.5}$ 仍重合，$\delta=10^{-2}$ 分开；$\eta=4.6\times10^{-5}$ 时在 $10^{-2.5}$ 重合，$10^{-3}$ 分开。$\delta^*/\eta$ 约在 30 到 80，与因子 $2p^2=98$ 同量级。**数值支持**；"恰好在 $C\eta$ 处交叉"我没有证明下界方向。

**推测。** $a$ 为超越数时 `prop:unitary` 不适用。对 Lebesgue 几乎所有 $a$，概率指数应为 $n/2$（非退化曲线上点的同时逼近是"极端"的，Kleinbock–Margulis 型结果，凭记忆，待核）。

## 1.6 结论一览（第一阶段）

| 问题 | 结论 | 档 |
|---|---|---|
| (1) 与 $v$ 无关，含混态 | 成立，对任意二维硬币 | 已证明 |
| (1) 上下界 | $2\varepsilon^2/p^2\le L\le\varepsilon^2$（偶数步）；奇数步 $\varepsilon=2$，$L\ge c_{\rm odd}>0$ | 已证明 |
| (1) 指数关系 | 概率指数 $=r/2$ | 夹逼已证明；指数依赖上游 |
| (2) $a=\tfrac12$ | 非单位根、非代数整数；$r=(p-1)/2$（$p\ne7$），$r=1$（$p=7$） | 已证明（引 Ljunggren 1942） |
| (3) 七格有理族 | $r=3$，概率指数 $3/2$ | 秩已证明；指数依赖上游 |
| (4) $2p$ 格 | 谱集合相同，偶数步概率逐步相等，奇数步概率为零 | 已证明 |
| (5) 有限精度 | $N_\delta(a)$ 局部常数；指数在稠密集上跳变；交叉尺度 $\delta^*\sim C\eta$ | 前两句已证明；交叉尺度为数值支持 |

## 1.7 数值核查

脚本和输出在 `scratch/`：[prime_walk_checks.py](scratch/prime_walk_checks.py)（7 秒）、[prime_walk_exponents.py](scratch/prime_walk_exponents.py)（48 秒）、[prime_walk_bounds.py](scratch/prime_walk_bounds.py)（约 1 分钟），各带同名 `.out`。

**A. 与初态无关、闭式、上下界**（$p\in\{3,5,7,11,13\}$，三种 $a$，$q\le80$，四个随机复初态和一个随机混态，矩阵直接求幂）：

- 不同初态的回归概率之差最大 $1.6\times10^{-15}$；混态与纯态之差 $1.1\times10^{-15}$。
- 与闭式 (2)(3) 之差最大 $2.0\times10^{-14}$。
- 偶数步 $\max(L-\varepsilon^2)=-1.8\times10^{-3}$；$\min L\,p^2/(8S)=1.000000$（$p\le23$，九种 $a$，$m\le2\cdot10^5$；等号在 $S\to n$ 处，远离回归）。
- 奇数步 $\min\|U^q-I\|=2.000000$；$\min L$ 对 $q\le2\cdot10^5$：$p=3$ 为 $0.430020$（等于 $c_{\rm odd}$），$p=7$、$a=\tfrac12$ 为 $0.567892$（$c_{\rm odd}=0.488968$）。
- 任意 Haar 随机二维硬币，格数 3 到 10：$A_q^\dagger A_q$ 偏离数量矩阵至多 $1.7\times10^{-14}$。三维硬币对照例：本征值 $0.099,0.175,0.781$，不是数量矩阵。
- $2p$ 格（$p=3,5,7$）：偶数步与 $p$ 格之差为 $0$，奇数步回归概率为 $0$。

**B. $a=\tfrac12$：**

- 全部 94 个奇素数 $p\le500$：$\prod_j(2x^2-(2+c_j)x+2)$ 为整系数，首项和常数项 $2^n$，模 2 同余于 $x^n$（所以根不是代数整数）。$p=7$ 时得到旧文档的 $8x^6-20x^5+36x^4-41x^3+36x^2-20x+8$。
- $N_{K/\mathbb Q}(6+c)=P_p$ 对这 94 个 $p$ 全部精确成立；$p\nmid P_p$。
- $P_m$ 为完全平方的 $m\le5000$ 只有 $0,1,7$；素数 $p\le20000$ 中只有 $p=7$。
- $X^2+1=2Y^4$ 在 $Y\le2\cdot10^5$ 内只有 $(1,1)$、$(239,13)$。
- 平方类的证书：对奇素数 $p\le300$，取 40 个 $\ell\equiv1\pmod p$，记录各 $6+c_j$ 模 $\ell$ 的二次剩余符号。除 $p=7$ 外，$n$ 个共轭的符号串两两不同；$p=7$ 时三串完全相同。
- $p=7$：$\sqrt{6+c_1}=3+c-c^2$（PSLQ 找到，手算验证）；$y_k=\omega^{e}u^{\pm1}$ 偏差 $10^{-61}$。
- PSLQ（200 位，系数上限 $10^4$）找 $\varphi_1,\dots,\varphi_n,\pi$ 的整数关系：$p=3,5,11,13,17$ 都没有；$p=7$ 找到 $(-2,-3,1,1)$，两两之间也各有一条。

**C. 七格有理族**（$j=0,\dots,40$）：范数公式、$v_{13}(b)=1$、$7\nmid8N+1$、三个共轭的符号串两两不同，全部成立。$N=168,1351$ 以及 $N=1,2,3,5$：PSLQ（系数上限 $10^5$）没有关系。

**D. 首次达标步数**（偶数步，$m\le2\cdot10^7$）：

| 情形 | 预期概率指数 | 记录值拟合斜率 | $N_\delta$，$\delta=10^{-1},10^{-2},\dots$ |
|---|---|---|---|
| $p=3$，$a=\tfrac12$ | 0.5 | 0.508 | 10, 38, 124, 286, 286, 5110, 17742, 65858, 65858, 544606 |
| $p=5$，$a=\tfrac12$ | 1.0 | 1.094 | 102, 264, 6142, 96806, 1030902, 8184638 |
| $p=7$，$a=\tfrac12$ | 0.5 | 0.460 | 140, 504, 2156, 2156, 11606, 11606, 129822, 271250, 271250, 7064106 |
| $p=7$，$a=672/1345$ | 1.5 | 1.73 | 140, 4314, 1239296, 22009490 |
| $p=7$，$a=5404/10809$ | 1.5 | （交叉区） | 140, 504, 491586, 20411924 |
| $p=11$，$a=\tfrac12$ | 2.5 | （数据太短） | 3444, 5435562 |

指数为 $\tfrac12$ 和 $1$ 的三行与预期相符。指数 $\ge\tfrac32$ 的几行在可算范围内只有三四个数量级，又夹着交叉区，只能说量级不矛盾，不构成对 $3/2$ 的独立支持。

**E. 固定 $\delta$ 看 $a$**（$p=7$，$a\in[0.49,0.51]$ 取 801 个点）：$\delta=0.05$ 时 $N_\delta(\tfrac12)=182$，在 $[0.49802,0.50103]$ 上不变；$\delta=0.01$ 时 $504$，在 $[0.49967,0.50020]$ 上不变；$\delta=0.002$ 时 $826$，在 $[0.49995,0.50008]$ 上不变。窗口宽度与 $\delta$ 成正比（比值 15 到 19）。区间上最大值分别为 3158、49730、79976。扰动不等式（命题 5.1）在五个 $a$、$q\le2\cdot10^5$ 上无反例。

## 1.8 提示的影响

任务消息在布置第一阶段的同时点了第二阶段的检查项，所以这一阶段不是盲做。具体地：

- 消息里出现了"Pell 数 $P_p$ 是否为完全平方""范数等式 $N_{K/\mathbb Q}(6+h_k)=P_p$""Ljunggren 方程 $X^2+1=2Y^4$""分离判别式、靠素理想做独立变号"。定理 A 的步骤三、五、七的路线由此可知，我不能声称是独立想到的。
- 问题 (3) 直接给了 $a=4N/(8N+1)$、$N=169(7j+1)-1$，消息里还有"169、13 的指数恰为一"。定理 B 的证书是照着这个提示找的。
- 没有受提示影响的部分：命题 1 的四元数论证和闭式 (2)(3)；命题 2 的下界和奇数步下界；步骤一（2 上方的赋值）；步骤四（互素性）；步骤六（Kummer 加变号）；步骤八和备注（用 2 上方素理想的个数卡秩，旧文档已有）；定理 B 放宽到"$7\nmid8N+1$ 且 $b(N)$ 非平方"；命题 4、5、6。
- 第一阶段全程没有打开 `notes/prime-walk.md`，也没有读 `docs/codex-qa-log.md` 和 `docs/claude-collab-draft-*.md`。

**第一阶段到此结束。** 结束时刻见下一行，由写入时的系统时钟给出；此刻的全文另存一份在 `scratch/prime-walk-stage1-frozen.md`，之后不再改动。

第一阶段结束时刻：2026-12-14 04:23:09 +0900。

---

# 第二阶段：与 `notes/prime-walk.md` 逐节比对

笔记在第一阶段结束之后才打开。全文 45 行，下面的行号都指笔记的行号。逐式核对的脚本是 [prime_walk_codex_steps.py](scratch/prime_walk_codex_steps.py)，输出在同名 `.out`。

记号对照：笔记的 $\phi=2\pi k/p$ 是我的 $\theta_k$，笔记的 $\theta$ 是我的 $\varphi_k$；笔记的 $h_k,\mu_k,D(q),T_L$ 是我的 $c_{2k},y,\varepsilon_q,N_\delta$。笔记取 $U_k=\mathrm{diag}(z^k,z^{-k})C$，与我的相差 $k\to-k$，不影响任何结论。

## 2.1 笔记 §1：末步读位置（第 7–13 行）

| 行 | 笔记的断言 | 核对 |
|---|---|---|
| 8 | $L_a(q)=1-\|p^{-1}\sum_kU_k^qv\|^2=p^{-2}\sum_{j<k}\|(U_j^q-U_k^q)v\|^2$ | 成立。单位向量的方差恒等式。数值差 $3.7\times10^{-14}$；与位置基直接演化差 $2.7\times10^{-14}$ |
| 9 | $U_j^{-q}U_k^q\in SU(2)$，$W+W^\dagger=(\operatorname{tr}W)I$，每项等于 $2-\operatorname{tr}(U_j^{-q}U_k^q)$，与 $v$ 无关；混态同理 | 成立。数值差 $3.2\times10^{-14}$ |
| 11 | 两根 $e^{i\theta},-e^{-i\theta}$；$Q=(U_k-i\sin\theta)/\cos\theta$ 为 Hermitian，本征值 $\pm1$；偶步每块 $(U_k^q-I)^\dagger(U_k^q-I)=4\sin^2(q\theta/2)I$ | 成立。差 $3.3\times10^{-13}$ |
| 12 | $D(q)^2/p^2\le L_a(q)\le D(q)^2$ | 右半对一切 $q$ 成立。**左半只对偶数步成立** |
| 13 | 奇步 $U_k^q=i\sin(q\theta)I+\cos(q\theta)Q$，$\operatorname{tr}(CU_k^q)=2\cos(q\theta)\cos\phi/\cos\theta$，$L\ge2(1-|\cos\phi|/\cos\theta)/p^2$，$D=2$ | 成立。两个公式差 $10^{-13}$ |
| 13 | 足够小的 $\delta$：$T_U(p\sqrt\delta)\le T_L(\delta)\le T_U(\sqrt\delta)$；概率指数是算符指数的一半 | 成立 |

**关于第 12 行。** 笔记的上下文是"偶步时"，证明里取的是 $(0,k)$ 一项，也只在偶数步有 $U_0^q=I$，所以作者的意思是对的。但显示式本身没有写限定。奇数步时 $D=2$，左半变成 $L\ge4/p^2$，这在 $p=3$、$a=\tfrac12$ 不成立：$q=3761$ 时 $L=0.430020<4/9$。奇数步由第 13 行单独处理，所以夹逼和指数结论都不受影响。建议在显示式前加"$q$ 为偶数时"。

**与第一阶段对照。** 结论相同。与 $v$ 无关：笔记用 $W+W^\dagger=(\operatorname{tr}W)I$，我用"$SU(2)$ 的实线性组合是四元数"，两者等价，笔记的更短。偶数步下界：笔记 $D^2/p^2$，我 $2D^2/p^2$（数值上偶步 $\min Lp^2/D^2=2.0000$，所以 2 是最佳常数）。奇数步下界：笔记只取一项，常数比我的 $c_{\rm odd}$ 小，但都是与 $q$ 无关的正数，够用。笔记末尾强调"只在候选步末读位置，不是中途反复吸收的首达分布"，这个界定是对的，正文应保留。

## 2.2 笔记 §2：奇素数分类（第 17–33 行）

**第 17–20 行（成立）。** $t_k=2+a(h_k-2)$ 和 $t_k^2-4=a^2(h_k-2)(h_k+4/a-2)$ 数值差 $10^{-15}$。$2+h_k=(1+z^{2k})(1+z^{-2k})$，$1+z^j$ 的范数是 $\Phi_p(-1)=1$，所以 $t_k=(2+h_k)/2$ 不是代数整数，$\mu_k$ 不是单位根。我第一阶段的步骤一得到稍强的结论（$\mu_k$ 在 2 上方每个素理想处赋值都非零），但这里只需要笔记的版本。

**点名一：范数等式（第 22–24 行，成立）。** $(b+b^{-1}z^j)(b+b^{-1}z^{-j})=b^2+b^{-2}+z^j+z^{-j}=6+(z^j+z^{-j})$；$p$ 为奇数时 $\prod_{j=0}^{p-1}(X+Yz^j)=X^p+Y^p$；$b^{-1}=-(1-\sqrt2)$，所以 $b^p+b^{-p}=2\sqrt2\,P_p$，$b+b^{-1}=2\sqrt2$。与我步骤三的写法（$\alpha-\omega^j\beta$）是同一个等式。精确核对：$N_{\mathbb Q(z)/\mathbb Q}(6+h)=P_p^2$ 对 $p\le23$ 用结式算，$N_{K/\mathbb Q}(6+c)=P_p$ 对全部 94 个奇素数 $p\le500$ 用最小多项式算。

**点名一：Ljunggren 那一步（第 25 行，成立）。**

- $P_p\equiv2^{(p-1)/2}\pmod p$、$P_p$ 为奇数：二项展开，$p\le23$ 精确核对。
- $b^p=H_p+P_p\sqrt2$，取范数得 $H_p^2-2P_p^2=(-1)^p=-1$。若 $P_p=Y^2$，则 $(H_p,Y)$ 是 $X^2+1=2Y^4$ 的正整数解。
- 两组解对应 $b^1=1+\sqrt2$ 和 $b^7=239+169\sqrt2$（已核）。$b^p$ 严格递增，所以 $p\in\{1,7\}$。
- 引用是否用对：用对了。这里需要的恰好是"$X^2+1=2Y^4$ 的正整数解只有 $(1,1)$、$(239,13)$"，这是 Ljunggren 1942 的定理，Steiner–Tzanakis 1991 给了较短的证明，两处的陈述相同。书目核对见 §2.6。
- 我的数值旁证：$Y\le2\cdot10^5$ 内没有别的解；$P_m$ 为平方的 $m\le5000$ 只有 $0,1,7$。

**点名二：分离判别式（第 27 行，成立）。** 把论证拆开：

1. $P_p$ 非平方、为奇数、与 $p$ 互素，所以有素数 $\ell\ne2,p$ 使 $v_\ell(P_p)$ 为奇数。成立。（$p=3,5,11,13$ 时最小的这种 $\ell$ 是 $5,29,5741,33461$。）
2. 在 $K$ 中可选 $\ell$ 上方的 $\mathfrak q_k$ 使 $v_{\mathfrak q_k}(6+h_k)$ 为奇数。成立，但笔记没写理由。理由是 $v_\ell(N_{K/\mathbb Q}x)=\sum_{\mathfrak q\mid\ell}f_{\mathfrak q}\,v_{\mathfrak q}(x)$，和为奇数则某一项为奇数，那一项的 $v_{\mathfrak q}$ 为奇数。
3. $h_i-2=(z^i-z^{-i})^2$ 的素因子全在 $p$ 上。成立。
4. $h_i-h_k=(z^{2i}-z^{2k})(1-z^{-2(i+k)})$，两个因子都是 $p$ 次单位根之差，素因子全在 $p$ 上。成立（$p=11$ 全部 $(i,k)$ 符号核对）。
5. 所以 $\mathfrak q_k$ 不整除 $6+h_i$（$i\ne k$；否则它整除 $h_i-h_k$，落在 $p$ 上方，与 $\ell\ne p$ 矛盾），也不整除任何 $h_i-2$。**这正是点名要判断的地方：素理想确实不出现在其他判别式里。**
6. 判别式 $D_i=(h_i-2)(h_i+6)$（$t_i^2-4=D_i/4$）。由 3–5，$v_{\mathfrak q_k}(D_i)$ 在 $i=k$ 时为奇数，$i\ne k$ 时为零。赋值矩阵模 2 是单位阵，$D_1,\dots,D_n$ 在 $K^\times/(K^\times)^2$ 中线性无关。
7. Kummer 理论给出 $\mathrm{Gal}(K(\sqrt{D_1},\dots,\sqrt{D_n})/K)\cong(\mathbb Z/2)^n$，$\sigma_k$ 把 $\mu_k$ 换成 $\mu_k^{-1}$，固定其余。成立。
8. 升幂去掉单位根，作用 $\sigma_k$ 后相除，得 $\mu_k^{2Mm_k}=1$，由非单位根得 $m_k=0$。成立。

笔记说"可在 $\mathbb Q(z)$ 做因式分解，再用素理想上升"。这一步也没有问题：$\ell\ne p$ 在 $\mathbb Q(z)/K$ 中不分歧，上升后阶的奇偶不变。不过第 6–7 步直接在 $K$ 上做就够了，因为 $\mu_k\in K(\sqrt{D_k})$；建议正文写明基域是 $K$。

与第一阶段对照：我在 $M=\mathbb Q(z)$ 上用约化后的判别式 $6+c_j$ 做，为此多了一条引理（$K$ 的元素何时在 $M$ 中为平方）。笔记用完整判别式在 $K$ 上做，省掉这条引理，更短。互素性我用"$6+c_j\equiv8\pmod{\mathfrak p}$"，笔记用"$\ell\ne p$"，等价。两条路得到同一个定理。

**七格（第 29–31 行，成立）。** 在 $\mathbb Q[x]/\Phi_7$ 中符号计算：$B_k^2-(z^k-z^{-k})B_k-2=0$（$k=1,2,3$），$B_2=z^2B_1$，$B_1B_3=2z$，全部为零。$U_k$ 的特征方程是 $\lambda^2-\frac{z^k-z^{-k}}{\sqrt2}\lambda-1=0$，代入 $\lambda=B/\sqrt2$ 就是第一条；数值上 $B_k/\sqrt2$ 与 $U_k$ 的一个本征值相差 $10^{-16}$。于是 $B_2/\sqrt2=z^2\lambda_1$，$B_3/\sqrt2=z/\lambda_1$，秩至多为一，再由非整性恰为一。我的证法不同（$6+c=(3+c-c^2)^2$，再数 2 上方的素理想），结论相同。笔记的证法更初等，适合正文。

**第 33 行（成立）。** 算符指数 $(p-1)/2$、七格为 1；概率指数 $(p-1)/4$、$\tfrac12$。与定理 A 一致。

**点名四的 $2p$ 推论（第 33 行，成立）。** $2p$ 格上 $z'=e^{\pi i/p}$，$z'^{\,k+p}=-z'^{\,k}$，所以 $U_{k+p}=-U_k$（已核）。偶数步 $U_{k+p}^q=U_k^q$，每对 $\{k,k+p\}$ 里取偶数代表 $2m$，$U^{(2p)}_{2m}=U^{(p)}_m$，原点块与 $p$ 格相同（数值差为 0）。奇数步成对相消，回归振幅为零。谱集合 $\{\pm1,\pm e^{\pm i\theta}\}$ 对取负封闭，所以 $\|U^q-I\|$ 逐步相同（差 $1.6\times10^{-15}$），秩相同。与我的命题 4 一致；我用的是直线上的奇偶性，笔记用 $U_{k+p}=-U_k$，都对。

## 2.3 笔记 §3：七格的有理扰动（第 37–39 行）——点名三

| 断言 | 核对 |
|---|---|
| $b'=4/a-2=6+1/N$ | 成立 |
| $7\mid N$ | 成立：$N=169\cdot7j+168$ |
| $8N+1$ 的素因子不是 2、7，不整除 $N$ | 成立：$8N+1$ 为奇数，$\equiv1\pmod7$，与 $N$ 互素 |
| $t_k$ 非整，故 $\mu_k$ 非单位根 | 成立：$t_k=2+4N(h_k-2)/(8N+1)$，分子在 $8N+1$ 的素因子上方是单位 |
| $b'\equiv5\pmod{169}$ | 成立：$N\equiv-1$，$1/N\equiv-1$，在 $\mathbb Z_{(13)}$ 中理解 |
| $N_{K/\mathbb Q}(b'+h_k)=b'^3-b'^2-2b'+1$ | 成立：$h$ 的最小多项式 $x^3+x^2-2x-1$，用结式核对 |
| $\equiv91\pmod{169}$，13 的指数恰为一 | 成立：$125-25-10+1=91=7\cdot13$ |
| 分母在 13 处是单位 | 成立：$13\nmid N$ |
| 三个因子的差只含 7 | 成立：$(b'+h_i)-(b'+h_k)=h_i-h_k$ |
| 可如上独立变号，秩为 3 | 成立 |

$j=0,\dots,199$ 用有理数精确算了一遍，全部满足。

"169"的来源：$a=\tfrac12$ 对应 $b'=6$，那里范数是 $P_7=169=13^2$，三个判别式的平方类全部退化。取 $b'\equiv5\pmod{169}$ 把 13 的指数从 2 改成 1，于是 13 上方恰有一个素理想以一次幂整除 $b'+h_k$。具体地，13 在 $K$ 中完全分裂，$x^3+x^2-2x-1$ 模 13 的根是 $7,8,10$，只有 $h\equiv8$ 满足 $5+h\equiv0$。

独立变号的条件逐条对过：判别式是 $t_k^2-4=a^2(h_k-2)(h_k+b')$，$a^2$ 是有理平方不影响平方类；选出的 $\mathfrak q$ 在 13 上方，不整除 $h_i-2$（在 7 上方），不整除别的 $b'+h_i$（差在 7 上方）。笔记括号里说"即便 $a$ 含 13 也只是平方因子"，正确。

与第一阶段对照：我算的是整元 $\beta_j=N(6+c_j)+1=N(b'+h)$ 的范数 $b(N)=169N^3+94N^2+17N+1\equiv78\pmod{169}$。$b(N)=N^3\cdot N_{K/\mathbb Q}(b'+h)$，$N^3\equiv-1$，$-91\equiv78$，两边一致。秩 3、概率指数 $\tfrac32$ 的结论相同。

我多得到一条：定理 B 的条件可以放宽到"$7\nmid8N+1$ 且 $b(N)$ 非平方"，$N=1$（$a=4/9$）就满足。笔记选这一族是为了让 $a\to\tfrac12$ 并且证书一眼可验，这个选择没有问题。

## 2.4 笔记 §4：有限精度（第 43–45 行）

- 第 44 行 $|\sqrt{L_a(q)}-\sqrt{L_{1/2}(q)}|\le q\,\|C(a)-C(\tfrac12)\|$：成立。$\sqrt L=\|PU^q\psi\|$，三角不等式加望远镜展开。数值上 $\max(\text{左}-\text{右})=-3.7\times10^{-4}$。
- 第 45 行差矩阵的平方是数量矩阵：成立。范数为 $\sqrt{(\sqrt a-1/\sqrt2)^2+(\sqrt{1-a}-1/\sqrt2)^2}=2|\sin\frac{\Delta\alpha}2|$，与我的写法相同。
- "前 $Q$ 步都不压线时，扰动小于最小间隙就保持同一首达步数"：成立，与我的命题 5.2 相同。
- "指数的变化不是固定精度下读数的不连续，只在先固定硬币再令精度趋零时出现"：成立，与我的解读相同。

笔记的不等式比我的命题 5.1 好：我是经算符范数绕了一圈，多出因子 $p/\sqrt2$。用笔记的不等式可以把交叉尺度说清楚：记 $q_0=N_\delta(\tfrac12)$，只要 $q_0\|\Delta C\|\le\sqrt\delta$，就有 $L_a(q_0)\le4\delta$，即 $N_{4\delta}(a)\le N_\delta(\tfrac12)$。七格上 $N_\delta(\tfrac12)\approx\kappa\,\delta^{-1/2}$，由 §1.7 D 的数据 $\kappa$ 在 40 到 70 之间，所以条件是 $\delta\gtrsim\kappa\,\eta$，$\eta=|a-\tfrac12|$。这与 §1.7 E 看到的 $\delta^*/\eta\approx30$ 到 $80$ 相符。这一段的档是：不等式已证明，$\kappa$ 的数值和"低于 $\delta^*$ 后确实分开"是数值支持。

笔记没有、我第一阶段有的两点：例外集可数且稠密（命题 6）；交叉尺度的数值表。可以选用。

## 2.5 两边结论对照

| 问题 | 我（第一阶段） | 笔记 | 是否一致 |
|---|---|---|---|
| (1) 与 $v$ 无关，含混态 | 成立，任意二维硬币 | 成立 | 一致 |
| (1) 上下界 | 偶步 $2\varepsilon^2/p^2\le L\le\varepsilon^2$；奇步 $\varepsilon=2$，$L\ge c_{\rm odd}$ | 偶步 $D^2/p^2\le L\le D^2$；奇步 $D=2$，$L\ge2(1-|\cos\phi|/\cos\theta)/p^2$ | 一致，常数不同 |
| (1) 指数关系 | 概率指数 $=r/2$ | 同 | 一致 |
| (1) 奇数步 | 回不到原点附近 | 同 | 一致 |
| (2) 非单位根、非整 | 是 | 是 | 一致 |
| (2) 秩 | $(p-1)/2$（$p\ne7$），1（$p=7$） | 同 | 一致 |
| (3) 七格有理族 | 秩 3，概率指数 $\tfrac32$ | 同 | 一致 |
| (4) $2p$ 格 | 相同；奇步概率为零 | 同 | 一致 |
| (5) 有限精度 | $N_\delta$ 局部常数；极限不可交换 | 同 | 一致 |

没有不一致的地方。

## 2.6 文献

今天用网页检索核对了书目（只看了检索结果和摘要页，没有打开论文全文）：

- R. Steiner, N. Tzanakis, *Simplifying the solution of Ljunggren's equation $X^2+1=2Y^4$*, J. Number Theory 37 (1991) 123–132。内容：用 Thue 方程加对数线性型重证 Ljunggren 定理，正整数解只有 $(1,1)$、$(239,13)$。**笔记写的"定理 1"这个编号没有核到**：核它需要下载笔记给的 PDF，我没有做。定理内容与笔记的用法相符。
- J. H. E. Cohn, *Perfect Pell powers*, Glasgow Math. J. 38 (1996) 19–20。Pell 数中的完全幂只有 $1$ 和 $169$。检索结果称这是对 Pethő 定理的重新发现。本文只用平方的情形，那是 Ljunggren 的结果，所以这篇作"也见"合适。
- N. Konno, Y. Shimizu, M. Takei, *Periodicity for the Hadamard walk on cycles*, Interdiscip. Inform. Sci. 23 (2017)，arXiv:1504.06396。Hadamard 行走在 $N$ 格环上有周期当且仅当 $N=2,4,8$。笔记的"非单位根"在奇素数情形是它的特例，方向一致。
- P. R. Dukes, *Quantum state revivals in quantum walks on cycles*, Results in Physics 4 (2014) 189–197，arXiv:1405.7345。
- Ljunggren 1942 的原始出处（Avh. Norske Vid. Akad. Oslo）凭记忆，待核。
- 检索"环上量子行走的近似回归与丢番图逼近"时见到 Chan 等人关于 approximate fractional revival 的工作（arXiv:2005.00492，用 Kronecker 引理，对象是邻接矩阵的连续时间行走）。只见到摘要级描述，未读。没有检索到把本征相位的乘法秩与硬币行走的回归时间指数联系起来的文献；检索很浅，不能据此判断优先权。笔记"暂不声称优先"的措辞是合适的。

## 2.7 没有做的

- 没有做 Lean 形式化。范数等式、$B_k$ 恒等式、$91=7\cdot13$ 这类有限计算适合放进 Lean；Kummer 那一步和 Ljunggren 定理不适合。
- 没有打开 Steiner–Tzanakis 和 Cohn 的全文。
- 概率指数依赖的 `prop:unitary` 和 `in:subspace` 按前提使用，没有重放。
- 指数 $\tfrac32$ 以上的数值范围不够，没有独立的数值确认。
- 没有读 `docs/codex-qa-log.md`、`docs/claude-collab-draft-*.md` 和 Codex 的其他笔记。

## 2.8 草稿脚本

都在 `scratch/`，各带同名 `.out`：

- [prime_walk_checks.py](scratch/prime_walk_checks.py)：第一阶段。与初态无关、闭式、上下界、$2p$ 格；$a=\tfrac12$ 的整性、范数、Pell 平方、平方类证书、PSLQ；七格有理族。7 秒。
- [prime_walk_exponents.py](scratch/prime_walk_exponents.py)：第一阶段。首次达标步数、指数拟合、固定 $\delta$ 对 $a$ 的依赖。48 秒。
- [prime_walk_bounds.py](scratch/prime_walk_bounds.py)：第一阶段。偶步下界的最佳常数、互素性、七格的显式平方根、任意二维硬币、放宽后的定理 B、周期例、扰动界。5 秒。（第一阶段 §1.7 写的"约 1 分钟"是估错了，实测 5 秒；那一段已冻结，不回头改。）
- [prime_walk_codex_steps.py](scratch/prime_walk_codex_steps.py)：第二阶段。笔记逐行核对。3 秒。
- [prime-walk-stage1-frozen.md](scratch/prime-walk-stage1-frozen.md)：第一阶段结束时的全文快照。
