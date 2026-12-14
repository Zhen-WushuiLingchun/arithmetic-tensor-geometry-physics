# 第一编框架与重排索引

对照基线为 `168d109`。第一至五章的行号随书稿这一版固定，章节间的引用以标签为准。下文未写目录的文件均在 `chapters/guide/` 下。列表的页码取[第一编分册](../output/pdf/book.pdf)正文页脚。相应 PDF 文件页为页脚数加 6。合订本另查[全书索引](lecture-formulas.tsv)。

## 五题从哪里回查

1. 第一节的第一句给出工作定义。前两章从局域限制和价格讲起，第三章把分母和整除性加到比较上。首节最后的说明区分狭义 ATG 与本讲义的取材范围。
2. 第 1–6 页的同一张二项表串起五层。第四层分两页，分别处理精度与各位。正式定义见下表。
3. 第一至五章各有“本章建立了什么”。第 119–120 页的依赖图和下列索引中可按名称反查外部输入，完整编号与页码见下表。
4. 实线从定义或书内证明出发，虚线从引用定理出发。第一章的对偶、给定谱平面后的半周长、给定双误差输入后的相关界，在图中分别列出。
5. “新视角和它们的界限”使用两种展平、降秩的整数矩阵、两站点滤波、周期轨道四个例子。读者自测在第 123 页，实验课 A 之前，五题与答案同页。

## 一　29 条编号定义

| 定义 | 对象 | 标签 | 源文件 | 印刷页 |
| --- | --- | --- | --- | --- |
| 1.1 | 系数表与站点 | `def:table` | [tables.tex L8](../chapters/guide/tables.tex#L8) | 7 |
| 1.2 | 局域限制 | `def:restriction` | [operations.tex L13](../chapters/guide/operations.tex#L13) | 9 |
| 1.3 | 按站点的积与直和 | `def:combine` | [operations.tex L28](../chapters/guide/operations.tex#L28) | 10 |
| 1.4 | 共同标签 | `def:unit` | [operations.tex L71](../chapters/guide/operations.tex#L71) | 11 |
| 1.5 | 秩与子秩 | `def:ranks` | [operations.tex L92](../chapters/guide/operations.tex#L92) | 11 |
| 1.6 | 展平与割秩 | `def:cut` | [operations.tex L101](../chapters/guide/operations.tex#L101) | 12 |
| 1.7 | 谱点和渐近谱 | `def:spectrum` | [operations.tex L122](../chapters/guide/operations.tex#L122) | 12 |
| 1.8 | 价格 | `def:price` | [operations.tex L139](../chapters/guide/operations.tex#L139) | 13 |
| 1.9 | 渐近限制 | `def:asymptotic` | [operations.tex L153](../chapters/guide/operations.tex#L153) | 13 |
| 2.1 | 共享标签、线与线长 | `def:wire` | [line.tex L11](../chapters/guide/line.tex#L11) | 24 |
| 2.2 | 谱价格系统与相容性 | `def:compatible` | [line.tex L104](../chapters/guide/line.tex#L104) | 27 |
| 2.3 | 谱平坦，又称欧氏谱系统 | `def:flat` | [line.tex L135](../chapters/guide/line.tex#L135) | 28 |
| 2.4 | 归一化平均宽度 | `def:width` | [polygon.tex L192](../chapters/guide/polygon.tex#L192) | 38 |
| 2.5 | 逐表取几何价格的上确界 | `def:geometry` | [crossing.tex L2](../chapters/guide/crossing.tex#L2) | 45 |
| 3.1 | 赋值与绝对值 | `def:absolute` | [places.tex L9](../chapters/guide/places.tex#L9) | 51 |
| 3.2 | 位与归一化 | `def:place` | [places.tex L36](../chapters/guide/places.tex#L36) | 52 |
| 3.3 | 给定精度的双误差分解 | `def:errors` | [places.tex L110](../chapters/guide/places.tex#L110) | 54 |
| 3.4 | 二进分数的高度 | `def:dyadic` | [modular.tex L7](../chapters/guide/modular.tex#L7) | 58 |
| 3.5 | 模比较 | `def:modular` | [modular.tex L12](../chapters/guide/modular.tex#L12) | 58 |
| 3.6 | 模谱点 | `def:modpoint` | [modular.tex L29](../chapters/guide/modular.tex#L29) | 58 |
| 3.7 | 模谱平坦 | `def:modflat` | [modular.tex L69](../chapters/guide/modular.tex#L69) | 59 |
| 3.8 | 标签成本与超出成本的部分 | `def:cost` | [modular.tex L101](../chapters/guide/modular.tex#L101) | 61 |
| 4.1 | 延拓的位与权重 | `def:weights` | [fields.tex L57](../chapters/guide/fields.tex#L57) | 76 |
| 4.2 | 张量的对数高度 | `def:height` | [fields.tex L109](../chapters/guide/fields.tex#L109) | 77 |
| 4.3 | 局部缺口 | `def:gap` | [prices.tex L65](../chapters/guide/prices.tex#L65) | 80 |
| 4.4 | 递降过滤、旗与分层 | `def:flag` | [flags.tex L19](../chapters/guide/flags.tex#L19) | 84 |
| 5.1 | 周期比较矩阵 | `def:period` | [comparison.tex L59](../chapters/guide/comparison.tex#L59) | 100 |
| 5.2 | 张量幂上的线性检验 | `def:test` | [comparison.tex L95](../chapters/guide/comparison.tex#L95) | 101 |
| 5.3 | 代数无关与超越次数 | `def:algind` | [comparison.tex L145](../chapters/guide/comparison.tex#L145) | 102 |

定义 2.2 把固定有限集上的共同谱点和尺度、加空站点的相容性、二值线与给定距离相合分成三项。定义 2.3 再取整个欧氏空间。ETG 定理 1.1 第 2 项、第 2.2 节式 (2.2) 后的定义与第 5 节首段是定位依据。原文这两段定义无独立编号。定理 1.1 第 3 项所给可选的等距不变及齐次性质未加入定义。

## 二　数学叙述改动对照

以下把定义提取、改记号和改变段落衔接也列入。已有命题没有拆为新命题。原稿 25 个命题、6 个引理、28 段 `proof`、14 个例题、18 道练习均保留。三个改过文字的 `proof` 分别在 `exterior`、`correlation` 和 `prices` 中，公式未改。

| 原稿位置 | 现位置 | 核对内容 |
| --- | --- | --- |
| `tables 4–23` | [tables.tex L4–28](../chapters/guide/tables.tex#L4) | 从量子问题改为乘法分解、系数域与积分表，直积基写成标准基。 |
| `tables 42–56、69–101、111–117` | [tables.tex L47–104](../chapters/guide/tables.tex#L47) | 三线性配对与七乘法留在主线。式 `eq:Dz` 的基矢改写成张量幂，物理节仍列原式。 |
| `operations 8–20、27–35` | [operations.tex L8–37](../chapters/guide/operations.tex#L8) | 限制、矩阵分组和直和的主体改为各站点的矩阵，补二阶投影的写法。 |
| `operations 68–125` | [operations.tex L71–142](../chapters/guide/operations.tex#L71) | 共同标签、秩、子秩、展平、谱点和价格提成定义，矩阵联合谱作类比。 |
| `operations 135–163` | [operations.tex L152–184](../chapters/guide/operations.tex#L152) | 提前说明直和倍数，给出渐近限制实例，插值例改用标准基。 |
| `duality 18、20、176` | [duality.tex L18](../chapters/guide/duality.tex#L18)、20、176 | “振幅、制备”改作“系数、得到、分解”。 |
| `line 3–18、56–63、96 之后` | [line.tex L3–22](../chapters/guide/line.tex#L3)、60–68、101–140 | 按 0、1、2 定线长，明确一站点情况与缩放单位，列相容三条件和谱平坦。 |
| `exterior 1–36、71、81、137` | [exterior.tex L1–38](../chapters/guide/exterior.tex#L1)、73、83、139 | 用有序子集、外幂次数、插入和删除叙述反交换，粒子解释放注。 |
| `polygon 3、9、190–196` | [polygon.tex L3](../chapters/guide/polygon.tex#L3)、9、190–205 | 明确半周长的前提，把平均宽度及其归一化放在一起。 |
| `flats 21` | [flats.tex L27](../chapters/guide/flats.tex#L27) | 原来的下一节改指移位交叉定理标签。 |
| `crossing 65–77、原第 86 行后` | [crossing.tex L1–28](../chapters/guide/crossing.tex#L1) | 几何价格上确界与移位交叉定理先于中继例，改用权重和中间空间讲构造。 |
| `crossing 4–8、37–62、79–84、97–107` | [crossing.tex L30–85](../chapters/guide/crossing.tex#L30)、137–143 | 目标、四外端直和估计与极小值为式（2.13）至（2.15），位于第 2.5 节。正文用柯西不等式同时求值和取等位置，保留原练习的微分解法。降到 √2 的是两项在指定割下所需的共同秩上界指数。 |
| `places 7–16、31、67、102–108` | [places.tex L7–21](../chapters/guide/places.tex#L7)、36–39、75、110–121 | 绝对值、位和一次双误差分解分开，补一格算例。 |
| `modular 7–24、61–65、79–86、159` | [modular.tex L7–32](../chapters/guide/modular.tex#L7)、69–79、101–111、190 | 明列量词、模谱点、模谱平坦和普通谱的取上确界范围。只凭割秩只够起步，三点长度 1、1、2 要另作模插点。 |
| `correlation 1–64` | [correlation.tex L1–64](../chapters/guide/correlation.tex#L1) | `prop:correlation`、`eq:corr` 保留。先定义归一化内积平方，随机平均中“寄存器”改为“指标”。 |
| `correlation 66–77、96–102` | [correlation.tex L66–85](../chapters/guide/correlation.tex#L66) | `eq:cross-exp` 及指数为正的证明和单项比较留在主线，物理解释移出。 |
| `fields 57–63、101–110、126` | [fields.tex L57–65](../chapters/guide/fields.tex#L57)、109–121、137 | 补全延拓的位、权重和向量高度，区分几种同名高度。 |
| `prices 3、59–60` | [prices.tex L3](../chapters/guide/prices.tex#L3)、65–75 | 用两个对角矩阵比较秩与长度，局部缺口从命题抽出编号，非负性的根据不变。 |
| `prices 70–101` | [prices.tex L85–116](../chapters/guide/prices.tex#L85) | `prop:renyi` 与 `eq:renyi-price` 先以归一化奇异值平方叙述，证明把“振幅表”改为“系数表”。 |
| `prices 142–144、231` | [prices.tex L118–120](../chapters/guide/prices.tex#L118)、199 | 整数矩阵例独立给出底域，符号矩阵仍在主线。 |
| `flags 19` | [flags.tex L19–22](../chapters/guide/flags.tex#L19) | 区分递降过滤、去掉重复项的旗与分层商。 |
| `transport 3、24` | [transport.tex L3](../chapters/guide/transport.tex#L3) | 把两个寄存器改成模二的幂的两个坐标。冷端和热端的含义留在第 24 行，与温度的区别移到两能级例。 |
| `comparison 59、87 之后、126–127` | [comparison.tex L59–66](../chapters/guide/comparison.tex#L59)、95–98、145–148 | 列出比较矩阵的方向、线性检验与代数无关的定义。 |
| `kummer 1，ch05 11–13` | [kummer.tex L1](../chapters/guide/kummer.tex#L1)、[ch05.tex L14](../chapters/ch05.tex#L14) | 轨道计算和命题 5.3 保持在比较矩阵之后。引用定理的用途先指出这一例，单摆的指引见物理节开头。 |
| `words 1、102、109` | [words.tex L1](../chapters/guide/words.tex#L1)、108–110 | 词与数值基保留在主线，散射的运动学条件保留在应用中。 |
| `approximation 1–11、69–102` | [approximation.tex L1–6](../chapters/guide/approximation.tex#L1)、70–103 | `prop:tau` 与 `eq:tau` 未改。先问同时逼近，再处理含有理关系的角度。 |
| `summary 1–40` | [summary.tex L1–179](../chapters/guide/summary.tex#L1) | 改画证明依赖，增加四个可见收益及界限。保留后续问题和形式化范围。 |

新段落见 [overview.tex L1–180](../chapters/guide/overview.tex#L1)、[selftest.tex L1–31](../chapters/guide/selftest.tex#L1)。五个章末小结分别在 [ch01.tex L18](../chapters/ch01.tex#L18)、[ch02.tex L17](../chapters/ch02.tex#L17)、[ch03.tex L17](../chapters/ch03.tex#L17)、[ch04.tex L16](../chapters/ch04.tex#L16)、[ch05.tex L18](../chapters/ch05.tex#L18)。第一、二、五章章首动机调整，第五章第 12 行新加张量幂和算术传递的连接。

首节第三层在 [overview.tex 第 96 行](../chapters/guide/overview.tex#L96) 区分了共同标签的未缩放价格和几何价格。[自测第五答](../chapters/guide/selftest.tex#L31) 指明降低的是共同秩上界的指数。

## 三　物理应用移到哪里

各章均先列“物理中的用法”，再列“习题与解答”。每节第一句话列出所用定义和结论。按章展开 TeX 引入文件，从章首至物理节前的所有编号引用均未指向五个物理节内部。第四章仍可按页码查章末的算术传递条件。

| 主题 | 原稿位置 | 现位置 |
| --- | --- | --- |
| 投影测量与直和的相位 | `operations 17、35` | [physics1.tex L4–7](../chapters/guide/physics1.tex#L4) |
| 乘法表的三对 Bell 态 | `tables 56–67` | [physics1.tex L9–21](../chapters/guide/physics1.tex#L9) |
| 七项制备 | `tables 69、103–109` | [physics1.tex L23–30](../chapters/guide/physics1.tex#L23) |
| 态转换比率 | `duality 200–207` | [physics1.tex L32–39](../chapters/guide/physics1.tex#L32) |
| 局域酉、相位与测量 | `tables 117–127` | [physics1.tex L41–52](../chapters/guide/physics1.tex#L41) |
| 三家实验室的借道与两台中继 | `line 3–5，crossing 1–64、79–86` | [crossing.tex L87–126](../chapters/guide/crossing.tex#L87) |
| 保真度、交叉衰减指数数例与图 | `correlation 8、66、77–94` | [correlation.tex L87–108](../chapters/guide/correlation.tex#L87) |
| 通过率与两支配对 | `correlation 104–164` | [correlation.tex L110–170](../chapters/guide/correlation.tex#L110) |
| 秩一分支上界和指定通过率最优值 | `correlation 197，pairing 1–189` | [pairing.tex L1–187](../chapters/guide/pairing.tex#L1) |
| 两能级熵曲线、滤波和局部缺口 | `prices 3、70–76、103–140，transport 24` | [physics4.tex L4–47](../chapters/guide/physics4.tex#L4) |
| 整数子式反查熵下界 | `prices 186–198` | [physics4.tex L49–61](../chapters/guide/physics4.tex#L49) |
| 相位门与单摆 | `ch05 12–13` | [physics5.tex L4–6](../chapters/guide/physics5.tex#L4) |
| 散射常数 | `words 102–110` | [physics5.tex L8–17](../chapters/guide/physics5.tex#L8) |
| 条纹问题与量子回归 | `approximation 3–8、104–163` | [approximation.tex L106–175](../chapters/guide/approximation.tex#L106) |
| 第五章习题和全部解答 | `summary 42–77` | [exercises5.tex L1–36](../chapters/guide/exercises5.tex#L1) |

`pairing.tex` 现由 `correlation.tex` 第 172 行引入，`physics4.tex` 由 `transport.tex` 第 73 行引入。`kummer.tex` 改小节标题，证明紧接比较矩阵。`elliptic.tex` 原文未改，由物理节引入。`prop:ellind` 留在单摆推导内。

第五章先在 [approximation.tex 第 104 行](../chapters/guide/approximation.tex#L104) 引入物理节及其开场，再排量子回归。原有 [check_foundations.py 第 161、166 行](../checks/check_foundations.py#L161) 按文件路径读取首次回归表，因此这段源码保留在 `approximation.tex` 末尾。调整分文件边界前后的 TeX 展开文本相同，原表的十档数据和校验逻辑均未改动。

## 四　13 个证明路线框

框内列出简述、用途、证明步骤、难处、本书未展开的环节。表中印刷页是引用定理的起始页，框紧接在陈述之后。原文版本见[文献说明](../references/README.md)。实验课 A.2 是五章之外的条件性重述，不计入 13 条。

| 引用定理 | 标签 | 原文定位 | 框所在文件 | 印刷页 |
| --- | --- | --- | --- | --- |
| 2.9 | `in:etg` | ETG 1.1、5.3，导言及 ew、hilbert、diagonal | [flats.tex L12](../chapters/guide/flats.tex#L12) | 39 |
| 2.11 | `in:exterior` | ATG B.1，附录 B | [flats.tex L165](../chapters/guide/flats.tex#L165) | 44 |
| 2.12 | `in:shifted` | ETG 4.1，crossing-appendix | [crossing.tex L19](../chapters/guide/crossing.tex#L19) | 46 |
| 3.6 | `in:modflat` | ATG 5.8，第 5 节及后续反证 | [modular.tex L80](../chapters/guide/modular.tex#L80) | 60 |
| 3.7 | `in:two` | ATG 8.1、1.1，第 8 节 | [modular.tex L137](../chapters/guide/modular.tex#L137) | 61 |
| 4.2 | `in:localfields` | [Sutherland 讲义 13](https://math.mit.edu/classes/18.785/2021fa/LectureNotes13.pdf) 13.5、13.19、13.21 | [fields.tex L85](../chapters/guide/fields.tex#L85) | 76 |
| 4.5 | `in:adelic` | Adelic A.1，A2–A9 | [prices.tex L48](../chapters/guide/prices.tex#L48) | 78 |
| 4.9 | `in:bridge` | Adelic 命题 A.12，A10 | [prices.tex L180](../chapters/guide/prices.tex#L180) | 83 |
| 4.13 | `in:grid` | Adelic G.9、G.13，G8–G10 | [flags.tex L150](../chapters/guide/flags.tex#L150) | 89 |
| 4.14 | `in:transport` | Adelic H.1，H2–H10 | [transport.tex L55](../chapters/guide/transport.tex#L55) | 92 |
| 5.2 | `in:orbit` | Mono 7.3 | [comparison.tex L138](../chapters/guide/comparison.tex#L138) | 102 |
| 5.5 | `in:odd` | Odd 1.1、1.2 | [words.tex L86](../chapters/guide/words.tex#L86) | 107 |
| 5.7 | `in:subspace` | Family 382，`integer_subspace` | [approximation.tex L21](../chapters/guide/approximation.tex#L21) | 109 |

最后一项查固定版本的 `CurvePeriods/ApproximationAndSubspace.lean`、`Projective/Proof.lean`、`Projective/Integer.lean`。这里追踪了射影版到整数特例的编排和原有证明，未在本机重建上游工程。

<a id="cross-references"></a>

## 五　跨册引用

逐行与 `168d109` 对照。20 处 `fromfirst` 有 17 处只改了第二参数，分布在 12 个文件中，另 3 处保留原号。各处均按标签和编号核对。

“第二册”和“第一编”两列用 PDF 文件页，分别给出手填号出现处和被引内容所在页。“页脚”列给出第一编的正文页码。末列是合订本 PDF 内部链接的实际起止页，按引入次序和目标类型逐个核对。例如同号的命题 5.11 与式（5.11）分别指向 `prop.5.11` 与 `equation.5.11`。

| 第二册源码 | 标签 | 原号 | 现号 | 第二册 | 第一编 | 页脚 | 合订本 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [coin.tex L159](../chapters/applications/coin.tex#L159) | `in:subspace` | 5.9 | 5.7 | 58 | 115 | 109 | 189 → 121 |
| [coin.tex L166](../chapters/applications/coin.tex#L166) | `prop:unitary` | 5.13 | 5.13 | 58 | 122 | 116 | 189 → 128 |
| [dual-energy.tex L74](../chapters/applications/dual-energy.tex#L74) | `prop:ellind` | 5.4 | 5.11 | 77 | 120 | 114 | 208 → 126 |
| [dual-energy.tex L82](../chapters/applications/dual-energy.tex#L82) | `eq:elliptic-deriv` | 5.5 | 5.11 | 77 | 118 | 112 | 208 → 124 |
| [tower.tex L11](../chapters/applications/tower.tex#L11) | `in:odd` | 5.6 | 5.5 | 86 | 113 | 107 | 217 → 119 |
| [iib.tex L51](../chapters/applications/iib.tex#L51) | `in:odd` | 5.6 | 5.5 | 103 | 113 | 107 | 234 → 119 |
| [connection.tex L3](../chapters/frontiers/connection.tex#L3) | `eq:assoc2` | 5.10 | 5.6 | 111 | 114 | 108 | 242 → 120 |
| [connection.tex L132](../chapters/frontiers/connection.tex#L132) | `in:odd` | 5.6 | 5.5 | 113 | 113 | 107 | 244 → 119 |
| [clock-windows.tex L42](../chapters/frontiers/clock-windows.tex#L42) | `eq:chord` | 5.14 | 5.14 | 134 | 122 | 116 | 265 → 128 |
| [clock-windows.tex L103](../chapters/frontiers/clock-windows.tex#L103) | `prop:tau` | 5.12 | 5.10 | 135 | 116 | 110 | 266 → 122 |
| [clock-windows.tex L113](../chapters/frontiers/clock-windows.tex#L113) | `in:subspace` | 5.9 | 5.7 | 136 | 115 | 109 | 267 → 121 |
| [clock-exercises.tex L58](../chapters/frontiers/clock-exercises.tex#L58) | `prop:tau` | 5.12 | 5.10 | 142 | 116 | 110 | 273 → 122 |
| [honeycomb.tex L183](../chapters/frontiers/honeycomb.tex#L183) | `prop:ellind` | 5.4 | 5.11 | 150 | 120 | 114 | 281 → 126 |
| [sunrise-boundary.tex L42](../chapters/frontiers/sunrise-boundary.tex#L42) | `eq:PF` | 5.16 | 5.16 | 151 | 123 | 117 | 282 → 129 |
| [dispersion.tex L99](../chapters/frontiers/dispersion.tex#L99) | `eq:elliptic-deriv` | 5.5 | 5.11 | 159 | 118 | 112 | 290 → 124 |
| [relative-exercises.tex L34](../chapters/frontiers/relative-exercises.tex#L34) | `lem:subreturn` | 5.11 | 5.9 | 160 | 116 | 110 | 291 → 122 |
| [relative-exercises.tex L38](../chapters/frontiers/relative-exercises.tex#L38) | `in:subspace` | 5.9 | 5.7 | 160 | 115 | 109 | 291 → 121 |
| [tunnel.tex L52](../chapters/frontiers/tunnel.tex#L52) | `eq:elliptic-deriv` | 5.5 | 5.11 | 164 | 118 | 112 | 295 → 124 |
| [tunnel.tex L81](../chapters/frontiers/tunnel.tex#L81) | `prop:ellind` | 5.4 | 5.11 | 165 | 120 | 114 | 296 → 126 |
| [three-loops.tex L111](../chapters/frontiers/three-loops.tex#L111) | `in:odd` | 5.6 | 5.5 | 178 | 113 | 107 | 309 → 119 |
