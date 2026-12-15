# VI　量子回归与周期关系

[章级提纲](outline.md) · [篇级骨架](skeleton.md) · [文献图谱](references.md) · 待所有者审定

本篇有两条可独立阅读的线。第一条从复现时间追到相位的有理关系，第二条从三个实际积分追到周期矩阵。先把频率或周期写对，再问什么样的数论结果能排除更短的描述。

<a id="vi1"></a>

## VI.1　离散量子行走与回归的观测量

- **先修**　I.3、III.1。篇首补有限 Fourier 变换、圆周距离与抽屉原理。
- **目标**　把严格周期、一次末步检测与持续监测中的首次到达分开。
- **读者路径**　粒子从奇数格环上一格出发，内部两通道先用行向量为 $(\sqrt a,\sqrt{1-a})$ 与 $(\sqrt{1-a},-\sqrt a)$ 的硬币混合，再向相反方向平移，$0<a<1$。平分时为 Hadamard 硬币。每次另备样本，只在固定的第 $q$ 步测位置。定义离开原点概率 $L(q)$ 和首次达标的步数 $T_L(\delta)$。
- **核心结果与性质**　已知。环上平移对角化为动量块。直接推论。比较各块与零动量块，先排除小容差下的奇数步，再把局部概率误差化为算子误差的平方。明确证明两端常数可依赖环长。
- **算例**　七格环取 $a=1/2$ 和初始通道 0。一步后离开概率 1，两步后回到原点的两项各有模方 $1/4$。严格周期不存在仍允许近回归。另作二维练习，把两个待对齐相位分进 $M^2$ 个方格，求步数不超过 $M^2$ 的同步近似。
- **撤去工具**　不用 ATG。抽屉法给等待上界，不能排除异常短的好逼近。
- **文献**　[Konno–Shimizu–Takei，定理 2.6、2.7，PDF p.6](https://arxiv.org/pdf/1504.06396#page=6) 只判定整步演化的严格周期。观测比较见[旧稿的动量分块](../../chapters/applications/coin.tex) `eq:local-exponent` 之前。
- **旧稿**　第 9 章 `Walk`、`check_walk.py`。核定初态、硬币、测量位置与每轮重备。

<a id="vi2"></a>

## VI.2　曲线周期系数与七格环的等待指数

- **先修**　VI.1、IV.8。
- **目标**　从严格周期问题走到误差随等待步数的幂律，检验“格子越多越难回来”的直觉。
- **读者路径**　对七格的六个非零动量块分别计时。解释本征值之间差一个单位根意味着什么，再引入对数的路径积分、乘法秩和含周期系数的线性型。
- **核心结果与性质**　直接推论，后半依赖外部输入。对 VI.1 的固定奇数格环（至少三格）、初态局域且 $a$ 为代数数的原模型，去掉有限阶相位后若乘法秩为 $r$，目标是证 $\lim_{\delta\downarrow0}\ln T_L(\delta)/\ln(1/\delta)=r/2$。下界需对 $1,\alpha_1,\ldots,\alpha_r$ 选有理无关组，用整数子空间定理，再逐一排除真子空间中的无穷子列。
- **算例**　对七格 Hadamard 行走，$A_k=2U_k^2$ 的迹 $w$ 满足 $w^3-5w^2+6w-1=0$，行列式 4。按 $T_{j+2}=wT_{j+1}-4T_j$ 从 $2,w$ 递推并模上述三次多项式得 $T_7=-87$，故 $U_k^{14}$ 的迹均为 $-87/128$。单位根的迹不可能是非整数有理数，得到 $r=1$，等待指数为 $1/2$。
- **撤去工具**　降为一个频率只靠代数。为等号排除过好逼近才用曲线周期算术。精确无关性本身不够。没有从这个输入得到有限容差下的最短步数。
- **文献**　[OpenAI，Family 382 的曲线周期范围](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L22)，具名定理 [integer_subspace，L186 起](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L186-L201)，取有限素位集为空。固定版的该项输入以源声明发布，按定理名与源行定位。旧版合订本引用定理 5.7（PDF p.121）、命题 9.2 与式 (9.8)–(9.9)（PDF pp.189–191）分别对应所需特例、等待指数和[七格递推式 `eq:seven-trace`](../../chapters/applications/seven.tex)。
- **旧稿**　第 5、9 章 `Walk`、`Seven` 和 `check_walk.py`。本地的整数恒等式与外引的子空间定理分别核查。

<a id="vi3"></a>

## VI.3　单摆、晶格与三粒子相空间

- **先修**　II.1、I.1。另补复频响应、Dirac δ 的换元和两体相空间。
- **目标**　在三个物理量中识别同一个函数，分清单位、代数前因子和真正不同的积分。
- **读者路径**　从单摆四分之一周期出发。再把正方晶格的原点 Green 函数展开成闭路计数。最后在一空间一时间维，对等质量、可区分、单位静质量的三粒子用两次两体分解固定相空间测度。
- **核心结果与性质**　已知积分与直接换元。记参数形式 $K(m)=\int_0^{\pi/2}(1-m\sin^2 u)^{-1/2}du$，$Q=2K/\pi$。摆的周期比、带外晶格的 $zg(z)$ 与 $2\sqrt{(w-1)^3(w+3)}\Phi_3(w^2)$ 都化为 $Q(m)$。晶格跃迁为 1，$z>4$，总质心能量 $w>3$。
- **算例**　令 $w=4$，由四根的交比得 $m=(w+1)^3(w-3)/[(w-1)^3(w+3)]=125/189$。选 $\sin^2(\phi_0/2)=m$、$z=4/\sqrt m$，并以 $1+m/4+9m^2/64+\cdots$ 验证晶格回路系数。三台仪器只需保存一次特殊函数求值。
- **撤去工具**　不用 ATG 或超越性。相同参数下的重复求积已经消去，尚不能回答两个不同参数是否独立。
- **文献**　[Guttmann，式 (4)，PDF p.2](https://arxiv.org/pdf/1004.1435#page=2)，[Laporta–Remiddi，式 (7.2)、(A.1)–(A.8)，pp.27–28](https://arxiv.org/pdf/hep-ph/0406160#page=27)。原文有以模数为自变量的记法，先核 $k^2=m$。
- **旧稿**　第 10 章 `Matching`、`PeriodTable`，`check_period_match.py`。重新对照 `eq:phase-space` 的 $2\pi$ 和粒子统计。

<a id="vi4"></a>

## VI.4　过滤、比较矩阵与算术传递

- **先修**　IV.9、VI.3。
- **目标**　解释用两种基读取同一积分时，哪些改变只是在换坐标，哪些信息需要一个共同的算术比较。
- **读者路径**　先给三路模式不同的衰减速度。一次测量能看出的首项构成过滤。再在椭圆曲线上画积分圈、选微分，用配对决定逆矩阵的方向。最后说明多组测试共用同一嵌入的必要性。
- **核心结果与性质**　已知。先证两套有限过滤的适配基。外引 Hodge 网格与算术传递时列齐高度条件、测试列表和极限。H.1 讲整组测试的共同选择与极限位移，不能解读为每个有限层已经相等。
- **算例**　从 $\mathrm{diag}(t^2,t,1)$ 找出 $F^2,F^1,F^0$。另取独立均匀的模 8 标签 $u,v$，把剪切前的读取 $u$ 换为 $u+v$，算条件熵 3 比特。再检查对偶标签作逆转置能保持配对。
- **撤去工具**　有限剪切只需线性代数。把整组共同测试在不同嵌入之间传递才需要新工具，例中的 3 比特不构成 H.1 的验证。
- **文献**　[Adelic，定理 G.9，p.172，定理 H.1，p.182](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf) 与[原文 H.1 的联合量词](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13949-L13978)。[Monodromy，8.1 节的相容呈现](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3365-L3396)。
- **旧稿**　第 4、5 章 `Periods`、`PeriodTable`、`check_foundations.py`。仅取有限算例，不声称这些模块覆盖算术传递。

<a id="vi5"></a>

## VI.5　互补周期、单值群与独立读数

- **先修**　VI.3、VI.4。
- **目标**　把“同一函数能省掉几次求值”改成“允许代数运算时至少要给多少个数”。
- **读者路径**　给两台摆设互补振幅，除去单位后测数值和斜率。用两条闭路和两种微分构造周期矩阵。沿参数环路继续和固定能量点的算术群作用分别说明。
- **核心结果与性质**　已知输入与条件推论。对相容呈现的数域点，周期轨道界给超越次数下界，作用的是指定标记下比较矩阵的逆。对无几何复乘的椭圆曲线，四个周期、准周期条目代数无关。还需证明换基可逆，并用行列式关系处理除以 $\pi$ 的归一化。
- **算例**　取 VI.3 的 $m=125/189$，计算 $j=21302308926361/8930250000$，排除复乘。将 $Q(m),Q'(m),Q(1-m),Q'(1-m)$ 互换成归一化周期数据。用 $Q(1-m)Q'(m)+Q(m)Q'(1-m)=1/[\pi m(1-m)]$ 检查，斜率均指对自身参数求导。以代数数为底的目标超越次数为 4，预给 $\pi$ 后为 3。对照 $m=1/2$ 两台读数重合的情形。
- **撤去工具**　Legendre 关系本身只给一个方程。排除所有其他代数约束要用单值群论文的外部定理。不能把任意两种能量都当成这一对互补参数。
- **文献**　[Monodromy，pp.1–2 与定理 7.3，p.41](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3211-L3229)，[非复乘例](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L202-L212)。[Sutherland，推论 21.12，p.6](https://math.mit.edu/classes/18.783/2015/LectureNotes21.pdf#page=6)。[DLMF 19.4.1](https://dlmf.nist.gov/19.4.E1)、[19.7.1](https://dlmf.nist.gov/19.7.E1) 先换成参数 $m$。
- **旧稿**　第 5、10 章 `PeriodTable` 的 `normalized`、`Matching`、`Jacobian`，`check_period_match.py`、`check_foundations.py`。把非复乘、比较方向和域的变化各自写成独立检查。
