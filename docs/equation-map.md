# 正文、验证对象与外部输入

[合订本式号表](lecture-formulas.tsv)按阅读次序列出式号、印刷页码、TeX 文件和行号。分册页码见[第一编式号表](book-formulas.tsv)与[第二、三编式号表](studies-formulas.tsv)。另见[具名 Lean 结论](lean-index.tsv)，每行附源文件 SHA-256 和传递公理。文件中的 `ATGNotes.X` 对应 `lean/ATGNotes/X.lean`。

文中独立推导、调入定理后的推导、有限算例、数值试探可同时出现在同一节。下表中的“纸面”表示本地 Lean 没有证明整句。“输入”表示按所列版本及假设引用。给出 Lean 名字时，覆盖范围以该声明的类型为准。各章的“解”与“注”仍是讲解，不把一条小恒等式的通过扩展为整节的通过。

## 第一编

第一编的[定义、证明路线与重排位置](part1-framework-index.md)按标签列出。编号定义有独立计数器。例如“定义 3.5”和“式 (3.5)”指向不同对象。下表的数字均指式号。每个引用定理后的路线框供查读原证，引用范围保持不变。

| 式号与例子 | 本地 Lean 覆盖 | 纸面和外部依赖 |
| --- | --- | --- |
| 1.1–1.5 乘法、三方相位、积分表 | `ThreeTables.seven` 允许非交换环，`triangle_rank`、`filter_inverse`、`ChapterOne.x_measurement` | 张量与双线性程序的字典、实验步骤在正文。积分表到第五章才给出基 |
| 1.6–1.12 限制、直和、割、退化 | `ChapterOne.signed_rank_complex`、`signed_rank_mod_two`、`W_three_terms`、`W_no_two` | 退化的插值代价、渐近次序纸面证明。没有把极限秩当成精确秩 |
| 1.13–1.16 谱对偶 | `ThreeTables.lift_quadratic` 只核查张量幂上的二次检验 | Strassen 对偶、锥分离、紧性和应用在正文论证 |
| 2.1–2.3 线、树、归一化 | 割的有限见证见实验课 | 一般插点、紧性和相容系统的构造为纸面 |
| 2.4–2.6 外代数的符号、移动、同步凸性 | `Exterior.car`、`opposite_paths`，有限模式数任意。`Geometry.behrend` 为等半径中点步骤 | 熵代价、退化和张量幂极限在正文 |
| 2.7–2.10 复制、次模性、半周长 | `Geometry.triangle_difference` 只检查三角形的有限加法步骤 | 论证以给定相容欧氏系统为前提。全空间的存在用 ETG 定理 1.1、5.3 |
| 2.11–2.12 线性码、外幂 | `Geometry.parity_cuts`，另见 `BlockRank` | 码在平面上的推导用 ATG 附录 A 的方法。带分数外幂的误差估计用 ATG 定理 B.1 |
| 2.13–2.15 交叉 | `Geometry.cost_min` 给连续变量的极小值估计 | 第 2.5 节从矩阵分解得到直和估计，用柯西不等式求最小值，练习 2.14 用求导复算。可达性用 ETG 定理 4.1 的移位构造 |
| 3.1 两种绝对值与相位 | `LocalPlaces.table`、`other_places`、`ThreeTables.residue`、`never_exact`、`parity_loss` | 乘积公式、整除和有理逼近分别论证 |
| 3.2–3.5 循环矩阵与子式 | `ThreeTables.errors`、`core_rank`，`Cycle.split`、`agrees_three`、`kernel`、`rank_cycle` 核查一般阶数 | 双误差的下界是正文的子式证明。未将 AM–GM 与选子式全部接入 Lean |
| 3.6–3.10 模谱与双误差几何价格 | 无本地一般定理 | 模秩纸面。模系统及一般双误差使用 ATG 定理 5.8、8.1、1.1 |
| 3.11–3.15 相关、过筛、两种配对 | `Pairing.sign_average`、`mixed_pairings`、`unsigned_experiment`。`Geometry.cost_min` 用于指数 | 相关界沿 ATG 定理 8.3，由双误差输入及纸面证明导出。指定控制位的联合概率界用 Cauchy |
| 3.16–3.18 两支各秩一 | `Pairing.signed_identity`、`signed_experiment`、`block_bound`、`sum_bound`，`Frontier.short_block`、`upper`、`attain` | 一般复矩阵投影、迹估计及双向界完整证明在正文。Lean 的标量不等式以块估计为前提，等号构造用指定的内积，不负责证明任意仪器模型 |
| 4.1–4.3 局部域 | `LocalPlaces.pell_norm`、`lift`、`lift_digits`、`norm34` | 基扩张的局部分解为数论输入。一般局部域与高度未形式化 |
| 4.4–4.7、4.20 变分、读数与滤波 | `Renyi.uniform`、`normalized`、`filter`、`temperature` | 比较系统存在性用 Adelic 定理 A.1。SVD 到读数在纸面，归一化恒等式在任意有限个正奇异值上核查 |
| 4.8–4.11、4.21 整数矩阵加强式、旁观指标与熵下界 | `Renyi.matrix_product` 从总子式估计推出加强式，`hadamard_bound` 核查具体熵界 | 各阶子式、有限素位归并在正文证明。保留其他指标的结果使用 Adelic 第 A10 节命题 A.12。三指标表只展示一个步骤 |
| 4.12–4.17 过滤与位移 | 两个方向的有限例用纸面演算 | 共同基构造、体积极限、分层恒等式在正文。Hodge 网格引用 Adelic G8–G10 |
| 4.18–4.19、4.22 剪切与传递 | `LocalPlaces.shear_fibre`、`fibreEquiv`、`fibre_size` 核查任意宽度完整读数的原像 | 条件熵、高位读数和尺度极限纸面。算术传递用 Adelic 定理 H.1，全套假设见章末查用页 |
| 5.1–5.3 删点路径、算术作用 | `Periods.dual_action`、`kummer_order`、`gaussian_thirteen` 和 `ThreeTables.lift_quadratic` | 相对同调、Kummer 实现、有限 Galois 理论和延拓、Mono 定理 7.3 另列为输入。两个参数的闭包在正文求出 |
| 5.4–5.6 多重 zeta 与 KZ | `Periods.shuffle_four`、`shuffle_five`、`dimension_prefix` | 有限列举核查词数。迭代积分、级数和正则化采用纸面论证。独立性与基来自 Odd |
| 5.7–5.9、5.14–5.15 逼近与等待 | `Periods.probability_test`、`steps` 核查前四档，整数程序查十档 | 子空间定理的整数版取自 Family 382。排除无穷子列、清分母、对数极限在正文。上游未在本机重新构建 |
| 5.10–5.13、5.16 单摆 | `Periods.legendre_cancel`、`legendre_det`、`recover`、`picard_fuchs`、`legendre_shift`、`discriminant`、`pendulum` | 积分、收敛、曲线比较与四数独立性推导在正文。后者依赖 CM 的整性、开像结果、Mono 轨道界 |
| A.1–A.6 三实验室 | `ThreeSites` 中的条件分支、测量概率、奇偶变换、割秩和反向排除 | 一般实验与态转换解释在纸面 |
| A.7–A.12 码态和陷阱 | `BlockRank.factor`、`rank_blocks`、`subgroup_rectangular`、`left_rank`、`right_rank`、`log_gap`、`range_three` | 由有限子群到两组商标号的计数在纸面。一般码价格使用 ATG 附录 A |

### 独立复算的分工

- `checks/check_foundations.py` 用非交换整数块乘法核查七乘积，用直接最小二乘对照分块投影。含复数、重合方向、维数一、极值块；采样不替代证明。
- 对整数矩阵，从所有子式的最大公因子读有限位指数，另从实 SVD 算 Rényi 熵。最高位剪切习题用条件分布直接枚举，含剪切被模数消掉的情形。
- 第二条椭圆路径直接对含根号的积分做高精度求积，另用特殊函数求值。相位表逐步检查整数不等式至 102281，第一个越线点再用反三角函数核对。相同算法的两次执行不算两条独立证据。
- 另一套审读记录在 [reviews](../reviews/) 和 [专题复核](claude-deep/)。复核人已经接触证明的部分按同稿复核看待。

## 第二编

[第二册定位](studies-formulas.tsv)的页码按第二册正文。下表按编号保留各步用到的输入。上游定理或正文证明没有出现在“本地 Lean”栏时，不计入核验范围。

| 式号与例子 | 本地 Lean 覆盖 | 纸面和外部依赖 |
| --- | --- | --- |
| 6.1–6.2 交换和控制测量 | `Swap.other_cut`、`id_minor`、`factorization` 给任意有限线序的两道分解。`Stairs.coefficient_upper`、`coefficient_attain` | 归一化、模长和最小化及存在性用有限维闭性，仪器有两个归一化分支和一个保留方向 |
| 6.3–6.5 有限重叠 | `Relay.line_bound`、`quadratic_saving`、`combine` | 以第一编的相容几何谱、普通和上界及 ATG 8.3 为输入。Lean 核查几何标量步骤，没有接入相关定理 |
| 6.6–6.11 速率区域与实验 | `Relay.angles`、`shifted`、`unequal_rays`、`exponent`、`fidelity_225` | 正向用 ETG 4.1 的构造，第七章重推。速率余量、截断、目标测试和联合概率在正文。参见[双中继复核](claude-deep/two-relay-review-2026-12-14.md) |
| 6.12–6.15 阶梯 | `Stairs.reciprocal`、`groups`、`threshold`、`norm_sum`、`qutrit_plateau`。`Swap` 给全方块的剩余秩分解 | 补零、特征多项式、Schur 三角化和谱分组在正文。`checks/check_relay.py` 核对截断交换、互逆配对和特征多项式。见[阶梯复核](claude-deep/one-free-arm-review-2026-12-14.md) |
| 6.16–6.17 四标号逼近 | `Border.involution`、`factor`、`rank_first`、`rank_24`、`exact_sum`、`original_error` 核验任意非零参数的分解、秩和残差 | 概率、紧性与优化极限在正文，`checks/check_border.py` 直接重排两个割 |
| 7.1–7.3 加一格与取一格 | `Exterior.car`，`Shell.up_two` 至 `down_two` 分别从四模式矩阵计算五个振幅 | 任意占据表的场和系数换算在正文 |
| 7.4–7.6 Wick 与整数对偶 | `Shell.amplitudes`、`two_orders` 给 34 与 33，`signed_inverse` 为二阶整数逆，`shell_four` 为 $H=4$ 的四行整数见证 | 无穷级数逐系数稳定、配对符号、Pascal 子式和一般整数消元采用 ETG 交叉附录的论证 |
| 7.7–7.11 中间能量和热计数 | `Shell.cutoffs`、`exact_modes`、`collapse` | Pokutta 定能层法在正文按左侧先作对偶、右侧先固定能量重推。配分函数的上下界、集中及极限为纸面。`checks/check_crossing.py` 从模式乘法算两种次序，另组装 H=8,E=4 三个移位的整数分解 |
| 7.12–7.14 单份与双份 | `Activation.singular`、`at_most_two`、`achieves_two`、`contraction`、`inverse`、`all_nine`、`unsigned`、`diagonal_readout` | Li–Qiao–Wang–Duan 定理 12 的三维情形。六个有符号振幅、局部测量约定、测量谱和通过率在正文 |
| 7.15–7.16 共线价格 | `Activation.two_upper_bounds` 核验合并两个界的最后一步 | 复数域上最大秩子式、均匀边缘、左右对调与张量幂为纸面证明。见[独立审读](../reviews/collinear-claude.md)，整体符号按 `J-S`。`checks/check_collinear.py` 检验有符号扇区、联合矩阵和奖励 |
| 7.17–7.19 有限最优占据与极限 | `Reward.ratio`、`mode`、`optimal_sector`、`penalty`、`six_at_two` | Lean 的非负奖励参数为 `z=exp(-μ)`，负奖励段则为 `exp(μ)`。取整与二项式极限在正文，一般带分数外幂用 ATG B.1 |
| 8.1–8.5 环面与割熵 | `EdgeCode.kernelEquiv`、`count`、`cut` 和 `shared_boundary` 从有限顶点的等价类核查梯度、投影、割基数比及边界计数，配合 `BlockRank` | 稳定子、环面拓扑、Schmidt 谱和叠加态为纸面。`checks/check_codes.py` 直接解面约束、取偏迹并核对 262144 种割 |
| 8.6–8.8 矩形网格 | 沿用 `EdgeCode` 的图计数 | 连通性与分格定价在正文。依赖 ATG A.1，复算按投影顺序分段积分，对照逐格对角线 |
| 8.9–8.12 三能级码 | `Qutrit.decode`、`lost_uniform`、`reversible` 和 `hidden`（平行四边形） | 由模三可逆变换到量子态恢复、任意凸四边形的对角线相交在正文。有限割表另行枚举 |
| 8.13–8.15 抬高一组点 | `Qutrit.gap`、`Lift.dexcess`、`one`、`cubic`，后者从闭式证明更强的下界 | 高斯投影、微分与积分交换、极坐标为纸面。复算由两半正态的卷积独立积分 |
| 8.16–8.17 粘合 | `Qutrit.one_link`、`double_link`、`two_links` | 图上最小割上界、子集投影维数及饱和的充分条件为纸面。复算缩并后枚举每种外边界分法。见[算例审读](../reviews/grid-and-lift-claude.md) |
| 9.1–9.4 环上的电路与读数 | `Walk.square`、`invariants`、`su`、`pair`、`Seven.measured` 核验二阶块、任意初始硬币的距离矩阵和三格吸收例 | 离散变换、方差恒等式与舍入总误差在正文。[区间记录](walk-returns.tsv)由 `checks/check_walk.py` 用整数量化逐步核查，另用复动量块对照 |
| 9.5–9.8 局部与全局 | `Walk.compare` 核验两个方向的容差换算，奇步用 `invariants` 的迹 | 谱分解、首达的夹逼与取极限在正文。关键下界经第一编第五章引用曲线周期的子空间定理。此处未接入上游 |
| 9.9–9.12 七格特例 | `Seven.trace_seven`、`common` 核验迹恒等式，`table` 从位置演化核验十四步整表，`precise` 直接在采样递推上查到第 154 项。`root`、`rotate`、`reverse`、`odd_gap`、`even_gap` | 从动量到矩阵递推、非采样时刻的弦长下界在正文。[初等证明复核](../reviews/walk-elementary-claude.md) |
| 9.13–9.17 素数环 | 七格证明见上一行。其他素数未作一般形式化 | 首一除法、模数抬升、变号和 Pell 范数在正文。排除大下标的平方引用 Ljunggren。`check_walk.py` 核验至 997 的奇素数。指数依赖同一上游输入。见[专题复核](claude-deep/prime-walk-review-2026-12-14.md) |
| 9.18–9.19 失谐 | `Walk.seven_divides`、`thirteen_once`（清分母后余 78）、`test_four_ninths` | 望远镜求和、命中稳定性、归纳族和双环推论在正文。清分母前余 91，分母 $N^3$ 模 169 取负一 |
| 10.1–10.3 两段时间和闭路 | `Matching.invert`、`steps`、`closed` 核验步数与两行符号的等价及计数 | 单摆、二项式展开和换元为纸面。`checks/check_period_match.py` 直接积分到转向点，枚举至 32 步并另从带尾界的级数复算 |
| 10.4–10.7 质量壳与三体相空间 | `Matching.momentum`、`four_points`、`substitution`、`parameters` 核验判别式、三个一次因子与参数 | Lorentz 不变测度、方向数、积分的拆合、微分与根号的选择及阈值在正文。脚本另用线性插值换元核验 |
| 10.8–10.10 两处数值及斜率 | `Matching.dparam`、`at_four`、`response` 核验参数导数、数值与读数的线性互换。`PeriodTable.normalized`、`two_energies` 由四项独立、Legendre 及反解公式推出四项观测独立 | 互补能量、严格单调性、非复乘、换底域与 Wronskian 在正文。依赖命题 5.4。独立微分及无量纲常数另以 48 位计算 |
| 11.1–11.6 动量、Gamma 比和奇矩 | 物理输入和解析推导为纸面。后续 `Moments.agrees` 用从零起的幂次 | Green–Wen arXiv 版式 (4.2) 第一行取正 $1/(stu)$，第二行 k 下限按展开修正为 1。`checks/check_moments.py` 直接求 Gamma 导数、极点和、幂级数，并对照三次项 |
| 11.7–11.9 正定性与 Gauss | `Parameters.equality_case`、`Moments.even_parameters` 以无关性输入核验偶数项最小解的参数联合独立 | Hankel 正定性、正交多项式、变号根、插值和唯一性为纸面。独立复算用 Cholesky 变换解广义本征值 |
| 11.10–11.12 原塔 | `Parameters.linear_count`、`Moments.fixed` 核验线性无关输入下的一般下界，形式证明走权的线性张成 | 零化多项式、尾项修正和正权消元为纸面与复算。见[第一轮专题审读](claude-deep/string-moments-review-2026-12-14.md) |
| 11.13–11.16 混合位置、公共标度 | `Parameters.rank_bound`、`parameter_count`、`equality_case`，`Moments.generated`、`budget`、`mixed`、`scaled`。以代数无关为输入，用代数拟阵的闭包秩处理任意有限族 | 下界另有初等单项式计数。混合位置的导数可逆、压缩迭代、公度逼近及可达性在正文，见[第二轮复核](claude-deep/string-moments-followup-2026-12-14.md)。未接入上游无关性证明 |
| 11.17 级数夹逼 | `ZetaBox.adjacent`、`rem_limit`、`bracket`、`s3`、`s5`、`s7`、`s9`。对正整数 p 由 Bernoulli 不等式双向望远镜，从 32 项夹住四个无穷和 | 纸面用积分比较，位置有理与原塔的闭包之别用紧性。参看 `notes/resolution.md` 中二进制区间的另一种算法 |
| 12.1–12.7 两条角曲线 | `Channels.symmetric`、`cubic`、`recurrence`、`collision`、`tenth`、`twelfth`、`two_angles`。`near_integers` 从四个 Dirichlet 级数的有理包围直接严格排除 9、3 | Gamma 对数换序、分拆和误差传播为纸面。`checks/check_channels.py` 从 Gamma 函数的圆周积分独立算出 A、B、P、Q |
| 12.8–12.10 级数及多重值 | `Angular.logTerm`、`power`、`ep` 实现形式对数的指数化，各项与原文符号对照在正文。`Channels.six_words` 验证已给出和式恒等式和偶值之后的消元 | 无穷乘积、卷积递推、双和的望远镜证明为纸面。Hoffman 基为引用。Zagier–Zerbini 式 (11)–(13) 及第 2.2 节 |
| 12.11–12.14 圆盘与球面 | `Channels.open_six` 验证两种直角六次值，给定对数各阶 | 有序积分、Gamma 的消去及一般单值构造的背景见正文和所引文献。数值复算用积分、Gamma 比与系数三路 |
| 12.15–12.17 IIB 的四项 | `Channels.solve_source`、`zero_mode`、`four_terms`、`iib`。最后一条显式输入 `OddInput`，对四个单项式给线性无关结论 | 模方程、非零模的衰减、齐次项来自 GMV (2.55) 和 Chester 等 (1.7)、(2.10)。只比较幂次项 |
| 12.18–12.21 全息系数 | `Channels.undetected`、`holography` 核验核方向和三条约束的双向等价 | 物理输入采 Chester 等 (4.3)–(4.13)，注意表 1 的支持范围。半径和围道积分在正文，符号脚本先求有限半径的留数再取极限 |

`ZetaInterface` 与上游的对应另记如下。`OddInput` 只对齐固定版 `lean/ComparatorChallenges/HoffmanBasis.lean` 第 56–59 行的结论。`series` 把 Mathlib 的解析 zeta 和第十一章使用的实级数接通。`over_pi`、`read_independent`、`tower`、`mixed` 证明以此输入可推第十一章的代数节点和混合模型下界。`Jacobian`、`Angular` 和 `ZetaInterface.rational_dimension` 一般结论另见 [固定权研究札记](../notes/angular.md)，专题复核前未纳入正文。

## 第三编

| 公式与对象 | 本地 Lean 覆盖 | 其余证明与证据 |
| --- | --- | --- |
| 13.1–13.5 自旋与换序 | `SpinBlocks.recouple`、`second`、`third`、`first_column` 验证换基、交换子、二阶和三阶系数的矩阵运算 | KZ 方程为 WZW 输入。四自旋基的计算、端点解的存在唯一性及递推为纸面。`checks/check_chiral.py` 用两端递推在中点相接 |
| 13.6–13.9 两通道的周期 | `SpinBlocks.eliminate`、`involution`、`normalize`，`odd_factors` 以 `OddInput` 为条件处理全体奇次因子 | Gauss 连接、端点幂的选择、Gamma 展开及模的物理归一化见正文。五个不同的 k 另以高精度核对 |
| 13.10–13.17 局域性与极点 | `Boson.top_unit` 证明剥去符号的最高极点矩阵 $I+D^*D$ 可逆，`Temperatures.shift`、`Boson.discard` 验证能级移动和秩不等式中的标量步骤 | 场的公理与不变型为输入，最高极点的提取、两次因式分解、一般交叉秩界由正文证明，见[专题复核](claude-deep/chiral-shell-review-2026-12-14.md) |
| 13.18–13.19 振子 | `Boson.stress`、`two_cuts`、`minors` 验证差分恒等式、交换两块及子式 | 复算脚本直接在占据数基上生成模式矩阵。检查电荷零和 2/3、输入层 0 至 4 的不同平移 |
| 13.20–13.26 温度 | `Temperatures.sum_rate`、`equal_rate`、`linear`、`tilt`、`sup_pair`、`orthogonal`、`shifted` 从全部有限样本的区域条件与 Gibbs 上确界推出两式。`uncovered` 核验习题末步的有理数下界 | 型计数、平移后某通道为空的处理、变分式及温度极限为纸面。脚本用交错级数夹住两个低能和，复算截断表与完整热迹 |
| 13.27–13.30 两种增长结论 | `EnergyGrowth.count_seed`、`bracket`、`log_step`、`recurrence`、`growth` 从单通道递推和种子态给出全范围常数 | 超可加极限与熵的变分对偶、导数态非零、张量积计数为纸面。脚本用多项式卷积独立核对十二份的态数。末题中 `ThermalTrace.high_temperature` 由 Tannery 定理证明换序后的实级数有极限 π²/6 |
| 14.1–14.5 模流的两种实现 | `Modular.matrix_units`、`fixed`、`echo` 验证相位作用、对角向量不变与单侧模平方，`ThermalTrace.variance` 处理任意有限谱的二阶和式 | Witten 式 (4.28)–(4.33) 及 del Campo 等式 (4)–(5)。矩阵表示、伴随的极分解及热容的微分见正文 |
| 14.6–14.11 两类二态系统 | `Modular.never_locked`、`window`、`no_wrap`、`echo_window`、`echo_scale` 验证非共度、每根相干项与总角度条件等价、概率窗口 | 任意矩阵的上界用去掉标量后的对易子。指数是命题 5.12 的直接应用。`checks/check_modular.py` 用有理区间排除二十万步内的早到者，再用纯化矩阵复算小例 |
| 14.12–14.17 乘积因子 | `Modular.inner_test` 在 $w^2=1-c$ 下验证 $c/2\le1-w\le c$，配合 `echo` | 乘积态的模流参照 Masuda 例 4.2，判据见 Connes 原文第 157 页推论 1.3.9。因子性、有限格逼近、判据的两方向和求和估计在正文证明 |
| 15.1–15.5 链和相对类 | `Boundaries.cycle_iff`、`integer_image`、`mod2_kernel`、`mod3_kernel`、`mod4_kernel`，`endpoints` 及四个 `at_` 定理在代表元上核验正合性 | 取商、胞腔与连续空间的对应、Stokes 积分见正文和 Hatcher 第 2.1 节。脚本验算一个寄存器的检查和 Pauli 关系 |
| 15.6–15.13 正实坐标与相位坐标 | `Matching.kallen` 和参数换元沿用第十章，`Sunrise.den`、`kernel` 定义共有分式。积分等价和 Fourier 平均没有 Lean 证明 | BV (3.19)、(4.1)、(5.2)，Broadhurst (13)–(15)。`checks/check_hexagon.py` 在 $192^2$ 个动量点上核对单格点响应、斜率和 Kogan–Gumbs (14)、(21) 的因子，另用 AGM 检验 |
| 15.14–15.19 微分方程与边界 | `Sunrise.divergence` 对实复有理函数证明含导数的散度，`bottom`、`two_ends` 验证边与两个峰。`flux_limit` 只在分项极限给定以后作合并 | BV (4.13)、(5.1) 的重推。换元、扇区划分、积分号下微分和竖边估计在正文。脚本分开核对系数、截断值与 $t$ 导数 |
| 15.20–15.24 立方和及 Apéry 极限 | `Franel.telescope`、`recurrence_f` 独立证明组合递推，`regular_relation`、`apery_error`、`apery_limit` 以 `Regular` 的两项初值、递推和正积分界为假设 | Tonien (2)、(3)、(7)。常数项提取、两级数的收敛、微分方程给 `Regular` 的推导在纸面。有理数核到 $n=90$。分母练习为引理 5.11 的一维应用 |
| 15.25–15.27 色散式 | 第十章的 Källén 多项式恒等式。色散核、边值、旋转射线与高能渐近未做 Lean | Laporta–Remiddi (10.8)、(10.10)、(10.14) 的十六倍归一化。`checks/check_sunrise.py` 独立比较扇区、色散积分与上半平面 Taylor 延拓 |
| 16.1–16.4 周期与反周期 | `Transmon.diagonal` 实例化电荷矩阵 | Fourier 换基、相位边界和传递矩阵行列式为纸面。电路模型与色散定义来自 Koch (2.1)–(2.5) |
| 16.5–16.9 作用量 | `Pendulum.slope`、`curvature`、`wronskian` 以 K、E 的导数和 Legendre 关系为假设 | 时间、面积、穿越与透射概率的区别由正文推导。引用 Airy 渐近及一致接合结果。`checks/check_mathieu.py` 对三组振幅独立求积 |
| 16.10–16.16 闭路 WKB | `Pendulum.exact_term`、`numerators`、`coeff₁`、`coeff₂`、`wkb₁`、`wkb₂` 分别检查二阶全微分的代数部分、分子、表与给定导数递推下的约化 | 奇部、留数、一般约化在纸面。`checks/check_mathieu.py` 从 Riccati 递推生成有理算符 |
| 16.17–16.19 阱底 | `Pendulum.invert_bottom` 代回三条反演方程 | Dunne–Ünsal (63)–(67) 的量子化作为输入，二项式、固定 N 和谐振子核对见正文。符号计算另由通用递推生成 |
| 16.20–16.24 带宽 | `Transmon.test_iff`、`first_test` 证明有限三对角正定判据，`tail_square`、`integer_certificate`、`endpoint_scaling`、`subtract` 核验端点配方和两组三十三阶整数检验 | DLMF 28.8.2 决定全宽，DU (60) 只取相对量。两条无限尾巴与变分界在纸面。八个 R 各用 57 阶矩阵和有理区间复算 |
| 16.25–16.29 三圈 | `Pendulum.differentiate`、`fluctuation`、`ground`，`Instanton.group`、`unique`、`remaining`。后两条以 `OddInput` 为条件，所求系数在有理线性组合内 | DU (58)–(59)、Escobar-Ruiz 等 (7)–(14) 给出输入。仅合并已发表的小数，未逐幅积分。已知解析部分、总值与合计另有分数运算核验 |
| 16.30–16.32 求和 | 无本地 Lean | 简单极点例由留数公式。Mathieu 跳跃与积分方程引用 Imaizumi (2.13)–(2.16)、(3.1)–(3.6) 并换元，不将它们认作 Bloch 带边差 |
