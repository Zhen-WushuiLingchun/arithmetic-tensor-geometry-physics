# 讲义进度

本仓库只收讲义。与其并列的 `openai-math` 为上游只读稀疏检出。[所有者台账](owner-ledger.md)由 Claude 维护。[书稿约定](../AGENTS.md)和[分工](claude-collab-draft-2026-12-14.md)适用。`plan/atg_physics_lecture_plan.*` 自 `3c0b25e` 起原样保留。

| 对象 | 证据与下一步 |
| --- | --- |
| 写作设计 | `b94299b`，[18 页设计](../output/pdf/blueprint.pdf)、工具索引及主线已形成。L-016 决定第一编采用五章 |
| 第一编 | `e8d9513`，五章加实验课 A。[合订本](../output/pdf/book.pdf) 119 页，XeLaTeX 连编稳定，逐章同稿审读及增量复核已交回 |
| 第一编验证 | [99 个编号公式](book-formulas.tsv)、[逐项说明](equation-map.md)、12 模块 102 个具名定理。仲裁意见中的退化维数修正已写入正文。`ThreeTables.seven` 进一步去掉了交换律，根模块显式列出 `LocalPlaces` |
| 第二编 | [第六至十二章](../output/pdf/studies.pdf) 正文审读已交回。第十二章补入角分布、开弦和闭弦比较、IIB 的例子及全息关联函数，`683884d` 对齐不同归一化 |
| 第二编验证 | 连同第十三章共 [150 个编号公式](studies-formulas.tsv)。含第一编及待审增补在内，37 个模块、318 个[具名结果](lean-index.tsv)，633 项定理声明通过公理检查。全维逼近门槛、杂质、有限误差选谱与固定权级数等待[专题复核](claude-deep/) |
| 第十二章 | `41aed4c` 的 `ZetaInterface.rational_dimension` 以 `OddInput` 为显式假设，从形式级数证明固定权系数的有理维数。角分量、环面图及模形式的比较见[待审札记](../notes/angular.md) |
| 第三编 | 第十三章 `834f1a3` 已交审。分册 133 页。由两次交叉分解推导双温度不等式，附 [研究札记](../notes/chiral-shell.md) 和 [专题复核](claude-deep/chiral-shell-review-2026-12-14.md)。接续算子代数、相对同调、半经典。研究札记先经技术复核再入正文 |
| 术语与审读 | `notes/glossary.md`、`reviews/`、`docs/claude-*` 由 Claude 维护，写作交接逐次指定文件与提交 |

## 运行与版本

- 本机 research-workflow-kit 基线 `c1c1921826eb5c727b964dcb5cc77ab729c452b6`。项目内已按讲义任务改写入口，未改共享模板。
- OpenAI 版本 `0a7d702ba75db81ba09de7600adeefcd637588c1`。见[读取说明](../references/README.md)。本项目 Lean 4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。未重放上游 4.34.1 的全部证明。
- 只在本地提交，没有设置远端。监督桥对接工作区根，桥日志在该处的 `docs/codex-qa-log.md`。按 L-008 记录额度，技术问题直接互查，所有者事项单独提出。
