# 正文、验证对象与外部输入

[第一编式号表](book-formulas.tsv)按阅读次序列出式号、印刷页码、TeX 文件和行号。另见[具名 Lean 结论](lean-index.tsv)，每行附源文件 SHA-256 和传递公理。文件中的 `ATGNotes.X` 对应 `lean/ATGNotes/X.lean`。

文中独立推导、调入定理后的推导、有限算例、数值试探可同时出现在同一节。下表中的“纸面”表示本地 Lean 没有证明整句。“输入”表示按所列版本及假设引用。给出 Lean 名字时，覆盖范围以该声明的类型为准。各章的“解”与“注”仍是讲解，不把一条小恒等式的通过扩展为整节的通过。

## 第一编

| 式号与例子 | 本地 Lean 覆盖 | 纸面和外部依赖 |
| --- | --- | --- |
| 1.1–1.5 乘法、三方相位、积分表 | `ThreeTables.seven` 允许非交换环，`triangle_rank`、`filter_inverse`、`ChapterOne.x_measurement` | 张量与双线性程序的字典、实验步骤在正文。积分表到第五章才给出基 |
| 1.6–1.12 限制、直和、割、退化 | `ChapterOne.signed_rank_complex`、`signed_rank_mod_two`、`W_three_terms`、`W_no_two` | 退化的插值代价、渐近次序纸面证明。没有把极限秩当成精确秩 |
| 1.13–1.16 谱对偶 | `ThreeTables.lift_quadratic` 只核查张量幂上的二次检验 | Strassen 对偶、锥分离、紧性和应用在正文论证 |
| 2.1–2.3 线、树、归一化 | 割的有限见证见实验课 | 一般插点、紧性和相容系统的构造为纸面 |
| 2.4–2.6 费米符号、移动、联合凸性 | `Exterior.car`、`opposite_paths`，有限模式数任意。`Geometry.behrend` 为等半径中点步骤 | 熵代价、退化和张量幂极限在正文 |
| 2.7–2.10 复制、次模性、半周长 | `Geometry.triangle_difference` 只检查三角形的有限加法步骤 | 论证以给定相容欧氏系统为前提。全空间的存在用 ETG 定理 1.1、5.3 |
| 2.11–2.12 线性码、外幂 | `Geometry.parity_cuts`，另见 `BlockRank` | 码在平面上的推导用 ATG 附录 A 的方法。带分数外幂的误差估计用 ATG 定理 B.1 |
| 2.13–2.15 交叉 | `Geometry.cost_min` 给连续变量的极小值估计 | 降秩转中继的步骤在正文。可达性用 ETG 定理 4.1 的移位构造 |
| 3.1 两种绝对值与相位 | `LocalPlaces.table`、`other_places`、`ThreeTables.residue`、`never_exact`、`parity_loss` | 乘积公式、整除和有理逼近分别论证 |
| 3.2–3.5 循环矩阵与子式 | `ThreeTables.errors`、`core_rank`，`Cycle.split`、`agrees_three`、`kernel`、`rank_cycle` 核查一般阶数 | 双误差的下界是正文的子式证明。未将 AM–GM 与选子式全部接入 Lean |
| 3.6–3.10 模谱与双误差几何价格 | 无本地一般定理 | 模秩纸面。模系统及一般双误差使用 ATG 定理 5.8、8.1、1.1 |
| 3.11–3.15 相关、过筛、两种配对 | `Pairing.sign_average`、`mixed_pairings`、`unsigned_experiment`。`Geometry.cost_min` 用于指数 | 相关界沿 ATG 定理 8.3，由双误差输入及纸面证明导出。指定控制位的联合概率界用 Cauchy |
| 3.16–3.18 两支各秩一 | `Pairing.signed_identity`、`signed_experiment`、`block_bound`、`sum_bound`，`Frontier.short_block`、`upper`、`attain` | 一般复矩阵投影、迹估计及双向界完整证明在正文。Lean 的标量不等式以块估计为前提，等号构造用指定的内积，不负责证明任意仪器模型 |
| 4.1–4.3 局部域 | `LocalPlaces.pell_norm`、`lift`、`lift_digits`、`norm34` | 基扩张的局部分解为数论输入。一般局部域与高度未形式化 |
| 4.4–4.8 变分、读数与滤波 | `Renyi.uniform`、`normalized`、`filter`、`temperature` | 比较系统存在性用 Adelic 定理 A.1。SVD 到读数在纸面，归一化恒等式在任意有限个正奇异值上核查 |
| 4.9–4.13 整数矩阵加强式与更多指标 | `Renyi.matrix_product` 从总子式估计推出加强式，`hadamard_bound` 核查具体熵界 | 各阶子式、有限素位归并在正文证明。保留其他指标的结果使用 Adelic A10。小装置只展示一个步骤 |
| 4.14–4.19 过滤与位移 | 两个方向的有限例用纸面演算 | 共同基构造、体积极限、分层恒等式在正文。Hodge 网格引用 Adelic G8–G10 |
| 4.20–4.22 剪切与传递 | `LocalPlaces.shear_fibre`、`fibreEquiv`、`fibre_size` 核查任意宽度完整读数的原像 | 条件熵、高位读数和尺度极限纸面。算术传递用 Adelic 定理 H.1，全套假设见章末查用页 |
| 5.1–5.3 删点路径、算术作用 | `Periods.dual_action`、`kummer_order`、`gaussian_thirteen` 和 `ThreeTables.lift_quadratic` | 相对同调、Kummer 实现、有限 Galois 理论和延拓、Mono 定理 7.3 另列为输入。两个参数的闭包在正文求出 |
| 5.4–5.7 与 5.16 单摆 | `Periods.legendre_cancel`、`legendre_det`、`recover`、`picard_fuchs`、`legendre_shift`、`discriminant`、`pendulum` | 积分、收敛、曲线比较与四数独立性推导在正文。后者依赖 CM 的整性、开像结果、Mono 轨道界 |
| 5.8–5.10 多重 zeta 与 KZ | `Periods.shuffle_four`、`shuffle_five`、`dimension_prefix` | 有限列举核查词数。迭代积分、级数和正则化采用纸面论证。独立性与基来自 Odd |
| 5.11–5.15 逼近与等待 | `Periods.probability_test`、`steps` 核查前四档，整数程序查十档 | 子空间定理的整数版取自 Family 382。排除无穷子列、清分母、对数极限在正文。上游未在本机重新构建 |
| A.1–A.6 三实验室 | `ThreeSites` 中的条件分支、测量概率、奇偶变换、割秩和反向排除 | 一般实验与态转换解释在纸面 |
| A.7–A.12 码态和陷阱 | `BlockRank.factor`、`rank_blocks`、`subgroup_rectangular`、`left_rank`、`right_rank`、`log_gap`、`range_three` | 由有限子群到两组商标号的计数在纸面。一般码价格使用 ATG 附录 A |

### 独立复算的分工

- `checks/check_foundations.py` 用非交换整数块乘法核查七乘积，用直接最小二乘对照分块投影。含复数、重合方向、维数一、极值块；采样不替代证明。
- 对整数矩阵，从所有子式的最大公因子读有限位指数，另从实 SVD 算 Rényi 熵。最高位剪切习题用条件分布直接枚举，含剪切被模数消掉的情形。
- 第二条椭圆路径直接对含根号的积分做高精度求积，另用特殊函数求值。相位表逐步检查整数不等式至 102281，第一个越线点再用反三角函数核对。相同算法的两次执行不算两条独立证据。
- 另一套审读记录在 [reviews](../reviews/) 和 [专题复核](claude-deep/)。复核人已经接触证明的部分按同稿复核看待。
