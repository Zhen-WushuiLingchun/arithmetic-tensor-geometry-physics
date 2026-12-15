# 文献图谱　物理输入与数学依据

[章级提纲](outline.md) · [篇级骨架](skeleton.md) · [三条试点的逐步核查](pilots.md)

**已核**指核对所列出处的陈述、编号或页码及引用范围，不覆盖整篇论文。**待核**是下一阶段候选，含旧稿曾引但本轮未复核的条目。教材未标已核的，版本与页码仍待核对。OpenAI 系列以 [openai/math 固定提交 0a7d702](../../references/README.md) 为准，按预印本引用。源文件定位方便对照，未重审上游长证明或运行形式化验证。

## 三条试点的原始文献

| 物理输入 | 数学输入 | 拼接处与限度 |
|---|---|---|
| VII · a　**已核** Green、Wen，[Superstring amplitudes, unitarity, and Hankel determinants of multiple zeta values](https://arxiv.org/pdf/1908.08426#page=17)，v2 式 (4.2)、(4.3)、(4.7)、(4.8) | **已核** [Bayer、Teichmann，The proof of Tchakaloff’s theorem，推论 2](https://arxiv.org/pdf/math/0502473#page=3) 与 [OpenAI，Algebraic independence of odd zeta values，定理 1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L116-L119) | 留数和给正测度，有限求积给上界，消去多项式把短模型变成线性关系。后两篇均未直接陈述该谱线问题。 |
| V · b　**已核** Cleve、Gottesman、Lo，[How to Share a Quantum Secret，式 (1)](https://arxiv.org/pdf/quant-ph/9901025#page=1) | **已核** [OpenAI，Arithmetic tensor geometry，附录 A 定理 A.1、式 (A.1)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7045) 与 [Bach，Learning with Submodular Functions，定义 3.1、式 (3.2)–(3.4)](https://arxiv.org/pdf/1111.6453#page=18) | 前者给全空间谱系统的共同值，后者说明直线上积分与分段线性。恢复差异要单独验算。 |
| III · c　**已核** Walter、Doran、Gross、Christandl，[Entanglement Polytopes，补充材料第 3 节，(S6)、(S7)、定理 1](https://arxiv.org/pdf/1208.0365#page=8) | **已核** Christandl、Vrana、Zuiddam，[Universal points in the asymptotic spectrum of tensors，定义 3.16](https://arxiv.org/pdf/1709.07851#page=23)，[定理 3.29、3.30、推论 3.31](https://arxiv.org/pdf/1709.07851#page=27) | 先识别局域谱的可行域，再核熵优化何时给谱点。这里用单站二分割，不向任意权重推广。 |

## 逐篇文献入口与待核条件

“已核”对应章纲文献栏中的指定版本与定位。每篇的链接进入逐章出处，原始论文与所用讲义分别注明。a、b、c 指上表的三条核查。右栏列出正式写章前仍要验证的前提或反例。

| 篇 | 主结果与证据范围 | 教材与延伸文献 | 后续核查 |
|---|---|---|---|
| I | **已核** [微分与独立参数](part-01.md#i1) 的 Meinrenken、Beecken–Mittmann–Saxena。[图的独立集](part-01.md#i2) 用 Oxley 与 Goemans，信息不等式用 [Madiman–Tetali、Kaced](part-01.md#i3)。 | **待核** Whitney 的拟阵原文，Shannon 的信息论原文，Oxley《Matroid Theory》，Cover–Thomas《Elements of Information Theory》。 | 明确基域、正则性与局部秩。一般熵不必为整数 |
| II | **已核** [Tong 的中心力计算](part-02.md#ii1)，[Cannas da Silva，定义 22.1–22.2、定理 23.1](part-02.md#ii2)。转角方向的核另在书内计算。 | **待核** Noether 原文、Marsden–Weinstein 的约化论文，Arnold《Mathematical Methods of Classical Mechanics》。 | 正则值、自由作用与奇异轨道分开。与 c 逐项核符号 |
| III | **已核** [Preskill 的偏迹与 Schmidt 分解](part-03.md#iii1)，[Ashtekar–Schilling](part-03.md#iii2)，[Dür–Vidal–Cirac、Walter 等](part-03.md#iii3)，[Bürgisser 等的零锥判据](part-03.md#iii4) 与 c。 | **待核** Kempf–Ness 原文，Shankar《Principles of Quantum Mechanics》，Nielsen–Chuang《Quantum Computation and Quantum Information》。 | 检查极值是否只在闭包出现。避免把零点存在写成有限步算法 |
| IV | **已核** [Wigderson–Zuiddam，定理 3.22](part-04.md#iv2) 与 c。ETG、ATG、Adelic 对照见下表。几何、模比较和高度条件见[本篇定义与证明安排](part-04.md#iv-defs)。 | **待核** Strassen《The asymptotic spectrum of tensors》原刊页码，Landsberg《Tensors: Geometry and Applications》，Neukirch《Algebraic Number Theory》。 | [共轭制备表](part-04.md#iv-transfer) 的证书与物理标定仍待核。不能把无界序列的排除当作有限精度的数值界 |
| V | **已核** [Kitaev、Bravyi–Kitaev 与 Hatcher](part-05.md#v2)，[Hamma 等的群态熵与 Donnelly 的边界约定](part-05.md#v3)，[ATG A.1](part-05.md#v4)、[纠错条件](part-05.md#v5) 及 b。 | **已核** Hatcher 例 2.36、2.43 与定理 3A.3 的相关陈述。**待核** Lieb–Ruskai 的强次可加性原证，Wilde《Quantum Information Theory》。 | 核对图连通性、码态的基与相位。区分逻辑信息、边界修正与谱价格 |
| VI | **已核** [Konno–Shimizu–Takei 的严格周期](part-06.md#vi1)，[曲线周期系数的具名输入](part-06.md#vi2)，[Guttmann、Laporta–Remiddi](part-06.md#vi3)，[Adelic G.9、H.1](part-06.md#vi4) 与 [Monodromy 7.3](part-06.md#vi5)。 | **待核** Aharonov 等《Quantum walks on graphs》，Cassels《An Introduction to Diophantine Approximation》，Silverman《The Arithmetic of Elliptic Curves》。 | 分开步数、容差、乘法秩、相容呈现和非复乘假设。曲线周期定理本轮只核源声明 |
| VII | **已核** a 与 [Zagier–Zerbini](part-07.md#vii1)，[Bocardo-Gaspar 等](part-07.md#vii5)，[Bloch–Vanhove](part-07.md#vii6)，[Alday 等、Batenkov–Yomdin](part-07.md#vii7)，[Grassi–Gu–Mariño](part-07.md#vii8)。 | **待核** Virasoro、Shapiro 的历史振幅，Green–Schwarz–Witten《Superstring Theory》卷一，Gautschi《Orthogonal Polynomials》。 | 先固定单位与减除。分别处理原塔、任意代数位置和共同尺度。真实振幅的采样余项未定 |
| VIII | **已核** [Mason–Tuite、Schumayer–Hutchinson](part-08.md#viii1)，[Dolan–Johnston 与 Watanabe–Murayama](part-08.md#viii2)，[Frenkel](part-08.md#viii3)、[Carpi 等](part-08.md#viii4)、[Witten](part-08.md#viii5)、[Bhardwaj 等](part-08.md#viii6)、[Gannon–Morrison 等](part-08.md#viii7) 及[四点 KZ 方程](part-08.md#viii8)。 | **已核** Etingof 等《Tensor Categories》例 2.3.6、定义 4.1.1。**待核** Borcherds、Knizhnik–Zamolodchikov 原文，Kac《Vertex Algebras for Beginners》，Haag《Local Quantum Physics》。 | 形式级数、算子定义域与热迹收敛各自核定。旧双温度界尚需重审，不能归给 Carpi 或 ETG |
| IX | **已核** [Page 的猜想与 Sen 的证明](part-09.md#ix1)，[Hayden–Preskill](part-09.md#ix2)、b、[Pastawski 等、Almheiri–Dong–Harlow、Dong–Harlow–Wall](part-09.md#ix4)。 | **待核** Watrous《The Theory of Quantum Information》，Harlow《Jerusalem Lectures on Black Holes and Quantum Information》。 | 分开随机酉均值、固定信道与码空间上的算符重建。有限码的恢复时间不能当作引力蒸发时间 |
| X | **已核** [可解标量势](part-10.md#x1)、[Martel–Poisson](part-10.md#x3)、[Darboux 例外点](part-10.md#x4)、[Casals–Ottewill](part-10.md#x5)、[二阶规则](part-10.md#x6)、[BTZ 热极点](part-10.md#x7)。Keeler–Martin–Svesko [1811.08433v3，式 (47)、表 2](https://arxiv.org/pdf/1811.08433v3#page=12) 与 [1910.07607v1，JHEP 10 (2020) 138，表 1–2、式 (3.5)–(3.20)](https://arxiv.org/pdf/1910.07607v1#page=11) 并读。另见[球区正则能量](part-10.md#x9)。 | **已核** [Carroll，测地偏离与入射坐标](part-10.md#x2)。**待核** Regge–Wheeler、Zerilli 的历史原文，梁灿彬《微分几何入门与广义相对论》，Chandrasekhar《The Mathematical Theory of Black Holes》。 | 核查时谐约定、支割、重极点、欧氏延拓与自旋结构。球区结论另列背景和变分族 |

## 同系列数学结果的分工

| 文献 | 本轮已核的原文位置 | 本书所需结论及范围 |
|---|---|---|
| [ETG · Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) | 第 2.1–2.2 节，定理 1.1、1.2、3.1、4.1、5.3，推论 6.2 | 先有谱点和相容性，再得共享标签的平均宽度、交叉中继下界和达到构造。选读中的 VOA 结论仍需独立的场论输入 |
| [ATG · Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) | 定理 1.1、2.1，定义 5.1，定理 5.8、8.1、8.3、16.4、16.5、A.1、B.1 | 双误差、相关、跨嵌入传递各有不同前提。附录 A 限于指定码张量的普通谱价格，附录 B 控制外幂扇区最大值 |
| [Adelic · Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf) | 定理 A.1、命题 A.12、定理 G.9、H.1 | 各位泛函与过滤比较。这里的 A.1 和 ATG 的码态 A.1 是两条不同的定理 |
| [Monodromy · Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) | pp.1–2 的椭圆曲线例、定理 7.3、第 8.1 节 | 条件核实后给周期表的轨道下界。固定点与解析延拓中的单值群要分开 |
| [Odd · Algebraic independence of odd zeta values](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf) | 定理 1.1、1.2 | 代数节点下界只需线性无关，共同尺度用代数无关，多重值的基另用定理 1.2 |
| [曲线周期系数的子空间定理](part-06.md#vi2) | 固定版本 Family 382 与源声明 `integer_subspace` 第 186–201 行，取空有限素位集 | 等待指数只用其整数特例。所需陈述的旧稿编号为引用定理 5.7，编号不属于上游论文 |

## 四部教材的写法与借鉴

以下是写作选择，未按某一版逐页引述。

- **Sakurai，Modern Quantum Mechanics。** III 先给每站可以旋转的测量装置，让读者说明哪些统计会变，再抽象出局域群。
- **Schwichtenberg，Physics from Symmetry。** II 从一次微小转动跟到生成元和守恒荷。到 III 用完全相同的提问检查作用在哪个空间上。
- **Shankar，Principles of Quantum Mechanics。** 把偏迹、复内积和谱分解放在第一次需要它们的地方。给一个能算到底的有限矩阵，再进入一般证明。
- **梁灿彬《微分几何入门与广义相对论》。** X 先用坐标无关的对象说明物理内容，再在局部标架算分量。固定每个指标所属空间，逐步核对换坐标与改规范的区别。
