# 原始材料

本文采用 [openai/math 的固定提交](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1)。对应的稀疏检出与讲义仓库并列。本目录只存阅读入口与指纹，原稿和上游证明保存在它自己的仓库中。`checks/verify_upstream.py` 比对提交号与 [52 个文件的 SHA-256](upstream.tsv)。文本指纹统一换行为 LF，PDF 按原字节。

| 记号 | 先看 | 阅读时要问 |
| --- | --- | --- |
| ETG | [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)，1.1、4.1、5.3、6.2 | 同一套价格怎样同时容纳所有点。交叉构造允许哪个移位范围 |
| ATG | [Arithmetic tensor geometry](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026)，5.8、8.1、8.3、A.1、B.1 | 模比较和普通比较分别用在何处。相关界用的是平方重叠还是振幅。标签积有什么特殊性 |
| Adelic | [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026)，A.1、A10、B1、B3、G8–10、H.1 | 在哪一步需要将不同处的测试放进一个平均。为何必须给所有测试共同选择嵌入 |
| Mono | [Monodromy and algebraic relations among periods](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)，1、7.3、8.1 | 先查呈现是否允许，再查作用方向和轨道维数 |
| Odd | [Algebraic independence of odd zeta values](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026)，导言主要定理 | 线性无关、代数无关、在固定数域上的基给出的约束有何分别 |
| Scope | [Family 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) 与 [整数向量版子空间定理](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/CurvePeriodSubspace.lean#L84-L94) | 逐项核对系数域、光滑性、端点、有限处的选择、真子空间所用的底域 |

另四篇是有关 Schanuel、其 $p$ 进版本、Leopoldt 与 Gross–Kuzmin、Mumford–Tate 的预印本。它们交代结果的范围，核对指纹不表示已逐篇审完证明。各论文的版本按[发布记录](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md)及目录日期标记。ATG 的 PDF 内页日期与发布日期不同。

[验证范围说明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/README.md)和 Family 382 的排除项都要保留。引用上游的 Lean 比对陈述时，讲义将它用作外部前提。本地只构建本讲义的独立 Lean 工程。其他文献随具体论证列于 `tex/sources.tex`。
