# 文献图谱　从物理问题追到定理

[篇级骨架](skeleton.md) · [三条试点的逐步核查](pilots.md)

**已核**仅指核对所列原文的陈述、编号及在试点使用的条件。**摘要**只看过摘要或书目信息。**待核**是下一阶段候选，含旧稿曾引但本轮未复核的条目。教材默认待核版本与页码。OpenAI 系列以 [openai/math 固定提交 0a7d702](../../references/README.md) 为准，按预印本引用。源文件定位方便对照，未重审上游长证明或运行形式化验证。

## 三个需要交叉读的地方

| 物理输入 | 数学输入 | 拼接处与限度 |
|---|---|---|
| VII · a　**已核** Green、Wen，[Superstring amplitudes, unitarity, and Hankel determinants of multiple zeta values](https://arxiv.org/pdf/1908.08426#page=17)，v2 式 (4.2)、(4.3)、(4.7)、(4.8) | **已核** [Bayer、Teichmann，The proof of Tchakaloff’s theorem，推论 2](https://arxiv.org/pdf/math/0502473#page=3) 与 [OpenAI，Algebraic independence of odd zeta values，定理 1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L116-L119) | 留数和给正测度，有限求积给上界，消去多项式把短模型变成线性关系。后两篇均未直接陈述该谱线问题。 |
| V · b　**已核** Cleve、Gottesman、Lo，[How to Share a Quantum Secret，式 (1)](https://arxiv.org/pdf/quant-ph/9901025#page=1) | **已核** [OpenAI，Arithmetic tensor geometry，附录 A 定理 A.1、式 (A.1)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7045) 与 [Bach，Learning with Submodular Functions，定义 3.1、式 (3.2)–(3.4)](https://arxiv.org/pdf/1111.6453#page=18) | 前者给全空间谱系统的共同值，后者说明直线上积分与分段线性。恢复差异要单独验算。 |
| III · c　**已核** Walter、Doran、Gross、Christandl，[Entanglement Polytopes，补充材料 `3，(S6)、(S7)、定理 1](https://arxiv.org/pdf/1208.0365#page=8) | **已核** Christandl、Vrana、Zuiddam，[Universal points in the asymptotic spectrum of tensors，定义 3.16](https://arxiv.org/pdf/1709.07851#page=23)，[定理 3.29、3.30、推论 3.31](https://arxiv.org/pdf/1709.07851#page=27) | 先识别局域谱的可行域，再核熵优化何时给谱点。这里用单站二分割，不向任意权重推广。 |

## 每篇从哪里开始读

每行最后一栏给出决定篇幅前要解决的问题。表内 a、b、c 均回指上表的已核文献，其余按行内标志处理。

| 篇 | 原始文献与用途 | 教材或系统读物（待核） | 下一次该核什么 |
|---|---|---|---|
| I | **待核** Whitney，On the Abstract Properties of Linear Dependence，独立集。Shannon，A Mathematical Theory of Communication，熵。 | Oxley，Matroid Theory。Cover、Thomas，Elements of Information Theory。 | 图秩和熵各满足哪些公理，何时失去整数秩解释。 |
| II | **待核** Noether，Invariante Variationsprobleme。Marsden、Weinstein，Reduction of symplectic manifolds with symmetry。 | Arnold，Mathematical Methods of Classical Mechanics。Cannas da Silva，Lectures on Symplectic Geometry。 | 正则值、自由作用与奇异轨道如何分开。符号与 c 逐项对齐。 |
| III | **已核** c 的两篇论文。**待核** Kempf、Ness，The length of vectors in representation spaces。 | Shankar，Principles of Quantum Mechanics。Nielsen、Chuang，Quantum Computation and Quantum Information。 | 哪些极值真可由可逆操作达到，哪些仅属闭包。 |
| IV | **已核** c 的谱点结论、b 的 A.1。**待核** Strassen，The asymptotic spectrum of tensors。[固定版本](../../references/README.md) 中 ETG 定理 4.1、6.2，ATG 定理 1.1、5.8、8.1、8.3 及 Adelic comparison for tensors and Hodge filtrations。 | Landsberg，Tensors: Geometry and Applications。Neukirch，Algebraic Number Theory。 | 把相容性、存在性、逼近误差、算术底域各自指向原命题。禁止把零算术代价特例当成跨位增益。 |
| V | **已核** b。**待核** Kitaev，[Fault-tolerant quantum computation by anyons](https://arxiv.org/abs/quant-ph/9707021)。Lieb、Ruskai，Proof of the strong subadditivity of quantum-mechanical entropy。 | Hatcher，Algebraic Topology。Wilde，Quantum Information Theory。 | 环面码与有限阿贝尔群指示张量的基选择。相位和边界条件会改变哪些结论。 |
| VI | **待核** Aharonov 等，[Quantum walks on graphs](https://arxiv.org/abs/quant-ph/0012090)。[固定版本](../../references/README.md) 的 Monodromy and algebraic relations among periods，`1、定理 7.3、`8.1，另对照曲线周期子空间定理的陈述。 | Cassels，An Introduction to Diophantine Approximation。Silverman，The Arithmetic of Elliptic Curves。 | 逐个区分离散步数、精度、乘法秩与非 CM 假设。 |
| VII | **已核** a。**待核** Virasoro，Alternative Constructions of Crossing-Symmetric Amplitudes。Shapiro，Electrostatic Analogue for the Virasoro Model。 | Green、Schwarz、Witten，Superstring Theory 卷一。Gautschi，Orthogonal Polynomials: Computation and Approximation。 | 无量纲单位与减除项需固定。历史振幅只作背景，以 a 为实际输入。 |
| VIII | **待核** Borcherds，Vertex algebras, Kac–Moody algebras, and the Monster。Knizhnik、Zamolodchikov，Current algebra and Wess–Zumino model in two dimensions。另查旧第 13 章热界所用 ETG 输入。 | Kac，Vertex Algebras for Beginners。Haag，Local Quantum Physics。Etingof 等，Tensor Categories。 | 形式级数、Hilbert 空间收敛与热迹有限性不能互换。SymTFT 另需具体缺陷模型。 |
| IX | **已核** b 的码态。**待核** [Hayden、Preskill，Black holes as mirrors](https://arxiv.org/abs/0708.4025) 与 [Dong、Harlow、Wall，Reconstruction of Bulk Operators within the Entanglement Wedge](https://arxiv.org/abs/1601.05416)。 | Watrous，The Theory of Quantum Information。Harlow，Jerusalem Lectures on Black Holes and Quantum Information。 | 随机酉平均、固定信道与指定算子代数的恢复分别保证什么。 |
| X | **待核** Regge、Wheeler，Stability of a Schwarzschild Singularity。Zerilli，Effective Potential for Even-Parity Regge-Wheeler Gravitational Perturbation Equations。**摘要** [Birmingham、Sachs、Solodukhin，BTZ 热极点](https://arxiv.org/abs/hep-th/0112055)，[Keeler、Martin、Svesko，BTZ 行列式与 Selberg zeta](https://arxiv.org/abs/1811.08433)，[Lashkari、Van Raamsdonk，正则能量与 Fisher 信息](https://arxiv.org/abs/1508.00897)。 | 梁灿彬《微分几何入门与广义相对论》。Chandrasekhar，The Mathematical Theory of Black Holes。 | 核对主变量、时谐约定、支割和重极点。BTZ 与真空球区的结论分别查边界条件，不直接移给一般黑洞。 |

## 四种讲法怎样落在本书

以下是写作选择，未按某一版逐页引述。

- **Sakurai，Modern Quantum Mechanics。** III 先给每站可以旋转的测量装置，让读者说明哪些统计会变，再抽象出局域群。
- **Schwichtenberg，Physics from Symmetry。** II 从一次微小转动跟到生成元和守恒荷。到 III 用完全相同的提问检查作用在哪个空间上。
- **Shankar，Principles of Quantum Mechanics。** 把偏迹、复内积和谱分解放在第一次需要它们的地方。给一个能算到底的有限矩阵，再进入一般证明。
- **梁灿彬《微分几何入门与广义相对论》。** X 先用坐标无关的对象说明物理内容，再在局部标架算分量。固定每个指标所属空间，逐步核对换坐标与改规范的区别。
