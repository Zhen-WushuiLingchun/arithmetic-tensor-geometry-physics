**结论：六个分支里，联系属于实质的有四个：弦振幅和 KZ 方程（多重 zeta 值的 Hoffman 基定理直接适用，作用是把"假设周期映射单射"去掉）、Feynman 积分（同一条定理加周期轨道定理）、拓扑序（abelian code 的割公式对环面码成立，拓扑纠缠熵以"减去一个平均宽度"的形式进入布线代价，本会话已核对）。全息只有类比加一个可算的 CSS 码例子，算子代数基本无关。系列的三个部分在逻辑上是一条链（几何 → 算术 → 周期），但物理例子几乎都只用到其中一段的终点定理，所以全书能诚实地串起来的线索是一条初等原理加一张依赖图，不是一条学生能逐步验证的证明链。**

# ATG 系列与各物理分支的独立对照

Claude 深度会话（台账 L-005），2026-12-14，对应台账 L-009。本文写成之前没有读 Codex 的章节地图修订稿、`docs/codex-qa-log.md` 和 `docs/claude-collab-draft-*.md`。只在 `docs/claude-deep/` 下写了文件，没有提交 git，没有联系 Codex。

相关文件：[example-assessment-2026-12-14.md](example-assessment-2026-12-14.md)（任务一），[recurrence-exponent-2026-12-14.md](recurrence-exponent-2026-12-14.md)（量子行走的回归指数）。

**证据分档。**

- **[已证明]**：完整的初等论证，或精确核对，或 Lean 已通过。
- **[上游·有 Comparator 陈述]**：以系列里有 Comparator 配置的 Lean 陈述为前提。本机没有重放 Comparator。
- **[上游·只有预印本]**：以预印本里的定理为前提，没有对应的 Comparator 陈述。
- **[数值支持]**、**[推测]**：字面意思。
- 外部文献一律凭记忆引用，题录没有逐条上网核对；把握不大的标"待核"。

**对上游的总体保留。** 这个系列声称证明了 Schanuel 猜想、奇 zeta 值的代数无关性、Mumford–Tate 猜想等多个著名公开问题。在我的知识范围内（截至 2026 年年中）它们都没有解决。本文不判断这些证明对不对，只回答"如果它们成立，对各物理分支意味着什么"。

---

## 0. 总表

| 分支 | 用到系列的哪一部分 | 联系 | 建议的难度层 | Lean |
| --- | --- | --- | --- | --- |
| 散射振幅与弦论 | 周期：Hoffman 基、奇 zeta 代数无关 | 实质（去假设型） | 四点展开在本科核心，多点在进阶 | 假设陈述已在 4.36.0 下通过，系数分离引理已证 |
| Feynman 积分 | 周期：同上，加周期轨道定理 | 实质，但隔着"哪个积分是哪个周期"这一步 | 单摆与 ζ(3) 在本科核心，六圈在进阶，椭圆情形在前沿 | 维数计数可判定；椭圆周期只能作假设 |
| 全息 | 几何：割积分、code 割公式；周期：单值 MZV | 类比为主，有一个可算例子 | 进阶到前沿 | 有限码的割秩可判定 |
| 代数拓扑与拓扑序 | 几何：abelian code 的 Gaussian 割公式 | 实质 | 割秩公式在本科核心，割积分在进阶 | 3×3 格点的割秩已在 Lean 里证出 |
| 算子代数 | 几何：谱点的对偶；算术：两误差秩界 | 类比到无关 | 前沿选读，不成章 | 只有玩具陈述 |
| KZ 与 VOA | 周期：Hoffman 基；Mumford–Tate 篇的周期等式 | KZ 实质；VOA 间接 | KZ 结合子在进阶，CFT 结构常数在前沿 | 假设陈述层面 |

难度层的含义：本科核心只需要线性代数、微积分、复变初步和量子力学入门；进阶另需稳定子形式、迭代积分或代数拓扑初步中的一样；前沿依赖研究文献或本身是开放问题。

---

## 1. 系列的三个部分和原文定位

后面各节用这里的编号引用。行号指各预印本的 `build/main.tex`，欧氏几何篇指明文件名。

**几何。**

- **G1 谱价格。** 欧氏几何篇 `intro.tex` 第 39–58 行，Theorem "Euclidean prices"（`thm:main`）：任意域上，张量的指标放在实 Hilbert 空间的点上，存在相容的代价 $H(T;x)$，两点之间一个 bit 的连线代价等于距离，$S$ 上共享的 $q$ 值指标代价是 $W(S)\log_2q$，$W$ 是平均宽度（线段给出长度，平面凸多边形给出半周长）。谱点的定义在 ATG 第 591–617 行。
- **G2 割积分。** ATG 第 520–559 行和欧氏几何篇 `intro.tex` 第 99–130 行：对超平面割的秩取对数再积分，恢复连线长度和平均宽度；它对直和不满足需要的求和规则（ATG 第 561–581 行）。
- **G3 CAT(0)。** ATG 第 714–721 行（`spatial:thm:cat0-midpoint`）：能承载相容谱价格的完备测地度量空间都是 CAT(0) 的。
- **G4 code 割公式。** ATG 第 7023–7039 行（`thm:code-cut`）：对有限 abelian 群乘积的子群 $C$，张量 $T_C=\sum_{c\in C}\bigotimes_je_{c_j}$ 在每个整欧氏谱系统里的值等于 $\tfrac{\sqrt{2\pi}}2\,\mathbb E_g\int\log_2r_T(\{j:g\cdot x_j>t\})\,dt$，割秩 $r_{T_C}(S)=|\pi_SC|\,|\pi_{J\setminus S}C|/|C|$。
- **G5 带分数的外幂。** ATG 第 7462–7477 行（`thm:scored-exterior`）。字典是自由费米子，见任务一文件第 3 节。

**算术。**

- **A1 两误差秩界。** ATG 第 457–518 行：一个矩阵同时带有范数小的误差和被 $2^q$ 整除的误差时，秩的下界。
- **A2 两误差定理。** ATG 第 234–268 行（`thm:geometric-cost`）和第 279–301 行（`cor:no-saving`）。
- **A3 跨位转移。** ATG 第 336–345 行讲思想（"被 $2^q$ 整除的非零整数绝对值至少是 $2^q$"，用域迹造这样的整数）；定理在第 5931 行（`thm:archimedean-transfer`）、第 6207 行（`thm:A3`）、第 6425 行（`cor:line-transfer`）。
- **A4 adelic 比较。** Adelic 篇第 386–414 行（`thm:Aprices`）：全局泛函 $H$ 与每个位上的局部泛函分布 $P_v$，满足 $P_v(T)\le H(T)+\lambda\log F_v(T)$ 和 $\sum_vn_v(\mathbb EP_v(T)-H(T))\ge0$。

**周期与超越。**

- **P1 周期轨道定理。** Monodromy 篇第 190–213 行（引言）和第 3210 行（`thm:period-orbit`）：周期矩阵满足的每个 $\overline{\mathbb Q}$ 系数多项式关系，在连通 2-adic 单值群 $G$ 的整条轨道上都成立，所以超越次数至少是 $\dim G$。无复乘的椭圆曲线的两个周期和两个拟周期代数无关（第 205–213 行）。
- **P2 多重 zeta 值。** 奇 zeta 篇第 116–119 行（`thm:headline`）：$\pi,\zeta(3),\zeta(5),\ldots$ 在 $\overline{\mathbb Q}$ 上代数无关。第 151–157 行（`thm:hoffman`）：指标只含 2 和 3 的多重 zeta 值构成基，权 $w$ 的维数 $d_w$ 是 $1/(1-t^2-t^3)$ 的系数。第 1164–1171 行（`cor:eval`）：周期映射 $E\otimes\mathcal H\to E[\mathrm{MZV}]$ 是同构，$\mathcal H$ 是 Brown 的动机多重 zeta 值代数。
- **P3 Schanuel。** Schanuel 篇第 155–161 行（`sc`）；代数数的对数的代数无关性在第 281–290 行（`four`）。
- **P4 Mumford–Tate 与阿贝尔簇的周期。** MT 篇第 109–116 行（`thm:mt`）；第 1292–1302 行：$\operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(P_A)=\dim\mathrm{MT}(A)$。
- **P5 曲线周期的逼近。** 只见于 Lean：`lean/docs/382.md` 第 22 行，`ComparatorChallenges/CurvePeriodApproximation.lean` 第 37–39 行（无理指数为 2），`CurvePeriodSubspace.lean` 第 84–94 行（子空间定理）。
- **P6 p-adic 部分。** Leopoldt 篇摘要（第 141–155 行）、p-adic Schanuel 篇摘要（第 184–197 行）。

**哪些有 Comparator 陈述。** 按 `lean/docs/382.md` 第 24 行，Comparator 陈述覆盖 P2、P3、P5 和 P6 的一部分，**不**覆盖一般的张量界（G1–G5、A1–A3）、adelic 比较（A4）、周期关系的单值定理（P1）和 Mumford–Tate（P4）。

**依赖关系**（从各篇引用的系列内预印本核对）：欧氏几何篇 → ATG → Adelic 篇 ⇄ Monodromy 篇 → 奇 zeta 篇、Schanuel 篇、MT 篇。Monodromy 篇第 326–333 行原话的意思是：Hodge 滤过的比较用到张量算术几何，具体是 adelic 比较定理给出的"各位上期望间隙的加权和不超过 $\lambda$ 乘高度"。

**系列自己说了多少物理。** 几乎没有。九篇里与物理直接有关的正文只有 ATG 第 7386–7395 行的一段"Relation to entanglement entropy"，说 code 张量在复数域上有相等的 Schmidt 系数，并引 Hamma–Ionicioiu–Zanardi 和一篇关于稳定子态与全息熵锥的硕士论文。下面各分支的联系都是本会话依据物理文献提出的。

---

## 2. 散射振幅与弦论

**(1) 用到哪一部分。** P2，三条都用：`thm:headline`、`thm:hoffman`、`cor:eval`。

**(2) 联系的性质。** 实质。树级弦振幅的低能展开系数就是多重 zeta 值，定理直接谈这些数。它起的作用是去掉假设，不给出新的振幅数值。

**(3) 最有希望的例子：四点振幅的低能展开。** 取 $\alpha'$ 的适当单位。

开弦（Veneziano 型）：
$$\frac{\Gamma(1-s)\Gamma(1-t)}{\Gamma(1-s-t)}=\exp\Bigl(\sum_{n\ge2}\frac{\zeta(n)}n\bigl(s^n+t^n-(s+t)^n\bigr)\Bigr)=1-\zeta(2)st-\zeta(3)st(s+t)+\cdots$$

闭弦（Virasoro–Shapiro 型），$s+t+u=0$：
$$\frac{\Gamma(1-s)\Gamma(1-t)\Gamma(1-u)}{\Gamma(1+s)\Gamma(1+t)\Gamma(1+u)}=\exp\Bigl(2\sum_{k\ge1}\frac{\zeta(2k+1)}{2k+1}\bigl(s^{2k+1}+t^{2k+1}+u^{2k+1}\bigr)\Bigr).$$

两式都来自 $\log\Gamma(1-x)=\gamma x+\sum_{n\ge2}\zeta(n)x^n/n$。[已证明，经典；两式都用 mpmath 核对到 20 位，`scratch/branch_checks.py` (B)]

把开弦指数里的 $\zeta(2k)$ 换成 0、$\zeta(2k+1)$ 换成 $2\zeta(2k+1)$，就得到闭弦的指数。这是"闭弦等于开弦的单值投影"在四点的样子。[已证明，对比两式即得]

- **旧方法已经知道的。** 展开式本身；多点情形的结构（Schlotterer–Stieberger 的 f 字母表分解，Broedel–Schlotterer–Stieberger–Terasoma 用 Drinfeld 结合子给出全阶展开，Stieberger、Brown、Schlotterer–Schnetz、Brown–Dupont、Vanhove–Zerbini 的单值投影）。这些结构都是在动机多重 zeta 值上定义的，要落到真实的数上，需要假设周期映射是单射。经典超越数论只知道 $\pi$ 超越和 $\zeta(3)$ 无理，连 $\zeta(3)/\pi^3$ 是否无理都不知道。
- **新工具补上的。** 周期映射是单射（`cor:eval`）。于是"某个展开系数里 $\zeta(3)\zeta(5)$ 前面的有理数"是良定的。一个具体的说法：十维 IIB 型弦的 $D^6R^4$ 项，树级贡献正比于 $\zeta(3)^2$，一圈、两圈、三圈的贡献分别正比于 $\zeta(2)\zeta(3)$、$\zeta(4)$、$\zeta(6)$（Green–Vanhove，系数凭记忆，待核）。这四个数是 $\zeta(3)^2$、$\pi^2\zeta(3)$、$\pi^4$、$\pi^6$ 的有理倍数，是 $\pi$ 与 $\zeta(3)$ 的四个不同单项式。它们在 $\mathbb Q$ 上线性无关，由 $\pi$ 与 $\zeta(3)$ 代数无关推出；经典结果连 $\zeta(3)^2/\pi^6$ 是否有理都不知道。所以"各圈的贡献可以从一个实数里唯一读出"此前是假设。[上游·有 Comparator 陈述]
- 多点振幅从 $\alpha'^8$ 阶起出现深度 2 的 $\zeta(3,5)$，那时需要整条 Hoffman 基定理。

**(4) 难度层。** 四点展开和 Gamma 函数：本科核心。多点、f 字母表、单值投影：进阶。圈级（椭圆多重 zeta 值、模图函数）：前沿，而且不在系列的定理范围内。

**(5) Lean。** `scratch/BranchCheck.lean` 在 Lean 4.36.0 + Mathlib v4.36.0 下通过（35 秒，公理只有标准三条）：

- 上游 `HoffmanBasis.lean` 的定义和三条陈述可以原样写成 `Prop`；
- `coeff_separation`：由"$\pi$ 与奇 zeta 值代数无关"推出，两个代数系数多项式在 $(\pi,\zeta(3),\zeta(5),\ldots)$ 处取值相同则相等；
- `zeta3_ne_alg_mul_pi_cubed`：$\zeta(3)$ 不是 $\pi^3$ 的代数倍数。

两个展开式本身需要 $\log\Gamma$ 的 Taylor 展开。Mathlib 有 `Gamma/Digamma.lean` 和反射公式、倍元公式，展开式有没有现成的没有细查。

**(6) 必须避免的说法。**

- "Hoffman 基定理说明多重 zeta 值的全部关系都由双重洗牌关系（或结合子关系）生成。"不成立。定理说的是数值代数与动机代数同构。双重洗牌关系是否生成全部动机关系是另一个公开问题。
- "新工具算出了新的振幅系数。"没有。
- "定理适用于圈级弦振幅。"系列没有处理椭圆多重 zeta 值和模图函数。
- "张量泛函（几何部分）适用于色因子或运动学张量。"没有任何依据。
- "adelic 比较定理就是 Freund–Witten 的 adelic 弦振幅。"两者只共用"乘积公式"这个祖先。前者是张量泛函的不等式，后者是局部 Gamma 因子的恒等式。

---

## 3. Feynman 积分

**(1) 用到哪一部分。** P2（无质量情形的周期），P1（椭圆情形），P4（来自高亏格曲线的周期），P5（周期的逼近性质）。

**(2) 联系的性质。** 实质，但中间有一步不来自本系列：把一个具体的 Feynman 积分认定为某个簇的周期。这一步靠物理和数学文献。

**(3) 例子。**

*(a) 进阶：$\phi^4$ 理论的本原图周期到六圈。* 三圈 $6\zeta(3)$，四圈 $20\zeta(5)$，五圈 $\tfrac{441}8\zeta(7)$，六圈第一次出现不能写成单 zeta 值乘积的数，含 $\zeta(3,5)$（Broadhurst–Kreimer 1995，Schnetz 的周期表；数值凭记忆）。

- 旧方法知道：这些数值；$\zeta^{\mathfrak m}(3,5)$ 在动机层面不可约（Brown）。
- 新工具补上：权 8 的多重 zeta 值空间恰好 4 维，而 $\pi^2$ 与奇 zeta 值在权 8 只有 3 个单项式 $\zeta(2)^4$、$\zeta(2)\zeta(3)^2$、$\zeta(3)\zeta(5)$。数值代数按权分次（奇 zeta 篇第 159 行），所以含 $\zeta(3,5)$ 的那个权 8 的六圈周期确实不是 $\pi$ 和奇 zeta 值的有理系数多项式。[计数：已证明，`branch_checks.py` (D)。结论：上游·有 Comparator 陈述，另加 Brown 的动机层结果"$\zeta^{\mathfrak m}(3,5)$ 不在三个单项式的张成里"，后者没有重算]

*(b) 本科核心：单摆。* 摆幅 $\theta_0$ 的周期是 $4\sqrt{\ell/g}\,K(k)$，$k=\sin(\theta_0/2)$。$K$、$E$ 和余模的 $K'$、$E'$ 是椭圆曲线 $y^2=(1-x^2)(1-k^2x^2)$ 的周期和拟周期，满足 Legendre 关系 $EK'+E'K-KK'=\pi/2$。

- 旧方法知道：$k$ 为代数数时 $K(k)$ 和 $K(k)/\pi$ 超越（Schneider）；四个数里至少两个代数无关（Chudnovsky，Monodromy 篇第 163–165 行也引了）。
- 新工具补上：曲线没有复乘时四个数代数无关。[上游·只有预印本，P1]
- 局限：这是关于数的性质的陈述，没有可测量的物理后果。任务一里因此没有选它当主例；作为"周期"一词的入门例子合适。

*(c) 前沿：等质量日出图。* 极大割是一族椭圆曲线的周期，完整积分是椭圆二重对数的值（Bloch–Vanhove）。P1 允许相对于光滑除子的上同调，原则上给出超越次数的下界 $\dim G$。算出这个 $G$ 是研究问题，本会话没有做。[推测]

**(4) 难度层。** 单摆、$\zeta(3)=\int_{[0,1]^3}\frac{dx\,dy\,dz}{1-xyz}$：本科核心。六圈与维数计数：进阶。椭圆情形、八圈的 K3 周期、余作用原理：前沿。

**(5) Lean。** Hoffman 字的计数和递推 $d_w=d_{w-2}+d_{w-3}$ 是有限可判定的。$\zeta(3)$ 的积分表示：`formalization.yaml` 第 1091 行引用了一个外部仓库 `ahhwuhu/zeta_3_irrational`，我没有看过它的内容。椭圆积分和椭圆曲线的周期在 Mathlib 里没有找到（搜了 `EllipticIntegral`、`ellipticK`，无结果），P1 只能作假设，而且它没有 Comparator 陈述。

**(6) 必须避免的说法。**

- "Feynman 积分都是多重 zeta 值。"不成立：带质量的两圈就出现椭圆周期，无质量 $\phi^4$ 在八圈出现 K3 曲面的周期（Brown–Schnetz）。
- "系列证明了余作用原理或宇宙 Galois 群的猜想。"没有。
- "P1 给出周期的超越次数。"它给的是下界。等号需要 Mumford–Tate 型的结论，系列只对阿贝尔簇和 1-motive 给出（P4）。
- "椭圆曲线的四个周期总是代数无关。"有复乘时超越次数是 2。日出图在特殊运动学点上可能正好落在复乘曲线上。
- "Feynman 图是张量网络，所以谱泛函给出 Feynman 积分的界。"没有依据。

**顺带：P5 的位置。** 曲线周期的无理指数为 2、子空间定理，是关于"这些数能被有理数逼近到多好"的陈述。目前只在量子行走的回归指数里找到了物理读法（见回归指数文件）。把它用于 KAM 型小分母条件的想法在任务一里评估过，因为门槛不可有效而放弃。

---

## 4. 全息

**(1) 用到哪一部分。** G2、G4（割积分与 code 割公式），G3（CAT(0)）；周期一侧有 P2（AdS 里的单值多重 zeta 值）。

**(2) 联系的性质。** 类比为主。系列里没有关于全息的定理。工具的输入是"点的位置和距离已经给定"，全息要回答的是"几何怎样从纠缠里出来"，方向相反。

**(3) 例子。**

*(a) 可算的例子：CSS 全息码态的欧氏布线代价。* [推测，没有算]

事实：用 code 张量（奇偶校验张量、复制张量）搭成的张量网络，收缩后仍是 code 张量，因为收缩就是对共享指标加等式约束再求和。所以 G4 适用于所有 $\mathbb Z_2$ 线性的张量网络态，包括环面码和用 CSS 码搭的全息码（Harris–McMahon–Brennen–Stace 2018，待核）。HaPPY 码的完美张量来自五量子比特码，它不是 CSS 码；对应的态能不能局部等价于某个 code 张量，我没有核对，所以不把 HaPPY 码算在 G4 的范围里。

- 旧方法知道：这类网络态的纠缠熵由最小割给出，是 Ryu–Takayanagi 公式的离散版本。
- 新工具给出的量：把边界量子比特放在单位圆上，G4 的值是"直线割的纠缠熵对所有直线取平均"，它是任何产生这个态的欧氏布线网络的代价下界。
- 可以检验的问题：把双曲网络画在 Poincaré 圆盘里，按欧氏长度计它自己的布线代价，与这个下界差多少。量级估计：纠缠熵按 $\log$ 增长时，两者都是 $O(\log n)$。
- 最便宜的检验：两层 Steane 码网络，$\mathbb F_2$ 上的线性代数，半天。失败的方式：两者只在量级上一致，常数差很多，那就只是一个算例，说明不了什么。

*(b) 类比：运动学空间。* Czech–Lamprou–McCandlish–Sully 用积分几何的 Crofton 公式把体内曲线的长度写成"与它相交的测地线"上的积分，密度是纠缠熵的二阶导数。G2 做的是同一件事的欧氏版本：连线长度等于割秩对数在超平面上的积分。两边都是"长度等于割的积分，被积函数是纠缠"。这是一个贴切的讲法，但没有定理把两者连起来。

*(c) 周期一侧：AdS 上的 Virasoro–Shapiro 振幅。* Alday–Hansen 等人用单值多重 zeta 值作拟设求曲率修正（待核）。拟设空间的维数计数依赖多重 zeta 值的维数公式，P2 使它无条件。这属于第 2 节的延伸。

**(4) 难度层。** (a) 进阶；(b)(c) 前沿。

**(5) Lean。** 有限 CSS 码的割秩是 $\mathbb F_2$ 上的有限计算，可判定，做法与第 5 节的环面码相同。

**(6) 必须避免的说法。**

- "平均宽度就是 RT 面的面积。"不成立。平均宽度是 GHZ 型共享指标的代价；全息态满足互信息的一夫一妻性（Hayden–Headrick–Maloney），GHZ 型纠缠在领头阶被认为不存在。
- "G3 说明涌现的体几何是非正曲率的，所以是双曲的。"G3 谈的是能承载谱价格的度量空间，与对偶于 CFT 态的体几何无关。原文只构造了欧氏平坦和 Hilbert 空间；双曲空间能不能承载谱价格，原文没有说。
- "adelic 比较定理对应 p-adic AdS/CFT。"只是用词相近。
- "欧氏几何篇里的 catalysts 一节是纠缠催化的定理。"那是路由构造里借用连线的装置（`catalysts.tex` 第 1–13 行）。

---

## 5. 代数拓扑与拓扑序

**(1) 用到哪一部分。** G4，以及它的输入：割秩公式 $r=|\pi_SC|\,|\pi_{J\setminus S}C|/|C|$。

**(2) 联系的性质。** 实质。环面码的圈气基态就是一个 abelian code 张量，G4 逐字适用。

**(3) 例子：环面码的割秩、拓扑纠缠熵和平均宽度。**

设 $G$ 是连通图，量子比特在边上，$C=Z_1(G;\mathbb F_2)$ 是圈空间，$T_C=\sum_{c\in C}|c\rangle$ 是所有闭合圈构型的等权叠加。

*命题 1（割秩）。* 把边集分成非空的两部分 $A\sqcup B$。记 $V_A$、$V_B$ 为两部分的边碰到的顶点集，$c_A$、$c_B$ 为两个子图的连通分支数。则
$$\log_2r(A)=|V_A\cap V_B|+1-c_A-c_B .$$

证明。$\ker(\pi_A|_C)$ 是支在 $B$ 里的圈 $C_B$，所以 $\dim\pi_AC=\dim C-\dim C_B$，$\log_2r=\dim C-\dim C_A-\dim C_B$。代入 $\dim Z_1=|E|-|V|+c$ 三次即得。∎

两侧都连通时 $\log_2r=|\partial|-1$：界面顶点数减一。减去的 1 就是拓扑纠缠熵 $\gamma=\log2$（Hamma–Ionicioiu–Zanardi，Kitaev–Preskill，Levin–Wen）。用代数拓扑的话说，$\log_2r$ 是覆盖 $G=A\cup B$ 的 Mayer–Vietoris 序列里连接同态 $H_1(G)\to H_0(A\cap B)$ 的秩。[已证明。在 $3\times3$ 到 $6\times6$ 的方格图上对 1200 个随机割暴力核对，全部相符，`branch_checks.py` (A)]

*命题 2（布线代价）。* 把每条边放在它的中点。如果每个半空间割的两侧都连通，则 G4 给出
$$H(T_C;x)=\sum_vW(\mathrm{star}(v))-W(S),$$
$\mathrm{star}(v)$ 是与 $v$ 相连的边的中点集，$S$ 是全部中点。

证明。顶点 $v$ 在界面上，当且仅当阈值 $t$ 把 $\mathrm{star}(v)$ 的投影分开；这样的 $t$ 的测度是投影的宽度。对 $g$ 取平均并乘 $\sqrt{2\pi}/2$ 得 $W(\mathrm{star}(v))$。常数项 $-1$ 在割把 $S$ 分开时出现，积出来是 $-W(S)$。∎ [恒等式本身已证明；等于谱泛函的值这一步是上游·只有预印本（G4）。数值核对：$L=3,\ldots,6$ 的方格上两边之差为零，所有半平面割两侧都连通]

读法：每个顶点的奇偶约束是一个 GHZ 型张量（差一个局部 Hadamard 变换），代价是它的星的平均宽度；所有顶点约束的乘积是恒等式，这一条冗余省下整个样品的平均宽度。**拓扑纠缠熵以"减去一个 $W(S)$"的形式进入布线代价。** 单个方格时 $C$ 是四个中点上的 GHZ 态，公式给出 $4\cdot\tfrac{\sqrt2}2-\sqrt2=\sqrt2$，正是这四点的平均宽度。[已证明]

- **旧方法知道的。** 每个割的纠缠熵是 $|\partial|-1$。
- **新工具补上的。** 把所有直线割合成一个数，并断言它是布线代价的下界。直接搭网络（每个顶点放一个奇偶张量，去掉一个冗余的）给出的上界是 $\sum_vW(\mathrm{star}(v))-\max_vW(\mathrm{star}(v))$。两者之差约为 $W(S)$。
- **开放问题。** 这份 $W(S)$ 的折扣能不能被真实的网络兑现？单个方格时能（GHZ 态）。大格点上我不知道。[推测。最便宜的检验：$2\times2$ 个方格，找一个比显式网络更省的布线，手算或小规模搜索，一两天]

**(4) 难度层。** 命题 1：本科核心，只用秩–零化度定理和图的圈空间维数。命题 2 和 G4：进阶。非阿贝尔拓扑序、$C=B_1$（只取可缩圈）时割秩对曲面拓扑的依赖：前沿。

**(5) Lean。** `scratch/BranchCheck.lean` 里的 `ToricCheck.cut_rank` 已通过：$3\times3$ 顶点的方格图，圈空间有 $2^4$ 个元素，一条竖直割（界面 3 个顶点）的割秩是 $2^2$，用 `decide +kernel`。命题 1 的一般形式需要图的圈空间维数公式，Mathlib 里没有找到（搜了 `cycleSpace`、`cyclomatic`，无结果），要自己写，中等工作量。命题 2 涉及实数积分，对有限点集可以化成有限和，可证但繁。

**(6) 必须避免的说法。**

- "G4 适用于所有拓扑序。"只适用于 abelian 群上的 code 张量。非阿贝尔拓扑序的量子维数不是整数，Schmidt 谱不平坦，不在范围内。带相位的扭曲量子双模型也不在范围内。
- "圈空间码知道曲面的拓扑。"$Z_1(G)$ 的维数只依赖图。曲面的亏格通过另一个码 $B_1$（面的边界生成的子群）进入。
- "带分数的外幂（G5）与自由费米子拓扑相的 K 理论分类有关。"没有依据。

---

## 6. 算子代数

**(1) 用到哪一部分。** G1 的背景（Strassen 的渐近谱），A1。

**(2) 联系的性质。** 类比到无关。系列处理的全是有限维张量。

**(3) 两处可以诚实对照的地方。**

*(a) 谱点是什么。* 张量在直和、张量积和限制预序下构成一个预序半环，谱点是到 $\mathbb R_{\ge0}$ 的单调半环同态。Strassen 的定理说渐近预序由全体谱点决定，证明用的是实代数里的表示定理（Kadison–Dubois 型，凭记忆）。这与交换 C⋆-代数的 Gelfand 对偶是同一类结论：一个交换的代数对象由它的"特征"构成的紧空间决定。对学过算子代数的读者，这是理解"谱点"一词最快的路。

*(b) 无限维的不连续性。* 秩不是连续的。van Dam–Hayden 的 embezzling 态说明，只允许范数误差时，借助一个大的催化态可以近似造出任何二体纯态，"代价"失去意义。算子代数对此的回答是因子的型和连续的维数函数。系列的回答是算术的：A1 把范数误差和一个被 $2^q$ 整除的误差放在一起，用整性恢复秩的下界。两种回答可以并排讲。

**(4) 难度层。** 前沿选读。建议写成一节"边界与对照"，不单独成章。

**(5) Lean。** 只有玩具陈述，例如 $\mathrm{diag}(1,\varepsilon)$ 的秩在 $\varepsilon\to0$ 时下跳。

**(6) 必须避免的说法。**

- "系列在算子代数方面有结果。"同一个仓库里有一篇关于 Kaplansky 拟迹猜想的预印本（`formalization.yaml` 第 57 行），它不属于 ATG 系列，不能算作这个工具的应用。
- "欧氏几何篇里的 Hilbert 空间一节是无限维张量的理论。"无限维的是放置点的空间，张量仍是有限维的。
- "谱泛函是 von Neumann 熵或某种迹。"它是限制单调、对张量积可加的泛函，对二体纯态退化为秩的对数。

---

## 7. KZ 方程与顶点算子代数

**(1) 用到哪一部分。** P2（Drinfeld 结合子的系数是多重 zeta 值）；奇 zeta 篇第 313–445 行和第 446–876 行（把多重 zeta 值写成穿孔直线上带切向基点的迭代积分，Beilinson 的路径构造在第 640 行）；P4（共形场论结构常数里的 Gamma 值）。

**(2) 联系的性质。** KZ：实质。VOA：间接，只通过亏格零的共形块。

**(3) 例子。**

*(a) 进阶：KZ 方程的连接矩阵。* 三点约化后的 KZ 方程是 $F'(z)=\bigl(\tfrac Az+\tfrac B{z-1}\bigr)F(z)$。从 0 到 1 的正规化连接矩阵是 Drinfeld 结合子 $\Phi(A,B)$，它按 $A$、$B$ 的非交换单项式展开的系数是多重 zeta 值（Le–Murakami）。$\mathfrak{sl}_2$ 的四点共形块满足超几何方程，连接系数是 Gamma 函数之比，展开后与第 2 节的 Veneziano 公式是同一个计算。所以第 2 节和这一节可以共用一个算例。

- 旧方法知道：结合子的系数、它满足的五边形和六边形方程。
- 新工具补上：`cor:eval` 说结合子的系数在 $\overline{\mathbb Q}$ 上生成的代数与动机多重 zeta 值代数同构。换句话说，KZ 结合子的系数之间没有动机层面之外的关系。[上游·有 Comparator 陈述]

*(b) 前沿：Lee–Yang 极小模型的结构常数。* [推测，推导草图]

$M(2,5)$ 模型唯一的非平凡 OPE 系数是
$$C^2=-\frac{\Gamma(6/5)^2\,\Gamma(1/5)\,\Gamma(2/5)}{\Gamma(3/5)\,\Gamma(4/5)^3},\qquad|C|=1.91131\ldots$$
（Cardy 1985，凭记忆；数值已核对）。用反射公式改写：$|C|^2=\Gamma(1/5)^6\Gamma(2/5)^2\sin^3(\pi/5)\sin(2\pi/5)/(25\pi^4)$。[已核对，`branch_checks.py` (C)]

曲线 $y^2=1-x^5$ 的周期是 Beta 函数值 $B(\tfrac j5,\tfrac12)$。用倍元公式和反射公式，$B(\tfrac15,\tfrac12)=2^{-3/5}\,\Gamma(1/5)^2/\Gamma(2/5)$，$B(\tfrac25,\tfrac12)$ 是 $\Gamma(1/5)\Gamma(2/5)^2/\pi$ 的代数倍数（手算；倍元公式的一个实例已数值核对）。所以它的 Jacobi 簇的周期域包含在 $\overline{\mathbb Q}(\pi,\Gamma(1/5),\Gamma(2/5))$ 里。这个 Jacobi 簇是 2 维的，有 $\mathbb Q(\zeta_5)$ 的复乘，复乘型 $\{1,2\}$ 本原，Mumford–Tate 群是 3 维环面（凭记忆）。P4 给出周期域的超越次数等于 3。一个由三个数生成的域含有超越次数为 3 的子域，这三个数就代数无关。于是 $\pi,\Gamma(1/5),\Gamma(2/5)$ 代数无关，$C^2$ 是超越数。

- 旧方法知道：三个数里至少两个代数无关（Vasil'ev、Grinspan，待核）。
- 风险：P4 没有 Comparator 陈述；拟周期也落在这个域里、MT 群是 3 维，这两步没有逐步核对。PSLQ 在系数不超过 2000 的范围内没有找到 $\pi,\Gamma(1/5),\Gamma(2/5),2,5$ 和黄金比之间的乘法关系，这只是一个不矛盾的检查。

**(4) 难度层。** (a) 进阶；(b) 前沿。

**(5) Lean。** 假设陈述层面与第 2 节相同。反射公式和倍元公式 Mathlib 有（`Complex.Gamma_mul_Gamma_one_sub`、`Complex.Gamma_mul_Gamma_add_half`，已查到）。结合子的形式幂级数计算在 Lean 里很重，不建议做。

**(6) 必须避免的说法。**

- "多重 zeta 值的超越性约束有理共形场论的融合矩阵和辫子矩阵。"物理的 level 取整数时，这些矩阵的元素是分圆域里的代数数。多重 zeta 值只出现在按 $1/(k+h^\vee)$ 的形式展开里。
- "`cor:eval` 说明 KZ 结合子是结合子概形的一般点。"不成立。动机 Galois 群是否等于 Grothendieck–Teichmüller 群是另一个公开问题。
- "系列处理了高亏格的共形块或 KZB 方程。"没有。

---

## 8. 算术部分放在哪里

L-009 列的六个分支里，没有一个直接用到算术部分（A1–A4）。算术部分最自然的物理落点在量子信息里，建议保留两处：

- **量子行走的回归**（已有专门文件）。精确复原被整性排除：$\sqrt2\,U$ 是整数矩阵，模 2 之后不是幂零的。这是 A3 的思想在最小例子上的样子。
- **Clifford+T 门的精确合成。** 可实现的幺正矩阵元素在 $\mathbb Z[e^{i\pi/4},1/\sqrt2]$ 里。逼近误差（阿基米德位）和分母里 $\sqrt2$ 的幂次（2 上方的位）互相制约，T 门数的下界来自"非零代数整数不能在所有位上都小"（Kliuchnikov–Maslov–Mosca，Ross–Selinger）。A2 是同一原理的张量版本：一个误差范数小，一个误差被 $2^q$ 整除，两者不能同时用来省连线。[类比；没有定理把 A2 用到门合成上]

其余几处只是用词或思想相近：Freund–Witten 的 adelic 振幅（第 2 节），Feynman 图的 $c_2$ 不变量用有限域上的点数判断周期的类型（与 P1 用 2-adic Galois 作用约束复周期是同一种想法），$\mathbb Z_d$ 环面码的割秩依赖 $d$ 的素因子分解（ATG 第 7191 行的引理和它引的 Song–Cao 预印本，后者我没有读过）。

---

## 9. 主线建议

**先说做不到的。** 系列内部确实是一条链：谱价格 → 两误差定理 → adelic 比较 → 周期轨道定理 → Hoffman 基、Schanuel、Mumford–Tate。但中间两环（Adelic 篇 1.7 万行、Monodromy 篇 1 万行）讲义不可能重证，Comparator 也不覆盖它们。物理例子分成两组，一组只用几何部分（第 4、5 节），一组只用周期部分的终点定理（第 2、3、7 节）。没有哪个物理例子同时用到链的两端。讲义如果写"新工具把全书串起来"，读者会期待一条能跟着走的推导，这条推导不存在。

**能做到的：一条原理，三种尺度，外加一张依赖图。**

原理是"非零的整数不能太小"，也就是乘积公式 $\prod_v|x|_v=1$。

| 尺度 | 整性说的是什么 | 系列里的位置 | 物理例子 | 层 |
| --- | --- | --- | --- | --- |
| 一个数 | 被 $2^q$ 整除的非零整数至少是 $2^q$ | ATG 第 336–345 行 | 量子行走不能精确复原；T 门数下界 | 本科核心 |
| 一个张量 | 整数子式不为零，秩就掉不下去 | A1、A2 | 共享指标的布线代价不能靠两种误差节省 | 进阶 |
| 一个周期 | 多项式关系必须在整条 Galois 轨道上成立 | P1 | 振幅和 Feynman 积分里的数没有隐藏关系 | 前沿（只陈述） |

第三行是第一行"取所有共轭再相乘"的推广：共轭换成了单值群的轨道。这个说法可以在讲义里讲清楚，不需要证明 P1。

另一条贯穿几何部分的线是"切开再积分"：割秩 → 对超平面积分 → 平均宽度 → code 割公式 → 环面码的 $\sum_vW(\mathrm{star}\,v)-W(S)$ → 全息里的运动学空间（类比）。

**建议的章节顺序。**

1. *本科核心。* 割秩与三角形上的 GHZ 态（G1、G2）。环面码的割秩等于界面顶点数减一（第 5 节命题 1）。Gamma 函数与四点振幅的 zeta 值展开（第 2 节）。单摆与椭圆周期（第 3 节 b）。量子行走的回归指数（原理的第一行，同时是周期部分 P5 唯一的物理读法）。
2. *进阶。* code 割公式与拓扑纠缠熵乘平均宽度（第 5 节命题 2）。多重 zeta 值、KZ 结合子、Hoffman 基，以及多点振幅和六圈周期（第 2、3、7 节）。两误差定理的陈述和一维情形（原理的第二行）。
3. *前沿。* 周期轨道定理的陈述与椭圆 Feynman 积分。Lee–Yang 结构常数。CSS 全息码的布线代价。费米扇区（G5）。算子代数的对照。adelic 比较。

量子行走放在第一层末尾有一个好处：它是唯一同时碰到"整性"和"周期的逼近"两条线的例子，可以当作从算术到周期的过渡。

---

## 10. 没有做的和主要风险

1. 没有读系列各篇的证明，只读了摘要、引言和主定理的陈述。行号核对过，定理的假设条件没有逐条核对（特别是 P1 的"相容的 Betti、de Rham、2-adic 映射"和 A4 的"全虚数域"）。
2. 第 5 节命题 2 依赖 G4，G4 只有预印本。命题 2 里的恒等式不依赖上游。
3. 第 7 节 (b) 是草图，两步关键事实凭记忆。
4. 第 4 节 (a) 和第 5 节的开放问题都没有算。
5. 外部文献没有上网核对。标"待核"的条目在引用前必须核对。
6. 新颖性没有检索：环面码的 $\sum_vW(\mathrm{star}\,v)-W(S)$、Lee–Yang 常数的超越性，是否已见于文献，不知道。

## 11. 文献（全部凭记忆，未上网核对）

振幅与多重 zeta 值：Schlotterer–Stieberger, J. Phys. A 46 (2013) 475401, arXiv:1205.1516。Broedel–Schlotterer–Stieberger–Terasoma, Phys. Rev. D 89 (2014) 066014, arXiv:1304.7304。Stieberger, J. Phys. A 47 (2014) 155401, arXiv:1310.3259。Brown, Forum Math. Sigma 2 (2014) e25, arXiv:1309.5309。Brown, *Mixed Tate motives over $\mathbb Z$*, Ann. of Math. 175 (2012)。Schlotterer–Schnetz, arXiv:1808.00713；Brown–Dupont, arXiv:1810.07682；Vanhove–Zerbini, arXiv:1812.03018。Green–Vanhove, hep-th/0510027（系数待核）。Freund–Witten, Phys. Lett. B 199 (1987) 191。

Feynman 积分：Broadhurst–Kreimer, hep-ph/9504352。Schnetz, arXiv:0801.2856。Brown–Schnetz, arXiv:1006.4064 和 arXiv:1208.1890。Panzer–Schnetz, arXiv:1603.04289。Brown, arXiv:1512.06409。Bloch–Vanhove, arXiv:1309.5865。

全息：Ryu–Takayanagi, PRL 96 (2006) 181602。Pastawski–Yoshida–Harlow–Preskill, arXiv:1503.06237。Czech–Lamprou–McCandlish–Sully, arXiv:1505.05515。Hayden–Headrick–Maloney, arXiv:1107.2940。Harris–McMahon–Brennen–Stace, arXiv:1806.06472（待核）。Alday–Hansen–Silva, arXiv:2209.06223；Alday–Hansen, arXiv:2306.12786（待核）。Gubser 等, arXiv:1605.01061。

拓扑序：Kitaev, Ann. Phys. 303 (2003) 2。Hamma–Ionicioiu–Zanardi, PRA 71 (2005) 022315 和 PRA 72 (2005) 012324（后者是 ATG 的 [HIZ]）。Kitaev–Preskill, PRL 96 (2006) 110404。Levin–Wen, PRL 96 (2006) 110405。

算子代数与渐近谱：Strassen, J. reine angew. Math. 384 (1988) 102。Christandl–Vrana–Zuiddam, *Universal points in the asymptotic spectrum of tensors*。van Dam–Hayden, PRA 67 (2003) 060302。

KZ 与共形场论：Knizhnik–Zamolodchikov, Nucl. Phys. B 247 (1984) 83。Drinfeld, *On quasitriangular quasi-Hopf algebras and a group closely connected with $\mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)$* (1990)。Le–Murakami, Nagoya Math. J. 142 (1996)。Cardy, PRL 54 (1985) 1354。Gross–Rohrlich, Invent. Math. 45 (1978) 193。Vasil'ev (1996)、Grinspan (2002) 关于 $\Gamma(1/5)$（待核）。

门合成：Kliuchnikov–Maslov–Mosca, Quantum Inf. Comput. 13 (2013)。Ross–Selinger, Quantum Inf. Comput. 16 (2016)。

## 12. 草稿脚本

| 文件 | 内容 | 结果 |
| --- | --- | --- |
| `scratch/branch_checks.py`、`.out` | (A) 方格图圈空间的割秩公式和割积分恒等式；(B) 两个四点振幅的指数公式；(C) Lee–Yang 常数与 Gamma 值；(D) Hoffman 维数 | 全部相符，18 秒 |
| `scratch/BranchCheck.lean`、`.out` | Hoffman 陈述写成假设；系数分离两条引理；$3\times3$ 格点的割秩 | Lean 4.36.0 下通过，35 秒，有一条"simp 参数未使用"的警告 |
