# IV　张量转换、渐近谱与算术比较

[章级提纲](outline.md) · [篇级骨架](skeleton.md) · [文献图谱](references.md) · 待所有者审定

本篇从三方制备出发，依次改变允许的操作、站点的位置、可接受的误差和系数域。ETG 指欧氏张量几何。ATG 处理的一个核心问题是同一张量能否同时满足普通范数逼近和算术整除条件。多处绝对值上的比较另标明所用论文。价格是给操作定界的量，除非另给通信模型，点距不代表真实传输时间。

<a id="iv1"></a>

## IV.1　局域限制、张量秩与退化

- **先修**　III.3。回用 I.2 的矩阵秩。
- **目标**　用资源的输入和输出方向固定秩、子秩与限制的记号。
- **读者路径**　把三站实验的振幅排成一张表。允许各站分别施线性映射，记 $T\succeq U$。复制一套装置用张量积，共同分支标签用分块直和。由先后操作和并用定义态射、复合和幺半积，再忘掉映射细节只留可达性。
- **核心结果与性质**　已知。$R(T)$ 是能供出 $T$ 的最小对角张量大小，$Q(T)$ 是 $T$ 能供出的最大对角张量大小。代数退化允许取极限。直接推论。复数域上 W 的秩为 3、边界秩为 2。
- **算例**　用 III.3 的两项差商作上界。将未归一化 W 按首站切成两片，线性组合矩阵为 $(a,b;b,0)$，行列式 $-b^2$，只有一个非零秩一方向。若张量秩为二，片空间必须含两个独立的秩一方向。再用单割秩排除边界秩一。
- **撤去工具**　普通线性代数够用。趋于极限时系数可发散，无法从边界秩直接读出成功概率。
- **文献**　[ETG，pp.1–3、7](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) 的张量与谱点约定。[ATG，第 16.1 节，pp.75–76](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5645-L5674) 的 Laurent 系数提取。此处只做复数单参数例。
- **旧稿**　第 1 章和实验 A。`ChapterOne` 的 `W_no_two`、`ThreeSites`，`check_foundations.py`。

<a id="iv2"></a>

## IV.2　渐近预序与 Strassen 对偶

- **先修**　IV.1。篇内先教交换半环、预序以及对数增长率。
- **目标**　精确说明在哪种松弛下，一族必要条件合起来也充分。
- **读者路径**　给每份相同实验多配一个公共控制寄存器。记录 $n$ 份共用的标签数和每份额外比特数。从有限不等式取对数极限，才提出如何找齐约束的问题。
- **核心结果与性质**　已知。在 Strassen 预序假设下，允许 $2^{o(n)}$ 个直和标签的渐近限制等价于所有保序、保单位的半环同态逐点比较。先列谱点四条公理，再按预序闭包、分离、乘法性、去掉辅助因子的次序组织证明。
- **算例**　$\langle2\rangle^{\otimes n}$ 供给 $\langle3\rangle^{\otimes m}$。展平给 $3^m\le 2^n$，截取坐标达到 $m=\lfloor n/\log_2 3\rfloor$。再多给 $2^{\lceil\sqrt n\rceil}$ 个标签，极限速率不变。
- **撤去工具**　不需要 ATG。二站矩阵秩已经完备，多站对偶把困难转移到谱点的构造。只找到一族谱点时只用必要方向。
- **文献**　[Wigderson–Zuiddam，2025 稿，例 2.20，定义 3.1、定理 3.22，PDF pp.32、39](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf#page=39) 采用输入在右的记法，和本书换向对照。原始归属见 Strassen，1988。
- **旧稿**　第 1 章对偶证明分步取用。`ThreeSites`、`check_foundations.py` 只检验例题，不能替代分离论证。

<a id="iv3"></a>

## IV.3　纠缠多面体与量子泛函

- **先修**　III.3、IV.2。III.4 供理解极值，非必修。
- **目标**　把 III 的联合局域谱限制转换成可以乘方的数。
- **读者路径**　先从接收者看到的谱求熵。若把滤波后的同一份样本送到所有站，必须用同一个态实现整组边缘谱。先说明为何不能分站各取最大值，再给单站割赋概率权重。
- **核心结果与性质**　已知。有限维复张量在单站二分割权重下，联合谱多面体上的加权熵最大值是下量子泛函的二进对数。上下泛函相等才得到可加、可乘的谱点。优化、谱点性质和 Strassen 对偶分列。
- **算例**　用等权算出 $F(W)=3/2^{2/3}$，$F(\mathrm{GHZ}_2)=2$。故 $n$ 份 W 向 $m$ 份 GHZ 的局域限制满足 $m/n\le h_2(1/3)$。逐站割秩只给 1。让读者指出还有哪一边缺构造。
- **撤去工具**　结论来自已有量子泛函。它精化了割秩上界，还没有给允许任意误差的成功率。
- **文献**　[Walter 等，补充材料定理 1](https://arxiv.org/pdf/1208.0365#page=8)。[Christandl–Vrana–Zuiddam，定义 3.16、式 (25)、定理 3.30、推论 3.31](https://arxiv.org/pdf/1709.07851#page=27)。演算见[试点 c](pilots.md)。
- **旧稿**　第 1 章、实验 A。`ChapterOne`、`ThreeSites` 与 `check_foundations.py` 用于秩的基准。

<a id="iv4"></a>

## IV.4　欧氏谱平坦与共享指标的价格

- **先修**　IV.2。需要概率平均和简单的凸包几何。
- **目标**　正面定义谱平坦的相容性，区分固定有限点集上的一个谱点与整个空间上一致的价格。
- **读者路径**　在一段电缆中插入空站，要求原实验的成本不变。再移动一根线的端点，最后让三个站共用同一标签。按谱点、相容族、距离、插点、整片空间、共享指标的顺序讲。
- **核心结果与性质**　已知。每个正直径有限集 $S$ 用同一个谱点给其上所有张量定价，$H_S=\delta(S)\log_2\varphi_S$。尺度 $\delta(S)$ 先定义为全站共享一个比特的价格。同点指标合并，非零单点张量取 0，零张量取 $-\infty$，二元线价等于距离。对 $I\subset S$，补空站要求 $H_S(T\otimes{\bf1})=H_I(T)$。当 $I$ 有正直径时，等价于 $\varphi_S(T\otimes{\bf1})=\varphi_I(T)^{\delta(I)/\delta(S)}$。用直线反例淘汰相邻割定价法，再讲精确插点与全空间的谱平坦存在定理。最后用 ETG 定理 5.3 确认在整片欧氏空间上 $\delta(S)$ 必等于归一化平均宽度 $\Delta(S)$，从而共享 $d$ 元标签的价格为 $\Delta(S)\log_2 d$。
- **算例**　距离 1 的等边三角形，一个共享比特的价为 $3/2$，三个独立边比特为 3。换到 $0,1,2$，取 $d>1$，两段各放一个 $d$ 元标签再取全站直和。割积分得 $2\log_2(d+1)$，谱点的直和律却给 $\log_2 d+2$。由此否决把割积分直接当作一般构造。
- **撤去工具**　几何增益来自 ETG。相容性约束的是乘过宽度的对数，不能强求不同点集上原始谱点数值相等。V 的码态恰有额外结构。
- **文献**　[ETG，2.1–2.2 节的定义、式 (2.1)–(2.2)，pp.7–8 与定理 1.1、1.2、3.1、5.3，pp.2、3、11、25](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)。[ATG，定理 1.1 的相容式](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L240-L250) 和 [p.7 的直和反例](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L571-L581)。
- **旧稿**　第 1–2 章 `Geometry`、`ThreeTables` 和 `check_foundations.py`。逐段复查旧文中“存在”和“所有系统同值”的量词。

<a id="iv5"></a>

## IV.5　交叉中继的精确资源边界

- **先修**　IV.4。
- **目标**　用同一摆放同时约束两个不同分组，体会几何定价为何能省去逐份搜索。
- **读者路径**　四个端点要得到两条独立线。一台中继按第一种二分承担低秩项，另一台按交叉的二分承担第二项。分别写清哪一台在哪个割付费。保持两项振幅相加，不能把它们改成随机混合。
- **核心结果与性质**　已知。两线的标号数对数分别为 $nt+o(n),nu+o(n)$，$t,u>0$。ETG 的移位构造在特定维数列上达到共同秩指数 $\sqrt{t^2+u^2}$。转到指定维数时，先略放大份数，再投影截断，最后让放大量趋零。
- **算例**　令两线各有三种标号。以交换算子 $S$ 写 $I=S+2P_-$，跨另一割的 $S$ 秩为 1，反对称投影秩为 3。再取两根 $2^n$ 级线，单路指数 2，两路共同指数 $\sqrt2$。小算例只作构造入门。
- **撤去工具**　单割秩不能同时控制两个分组。ETG 给共同下界及匹配构造。没有使用算术传递。实验通过率留到 IV.7。
- **文献**　[ETG，定理 4.1，p.16](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L21-L43) 与[推论 6.2，p.29](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L146-L162)。移位范围严格为 $|\delta|<t^2+u^2$。
- **旧稿**　第 6 章 `Swap`、`Relay`、`check_relay.py`。对照 `chapters/applications/rates.tex` 中指定维数的处理。

<a id="iv6"></a>

## IV.6　有限精度制备与双误差秩界

- **先修**　IV.1。篇内补二进分母、整除、奇异值和子式。
- **目标**　把通常大小和整除性放进同一次近似，辨明各自能掩盖的错误。
- **读者路径**　考虑理想相干复制矩阵。仪器只感知小的均方误差，计算机另用固定分母存储系数并检查模 $2^q$ 的余数。分开写三张表，绝不把整除误差当作小振幅。
- **核心结果与性质**　已知。共享指标积 $Y=Z+G+E$，$2^b Z$ 与 $2^{-q}G$ 逐项为整数，$b\ge0,q\ge1$ 为整数，$\epsilon=\|E\|_F/\|Y\|_F<1$。固定割上 $Y$ 的秩为 $r$，则 $R(Z)\ge(1-\epsilon^2)r[q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})]/(q+b)$。本章安排从子式上下界完整推。
- **算例**　取 $Y=I_2$，$u=2^b$，$b\ge1$。给 $Z$ 对角填 1，右上填 $-u$、左下填 $-1/u$。把两处差分别给 $G,E$，得 $q=b,\epsilon=1/(\sqrt2 u)$。$Z$ 的行列式为零，秩为 1，下界随 $b$ 增大趋于 1。
- **撤去工具**　ATG 定理 2.1 给统一估计，矩阵情形能独立证明。若忽略给定分母，可让很小的误差与很大的整除项恰好抵消行列式，不能照搬单独的范数估计。
- **文献**　[ATG，定理 2.1，PDF p.6](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L474)。对照 [第 5 节定义 5.1，p.12](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) 的渐近模比较，单次矩阵界不等于预序定义。
- **旧稿**　第 3 章 `Cycle`、`ThreeTables` 与 `check_foundations.py`。二阶例算完后再推广到循环矩阵。

<a id="iv7"></a>

## IV.7　张量近似、保真度与后选择

- **先修**　IV.4–IV.6。
- **目标**　解释双误差约束怎样跨过单个矩阵割，并区分条件保真度和单次成功率。
- **读者路径**　同一台交叉中继加一个控制位。一次实验先看是否通过，再在通过样本中投影到目标态。分别记录 $p,F,pF$，由此询问大幅相消后能否重新对准目标。
- **核心结果与性质**　已知。先写模比较和模谱平坦，外引存在性。对共享指标积逐项解释双误差界中的分母位数、整除位数、相对范数和格式大小。再用相关界 $\sup_H H(X)+\Delta(S)\log_2(1/F)\ge w(Y)$，$F$ 为非零 Frobenius 余弦的平方。直接推论。两支相加用直和上界，控制位投影的概率另用 Schmidt 投影估计。
- **算例**　先截留一个 $d$ 元共享指标的 $r$ 项，$F=r/d$ 取等。再取旧第 6 章 $n=225$、两线各 $2^n$ 级、两项分组秩上限分别 $2^{8n/5},2^{14n/25}$。重做矩形摆放的两条距离估计，得到 $F\le2^{1-225(10\sqrt5-22)/15}<0.048$。对照 $pF\le\max R_\pm/2^{2n}$ 的不同含义。
- **撤去工具**　精确秩结论不保证近似稳定。ATG 8.3 排除了让通过概率很小却把条件保真度任意调高的企图。应用时没有额外给定有限位数据。算术在此进入上游证明。
- **文献**　[ATG，定理 1.1 式 (1.1)、5.8、8.1，PDF pp.2–3、16、27](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf)，[定理 8.3，p.31](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2398)。矩形和数值取自旧文 `eq:large-example`，非原文定理的数值。
- **旧稿**　第 3、6 章 `Geometry`、`Stairs`、`Relay`、`check_relay.py`。制备协议和抽象分解的假设各审一次。

<a id="iv8"></a>

## IV.8　赋值、乘积公式与代数标定

- **先修**　III.1、IV.6。
- **目标**　从同一组精确系数的多个读数定义绝对值、位、分母和高度。
- **读者路径**　回到滤波后的双粒子。先给实验记录的模方比，再给电路的精确整数表。两者能回答的问题不同。用互素整数对固定射影代表，随后推广到数域。
- **核心结果与性质**　已知。以通常绝对值的延拓配局部次数权重 $n_v$，非零标量满足 $\sum n_v\ln|a|_v=0$。用共同分母和无穷位大小定义复杂度。专门区分射影高度和 ATG 式 (16.4) 的有尺度大小。
- **算例**　在 $\mathbb Q$ 上用 $12/5$ 核对 $2,3,5,\infty$ 各位。再对 $M_m=\mathrm{diag}(1,p^m)$ 算普通秩 2、模 $p$ 秩 1、第二个不变量因子的指数 $m$，以及 Schmidt 概率 $(1,p^{2m})/(1+p^{2m})$。$m$ 增大时纠缠趋零。
- **撤去工具**　无需新定理。乘积公式能消去标量重标度，保留系数域和所选基之后才能讨论额外整除信息。小数拟合不能指定有限位。
- **文献**　[Sutherland，MIT 18.785，Lecture 13，定理 13.21](https://math.mit.edu/classes/18.785/2021fa/LectureNotes13.pdf#page=7)。[ATG，第 16.2 节式 (16.4)，p.78](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5826-L5844)。
- **旧稿**　第 4 章 `LocalPlaces`、`Renyi`、`check_foundations.py`。把高斯素位练习留在有理数算例后。

<a id="iv9"></a>

## IV.9　多处绝对值下的张量比较与 Rényi 熵

- **先修**　IV.4、IV.8。
- **目标**　给出几何价格、局部价格及其全局比较的准确对象，让读者从两站读数反推纠缠约束。
- **读者路径**　实验员只交出整数标定表的总强度和子式的整除性。先尝试给 Schmidt 熵定界，再问添加旁观寄存器后还可以依靠哪一个定理。
- **核心结果与性质**　已知。采用全虚数域，必要时添 $i$，自然对数。对同一非零 $T$，存在共同的几何泛函及各位局部泛函的分布，$\sum_v n_v(\mathbb E P_v(T)-H(T))\ge0$。直接推论。两站距离 $d>0$，无穷位的直和刻度为 $d+\lambda/2$，奇异值分解给 $P_\infty=\lambda\ln\|M\|_F+dS_{\lambda/(2d+\lambda)}$。有限位用整系数可逆变换与不变量因子。
- **算例**　取 $K=\mathbb Q(i)$，矩阵两行为 $(1,1),(1,-1)$，$d=1,\lambda=2$。总模方 4，二进消元指数 0、1。先遮住矩阵元，从总强度和整除性得 $S_{1/2}\ge\ln(8/5)$。揭开后直接算得 $\ln2$。
- **撤去工具**　矩阵界也可用子式与乘积公式推出。Adelic 定理额外给出对一般配置和张量同时适用的泛函及带旁观指标的比较。不能把单个确定的 Schmidt 读数套到任意多体态。
- **文献**　[Adelic，A 部分，设定和定理 A.1(1)–(3)，pp.5–7](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L325-L410)，[命题 A.12，p.26](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf)。与 [ATG 附录 A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7045) 的同号定理分开。
- **旧稿**　第 4 章 `Renyi`、`LocalPlaces`、`check_foundations.py`，重点复核 `chapters/guide/physics4.tex` 的自然对数和基约定。

<a id="iv10"></a>

## IV.10　共轭制备表与跨位逼近的障碍

- **先修**　IV.4、IV.7–IV.9。选读，候选例不作后文前提。
- **目标**　给出一个所有单割秩都可能相同的检验对象，分辨逐割传递与全平面谱传递。
- **读者路径**　两个控制档使用同一张有理系数表 $A+zB$，只切换 $z=\pm\sqrt2$。装置要另外给出整体幅度标定。先把两个档当成独立源，再加入它们必须来自同一数域张量的约束。
- **核心结果与性质**　已知。ATG 定理 16.4 排除在指定大小、精度和多项式证书条件下的一类无界逼近序列。定理 16.5 另给单割版。需要研究。下述制备表能否完整实例化前者，写作时逐条核，未核完不得作为已得物理结论。
- **算例**　单位等边三角形，$d=2^{3J}$。正档目标是三方共享 $d$ 元标签，负档允许 $d/2$ 个积项和三种“二体矩阵乘旁观向量”之和。取三个矩阵均为单位阵、旁观向量均为 $e_0$，比较三个割秩和全平面价格。参数、反例与待核事项见[本篇末的核对表](#iv-transfer)。
- **撤去工具**　一个指定的整数负档目标常可直接用乘积公式排除。这里要同时控制整个多项式族。单割秩没有一致缺口，全平面上界却有。若两档可独立调节、只知道归一化射线或没有高度预算，则不能主张此障碍。
- **文献**　[ATG，式 (16.1)–(16.2)、定义 16.1，pp.75–76](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5594-L5710)，[定理 16.4，p.79](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L5958) 和[定理 16.5，p.81](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf)。
- **旧稿**　第 4 章 `LocalPlaces`、`check_foundations.py` 只借共轭例。此族无现成旧证明、模块或脚本。

<a id="iv11"></a>

## IV.11　费米占据与带权外幂

- **先修**　I.2、IV.4。独立选读。
- **目标**　解释配置的最大几何价格与概率平均有何不同。
- **读者路径**　让粒子通过两个可占据模式。先写创造、湮灭的符号表和总奇偶约束，再将互斥占据写成外幂。由固定粒子数和能层的扇区引入列基与分数。
- **核心结果与性质**　已知。ATG 附录 B 用投影服从 logistic 分布的旋转不变向量，表示带权外幂扇区最大值的渐近速率，并给有限份余量。这里按原文的自然对数单位。
- **算例**　取相距 1 的两份相同非零列，分数均为 0。一次每个非零扇区都是简单张量，$M_1=0$。极限由 $\int_0^\infty (1+e^u)^{-1}du=\ln2$ 给出。把实际 Born 加权平均单列，不能拿最大值代替。
- **撤去工具**　反对易和占据表靠外代数即可。附录 B 的价值是把随份数扩大的扇区优化替换成固定维度期望，不需要另作算术共轭假设。
- **文献**　[ATG，定理 B.1，式 (B.1)–(B.2)，p.97](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7462-L7496)。在使用最大值前照录该处 $M_n$ 的扇区定义。
- **旧稿**　第 7 章 `Exterior`、`Shell`、`Activation`、`Reward`，`check_crossing.py`、`check_collinear.py`。

<a id="iv-transfer"></a>

### IV.10 的参数与证书核对表

以下是选题所需的核对项目。标量表、归一化射线和控制旋钮的物理实现应分别审查。这里不预设已经有实验能完成这种精度的制备。

| 原文条件 | 拟代入的数据与核查办法 |
|---|---|
| [ATG 第 16.1 节，式 (16.1)–(16.2)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5594-L5642) | $J$ 为趋于无穷的整数，取 $J\ge6$。目标 $X=\sum_{i=0}^{d-1}e_i^{\otimes3}$，$d=2^{3J}$。$\Delta=3/2\in[1,3]$，$\log_2 D_X=9J$，$w=\tfrac32\log_2 d$。 |
| [定义 16.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5693-L5707) | 记 $\Phi_s$ 为 $s$ 个任意积项与三项 $M_{AB}\otimes c_C,M_{BC}\otimes a_A,M_{CA}\otimes b_B$ 的和，矩阵和向量每个分量都是参数。各坐标为整系数多项式，次数至多 3，系数绝对值和至多 $s+3$。参数每取一组复数值都须满足价格界。对实际用到的赋值另要求 $\log^+\lvert z_i\rvert\le 2^{\mathrm{poly}(J)}$，统一控制常数。 |
| [式 (16.4)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5826-L5844) | $K=\mathbb Q(\sqrt2)$，次数 2，判别式 8，两个实位权重各 $1/2$。$T=A+\sqrt2 B$，$A,B$ 为有理表。独立要求 $\mathrm{size}(T)\le H$，以两个无穷位的较大读数加有限位共同分母项计。不能从输出态归一化推断。此处使用 ATG 的数域约定，与 IV.9 的全虚数域分开。 |
| 定理 16.4(i) | 另要求两个嵌入下的实际表均可用 $\Phi_d$ 表示，且有上述参数界。两张表可以用不同参数作证。共同算术来源约束的是 $T$，定义 16.1 并未要求两份证书的参数也互为共轭。 |
| 定理 16.4(ii)–(iii) | 试取 $P=H=2^J$，$g=1/J$，$\rho=1/2$，$Q=2HJ^4$。$P$ 超多项式，$\log_2 P=J$，$Q\le 2^{\mathrm{poly}(J)}$，$\rho Q=H/g^4$。正档与 $X$ 的 Frobenius 距离至多 $2^{-P^{1/5}}$，负档与某个 $\Phi_{d/2}$ 的距离至多 $2^{-Q}$。都是未归一化的绝对误差。 |

**割秩与平面价格。** 每个二体项可由一根 $d$ 元线经局域映射得到，故全平面价格不超过 $\log_2 d$。把普通和视为分块直和的局域像，式 (16.2) 给
$$
\mathcal P(\Phi_s)\le \tfrac32\log_2(s+3d^{2/3}).
$$
减去 $w$ 后，$s=d$ 时上界为 $\tfrac32\log_2(1+3\cdot2^{-J})<1$，$s=d/2$ 时为 $\tfrac32\log_2(1/2+3\cdot2^{-J})<-1/J$。另一方面，令积项全为零，取
$Y_{ijk}=\delta_{ij}\delta_{k0}+\delta_{jk}\delta_{i0}+\delta_{ki}\delta_{j0}$。首站展平中，第 $i>0$ 行只在 $(i,0),(0,i)$ 取 1，第零行在 $(0,0)$ 取 3、其余对角元取 1。各行独立，对称性给其余两割。三个秩都与 $X$ 相同，故不能从任一固定割为整个族开出严格较低的秩上界。

**低次消去的限度。** 设复系数多项式总次数至多 $r=d/2$，在整个负档候选族上为零。该族含全部至多 $r$ 个简单张量之和且可整体缩放，故逐个齐次部分也在这些和上消失。取 $k\le r$ 次齐次部分，代入 $\sum_{i=1}^k t_iU_i$，$U_i$ 为任意简单张量。$t_1\cdots t_k$ 的系数为对应对称多线性型在这些 $U_i$ 上的值乘 $k!$。简单张量张成全空间，故多线性型为零。常数项由零张量排除。这样排除的是一条低次多项式恒等式的办法，尚未排除所有初等高度论证。

**待核事项。** 写作前把两种证书的形式、系数大小与统一量词重新逐项对照原文，给出有物理标定含义的制备族，并尝试较简单的独立证明。拟检验的是无界序列的排除，不推出单台仪器在某个有限 $J$ 的误差阈值。

<a id="iv-defs"></a>

### 工具的定义层次与证明安排

本篇开头用同一台中继的两份验收记录提出张量算术几何的问题。一份记录通常范数下的误差，另一份记录有限分母、整除或共轭条件。**张量算术几何研究带算术约束的张量比较，用与几何摆放相容的谱量控制转换、近似和传递。** 普通谱、欧氏张量几何提供基础工具。Adelic 论文和周期论文各有自己的输入条件。

下表给出正文中拟单独编号的定义组及证明范围。章号为提议，不预占正文定理号。每组先给可操作的小例，定义后附一个读者能检验的条件，再标明第一个使用它的论证。

| 位置 | 拟编号的对象 | 拟在书内完成的推理 | 明确外引的部分与下一次使用 |
|---|---|---|---|
| IV.1 | 站点与限制，直和与按站点的积，秩、子秩和割秩，退化 | 局域映射复合、W 的秩与边界秩、割秩单调性 | IV.2 用这些运算搭出半环 |
| IV.2–3 | 渐近预序，谱点与对数价格，单站权重量子泛函 | 对偶两个方向分开，正文给必要性，证明专题按旧稿展开充分性。W 的熵优化逐步完成 | 多面体性与上下量子泛函相等分别引 Walter 等和 CVZ。IV.4 使用谱点公理 |
| IV.4 | 摆放、相容性、谱空间与谱平坦，几何价格 $\mathcal P$ 和共享指标积的权 $w$ | 线价三角不等式、移动指标界、零距离合并、子集归一化和直和反例。先证明 $\mathrm{diam}(S)\le\delta(S)\le L_{\mathrm{tree}}$，其中 $L_{\mathrm{tree}}$ 是任一连接树的长度 | ETG 3.1、1.2、5.3 分别解决插点、存在与定值。IV.5、V.4、VIII.4 各用其中不同部分 |
| IV.6–7 | 二进高度，模比较，模谱点与模谱平坦，相关度和条件保真度 | 单割双误差界。将一次性界与所有精度、充分大张量幂的模预序并排。把相关界应用到控制位协议 | ATG 定义 5.1 的量词先于定理 5.8。定理 8.1、8.3 分别用于双误差和相关度。普通谱点与模谱点不可互换 |
| IV.8–10 | 位、规范化绝对值，张量高度及有尺度的大小，局部泛函，参数证书 | $\mathbb Q$ 上的乘积公式，整数子式的整除，矩阵奇异值与两站熵的换算 | Adelic A.1 用于 IV.9，ATG 16.4 与 16.5 只用于 IV.10 的待核对照 |
| VI.4–5 | 递降过滤、周期比较矩阵、相容呈现 | 两套过滤的适配基。将矩阵元的乘积写成张量幂的矩阵元，把有限次多项式关系改写成直和与张量幂上的线性关系 | Adelic H.1 与 Monodromy 7.3 分别管共同传递与轨道界。V 的码态定值和 VII 的奇值下界均不从此推出 |

**证明顺序。** IV.4 先证明由公理推出的几何性质，再引用存在性，最后使用共享标签定值。IV.7 对每个支柱定理都要交代输入、结论和若去掉其中一个条件时哪一步不能做。正文不要求读者先掌握整套上游构造，证明专题保留可逐步检查的二站和单割情形。
