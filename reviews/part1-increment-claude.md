# 第一编增量审读（Claude 日常会话）

- **对象**：
  - `e8d9513` 的 `chapters/guide/pairing.tex`（第三章课后补充）；
  - `81ed6b1`、`e3736d9` 的 Lean 模块 Cycle、Pairing、Frontier、LocalPlaces、Renyi、Periods；
  - 合订本 `book.tex`。
- **结论**：pairing.tex 逐式核对全部通过。六个 Lean 模块构建通过，抽查的 16 条定理只用标准公理。合订本在我的 scratch 里连编三次无警告，共 119 页，与 `output/pdf/book.pdf` 页数一致。第五章的 S1（记号）、S2（初读可跳过）已落实。只有两条小建议（L1、L2），不影响内容。

## pairing.tex（全部通过）

### 四比特例子

- 逐项展开：2U、2V 各四项及其符号，U+V=Ŷ。
- p=1/4，F=1；通过两道测量的概率仍为 1/4，恰好饱和 pF≤1/D。
- 图中各格的位置与符号核对无误。
- 图注"中间这张表有四个非零奇异值，按 AD|CB 重排后只有一个"成立：V 的四个非零格分处不同的行和列。

### 命题 onepair

- d₁=1 的情形归结为单路径的投影界，(1,3) 的最优值为 2/3。
- 第一步：固定 A、B 与 c 后，X_c 取遍 𝒰+𝒱；Cauchy 不等式。
- 第二步：
  - ⟨u_i,u_j⟩=δ_ij，⟨u_i,v_j⟩=l_j†A†Br_i=s_iδ_ij，共轭约定在第一项；
  - u_i 张成 𝒰，v_i 张成 𝒱，各块互相正交；
  - u±v 互相正交，模方为 2(1±s)。
- 第三步：
  - ⟨Y_c,u_i⟩=x_i(c)，⟨Y_c,v_i⟩=y_i(c)；块投影的两项；
  - M_c 秩不超过 2，其迹为 x(c)−y(c)；|tr M|²≤2‖M‖²，对 c 求和得式 (trace-small)。
- 第四步：
  - 1/(1−s)=1+s/(1−s)；平行四边形恒等式；
  - Σp_i=2；Σs_i≤1 由 Cauchy 不等式得到。

### 命题 pfcurve

- 与我在 `reviews/one-branch-pair-curve-claude.md` 中复核的一致。
- 新增"两维不等时，目标按两种割都有 D 个相等的 Schmidt 系数"：Y 在两种割下都是 D 阶置换矩阵，成立。
- 两段的 p(r) 和显式 r 无误。

### 图与段落

- 曲线 F=min(1, 1/(4p))；"全取正号"的点 (3/4, 1/3) 正是例 twodimers，落在 pF=1/4 上。
- 随机选路时，保真度为两条重叠的加权平均，仍至多 1/D。
- 多结果合并不在本命题范围内，这句话已写明。
- 与几何方法对照：秩一时 c(0)=√2−1，与深度会话的数字一致。

## Lean 抽查

- **构建**：`lake build` 成功。`lake build ATGNotes.LocalPlaces` 也成功（见 L1）。
- **公理审计**：16 条定理只用 propext、Classical.choice、Quot.sound 的子集。脚本为 `C:/Users/hydro/AppData/Local/Temp/claude/s/492481016886/scratchpad/leancheck/AxiomAudit3.lean`，审计范围：
  - Pairing：signed_identity、signed_experiment、block_bound、sum_bound；
  - Frontier：short_block、attain；
  - Cycle：rank_cycle；
  - LocalPlaces：table、pell_norm、fibre_size；
  - Renyi：normalized、matrix_product；
  - Periods：kummer_order、gaussian_thirteen、shuffle_five、steps。
- **禁用结构**：全目录没有 sorry、admit、axiom、native_decide、implemented_by。`steps` 用的是 `decide +kernel`，审计只显示 propext。

### 陈述与正文是否相符

| 模块 | 正文 | 判断 |
| --- | --- | --- |
| Cycle.rank_cycle | 第三章 r×r 循环矩阵秩 r−1 | 对任意 n 成立，只需 u·t=1；`agrees_three` 把它接回 ThreeTables |
| Pairing.signed_identity / signed_experiment | 四比特例子 | 一致，⟨horiz,singlets⟩=−2，归一后为 −1/2 |
| Pairing.block_bound | 原来的长证明的标量步骤 | 正文已改用迹简证，这条作为原证明的记录保留，符合你的安排。式中 hc、hr 是手推出来的前提 |
| Frontier.short_block | 第四步 f≤p+2s | 一致；s=1 时 Lean 的 v/0=0 正好对应"第二项不写" |
| Frontier.attain | 命题 pfcurve 的构造 | 只在 Gram 模型里证明（给定 ‖U‖=‖V‖=1、⟨U,V⟩=2/k−1、两个重叠各 1/√D）。readingnote 写的"给定内积后的整条等号构造"如实 |
| LocalPlaces | 第四章的局部读数、提升、Pell、剪切原像 | 一致。fibre_size 给出显式双射，比"等概率"更强 |
| Renyi.matrix_product | 式 (matrixproduct) | 子式估计作为前提 `minor`，readingnote 已写明 |
| Periods | 第五章的有限算例 | 一致。steps 只到 k≤4（q≤61），大 q 仍靠 Python 复算 |

## 建议

**L1　LocalPlaces 不在根导入里。** `lean/ATGNotes.lean` 只导入了 11 个模块，缺 LocalPlaces。`lake build` 默认只构建根及其依赖，所以以后改动 LocalPlaces 时，从根构建查不出它的错误。它现在能编译，是因为单独构建过。建议在根文件补一行 `public import ATGNotes.LocalPlaces`。

**L2　Periods.sunrise 暂无正文对应。** j(125/189) 的定理在第 1–5 章正文里没有引用。若是给后面章节（日出图？）准备的，留着无妨，到时在 readingnote 里写上对应的式子即可。
