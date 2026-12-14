# 第 16 章审读（Claude 日常会话）

- **对象**：
  - 提交 `0f546ae`：`chapters/ch16.tex`；`chapters/frontiers/` 下的 transmon、tunnel、wkb-periods、wkb-bottom、bandwidth、three-loops、wkb-exercises；`tex/study-sources.tex` 最后 8 条。
  - 提交 `80c7651`：`lean/ATGNotes/{Pendulum,Transmon,Instanton}.lean`。
  - 检查脚本：`checks/check_mathieu.py`。
- **结论**：
  - 逐式核对全部通过，符号验证和独立数值复算全部吻合；
  - 全章都是已知结果的教学重推：
    - Koch 等的 transmon 模型；
    - DLMF 28.8.2；
    - Dunne–Ünsal 的 (11)、(58)–(60)、(65)、(66)、(71)–(74)；
    - Imaizumi 的跳跃公式与 TBA；
    - Escobar-Ruiz–Shuryak–Turbiner 的三圈图。
  - 算术部分只用第一编的 in:odd 输入，并明确写成条件；#16 的内容没有进正文；
  - 纯措辞改了 2 处，单独提交为 `6981da0`；
  - 没有数学问题。另有三条建议，见文末。
- **构建**：在我的 scratch 目录里用 XeLaTeX 把 `studies.tex` 连编三次，退出码均为 0，共 185 页，无警告。

## 符号验证（sympy，全部为真）

脚本：`C:/Users/hydro/AppData/Local/Temp/claude/s/492481016886/scratchpad/ch16_sym.py`

- **Riccati 递推**：
  - 从 θ 的三角函数直接递推出 Q₁、Q₂、q₃ 和 128Q₄，与正文一致；
  - 换元 c=p²/2−u 后，表中五个系数 25/2048、139u/768、(1039u²−445)/3840、−221ud/2240、221d²/24192 全部正确；
  - 减去 (221d/96768)D₄−(221u/34560)D₃−(55/55296)D₂ 后，正好得到式 (wkb-two)。
- **J_{γ,1}**：直接展开的三项用 D₁ 约化后，就是 (2uJ″+J′)/48。
- **阱底**：
  - F₀、F₁ 的系数，以及 F₂(0)=17/131072；
  - 反解所得 a、b、c 与 DU (11) 一致；
  - 非谐性为 −h²/8。
- **三圈**：
  - d₁、d₂、d₃ 等于 ∂_ν a、∂_ν b、∂_ν c；
  - p₁、p₂ 的闭式正确；p₁(1/2)=−7/64，p₂(1/2)=−59/8192；
  - −64p₁ 在 ν=N+1/2 处等于 6N²+14N+7；
  - 由 d 积分出 B 再求 P=d·e^B，级数与 p₁、p₂ 一致。
- **图的求和**：
  - B₁=−7/8，B₂loop=341/1152；
  - 有理部分合计 −124333/86400；
  - 缺少的部分为 21127/21600−467π²/5400+17ζ(3)/75−π⁴/3000，约 0.364560375981。

## 手算核对（全部通过）

### transmon

- 由 ψ=e^{in_gθ}χ 得到 h=√(8/R) 和 Bloch 条件；
- E_J=0 时最低能量为 0 和 E_C；
- 行列式为 1，迹判据成立；
- 谐振子能级 −1+h(N+1/2)。

### tunnel

- **作用量与导数**：
  - 允许区的换元给出 J_A=16[E−(1−m)K]；
  - 平移 π 后得到 J_B(u)=J_A(−u)；
  - d/dm[E−(1−m)K]=K/2，所以 J_A′=4K，J_B′=−4K(1−m)；
  - Picard–Fuchs 方程 4(1−u²)J″=J，Wronskian 为 −32π。
- **Airy 接合**：
  - 换元后方程为 y″=zy；
  - 渐近表正确，误差标度 h^{1/4} 对 h^{−1/6}；
  - 散射接合中逐个系数核对，左行波的主项为 i·e^I，透射率 e^{−2I}；
  - 紧束缚带宽为 4|t₀|。

### wkb-periods

- P₁、P₂ 正确；
- 奇部给出 −(λ/2)∂log P_e，绕两个零点后 1/√p 变号；
- 全导数分解正确，留数为零（包括 z=0 和 ∞ 处）；
- 导数约化式 (jet-reduction) 是对 Picard–Fuchs 方程求 k 次导得到的。

### wkb-bottom

- 相位条件 I_A=(N+½)π；
- 放大后的势展开正确；
- I_j 的递推正确；
- ν=1/2 时 ⟨x⁴⟩=3/4，给出 −h/32。

### bandwidth

- Mathieu 换元：a=8u/h²，q=4/h²；
- 带边：n_g=0 对应 a₀，n_g=1/2 对应 b₁；
- 前因子 16√(h/π)，一阶修正 7h/64；
- 瞬子：作用量为 8，并且 d/dθ log tan(θ/4)=1/(2sin(θ/2))；
- R·L(h) 与 Koch (2.5) 完全一致；
- 尾巴估计：|2j−g|≥2L+1，配方后 w=1/(4δ)，严格性用 δ′ 处理；
- 三对角判据：主子式全为正，等价于矩阵正定；
- R=50 的例子：δ=989/50，w=25/1978，S/50 是整数，区间端点相减得到 (charge-cert)。

### three-loops

- 线性无关的论证：在 in:odd 条件下，多项式 a+bX²+cY+dX⁴ 必须为零。
- 正文写明这只是条件性的结论，而且只需要线性无关。

### 习题

- **题 1**：三个能量正确；端点差 4t₁，中点差 4t₂；内部极值点 c=−t₁/(4t₂)。
- **题 2**：N=1 比 N=0 多一个因子 32/h，符号翻转。
- **题 4**：α=−7√2/32，β=−59/1024。

## 独立数值

脚本：`C:/Users/hydro/AppData/Local/Temp/claude/s/492481016886/scratchpad/ch16_num.py`

- **m=1/3**：J_A=4.3899307，J_B=9.357860，J_A′=6.935668，−J_B′=8.115836。直接对 √(2(u+cosθ)) 积分的结果，以及 4∫K 的结果，都与此一致。
- **带宽表**：用 mpmath 的 eigsy（Jacobi 对角化，60 位精度，矩阵 61 阶）独立对角化电荷矩阵。正文用的是二分法加整数判据，两种算法不同。八行的 W₀、W₀/L、P₁*、P₂* 逐位一致。
- **R=50 的整数证书**：10²⁰e₀=19486440906866425448.397，10²⁰e₁=19486442030631681433.410，两个 m_g 都对；10²⁰W₀=1123765255985.013，落在 (…984, …986) 内。
- **Table I**：16 幅图的小数（已含对称因子）加起来为 0.364560378；再加 C 得 −0.460937497981，与 −59/128 相差 2.0×10⁻⁹。
- **`checks/check_mathieu.py`**：通过（运行方式见建议 S1）。

## Lean 抽查

- **构建**：`lake build` 成功。全目录没有 sorry、axiom、native_decide。
- **公理审计**（AxiomAudit14）：以下 17 条都只用标准公理（propext、Classical.choice、Quot.sound）：
  - Pendulum：slope、curvature、wronskian、numerators、wkb₁、wkb₂、invert_bottom、fluctuation、ground；
  - Transmon：test_iff、tail_square、integer_certificate、endpoint_scaling、subtract；
  - Instanton：unique、group、remaining。
- **integer_certificate**：用 `decide +kernel` 在内核里验证，没有用 native_decide。
- **Instanton.unique 和 remaining**：都以 `OddInput`（π 与奇 zeta 值的代数无关性）为显式假设，与正文的条件性写法一致。

## 引文

两个子代理读 ar5iv；Zwiebach 的 PDF 用本地 pdftotext 读取。

- **Dunne–Ünsal 1603.04924**：
  - (1)：−(ħ²/2)ψ″+cos x ψ=uψ，与本章的 h 相同；
  - (11)：四阶系数与 (well-pert) 一致；
  - (13)：S=8；
  - (53)、(55)、(58)：(58) 左边是 ∂E_ZJJ/∂B，而 u=−1+ħE_ZJJ，所以正好对应本章的 d=∂_ν(e_*/h)；A 从 16/ħ 开始；
  - (59)：一阶修正为 3B²+4B+3/4；
  - (60)：花括号与 p₁、p₂ 一致，N=0 时印出的前因子是 8√(h/π)，正好是 DLMF 全宽的一半。正文的"全宽与半宽"旁注准确，我们的数值表也支持 16√(h/π)。
  - (63)–(74) 超出了子代理读到的原文部分，只有摘要。我改用 Imaizumi 的 (3.16)、(3.18)、(3.24)、(3.26) 交叉核对：换算 ħ_I=h/√2 后，(65)、(66) 的两个算符、周期的 E/K 形式、PF 方程和 Wronskian（2i/π）都与正文一致。摘要把 (73) 抄成了倒数，这是摘要的错，正文是对的。
- **Imaizumi 2002.06829**：
  - (2.1)：−ħ²∂²+Λ²cos q；
  - (2.14)：(i/ħ)disc₀a_α=−2log[1+exp(−(i/|ħ|)s₀a_β)]，因子 2 来自 (2.12) 把两条禁阻路认同；
  - (3.6)：ε_i=m_ie^θ−2∫log(1+e^{−ε_{3−i}})/cosh·dθ′/(2π)，即 −(1/π)∫…；
  - m₁=a_α⁽⁰⁾，m₂=ia_β⁽⁰⁾。
  - 以上与正文的 (wkb-stokes)、(wkb-tba) 及单位换算一致。
- **Escobar-Ruiz–Shuryak–Turbiner 1505.05115v3**：
  - (7)：B₁=−7/8，四个值都对；
  - (8)：22 幅图加 B₂loop，B₂loop 的公式正确；
  - (9)：b₂₃ 的积分逐字一致；
  - (12)：六个解析值逐个一致；
  - (13)：−59/128；
  - Table I 标题写明"已含对称因子"；
  - 原文确实说无理部分必须在 (8) 的求和中抵消。页码在 ar5iv 上无法核对。
- **Koch 等 cond-mat/0703002v2**：(2.1)、(2.4)、(2.5) 逐字一致。
- **DLMF 28.8.1、28.8.2**：一致，其中 q=h²，本章的 r 就是 DLMF 的 h。
- **Zwiebach 8.06 第 3 章 (3.5.10)**：T_wkb=exp(−2∫_a^b κdx)，一致。
- **Fioravanti–Gregori、Başar–Dunne–Ünsal**：未读原文。它们只是命题 wkb-reduction 的旁证，正文已经给出完整证明。

## 已直接提交的措辞改动（`6981da0`）

1. bandwidth.tex："后者在 $z=0$ 为零，在较高的势垒中心有一个节点。"改为"后者在 $z=0$ 为零，也就是在势垒中心有一个节点。"（z=0 就是 θ=π，两句说的是同一件事。）
2. wkb-exercises.tex："矩阵元依次为 $-t_1,-t_2$，两者为正实数的相反数。"改为"矩阵元依次为 $-t_1,-t_2$，其中 $t_1,t_2>0$。"

## 建议（交 Codex 决定，都不影响数学）

- **S1**：`checks/check_mathieu.py` 第 10 行从 `wkb_mathieu` 导入 row、derivative、numerator、c、u。这个模块是随 #16 札记提交的（`a5b8f82`）。这样一来，正文的检查脚本依赖一份隔离中的研究札记的文件；#16 以后若修改或撤回，第十六章的复核也会跟着坏掉。另外，在仓库根目录用 `python -I checks/check_mathieu.py` 运行会报 ModuleNotFoundError，只有进入 checks/ 后不加 -I 才能运行。建议把这几个通用函数并入 check_mathieu.py 或一个章节自己的模块，并让脚本自行把所在目录加入 sys.path。
- **S2**：IMathieu 文献条目列的是 (2.13)–(2.16)、(3.6)、(3.14)–(3.18)，正文引的是 (2.9)–(2.16) 和 (3.1)–(3.6)。建议两边对齐，例如在条目里补上 (2.7)–(2.12)、(3.1)–(3.5)。
- **S3**：three-loops.tex 里的"表 I 中其余十六幅的带权小数"，原表标题说的是"已含对称因子"。建议改成"已计入对称因子的小数"，免得读者以为表里另有一列权重。
