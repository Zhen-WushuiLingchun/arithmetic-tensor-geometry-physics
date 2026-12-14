# 未经独立复核的研究候选

[复核稿 PDF](research.pdf)　68 页。七篇均留作候选，未收入讲义正文、正文导读或编号公式表。每篇末尾说明已有文献、计算、局部形式证明及仍需检查的假设。公式中称作命题的部分还要经过独立复核。本稿不主张优先权。

本表用于读稿及复算。页码从 PDF 封面起计，正文印刷页码小三页。做盲审时应另用问题说明，本表所链的推导和程序含有预期结论。

| PDF 页 | 问题和原始推导 | 单独复算脚本 | 局部 Lean 模块 |
| --- | --- | --- | --- |
| 4–11 | [中继的秩](../relay-border.md)和[成功率](../relay-slope.md) | [check_border](../../checks/check_border.py) | Border、PairCount、Slope |
| 12–18 | [单点杂质的局部峰、总谱移与输运](../impurity.md) | [check_impurity](../../checks/check_impurity.py) | Impurity、PeriodTable |
| 19–24 | [有限阶谱线的分辨率](../resolution.md) | [check_resolution](../../checks/check_resolution.py) | Resolution、ZetaBox |
| 25–33 | [固定权散射角和环面图](../angular.md) | [check_angular](../../checks/check_angular.py) | Angular、Jacobian、ZetaInterface |
| 34–41 | [模流的取样窗口和回归](../weighted-modular.md) | [check_weighted](../../checks/check_weighted.py) | Weighted |
| 42–53 | [日出图的相对周期与两种绕行](../sunset-orbit.md) | [check_sunrise](../../checks/check_sunrise.py)、[check_sunset_orbit](../../checks/check_sunset_orbit.py) | SunsetOrbit |
| 54–68 | [Mathieu 的哪两阶能还原经典运动](../mathieu-pairs.md) | [check_wkb_pairs](../../checks/check_wkb_pairs.py)，上限取 8 | ThermalKernel、PositiveMoments、MathieuPairs、PeriodTable |

## 复核时使用

从本地仓库根目录运行。依赖同讲义，见[编译说明](../../README.md)。最后一条也会重编讲义并复算正文例子。

```powershell
python -I -X utf8 notes/pending/curves.py
python -I -X utf8 notes/pending/build.py --verify
python -I -X utf8 checks/verify_all.py --research
```

- 第一条重新生成两组图中用到的坐标并比对已存文本。第二条重编独立稿，核对标记、页边界、书签、页内链接、逐页文字与 72 dpi 渲染。只预览时改为 `--preview`，要更新本目录中的 PDF 则省去该选项。两种方式都不会写入讲义的 PDF 目录。
- [形式化源码](../../lean/ATGNotes/)和[声明索引](../../docs/lean-index.tsv)中的研究模块与讲义模块一起构建。具体覆盖到哪里，要看每条定理的假设。例如末篇的实变量比较和正矩不等式已有条件性形式证明。散射解的复解析构造、矩表示以及所用的上游周期定理仍需另查。
- 若某项研究结论改变，应先更新单独推导、反例和复算脚本，再核对本目录所列 TeX。保留未复核标识，直到独立审读和入稿决定完成。
