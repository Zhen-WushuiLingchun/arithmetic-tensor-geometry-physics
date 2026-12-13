**结论：三个候选里只有 (c) 能当"新工具给出新物理"的主例，而且它靠的不是附录 A、B 的张量泛函，是同一系列里有 Lean 陈述的"曲线周期子空间定理"：五格点环上误差缩小十倍，等待步数约乘一百，七格点环上只乘十。(a) 适合做教学算例，不适合当卖点；(b) 是张量泛函唯一严格超出割纠缠熵的地方，物理字典是自由费米子，但操作含义弱。**

# 候选物理主例的独立评估

Claude 深度会话（台账 L-005），2026-12-14。交付前没有读 `docs/codex-qa-log.md`、`docs/claude-collab-draft-*.md` 和 Codex 的新笔记；读过的项目文件只有 `docs/owner-ledger.md`、`AGENTS.md`、`SUBAGENTS.md`、`plan/atg_physics_lecture_plan.tex`。

行号都指 `openai-math/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex`，另有说明的除外。附录里的定理编号（A.1、B.1 等）是我按 LaTeX 计数规则推的，引用时请以标签和行号为准。

证据分三档，每条结论后面用方括号标出：

- **[已证明]**：原文给了完整证明，或本会话给了完整的初等论证或精确的计算机代数核对。来自原文的另注"原文"，并注明有没有 Lean 陈述；原文的长证明我没有逐步复核。
- **[数值支持]**：只有数值证据。
- **[推测]**：本会话的推导还没有逐步核对，或是开放问题。

---

## 0. 排序

| 名次 | 候选 | 当主例是否合适 | 一句话理由 |
| --- | --- | --- | --- |
| 1 | (c) 环上离散量子行走的近似复原 | 合适 | 问的是一个可测的标度律；经典工具只给出上界和一个几乎空的下界，系列里的新定理把指数钉死；有限部分能在 Lean 里证完，黑箱部分有现成的 Lean 陈述 |
| 2 | (a) abelian code 张量的 Gaussian cut 公式 | 只适合当教学算例 | 能算、能形式化、有量子态解释；但定理的内容恰好是"新泛函在这类态上等于旧的割熵积分"，没有新物理 |
| 3 | (b) scored exterior powers 与 logistic 律 | 适合当进阶专题 | 字典是自由费米子，logistic 尾就是 Fermi–Dirac 分布；这里新泛函严格大于割熵积分，是真正的新内容；但证明长，没有 Lean 覆盖，操作含义间接 |

如果只看"新内容多少"，(b) 排在 (a) 前面。上表按"能不能写成本科生走得通、又兑现所有者要求的主例"排。

对原方案的直接影响：原方案把 (a) 列为"首要主线"（`plan/atg_physics_lecture_plan.tex` 第 4 节）。(a) 可以留在第 8 章做算例，但主例的位置应当让给 (c) 的升级版，见第 5 节的例一。

---

## 1. 先交代一件贯穿 (a)(b) 的事：割积分下界是初等的

这一条决定了 (a) 的评价，所以单独写。

**设定。** 把张量的每个指标放在欧氏空间的一个点上。restriction 是在每个点上各作用一个线性映射（原文 591–600 行），对量子纯态来说就是 SLOCC 转换（成功概率可以任意小，只要不为零）。两点间一条 $d$ 维的 wire 是一对 $d$ 维最大纠缠态。一组 wire 的加权线长是 $\sum$ 长度 $\times \log_2 d$（175–188 行）。

**初等下界。** 设 $T$ 能由一组 wire 的张量积 $Y$ 经 restriction 得到，中继点可以放在任意位置。对任一个超平面切割，$T$ 的 flattening 秩不超过 $Y$ 的，因为两侧各自的线性映射不增加矩阵秩。对所有超平面按 Gaussian 方向和阈值积分，$Y$ 的积分恰好是它的加权线长（520–537 行）。所以

$$\text{加权线长}\ \ge\ \mathrm{CutInt}(T;x):=\frac{\sqrt{2\pi}}{2}\,\mathbb E_g\int\log_2 r_T(\{j:g\cdot x_j>t\})\,dt .$$

这只用了秩的单调性和 Crofton 型积分，不需要谱泛函。[已证明，本会话的初等论证]

**谱泛函多出来的是什么。** 原文自己说得很清楚（561–581 行）：割积分对"和"没有好的界，$\max$ 随切割变化，积分之后不再是 $\max$。谱泛函 $H$ 对直和可加，所以对 $l$ 项之和有 $H\le\max+\delta(S)\log l$（683–686 行）。物理上，"和"是若干种不同接线方式的相干叠加。只用一种接线方式时，割积分下界已经够用。

**两者谁大没有定论。** 直线上 $0,1,2$ 三点、两段 $d$ 维 wire 的直和，割积分是 $2\log_2(d+1)$，而 $H\le\log_2 d+2$（571–577 行），这里 $H<\mathrm{CutInt}$。在 (b) 的费米扇区上则有 $H>\mathrm{CutInt}$（见 3.5）。所以 $H$ 不是割积分的加强版，是另一个量。

**后果。** 附录 A 的定理说，对 code 张量 $H=\mathrm{CutInt}$。于是在 code 态上，新泛函给出的布线代价下界，与二十年前就能算的割纠缠熵逐一积分得到的下界，是同一个数。

---

## 2. 候选 (a)：abelian code 张量的 Gaussian cut 公式

### 2.1 原文定理的准确陈述和假设

**对象**（7006–7013 行）。$J$ 是有限非空集，$A_j$ 是有限阿贝尔群，$C\le\prod_{j\in J}A_j$ 是子群。在任意域 $F$ 上取

$$T_C=\sum_{c\in C}\bigotimes_{j\in J}e_{c_j}.$$

$r_T(S)$ 是 $T$ 跨 $S\mid J\setminus S$ 的 flattening 秩，平凡切割取 1。

**假设**（7015–7021 行）。固定 $F$ 上整个欧氏空间 $\mathbb R^d$ 上的任意一个"普通谱系统"$H$：同一点上的因子合并成一个，对每个有限点集它是某个谱点的对数乘以尺度，对点集 $P$ 上的共享二值指标取值等于归一化平均宽度 $W(P)$。这样的系统存在，原文引自欧氏几何那篇的 Theorem 1.1 与 5.3。

**结论**（Theorem A.1，标签 `thm:code-cut`，7023–7039 行）。对每个这样的系统，

$$H(T_C;x)=\frac{\sqrt{2\pi}}2\,\mathbb E_{g\sim N(0,I_d)}\int_{\mathbb R}\log_2 r_{T_C}(\{j:g\cdot x_j>t\})\,dt,\qquad r_{T_C}(S)=\frac{|\pi_SC|\,|\pi_{J\setminus S}C|}{|C|}.$$

把 $C$ 平移成陪集，两个公式都不变。值与谱系统的选择无关（7041 行）。

**证明结构。** 线段挤出引理（`lem:extrusion`，7089 行）；zonotope 挤出（`cor:zonotope`，7165 行）；逐位数字引理（`lem:code-digits`，7191 行）；投影次序公式（Proposition A.5，`prop:greedy`，7224 行）；最后用 Lovász 扩张把贪心增量改写成割积分（7341–7384 行）。

**状态。** [已证明，原文；没有 Lean 陈述]。`lean/docs/382.md` 明说 Comparator 陈述不覆盖论文里的一般张量界。上游的存在性定理（欧氏谱系统存在）是一篇单独的长文，我没有复核。

### 2.2 物理字典

| 数学 | 物理 |
| --- | --- |
| $T_C$ 归一化后的态 $\lvert C\rangle$ | CSS 型稳定子态：被 $X^c$（$c\in C$）和 $C$ 的零化子给出的 $Z$ 型算符稳定 |
| 陪集 $h+C$ | 每个格点作用一个 $X$ 型 Pauli，局域幺正 |
| $\log_2 r_{T_C}(S)$ | 跨 $S$ 的纠缠熵，Schmidt 谱平坦（7386–7395 行） |
| restriction | SLOCC |
| 放置 $x_j$ | 各方所在的位置；重合的点表示这几方可以联合操作 |
| $H(\cdot;x)$ | 一族 SLOCC 单调量，归一化为：距离 $s$ 上的一个 ebit 值 $s$ |
| 公式右端 | 对所有超平面切割的纠缠熵做 Crofton 平均 |

平面情形可以写成 $H=\tfrac12\int S_\ell\,d\mu(\ell)$，$\mu$ 是直线的运动不变测度，$S_\ell$ 是直线 $\ell$ 两侧之间的纠缠熵。[已证明，本会话的换元]

### 2.3 物理读法有没有可操作含义

有，但不新。

- **有的部分。** $n\,H(T;x)-o(n)$ 是"用任意带中继的纠缠对网络、经 SLOCC 制备 $T^{\otimes n}$"所需的 ebit×距离 的下界（Corollary 1.2，279–301 行，还允许两种误差）。LOCC 是 SLOCC 的子集，所以对 LOCC 同样成立。
- **不新的部分。** 按第 1 节，对 code 态这个下界就是割熵的 Crofton 积分，初等论证即可得到。
- **拿它比较两个 code 态时更弱。** code 态之间的渐近转换率上界是 $H(T_C)/H(T_{C'})$，而逐个切割取 $\min_S \log r_C(S)/\log r_{C'}(S)$ 的界不会比它差，因为 $H$ 是各切割对数秩的正系数积分。[已证明，本会话的一行论证]
- **看不见的东西。** 只有半空间切割进入公式。原方案的示范 B 已经指出：单位正方形上 $C=\{(a,b,a,a+b)\}$ 与两条对角 Bell 对的 $H$ 都是 $2\sqrt2$，尽管对角二分的纠缠不同。我用精确的角度积分复算，两者都是 2.828427。[已证明，本会话数值积分核对到 6 位，`scratch/checks_abc.py`]

一个可以写进讲义的小推论：把 toric code 基态铺在 $\mathbb R^3$ 里的凸闭曲面 $\Sigma$ 上，每个平面把 $\Sigma$ 切成两个连通片，纠缠熵是"切断的稳定子数 $-\gamma$"，$\gamma=1$ bit。代入公式得

$$H=(\text{面积项})-\gamma\,W(\Sigma),$$

其中 $W(\Sigma)$ 正是"全体格点共享一个 GHZ 比特"的价格。拓扑纠缠熵以"少付 $\gamma$ 个全局 GHZ 比特"的形式出现。[推测：推导只有几行，但格点细节和带边界的情形没有核对；内容是已知熵公式的重新包装，不是新物理]

### 2.4 旧方法已经知道什么

- 割秩公式和平坦谱：Hamma–Ionicioiu–Zanardi 2005（原文引用，条件 (14) 与 Corollary 2）；Fattal 等 2004 的稳定子态纠缠公式；编码理论里是 Forney–Trott 的状态空间定理（原文引用）。
- 稳定子态的多体结构：Bravyi–Fattal–Gottesman 2006（GHZ 提取率）。
- toric code 的面积律与拓扑项：Hamma 等 2005，Kitaev–Preskill 2006，Levin–Wen 2006；基态依赖性见 Zhang–Grover–Turner–Oshikawa–Vishwanath 2012。
- 渐近 SLOCC 与谱点：Strassen 1987、1988；Vrana–Christandl 2015、2017；Christandl–Vrana–Zuiddam 的 quantum functionals。
- 共享指标的割积分与平均宽度：Bryant–Tupper 2014，Zhou 2026（原文 552–555 行）。

### 2.5 新工具真正补上了什么

1. 在 code 张量上，任何欧氏谱系统取同一个值，并且这个值等于割积分。这是对新不变量的标定：它说明新泛函在稳定子态上**不**携带超出半空间割熵的信息。
2. code 张量因此可以当作"已知价格的参照物"，去夹别的张量。原文的两个用途都是数学的（7050–7058 行：一个特征 $p$ 的基变换，一个有限群 Fourier 变换的特征标表张量）。
3. 证明的上界方向（"分发数字"，7326–7338 行）用的是 $H$ 的凸性和复制不等式，不是显式的接线方案，所以**没有**给出"割积分可达"的物理协议。

一句话：(a) 化简的是新泛函的计算，不是任何已知的物理难题。

### 2.6 本科生能走通的讲解路线

1. 两个 qubit 的 Bell 对放在距离 $s$ 上，定义"价格"$s$；三个 qubit 的 GHZ 放在三角形上，问价格。
2. 一维 Gaussian 的 $\mathbb E|g|=\sqrt{2/\pi}$，推出两点的平均宽度是距离、三点是半周长（原文 539–550 行已经写了完整论证）。
3. 第 1 节的初等下界：秩在局域映射下不增，逐个切割积分。到这里不需要任何新理论。
4. code 态的割秩公式：把 flattening 矩阵排成不相交的全 1 块（7371–7381 行；原方案 4.2 节的写法可用）。
5. 直线上的求和公式和四 qubit 算例；正方形上的"看不见对角纠缠"。
6. 用直和反例说明为什么割积分不能当定义（571–577 行）。
7. 陈述 Theorem A.1，明说它是引用。贪心增量与 Lovász 扩张那一步（7344–7363 行）是有限求和的重排，可以完整证明；挤出引理和投影次序公式放附编。

### 2.7 Lean 里能证什么

能完整证明（有限或初等）：

- 具体小码的全部割秩，`decide` 即可。
- 一般的割秩公式 $r=|\pi_SC||\pi_{S^c}C|/|C|$：有限群的陪集计数加块矩阵的秩。
- $f(S)=\log|\pi_SC|$ 的次模性；贪心增量之和等于阈值积分（Lovász 扩张的两种写法）。
- 直线放置的求和公式。
- 第 1 节的初等下界，作为"秩在两侧线性映射下不增"的推论（Mathlib 有 `Matrix.rank_mul_le`）。
- 两点、三点的平均宽度，需要 Gaussian 一阶绝对矩，Mathlib 的 Gaussian 积分够用，工作量中等。

只能写成显式假设：

- 欧氏谱系统的存在性（欧氏几何篇 Theorem 1.1、1.3）。
- Theorem A.1 本身。

OpenAI 的 `OAI/LinearAlgebra/SpectralBooks/` 有 498 个文件，其中有 `WireCutRank`、`FlatLaw` 等模块，但 ATG 的张量界不在 Comparator 范围内，版本也不同（4.34.1 对我们的 4.36.0），不建议引用。

---

## 3. 候选 (b)：scored exterior powers 与 rank one 的 logistic 律

### 3.1 原文定理的准确陈述和假设

**对象**（7426–7451 行）。$v_1,\dots,v_s$ 张成 $V=K^r$。有 $n$ 个"颜色"。第 $i$ 个输入处取外代数 $\bigwedge K^n$，标准基由子集 $S_i\subseteq[n]$ 标记。张量在 $(S_1,\dots,S_s)$ 处的系数是 $V\otimes K^n$ 中列 $v_i\otimes e_j$（$j\in S_i$，按 $(i,j)$ 字典序）的行列式。限制到 $|S_i|=k_i$ 得到度数扇区 $T_n(\mathbf k)$。输入 $i$ 放在 $x_i$，每单位度数给一个实数分数 $t_i$。用自然对数单位 $P_x=(\ln 2)H$，定义

$$M_n=\max_{\mathbf k:\,T_n(\mathbf k)\ne0}\Bigl(P_x(T_n(\mathbf k))+\sum_i t_ik_i\Bigr).$$

**结论**（Theorem B.1，标签 `thm:scored-exterior`，7462–7477 行）。$Z$ 是 $\mathbb R^d$ 中旋转不变的随机向量，在每个单位方向上的投影尾概率为 $\Pr(Z\cdot v>u)=(1+e^u)^{-1}$。在 $K$ 上每个整欧氏谱平坦上，

$$F=\lim_{n\to\infty}\frac{M_n}{n}=\mathbb E\max_{B\ \text{为列基}}\sum_{i\in B}(t_i+x_i\cdot Z),\qquad 0\le nF-M_n\le s\,\Delta_x\ln(n+1).$$

**rank one 的核心**（Lemma `lem:scalar-exterior`，7698–7705 行）。两个点 $(0,0)$ 与 $(v,-z)$、$\|v\|=1$ 时，第二个输入度数为 $a$ 的扇区秩是 $\binom na$，于是

$$\Phi_1=\lim_n\frac1n\max_a\Bigl[\ln\binom na-az\Bigr]=\ln(1+e^{-z})\qquad(\text{7715–7717 行}).$$

一般凸体上 $\Phi_1(K_0)=\mathbb E\,h_{K_0}(Z,1)$，用 Hahn–Banach 加 Riesz 表示找支撑测度（7719–7784 行）。高秩用公共 zonotope 加拟阵贪心算法（Proposition `cor:scalar-lift`，7825–7919 行）。

**状态。** [已证明，原文；没有 Lean 陈述]。证明依赖同系列另一篇（Hamiltonian cycle 的电路下界）第 8–10 节的构造，我没有读那篇。

### 3.2 物理字典

外代数就是费米子 Fock 空间，所以这里的字典不是类比，是同一个数学对象。

| 数学 | 物理 |
| --- | --- |
| 颜色 $j\in[n]$ | $n$ 种味（或 $n$ 份独立拷贝） |
| 输入 $i$ 处的 $\bigwedge K^n$ | 格点 $i$ 上 $n$ 个费米模的 Fock 空间 |
| 列 $v_1,\dots,v_s\in K^r$ | $r\times s$ 轨道矩阵：每种味有 $r$ 个费米子填 $r$ 条轨道 |
| 整个行列式张量 | $n$ 种味的 Slater 行列式态 |
| 列基 $B$ | 单味波函数里振幅不为零的占据构型（哪 $r$ 个格点有粒子） |
| 度数扇区 $\mathbf k$ | 各格点粒子数固定的扇区，即粒子数超选择下的局域电荷扇区 |
| 分数 $t_i$ | 格点 $i$ 的化学势 |
| $M_n$ | 对电荷扇区做 Legendre 变换的"巨势" |
| $\ln(1+e^{-z})$ | 能量为 $z$ 的单个费米模的巨势（$\beta=1$） |
| 尾概率 $(1+e^u)^{-1}$ | Fermi–Dirac 占据数 |
| "最大项与求和只差 $\ln(n+1)$" | 正则系综与巨正则系综等价 |
| 最大权基的贪心算法 | 在随机线性势 $x\cdot Z$ 里从高到低逐个填格点 |

两格点 rank one 的情形，就是一个粒子在两个格点上离域、$n$ 种味、投影到一侧有 $a$ 个粒子：得到秩 $\binom na$ 的最大纠缠态。这正是 Wiseman–Vaccaro 2003 定义的"粒子数超选择下可用的纠缠"。

零化学势时公式可以化得更干净。对旋转不变的 $Z$，$\mathbb E\,h_K(Z)$ 与平均宽度成正比，比例由线段定出：$\mathbb E(Z\cdot v)_+=\int_0^\infty(1+e^u)^{-1}du=\ln2$。所以

$$\frac{F(t=0)}{\ln2}=W\bigl(\mathrm{conv}\{\textstyle\sum_{i\in B}x_i:\ B\ \text{为列基}\}\bigr),$$

即"每种味的价格（bit）等于总位置多面体的平均宽度"。这个多面体的顶点是 $r$ 个粒子可能的总位置（电偶极矩）。[已证明，本会话由 Theorem B.1 推出，一步]

### 3.3 物理读法有没有可操作含义

- rank one 两格点：有。它就是超选择约束下的可提取纠缠，$\ln 2$ 这个值是"每种味一个 ebit"。
- 一般情形：间接。$M_n$ 是"最好的电荷扇区的谱泛函值加化学势项"，谱泛函本身只有"SLOCC 布线代价下界"这一种操作读法。随机向量 $Z$ 不是物理的随机场，它是表示一个旋转不变范数的测度。
- 所以整体属于"字典是真的，可操作含义弱"。

### 3.4 旧方法已经知道什么

- 超选择下的纠缠：Wiseman–Vaccaro 2003，Phys. Rev. Lett. 91, 097902（已联网核对题录）。
- 自由费米子的约化密度矩阵：Peschel 2003。注意 Slater 行列式扇区的 Schmidt 谱一般不平坦，所以秩和熵不再相等。
- logistic 分布是正态尺度混合：Andrews–Mallows，Barndorff-Nielsen–Kent–Sørensen 1982（原文引用，7793–7795 行）。
- 拟阵贪心算法：Edmonds 1971（原文引用）。
- 同系列较早的版本：Hamiltonian cycle 那篇第 8–10 节，在 Hadamard 锥上、代数闭域上（原文 7453–7460 行）。

### 3.5 新工具真正补上了什么

(a) 里新泛函等于割积分；(b) 里它严格更大。这是我认为 (b) 最值得写的一点。

取 $r=1$、三个格点放在单位正三角形上、$t=0$。扇区张量是 $\sum\pm e_{S_1}\otimes e_{S_2}\otimes e_{S_3}$，对 $[n]$ 的有序三划分求和，符号是排列的符号；它是外代数乘法的结构张量，$n=3$、$\mathbf k=(1,1,1)$ 时就是 3 阶行列式张量 $\varepsilon_{ijk}$。

- 三个割秩是 $\binom n{k_i}$（每行的列支撑互不相交，符号不影响秩）。均衡扇区 $\mathbf k=(n/3,n/3,n/3)$ 的割积分是 $\tfrac32h(1/3)\,n=1.377n$ bit。[已证明，本会话；$n\le6$ 时暴力核对了割秩]
- Theorem B.1 给出 $F(0)/\ln2=W(\text{三角形})=1.5$ bit。扇区乘积是更大扇区的 restriction（7543–7550 行），所以 $p(\kappa)=\lim P(T_n(n\kappa))/n$ 是凹函数，$F$ 是它的共轭；正三角形的对称性加凹性给出均衡扇区达到最大值。所以均衡扇区的谱泛函值是 $1.5n-o(n)$ bit。[已证明，以 Theorem B.1 为前提；Legendre 这一步是本会话的推导]
- 一致性检查：外代数是 Clifford 代数的退化，偶数维非退化 Clifford 代数同构于 $2^{n/2}$ 阶矩阵代数，其结构张量是矩阵乘法张量，在单位正三角形上价格恰为 $3\cdot\tfrac n2=1.5n$。谱泛函对退化单调，所以上界 $1.5n$ 独立成立，与定理的值吻合。[推测：草算，没有逐步核对]

于是：三方费米扇区态的布线代价下界比全部割纠缠熵给出的高 8.9%，与 $n$ 个 GHZ 比特、或 $2^{n/2}$ 阶矩阵乘法张量同价。这是割秩看不见的。

### 3.6 本科生能走通的讲解路线

1. 一个粒子、两个格点、$n$ 种味：写出态，投影到"右边有 $a$ 个粒子"，数出秩 $\binom na$。
2. 加化学势，算 $\sum_a\binom nae^{-az}=(1+e^{-z})^n$，证明最大项与总和的对数只差 $\ln(n+1)$。读出 Fermi 函数。
3. 三个格点：写出 $n=3$ 的扇区，认出它是 $\varepsilon_{ijk}$；算三个割秩；与"无符号版本"（积和式型）对比，指出符号不能用局域变号消掉。
4. 陈述 Theorem B.1，把右端读成"在随机线性势里按贪心规则填格点"；用一维放置把期望算到底。
5. 3.5 的对比：$1.5$ 对 $1.377$。
6. Hahn–Banach、支撑测度、公共 zonotope 全部放附编，只列假设与结论。

第 6 步之前都是组合恒等式和一元积分，本科生能走通。完整证明走不通。

### 3.7 Lean 里能证什么

能完整证明：

- 二项式恒等式与最大项界（Mathlib `add_pow`）。
- $\int_0^\infty(1+e^u)^{-1}du=\ln2$。
- 两格点扇区是带符号的置换矩阵，秩为 $\binom na$。
- 小 $n$ 的扇区张量及其割秩，`decide`；$n=3$ 的扇区等于 $\varepsilon_{ijk}$。
- 拟阵贪心规则的阈值计数形式（7907–7915 行），Mathlib 有 `Matroid`，贪心最优性可能要自己写。

只能写成显式假设：

- Theorem B.1 及其全部引理。
- 3.5 中的 Legendre 步骤可以形式化，但它以 B.1 为前提。

---

## 4. 候选 (c)：五格点环上的离散量子行走

> **更新（同日）。** 候选 (c) 后来改成了更精确的问法：$T(\varepsilon)=\min\{q\ge1:\|U^q-1\|\le\varepsilon\}$ 的增长指数，$N=5$ 与 $N=7$。完整的推导、与经典结果的比较、数值和 Lean 可行性见 [recurrence-exponent-2026-12-14.md](recurrence-exponent-2026-12-14.md)。结论与本节一致：以上游定理为前提，指数分别是 2 和 1。本节保留原样。

### 4.1 模型，以及"原文定理"是哪一条

**模型。** Hilbert 空间 $\mathbb C^5\otimes\mathbb C^2$。一步演化 $U=S\,(1\otimes H)$，$H$ 是 Hadamard 硬币，$S$ 按硬币态把粒子向左或向右移一格。$M=\sqrt2\,U$ 是元素为 $0,\pm1$ 的整数矩阵，$MM^{\mathsf T}=2$。

**ATG 正文里没有量子行走，也没有直接可用的定理。** 起作用的是同一系列的另一组结果，出处是 Lean 而不是那九篇预印本：

- `lean/ComparatorChallenges/CurvePeriodSubspace.lean` 第 84–94 行，`integer_subspace`：设 $A$ 是 $d\times d$ 复矩阵，行线性无关，元素属于"曲线周期域"$F$（$\overline{\mathbb Q}$ 上光滑仿射曲线上、端点为代数点的迭代积分生成的域）。对每个 $\epsilon>0$，存在有限个 $\mathbb Q^d$ 的真子空间，使得满足 $\prod_i|(Ax)_i|\le\|x\|^{-\epsilon}$ 的非零整向量 $x$ 全部落在其中。这是系数取自周期域的 Schmidt 子空间定理。
- `lean/ComparatorChallenges/CurvePeriodApproximation.lean` 第 37–39 行，`irrationality_exponent`：$F$ 中每个无理实数的无理指数等于 2。
- `lean/docs/382.md` 第 22 行把这两条列在本系列的 Lean 范围内，并说 Lean 证明了它们。

**状态。** [已证明，原文；有 Comparator 陈述，解答模块在 `OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean`]。我们没有构建，也没有重放 Comparator。已下载的九篇预印本里没有这两条定理的证明文本（全文检索 "irrationality exponent"、"subspace theorem" 无结果），所以讲义引用时只能指向 Lean 陈述。

**ATG 系列里与此相关、但更弱的一条。** Leopoldt 篇的 Corollary "Complex logarithms"（该文 `main.tex` 第 4889–4907 行）给出对数的多项式值下界 $|B(z)|\ge2^{-2^{(\log_2H)^C}}$，阈值不可有效计算。对线性型，它远弱于 Baker 的 $H^{-C}$。回归时间只涉及线性型，所以这条用不上。

### 4.2 物理字典

| 物理 | 数学 |
| --- | --- |
| 一步演化 $U$ | 整数矩阵 $M=\sqrt2U$，$MM^{\mathsf T}=2$ |
| 本征相位 $\theta_k$ | $\sin\theta_k=\sin(2\pi k/5)/\sqrt2$；本征值为 $\pm1,\ \pm e^{\pm i\theta_1},\ \pm e^{\pm i\theta_2}$ |
| 精确复原 $U^t=1$ | 所有本征值是单位根 |
| 近似复原误差 $\varepsilon(t)=\|U^t-1\|$ | $t$ 偶时等于 $2\max_k|\sin(t\theta_k/2)|$，与 $\max_k\|t\alpha_k\|$ 同阶，$\alpha_k=\theta_k/2\pi$，$\|\cdot\|$ 是到最近整数的距离 |
| 等待步数 $T(\varepsilon)$：第一次 $\varepsilon(t)\le\varepsilon$ 的 $t$ | $(\alpha_1,\alpha_2)$ 的同时有理逼近 |
| 独立相位数 $d$ | $1,\alpha_1,\alpha_2$ 在 $\mathbb Q$ 上张成空间的维数减一 |
| "误差缩小十倍，步数乘多少" | 同时逼近指数 $1/d$ |

五格点环的精确数据（`scratch/qwalk5_algebra.py`，sympy 精确计算）：

- $M$ 的特征多项式是 $(\mu^2-2)(\mu^8-3\mu^6+9\mu^4-12\mu^2+16)$。
- $x=e^{2i\theta_k}$ 满足 $4x^4-6x^3+9x^2-6x+4=0$，在 $\mathbb Q$ 上不可约，Galois 群 8 阶（$D_4$），$\cos2\theta_k=\cos^2(2\pi k/5)$。
- 2-adic Newton 多边形的斜率是 $\pm1$，各两个。

[已证明，本会话精确计算]

### 4.3 物理读法有没有可操作含义

有。$\varepsilon(t)$ 控制任意初态的回归保真度，$T(\varepsilon)$ 是 Poincaré 回归时间，环上的硬币量子行走有光子实验实现（凭记忆，出处待核）。问题本身（"误差缩小十倍，要多等多久"）就是一个可测的标度律。

限制：定理是 $t\to\infty$ 的渐近陈述，常数不可有效计算，对任何给定的有限步数不提供保证。

### 4.4 旧方法已经知道什么

**不会精确复原。** Dukes 2014 用本征值方法得到部分结果；Konno–Shimizu–Takei 2017（arXiv:1504.06396，已联网核对）证明 Hadamard 行走只在 $N=2,4,8$ 的环上有周期，周期分别是 2、8、24。我的本征值公式复现了这三个周期。

一个更短的证明：模 2 之后，格点上两个硬币分量之和服从 $s_j'=s_{j-1}+s_{j+1}$，也就是 Rule 90 元胞自动机。$\mathbb F_2$ 上 $(P+P^{-1})^{2^m}=P^{2^m}+P^{-2^m}$，$N$ 不是 2 的幂时它不为零，所以 $M^t$ 总有奇数元素，而 $U^t=c\cdot1$ 要求 $M^t=\pm2^{t/2}$ 的倍数。于是 $N$ 不是 2 的幂时没有精确复原，相差整体相位也不行。$N=16$ 时 Rule 90 幂零，这个判据不起作用，但行走仍不复原，所以它只是必要条件。[已证明，本会话的初等论证；$t\le40$ 时用精确计算核对了 $M^t$ 有奇数元素。是否见于文献没有查]

**等待步数。** 三条经典结果，按强弱排列：

| 工具 | 结论 | 性质 |
| --- | --- | --- |
| 整性（Liouville 型） | $U^t-1$ 的元素属于 $2^{-t/2}\mathbb Z$ 且不全为零，故 $\varepsilon(t)\ge2^{-t/2}$，$T(\varepsilon)\ge2\log_2(1/\varepsilon)$ | 初等，可有效计算 |
| Baker 的对数线性型下界 | $\varepsilon(t)\ge t^{-C}$，故 $T(\varepsilon)\ge\varepsilon^{-1/C}$ | 可有效计算；按 Baker–Wüstholz 1993 的常数公式粗估 $C\sim10^{12}$（公式凭记忆，量级仅供示意） |
| Dirichlet 抽屉原理 | 对每个 $Q$ 有 $q\le Q$ 使 $\max_k\|q\cdot2\alpha_k\|\le Q^{-1/d}$，故 $T(\varepsilon)\le2(2\pi/\varepsilon)^d$ | 初等，上界 |

所以经典工具对"误差缩小十倍"的回答是：步数至多乘 $10^d$，至少乘 $10^{1/C}$，后者与 1 没有区别。指数是不是真的等于 $d$，取决于"代数数的对数除以 $\pi$"的同时逼近指数，在我的知识范围内（截至 2026 年年中）这是公开问题；$\pi$ 本身的无理指数的最好上界约为 7.1。

对照：连续时间行走 $e^{-iA\tau}$ 的本征值是代数数，只有一个独立频率比 $(3-\sqrt5)/2$，是二次无理数，最优复原时间由 Fibonacci 数给出，$\varepsilon\cdot\tau\to4.8798$。这完全是 Lagrange 的连分数理论。多个代数频率时用 Schmidt 1970 年的经典子空间定理。**离散时间的情形之所以难，是因为相位是代数数的对数，落在经典子空间定理的范围之外。**

### 4.5 新工具真正补上了什么

把 `integer_subspace` 用到 $d=3$、三个线性型 $x_0,\ \alpha_1x_0-x_1,\ \alpha_2x_0-x_2$ 上。$\alpha_k=\log\lambda_k/(2\pi i)$，$\log\lambda_k$ 和 $2\pi i$ 都是 $\mathbb G_m$ 上 $dx/x$ 沿代数端点路径的积分，所以 $\alpha_k\in F$。若 $\max_k\|q\alpha_k\|\le q^{-1/2-\delta}$，则三个线性型之积不超过 $q^{-2\delta}$，$x=(q,p_1,p_2)$ 落在有限个真子空间里。每个子空间 $c_0x_0+c_1x_1+c_2x_2=0$ 给出

$$q\,|c_0+c_1\alpha_1+c_2\alpha_2|\le(|c_1|+|c_2|)\,q^{-1/2-\delta},$$

左边的系数由线性无关性不为零，所以 $q$ 有界。结论：

> 对每个 $\delta>0$，$t$ 充分大时 $\varepsilon(t)\ge t^{-1/2-\delta}$。与 Dirichlet 上界合起来，$T(\varepsilon)=\varepsilon^{-2+o(1)}$：误差缩小十倍，等待步数乘 $10^{2+o(1)}$。

[已证明，前提是 (i) `integer_subspace`，(ii) $1,\alpha_1,\alpha_2$ 在 $\mathbb Q$ 上线性无关。(ii) 由 Galois 群是 $D_4$ 加上 $x$ 不是代数整数推出：若 $x_1^ax_2^b$ 是单位根，用固定 $x_1$、把 $x_2$ 变成 $1/x_2$ 的自同构，得 $x_1^{2a}$ 是单位根，矛盾。这段论证是本会话的，没有形式化]

**数值**（`scratch/qwalk5_revival.py`，$t\le2\times10^8$，记录点用 50 位精度复算）：

| $t$ | 264 | 6142 | 96806 | 1030902 | 20589690 | 49364018 |
| --- | --- | --- | --- | --- | --- | --- |
| $\varepsilon(t)$ | $6.1\times10^{-2}$ | $3.7\times10^{-2}$ | $8.1\times10^{-3}$ | $3.1\times10^{-3}$ | $9.3\times10^{-4}$ | $3.8\times10^{-4}$ |
| $\varepsilon\sqrt t$ | 1.00 | 2.90 | 2.52 | 3.12 | 4.21 | 2.66 |

全部 17 个记录点上 $\varepsilon\sqrt t$ 在 1.0 到 6.1 之间，拟合斜率 $-0.469$。[数值支持]

**补上的东西。** 匹配 Dirichlet 上界的下界，也就是指数本身。代价是阈值不可有效计算。没有用到 ATG 的张量泛函；用到的是系列的终点定理。

### 4.6 本科生能走通的讲解路线

1. 写出 $U$，对格点做离散 Fourier 变换，化成五个 $2\times2$ 块，解出本征相位。
2. 观察：$N=4$ 时 $\theta=\pi/4$，周期 8；$N=5$ 时 $\theta/\pi$ 看起来是无理数。
3. 模 2：认出 Rule 90，用特征 2 下的 $(a+b)^2=a^2+b^2$ 证明不复原。这是"实数里很小"与"2-adic 里很大"的第一次相遇。
4. Liouville 型下界 $\varepsilon(t)\ge2^{-t/2}$：一行。
5. Dirichlet 抽屉原理，完整证明上界 $T(\varepsilon)\le C\varepsilon^{-2}$。
6. 做数值实验，看到 $\varepsilon\sqrt t$ 有界；再做连续时间行走，看到 $\varepsilon\tau$ 收敛，认出黄金分割与 Fibonacci 数。
7. 问：下界能不能证？讲 Baker 定理给出什么（陈述，不证）。
8. 陈述周期子空间定理，用 4.5 的三行推导得到指数 2。
9. 回到 ATG：第 3、4 步的"整除性给下界、范数给上界"，正是原文 Theorem 2.1（457–518 行）在 $1\times1$ 情形的样子。

第 1–6 步完全自足。第 7、8 步是引用。

### 4.7 Lean 里能证什么

能完整证明（有限、可判定或初等）：

- $M$ 是 $10\times10$ 整数矩阵，$MM^{\mathsf T}=2$：`decide`。
- 模 2 约化到 Rule 90；$\mathbb F_2$ 上 $(P+P^{-1})^{2^m}\ne0$（Mathlib 的特征 $p$ 二项式引理）；推出对所有 $t\ge1$ 有 $U^t\ne c\cdot1$。
- Liouville 型下界。
- 多维 Dirichlet 逼近（Mathlib 只有一维的 `Real.exists_int_int_abs_mul_sub_le`，多维要用抽屉原理自己写，约百行）。
- 由"子空间定理的陈述"推出"同时逼近指数为 $1/d$"的三行论证。
- $e^{2i\theta}$ 不是单位根：极小多项式首项系数为 4，要用 Gauss 引理，中等工作量。

只能写成显式假设：

- `integer_subspace` 的陈述。挑战文件只 `import Mathlib`，定义自足，可以把陈述连同它的定义抄进我们的文件当假设；Lean 版本差两个小版本，可能要小改。
- $\theta_k/2\pi\in$ `curvePeriodField`。原则上可证（要给出 $\mathbb G_m$ 的坐标环、光滑性、Kähler 微分的秩和一条路径），工程量不小，建议先当假设。
- $1,\alpha_1,\alpha_2$ 的线性无关性。可判定，但在 Lean 里要做八次域里的计算，工作量大。若只要指数 $\ge1$，可以绕开它，只用 `irrationality_exponent`。

---

## 5. 更好的例子（两个）

两个例子都是从候选里长出来的，不是另起炉灶。我考虑过并放弃的方向列在本节末尾。

### 例一：代数幺正演化的复原指数，以五格点环和七格点环的对比为核心

**陈述。** $U$ 是元素为代数数的有限维幺正矩阵（硬币量子行走、元素为代数数的 Floquet 线路、Clifford+T 线路里反复作用同一个门，都属于这一类）。设本征值生成的乘法群模去单位根后的秩为 $d$。$d=0$ 时有精确周期；$d\ge1$ 时 $T(\varepsilon)=\varepsilon^{-d+o(1)}$。上界是 Dirichlet，下界用 `integer_subspace`。[已证明，前提是 `integer_subspace`；推导同 4.5，本会话]

**新在哪里。**

1. 指数是精确的。此前可证的下界只有 Baker 型。
2. $d$ 不是相位的个数，而是一个算术不变量，会出人意料。七格点环有三个相位，但

   $$e^{2i\theta_k}=\zeta_7^{a_k}\,u^{\pm1},\qquad u=\frac{-3+i\sqrt7}{4}=\frac{\pi_2^2}{2},\quad\pi_2=\frac{1+i\sqrt7}{2},$$

   其中 $a$ 取二次非剩余 $\{3,5,6\}$ 时配 $u$，取二次剩余 $\{1,2,4\}$ 时配 $u^{-1}$。所以 $d(7)=1$：七格点环上误差缩小十倍只需多等十倍，五格点环上要一百倍。达到 $\varepsilon\le10^{-3}$，七格点环在 $t=11606$，五格点环在 $t=20589690$。[已证明，本会话精确计算：$e^{2i\theta_k}$ 的极小多项式 $8x^6-20x^5+36x^4-41x^3+36x^2-20x+8$ 等于上述六个根对应的乘积，`scratch/n7_exact.py`。数值上 $N=7$ 的 16 个记录点 $\varepsilon\cdot t$ 在 2.8 到 45 之间，`scratch/n7_probe.py`]
3. 有一本现成的字典。$M$ 是整数矩阵且 $MM^{\mathsf T}=2$，所以它的本征值是 Weil 2-数（所有共轭的绝对值都是 $\sqrt2$ 的代数整数），与 $\mathbb F_2$ 上阿贝尔簇的 Frobenius 本征值是同一类对象。于是：精确复原对应超奇异；模 2 的 Rule 90 对应 $p$-rank 与 Newton 多边形；$d$ 对应文献里的 angle rank（Dupuy–Kedlaya–Zureick-Brown，arXiv:2112.02455，已联网核对题录）。$\pi_2$ 是 $\mathbb F_2$ 上迹为 1 的普通椭圆曲线的 Frobenius 本征值。七格点环的反常与 2 在 $\mathbb Q(\sqrt{-7})$ 中分裂有关，完整的解释还没有写出。[字典本身是定义层面的对应，已证明；"它在物理文献里是新的"是推测，我只做了一次检索，没有找到把量子行走谱与 Weil 数或 angle rank 联系起来的文献]
4. 同一条定理的第二个物理面孔：教科书里证明单比特通用性的"无理转角反复作用"论证。要保证 $K$ 次以内的幂能把圆周铺到间距 $\varepsilon$，需要知道转角不能被有理数逼近得太好；有了无理指数等于 2，步数是 $\varepsilon^{-1+o(1)}$，此前只能证到 $\varepsilon^{-C}$。[推测：三距离定理的标准推论，没有写出细节]

$d(N)$ 的数值表（PSLQ，200 位精度，系数上界 $10^5$；`scratch/angle_rank_table.py`）：

| $N$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| --- | - | - | - | - | - | - | - | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| 相位数 | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 7 | 8 | 8 | 9 | 9 | 10 |
| $d(N)$ | 1 | 0 | 2 | 1 | 1 | 0 | 4 | 2 | 5 | 2 | 6 | 1 | 7 | 2 | 8 | 4 | 9 | 4 | 8 |

[数值支持。$N=3,5,7$ 的标度指数另有直接数值核对；$N=5,7$ 的 $d$ 有精确证明；其余只有 PSLQ]

**为什么可能行。** 黑箱是整个系列里少数有 Comparator 陈述的定理之一；从黑箱到物理结论只有三行；有限部分（Rule 90、Newton 多边形、$N=7$ 的恒等式）都可判定，正好兑现"例子有 Lean 版本"；数值已经与预言一致。它也天然地讲出了 ATG 的母题：一个量在实数里小、在 2-adic 里大。

**最便宜的证伪检验及代价。**

- 已做：$N=3,5,7$ 的标度指数，预言 $-1,-1/2,-1$，实测 $-0.97,-0.47,-1.09$。总计不到一分钟。
- 下一步：$N=9$（预言指数 $-1/4$）、$N=14$（$-1$）、$N=21$（$-1/8$）。高指数需要 $t$ 到 $10^{10}$ 以上或改用格基约化找记录点，约半天。
- $d(N)$ 的一般公式和证明：几天，可以作为讲义里的一小段新工作。
- 查新：angle rank 与量子行走、Rule 90 约化、回归时间的 Diophantine 估计，约半天。

**失败风险。**

1. 上游定理出问题。`integer_subspace` 蕴含 $\pi$ 的无理指数为 2，这在我的知识里是著名的公开问题。我们没有独立重放 Comparator；openai-math 的 README 自己说部分结果可能有误。讲义必须把它写成"以 Lean 陈述为前提"。
2. 题不对文。这个例子用的是系列的终点定理，不是张量泛函。若所有者要求主例必须直接使用 $H(T;x)$，它不满足，只能和 (a) 或例二搭配。
3. 不可有效。对有限步数没有保证，实验上不可检验到定理的精度。
4. 新颖性。回归时间与同时逼近的关系是旧知识；新的只有精确指数、$d(N)$ 的算术解释和七格点环的反常。Weil 数的字典可能已有人写过。
5. Lean 桥接。`curvePeriodField` 的成员性和线性无关性都不是一两天能证完的。

### 例二：行列式态对积和式态，费米符号是否抬高布线代价

**陈述。** 3.5 已经得到：三方、$n$ 种味、均衡粒子数的费米扇区态 $\Lambda_n$（外代数乘法张量）在单位正三角形上的谱泛函值是 $1.5n$ bit，割积分是 $1.377n$ bit。把所有符号改成正号，得到"无符号版本"$\Pi_n$：它是 $n$ 份 qubit W 态投影到型类上的张量，$n=3$ 时是 3 阶积和式张量。两者的全部割秩相同。问题是 $H(\Pi_n)$ 等于多少。

**新在哪里。** 若 $H(\Pi_n)<1.5n$，就得到一个只由交换统计决定的布线代价差：同样的纠缠熵，费米版本更贵。即使 $H(\Pi_n)=1.5n$，"一族自然的物理态上，SLOCC 布线下界严格高于全部割熵"本身也是割秩方法得不到的结论。

**为什么可能行。**

- $n=3$ 时两者已知不等价：$\det_3$ 的张量秩是 5，$\mathrm{perm}_3$ 的是 4（凭记忆，出处待核）。
- 原文证明里的关键步骤，剪切 $(a,b)\mapsto(a+b,b)$ 下行列式不变（7629–7639 行），对积和式不成立。所以 $\Pi_n$ 的值没有理由自动相同。
- 上界 $H(\Pi_n)\le1.5n$ 成立：W 是 GHZ 的退化。[推测：草算]

**最便宜的证伪检验及代价。** 谱泛函没有通用算法，做不了数值检验，只能做纸面检验。

- 把 3.5 的 Legendre 步骤和 Clifford 上界逐步写出来核对：半天。若这里出错，整个例子作废。
- 把附录 B 的证明逐步搬到积和式上，看在哪一步断：一到两天。断点在公共线段引理，则有希望分出高下；若 rank one 的支撑测度论证对积和式照样成立，则 $H(\Pi_n)=1.5n$，没有统计差别。
- 查 W 态在欧氏谱点上的值是否已有结论：半天。

**失败风险。**

1. 没有差别：$H(\Pi_n)$ 也是 $1.5n$。
2. 算不出来：$H(\Pi_n)$ 夹在两个界之间定不下来，例子只剩一半。
3. Theorem B.1 没有 Lean 陈述，也不在 Comparator 范围内，是三个候选里最没有保障的一条。
4. 操作含义仍然只是 SLOCC 下界。成功概率可以指数小，物理学家未必认它是"代价"。
5. 证明对本科生太长，只能讲 rank one。

### 考虑过并放弃的方向

- **KAM 稳定性、准周期 Schrödinger 算子（almost Mathieu）。** 这些理论只需要频率的无理指数有限，Mahler 和 Baker 的经典结果已经够，新定理不带来新结论。
- **单摆周期与作用量的代数无关性**（原方案算例三）。是定理的直接套用，没有可操作的物理后果。
- **弦振幅的 MZV 系数分离**（原方案算例二）。新输入是数值 MZV 的无关性；它保证的是表示的唯一性，属于认识上的便利，不是新物理。可以保留为一节，不宜当主例。
- **"量子 Steiner 问题"**：把 GHZ 分发到若干节点的最小 ebit×距离。结论漂亮（三角形上是半周长 1.5，低于 Steiner 树的 $\sqrt3$，并且由 Strassen 的提取定理可达），但下界用第 1 节的初等论证就够了，不需要新工具。适合做 (a) 那一章的开场，不适合当"新工具"的例子。

---

## 6. 证据分档总表

| 结论 | 档位 | 依据 |
| --- | --- | --- |
| Theorem A.1、B.1 的陈述 | 已证明（原文） | 行号见 2.1、3.1；无 Lean 陈述 |
| 单网络布线代价 $\ge$ 割积分 | 已证明（本会话） | 第 1 节 |
| code 态之间的转换率界不强于逐割界 | 已证明（本会话） | 2.3 |
| 正方形上两个态都是 $2\sqrt2$；三角形 GHZ 为 1.5 | 已证明（本会话，数值积分到 6 位） | `scratch/checks_abc.py` |
| toric code 的 $-\gamma W(\Sigma)$ 项 | 推测 | 2.3 |
| $F(0)/\ln2=W(\text{总位置多面体})$ | 已证明（以 B.1 为前提） | 3.2 |
| 费米均衡扇区 $H=1.5n$、割积分 $1.377n$ | 已证明（以 B.1 为前提）；割秩在 $n\le6$ 时暴力核对 | 3.5 |
| Clifford 退化给出上界 $1.5n$ | 推测 | 3.5 |
| 五格点环的特征多项式、不可约性、Galois 群、Newton 斜率 | 已证明（本会话精确计算） | `scratch/qwalk5_algebra.py` |
| $N$ 非 2 的幂时不精确复原（Rule 90） | 已证明（本会话） | 4.4 |
| $T(\varepsilon)\le2(2\pi/\varepsilon)^2$ | 已证明（Dirichlet） | 4.4 |
| $T(\varepsilon)\ge\varepsilon^{-2+o(1)}$ | 已证明，以 `integer_subspace` 与线性无关性为前提 | 4.5 |
| $\varepsilon\sqrt t\in[1.0,6.1]$，$t\le2\times10^8$ | 数值支持 | `scratch/qwalk5_revival.py` |
| 七格点环 $e^{2i\theta_k}=\zeta_7^au^{\pm1}$，$d(7)=1$ | 已证明（本会话精确计算） | `scratch/n7_exact.py` |
| $d(N)$ 表，$N\le21$ | 数值支持 | `scratch/angle_rank_table.py` |
| Weil 数字典在物理文献里是新的 | 推测 | 一次检索无结果 |
| $H(\Pi_n)$ 与 $H(\Lambda_n)$ 不同 | 推测（开放） | 例二 |

---

## 7. 没有做和没有核实的

- 没有构建 OpenAI 的 Lean 仓库，没有重放 Comparator。"Lean 证明了"一律出自 `lean/docs/382.md` 的自述。
- 没有逐步复核附录 A、B 的长证明，也没有读它们依赖的欧氏几何篇正文（只读了引言）和 Hamiltonian cycle 篇。
- 系列的终点结论（Schanuel 猜想、$\pi$ 的无理指数为 2、$\omega=9/4$ 等）在我的知识范围内都是未解决的著名问题。我无法独立判断它们的证明，只能如实转述仓库的状态：有 Comparator 陈述的写明有，没有的写明没有。
- 文献里只有三条做了联网核对题录：Konno–Shimizu–Takei（arXiv:1504.06396）、Dupuy–Kedlaya–Zureick-Brown（arXiv:2112.02455）、Wiseman–Vaccaro（quant-ph/0210002）。Baker–Wüstholz 1993 的题录核对了，常数公式没有。其余凭记忆，写进讲义前要逐条核对。
- 例一的新颖性检索很不充分。

## 8. 对原方案的具体意见

1. 第 4 节把 (a) 列为首要主线，理由是"有明确的计算对象、有限域算法和量子态解释"。这三点都成立，但它们恰好说明这是一个旧对象。建议改写该节开头：先给第 1 节的初等下界，再把 Theorem A.1 定位为"新泛函在稳定子态上退化为旧量"。
2. 4.5 节"能否从其几何响应提取有用的拓扑信息"现在有了确定的回答：只能提取半空间割熵里已有的信息。
3. 第 5 节（弦振幅）和第 6 节（单摆）可以保留为短节，但不要占主例的篇幅。
4. 原方案没有提到 `CurvePeriodSubspace` 与 `CurvePeriodApproximation` 这两组 Lean 陈述。它们是整个系列里离物理最近、又有形式化保障的结果，建议加入"原文定位"表。
5. 原方案 4.4 节的两个四 qubit 示范，数值我都复算过，正确。

## 9. 文献

原文及其引用（题录以原文参考文献表为准）：

- OpenAI, *Arithmetic tensor geometry*, 2026-12-11 版。
- OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 2026-11-24 版（只读了引言）。
- OpenAI, *The conjectures of Leopoldt and Gross–Kuz'min*, 2026-12-11 版，第 4875–4946 行。
- `openai-math/lean/docs/382.md`；`lean/ComparatorChallenges/CurvePeriodSubspace.lean`；`lean/ComparatorChallenges/CurvePeriodApproximation.lean`。
- A. Hamma, R. Ionicioiu, P. Zanardi, Phys. Rev. A 72, 012324 (2005).
- G. D. Forney, M. D. Trott, IEEE Trans. Inform. Theory 39 (1993) 1491；50 (2004) 2935.
- D. Bryant, P. Tupper, Discrete Math. Theor. Comput. Sci. 16 (2014).
- V. Strassen, J. reine angew. Math. 375/376 (1987) 406；384 (1988) 102.
- P. Vrana, M. Christandl, J. Math. Phys. 56 (2015) 022204；Commun. Math. Phys. 352 (2017) 621.
- O. Barndorff-Nielsen, J. Kent, M. Sørensen, Internat. Statist. Rev. 50 (1982) 145.
- J. Edmonds, Math. Programming 1 (1971) 127.

已联网核对题录：

- N. Konno, Y. Shimizu, M. Takei, *Periodicity for the Hadamard walk on cycles*, Interdiscip. Inform. Sci. 23 (2017) 1–8, [arXiv:1504.06396](https://arxiv.org/abs/1504.06396).
- T. Dupuy, K. Kedlaya, D. Zureick-Brown, *Angle ranks of abelian varieties*, [arXiv:2112.02455](https://arxiv.org/abs/2112.02455).
- H. M. Wiseman, J. A. Vaccaro, *Entanglement of indistinguishable particles shared between two parties*, Phys. Rev. Lett. 91, 097902 (2003), [arXiv:quant-ph/0210002](https://arxiv.org/abs/quant-ph/0210002).
- A. Baker, G. Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. 442 (1993) 19–62.

凭记忆，待核对：

- P. R. Dukes, *Quantum state revivals in quantum walks on cycles*, Results in Physics 4 (2014) 189.
- W. M. Schmidt, *Diophantine Approximation*, Lecture Notes in Math. 785, 第 VI 章（子空间定理及其对同时逼近的推论）。
- D. Fattal, T. Cubitt, Y. Yamamoto, S. Bravyi, I. Chuang, *Entanglement in the stabilizer formalism*, quant-ph/0406168.
- S. Bravyi, D. Fattal, D. Gottesman, J. Math. Phys. 47 (2006) 062106.
- A. Kitaev, J. Preskill, Phys. Rev. Lett. 96, 110404 (2006)；M. Levin, X.-G. Wen, Phys. Rev. Lett. 96, 110405 (2006).
- Y. Zhang, T. Grover, A. Turner, M. Oshikawa, A. Vishwanath, Phys. Rev. B 85, 235151 (2012).
- M. Christandl, P. Vrana, J. Zuiddam, *Universal points in the asymptotic spectrum of tensors*, arXiv:1709.07851.
- I. Peschel, J. Phys. A 36 (2003) L205.
- O. Martin, A. Odlyzko, S. Wolfram, *Algebraic properties of cellular automata*, Commun. Math. Phys. 93 (1984) 219（Rule 90 的幂零性）。
- L. Banchi, G. Coutinho, C. Godsil, S. Severini, J. Math. Phys. 58, 032202 (2017)（连续时间态传输与 Kronecker 定理；题录已核对，内容凭记忆）。
- $\det_3$ 与 $\mathrm{perm}_3$ 的张量秩：N. Ilten, Z. Teitler, *Product ranks of the 3×3 determinant and permanent*, Canad. Math. Bull. 59 (2016)。

## 10. 草稿脚本

都在 `docs/claude-deep/scratch/`，Python 3.13，依赖 numpy、sympy、mpmath。每个脚本旁边有同名的 `.out` 输出。

| 脚本 | 内容 | 用时 |
| --- | --- | --- |
| `qwalk5_algebra.py` | 五格点环的特征多项式、不可约性、Galois 群、Newton 多边形、$M^t$ 的 2-adic 赋值 | 数秒 |
| `qwalk5_revival.py` | 五格点环记录复原步数到 $t=2\times10^8$；连续时间对照 | 4 秒 |
| `checks_abc.py` | $N=3,5,7$ 的标度；附录 A 的平面算例；附录 B 的最大项界与小 $n$ 割秩 | 15 秒 |
| `n7_probe.py`、`n7_probe2.py` | 七格点环相位之间的整数关系（PSLQ）与高精度记录点 | 约 1 分钟 |
| `n7_exact.py` | 七格点环本征值结构的精确恒等式 | 数秒 |
| `angle_rank_table.py` | $d(N)$ 表（$N\le21$）与 $N\le13$ 的 Newton 斜率 | 数分钟 |

`checks_abc.py` 第 (1) 部分对 $N=7$ 打印的"预期 $-0.333$"是写脚本时的错误预期（当时以为三个相位独立），实测 $-1.09$ 才对，原因见例一。脚本没有改，留作记录。
