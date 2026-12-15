# V　规范约束、拓扑序与量子纠错

[章级提纲](outline.md) · [篇级骨架](skeleton.md) · [文献图谱](references.md) · 待所有者审定

先从一个可翻转的边比特讲规范约束。篇首随图引入链复形和同调，紧接着用局域不可区分与依拓扑而变的简并说明这里的拓扑序。固定图上的纠缠、对整个码空间的纠错和张量的谱价格分别计算。

<a id="v1"></a>

## V.1　格点规范场与约束复形

- **先修**　I.2、III.1。II.2 的约化作为对照。
- **目标**　区分物理约束和对同一配置的重复描述。
- **读者路径**　先在一块方格上放二值边变量，沿边走一圈测通量，翻动某个顶点相邻的所有边。逐边验明通量不变，再画顶点、边、面三个向量空间。
- **核心结果与性质**　已知。取 $\mathbb F_2$ 系数，$\partial_1\partial_2=0$，对偶有 $d_1d_0=0$。平直联络模顶点变换由 $\ker d_1/\mathrm{im}\,d_0$ 描述。Hamiltonian 中带能量代价的星算子与硬性施加的 Gauss 约束须分清。
- **算例**　单个填满的方格，四顶点四边一面，$\mathrm{rank}\,d_0=3$，$\mathrm{rank}\,d_1=1$，商的维数为 0。拿走面而保留边，出现一个独立环。用 $\pm1$ 的 Wilson 环路区分两类。
- **撤去工具**　初等同调给全部计数。局域数据模等价关系的形式不自动产生 ATG 谱点。连续 Maxwell 场的散度约束作为本章末的物理对照。
- **文献**　[Kitaev，式 (1)–(5) 与 PDF p.8](https://arxiv.org/pdf/quant-ph/9707021#page=8)。[Hatcher，Algebraic Topology，例 2.36](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=150)。
- **旧稿**　第 8 章 `EdgeCode`、第 15 章 `Boundaries`，`check_codes.py`、`check_hexagon.py`。

<a id="v2"></a>

## V.2　环面码、边界与系数群

- **先修**　V.1。
- **目标**　把闭弦、局域稳定子和不可收缩的逻辑操作放在同一张图上。
- **读者路径**　开弦的两端翻转两项检查。让两端相遇，看留下的闭弦能否逐面消掉。把星和面写成相互对易的 Pauli 积，再引入 CSS 码与小区域的不可区分性。
- **核心结果与性质**　已知。$\partial_2=H_Z^\top,\partial_1=H_X$ 的约定下，逻辑 Z 型算符由 $H_1$ 标记。环面有两个逻辑比特。开边界时弦端可落在哪里由边界条件指定。局部不可区分本身不足以证明任意扰动下稳定。
- **算例**　$3\times3$ 周期方格有 18 条边、8 个独立星检验和 8 个独立面检验，余 2 比特。对照 Bravyi–Kitaev 图 2 的平面码，18 条边、9 个独立星检验和 8 个独立面检验，余 1 比特。选读把透镜空间 $L(8,1)$ 的胞腔微分 8 分别模 2、3，算 $H_1$ 维数 1 与 0，解释为何无法从模 2 维数读出幂次 3。
- **撤去工具**　链复形足够。挠群的素数分解提供换系数的信息，与张量跨位比较的输入不同。
- **文献**　[Kitaev，pp.2–6](https://arxiv.org/pdf/quant-ph/9707021#page=2)，[Bravyi–Kitaev，图 2、pp.3–4](https://arxiv.org/pdf/quant-ph/9811052#page=3)，[Cowtan 等，附录 A.2](https://arxiv.org/pdf/2503.05003#page=33)。[Hatcher，例 2.43、定理 3A.3](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=153)。
- **旧稿**　第 8、15 章 `EdgeCode`、`Boundaries`，`check_codes.py`、`check_hexagon.py`。透镜空间的胞腔选择重新审。

<a id="v3"></a>

## V.3　码态的割熵与边界修正

- **先修**　V.1、I.3。
- **目标**　由边上的等幅叠加求约化谱，说明少掉的一比特来自哪一条全局关系。
- **读者路径**　固定连通图上星翻转生成的一个扇区，先问切开后两边共享哪些顶点值。把同一边界标号的振幅排成矩形块，再与泛用的规范场区域分解比较。
- **核心结果与性质**　已知输入加直接推论。取梯度码 $C=\mathrm{im}\,d_0$。非零 Schmidt 权重相等。非空两侧删孤点后分别有 $p,q$ 个分支，共用 $b$ 个顶点，割熵为 $b+1-p-q$ 比特。两侧都连通才简化为 $b-1$。
- **算例**　四边回路取两条邻边，$b=2,p=q=1$，得 1 比特。取一对对边，$b=4,p=q=2$，仍为 1 比特。列出八个偶校验码字复算。把边界计数与一般格点规范场的扇区内熵对照。
- **撤去工具**　群态分块与图秩足够。不把每一项常数修正都解释成普适拓扑纠缠熵。V.4 才需要把所有方向的割变成共同价格。
- **文献**　[Hamma–Ionicioiu–Zanardi，定理 1，p.3](https://arxiv.org/pdf/quant-ph/0409073#page=3)。[Donnelly，式 (32)、(34)](https://arxiv.org/pdf/1109.0036#page=4) 的扩展 Hilbert 空间约定。
- **旧稿**　第 8 章 `EdgeCode` 的 `cut`、`shared_boundary` 与 `check_codes.py`。

<a id="v4"></a>

## V.4　开网格的高斯割公式

- **先修**　V.3、IV.4。
- **目标**　说明怎样从指数多项振幅直接算出全平面价格。
- **读者路径**　把每条边的量子比特放在边中点，改变横纵间距，考虑移动直线划出的所有分区。先证明任一非平凡截线两侧的边分别连通。读者能认出 V.3 的常数修正后再作积分。
- **核心结果与性质**　已知。ATG A.1 对有限阿贝尔码及陪集给所有全空间普通谱系统共同的高斯割积分。直接推论。开矩形网格令 $N_v$ 为顶点相邻的边中点，$N$ 为全部中点。按投影宽度积分得 $\sum_v\Delta(N_v)-\Delta(N)=\sum_{i,j}\sqrt{a_i^2+b_j^2}$，$a_i,b_j$ 为正的相邻间距。
- **算例**　先在宽 3、高 4 的单格算出 5，再算宽 3、5 且高 4 的两格，得到 $5+\sqrt{41}$。最后取每边长 1、每方向 100 个顶点，共 $2^{9999}$ 个非零振幅，只需 $99^2$ 个对角线长度，总价 $9801\sqrt2$。
- **撤去工具**　不用 A.1 也能积出这个几何数值。A.1 证明它确实是所有指定谱系统共同的张量价格。这个数量不等于一般物理测量复杂度。剪掉一个孔后须重验连通性。
- **文献**　[ATG，附录 A 定理 A.1 与式 (A.1)，p.92](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7045)，[ETG，定理 5.3，p.25](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L170)。网格化简另见[旧稿的逐顶点推导](../../chapters/applications/grid.tex)。
- **旧稿**　第 8 章 `EdgeCode`、`check_codes.py`。把平面几何推导和有限图的计数复核分开。

<a id="v5"></a>

## V.5　擦除恢复与访问次序

- **先修**　III.1、I.3。价格部分另需 V.4。
- **目标**　分开回答给定区域能否解码，和一把移动的直尺记录了哪些区域。
- **读者路径**　用最大纠缠参考代替未知输入。先在幸存站做线性可逆解码，检查被擦除站与参考解耦，再按一条直线逐站收集。由过站前后的两段长度推导斜率。
- **核心结果与性质**　已知。精确擦除判据与强次可加性。直接推论。对纯态熵积分，参考位置跨过单站 $j$ 的斜率跳量是 $I(R:j\mid A)$。对 A.1 的复码态它也是谱价格的跳量。重合站只能读出联合跳量。
- **算例**　在 $\mathbb F_3$ 上用 [Q、P 两态及两种顺序](pilots.md)。擦 C 后，Q 从 BD 还原 $s=d-2b$，P 完全丢失。用 B、C、D 顺序画出一模一样的价格曲线，换 C、B、D 顺序再读跳量。
- **撤去工具**　解码、条件互信息和 Lovász 扩展都不靠 ATG。只有将这条曲线认作普通谱系统的共同值才用 A.1。IX 使用独立的恢复判据。
- **文献**　[Cleve–Gottesman–Lo，式 (1)](https://arxiv.org/pdf/quant-ph/9901025#page=1)，[Almheiri–Dong–Harlow，式 (3.12)–(3.14)](https://arxiv.org/pdf/1411.7041v3#page=12)，[Hayden 等，式 (1)](https://arxiv.org/pdf/quant-ph/0304007#page=2)，[Bach，定义 3.1](https://arxiv.org/pdf/1111.6453#page=18)。
- **旧稿**　第 8 章 `Qutrit` 的 `decode`、`gap`，`Lift`、`check_codes.py`。两次序与整线对照的复算记录见试点 b。
