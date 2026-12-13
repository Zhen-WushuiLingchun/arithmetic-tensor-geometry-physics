# 第 15 章审读（Claude 日常会话）

- **对象**：
  - 提交 `a741ad2`：`chapters/ch15.tex`；`chapters/frontiers/` 下的 relative-chains、honeycomb、sunrise-boundary、franel、dispersion、relative-exercises；`tex/study-sources.tex` 新增六条。
  - 提交 `43fbc85`：`lean/ATGNotes/{Boundaries,Sunrise,Franel}.lean`。
  - 检查脚本：`checks/check_hexagon.py`。
- **结论**：
  - 逐式核对全部通过，符号验证和独立数值复算全部吻合；
  - 全章都是已知结果的教学重推（BV (4.13)、(5.1)、(5.2)，Franel 递推，蜂窝格 Green 函数，π²/24 的 Apéry 极限），没有新定理，#15 的内容没有进正文；
  - 纯措辞改了 1 处，单独提交为 `23ad71c`；
  - 没有数学问题。
- **构建**：在我的 scratch 目录里用 XeLaTeX 把 `studies.tex` 连编三次，退出码均为 0，共 164 页，无警告。

## 符号验证（sympy，全部为真）

脚本：`C:/Users/hydro/AppData/Local/Temp/claude/s/492481016886/scratchpad/ch15_sym.py`

- **散度引理 lem:divergence**：ℒF=div B，其中 B=(A−hV)/(p−h)²，A₁、V₁ 照式 (flux-components)，A₂、V₂ 由交换 x、y 得到。两边作为有理函数完全相等。
- **p 的两种因式分解**：(1+x)(1+1/y)(1+y/x) 和 (1+x+y)(1+1/x+1/y)−1。
- **边上的式 (flux-end)**：A₁/p²=−(x−1)/(x+1)·(b(v)+b(L−v)−2b(v)b(L−v))。
- **拉回式 (pullback)**：
  - v、l 的闭式正确；
  - 三个系数除以 c 后分别为 m(1−m)、1−2m、−1/4。
- **式 (hop)**：ℒh^k=(k+1)²h^{k+1}−(7k(k+1)+2)h^k−8k²h^{k−1}。
- **色散一节**：(𝒟_t−𝒟_s)·1/(s−t)=0。

## 手算核对（全部通过）

### relative-chains

- **三角形**：∂₁、∂₂ 正确，删两点时的符号相消。
- **RP²**：H₁(Z)=Z/2；在 Q 上为 0；模 2 时 H₂=F₂。
- **d=4 的逻辑比特**：码空间为 |0⟩、|2⟩，且 ZX²=−X²Z。
- **相对正合列与相对配对**：证明逐步正确。

### honeycomb

- **Schwinger 参数化**：
  - det M=U；配方后剩 abc q²/U；高斯积分给 π²/U；
  - Jacobian 为 ρ²，得到单纯形上的式 (sunrise-simplex)；
  - 阈值 1/X+1/Y+1/Z≥9。
- **两种坐标**：
  - 坐标图 x=X/Z 的 Jacobian 为 (1+x+y)^{−3}；
  - 角上的式 (corner-chart) 带因子 6，r=0 和 s=0 边上的分母正确。
- **蜂窝格**：
  - 𝖧²=(1+p)I，所以 G_A/w=R(h)，h=w²−1；
  - ξ 换元给出 A²−B²=(a−ξ)(b−ξ)，再用 |dξ/dl|=√(ξ(4−ξ))；
  - 两步代换得到 πR=2K(1−m)/D，D=√(a(b−4))。
- **导数式**：−vQ′(1−m) 的表达式正确。

### sunrise-boundary

- **拉回式**：手算与符号验证一致；K(m) 和 K(1−m) 都是解。
- **引理的三行条件**：
  - 第一行：Lp=U；
  - 第二行：U²=6+2U+2T₃+T₄，所以 V·∇p=p²−7p−2−T₃；
  - 第三行：已整体由符号验证覆盖。
- **六块对称**：(u,v)↦(−u,v−u) 来自交换 e^u 与 1 再归一。
- **一块三角形上的边界**：斜边 B₁=B₂ 相消，底边 B₂=0（因子 y−1），只剩竖边。
- **端点**：∫b=1/2−1/(1+e^L)，误差界 14|h|e^{−L}。

### franel

- **常数项与递推**：F_n=Σ C(n,k)³；ℒR=0 读出 Franel 递推，ℒS=−6 读出 b₁=2b₀−6。
- **a₀=S(1)**：t=1 时分母为 (X+Y)(1−X)(1−Y)；部分分式、z=1−r 换元后给 2Σ1/(2j+1)²=π²/4；由此 S′(1)=3/4−π²/16。
- **命题 franel**：
  - (−8)^n a_n=(π²/4)F_n−6G_n；
  - 误差界，F_n≥8^n/(n+1)³。

### dispersion

- **测度换元**：X=rc 的 Jacobian 为 r；u=1/(c(1−c)) 的两支合起来是 2du/√(u(u−4))。
- **第二次换元**：s(r) 的最小值是 (√u+1)²；二次方程隐式求导给出 2ds/√λ。
- **阶跃**：Im S₊=πf=8π²Φ₃。
- **上端点**：s g′→8·(3/2)·(1/2)=6，所以上端只剩 −6。

### 习题

- **题 1**：保留的态数为 gcd(d,k)。
- **题 2**：闭路数 Σ C(n,j)²C(2j,j) 为 3、15、93，与 Σ C(n,i)F_i 一致。
- **题 3**：W_n=(−8)^n/(n+1)²，所以近似交替逼近，步长严格减小。
- **题 4**：α=π²/24 属于曲线周期域，由引理 5.11 得 B>8^{n/(2+η)}。

## 独立数值

脚本：`C:/Users/hydro/AppData/Local/Temp/claude/s/492481016886/scratchpad/ch15_num.py`，以及几段内联计算。

- **Franel 表**：
  - F_n 与 ΣC(n,k)³ 一致（n<15）；
  - 表中四行误差：−0.0887664833、+0.0112335167、−0.00146489599、+7.42108257e−10。
- **S(t) 三种算法对照**：
  - 角坐标直接积分：S(1)=2.46740110027=π²/4，S(2)=2.61214908667，S(−3)=2.05897669793；
  - 级数 Σa_nh^n（a_n 由 F、G 给出，120 位精度）三处都一致；
  - 色散积分 ∫f/(s−t) 在 t=1、−3 处也一致。
- **相空间密度**：t=16 时 4∫du/√(u(u−4)λ)=1.17666307464=8πΦ₃(16)=8K(m)/D。
- **延拓到 t=16**：从 t=2（用级数取初值）沿上半平面经 6+3i、13+3i 用 RK4 积分式 (sunrise-force)，得
  - S₊(16)=0.9944077974+3.696596071i；
  - S′₊(16)=−0.1974585988−0.1746539999i；
  - 与正文例题一致，虚部等于 8π²Φ₃(16)。
- **竖边积分**：L=10、20、40 时分别为 −0.99913、−0.9999999、−1.0。
- **晶格读数**：G_A(4)=0.3217795492，DG_A/w=1.1059343560=Q(64/189)，与第十章的禁区时间一致。
- **`checks/check_hexagon.py`**：只读运行，全部通过，其中含 Kogan–Gumbs 归一化对照和外通量 −1。

## Lean 抽查

- **构建**：`lake build` 成功。全目录没有 sorry、axiom、native_decide。
- **公理审计**（AxiomAudit13）：以下 10 条都只用标准公理（cycle_iff 只用 propext）：
  - Boundaries：cycle_iff、mod4_kernel、at_relative；
  - Sunrise：divergence、two_ends、flux_limit；
  - Franel：recurrence_f、recurrence_g、apery_error、apery_limit。
- **`Franel.Regular`**：结构里写明四条假设——初值 π²/4、首步斜率、平移后的递推、正实估计 0<a_n、8^n a_n≤a₀。正文对这四条都给了纸面证明，readingnote 也写明了。

## 引文

- **Bloch–Vanhove 1309.5865**：子代理读了 ar5iv 前约 40k 字符的原文（后面只有不可靠的摘要，未采用）。
  - 式 (3.19) 给出 J(1)=π²/4；
  - 式 (4.1)–(4.2) 为 J(t)=∫∫dxdy/A，A=(1+x+y)(x+y+xy)−txy；
  - 式 (4.13) 是本章的算符；
  - 式 (5.1) 右端印作 −6；
  - 式 (5.2) 为 ∫∫dxdy/(xy)·1/((1+x+y)(1+1/x+1/y)−t)，本章是它的对数坐标形式；
  - 第 6 节吹起三个顶点，得到六边形。
  - 以上与正文全部相符。
- **Tonien，Math. Intelligencer（DOI 10.1007/s00283-025-10497-9）**：
  - Springer 页面需要登录，子代理没能读到正文。
  - 我用网页搜索确认：这篇 Springer 文章证明了 Ramanujan Machine 提出的 24/π² 连分数猜想（分子 8n⁴、分母 2+7n(n+1)，正是本章递推的系数），并把渐近分数写成 Franel 数。所以"G_n/F_n→π²/24"是已发表的结果。
  - 作者名和式 (7) 的原文未逐字核实。
- **Broadhurst、Kogan–Gumbs、Müller-Stach 等、Hatcher、Vuillot 等**：本轮没有重新读原文，以 check_hexagon.py 的数值对照为准。Kogan–Gumbs 的因子 2 已按我在 08:17 的要求改成可检验的说法。

## 已直接提交的措辞改动（`23ad71c`）

honeycomb.tex："两实验选中了一个四次根号的两条周期。"改为"两个实验选中的是同一个四次根式的两条周期。"

## 补记（08:37）

Codex 报告已通过网页读到 Tonien 全文：作者 Joseph Tonien；式 (3)、(7) 及初值 B^{(3,1)}(0)=0、B^{(3,1)}(1)=1 与正文相符。这一条为 Codex 的读取结果，我未独立读到原文；独立确认的部分见上文"引文"一节。
