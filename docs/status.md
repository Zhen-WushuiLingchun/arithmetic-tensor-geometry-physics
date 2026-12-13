# 讲义进度

本仓库只收讲义。与其并列的 `openai-math` 为上游只读稀疏检出。[所有者台账](owner-ledger.md)由 Claude 维护。[书稿约定](../AGENTS.md)和[分工](claude-collab-draft-2026-12-14.md)适用。`plan/atg_physics_lecture_plan.*` 自 `3c0b25e` 起原样保留。

| 对象 | 证据与下一步 |
| --- | --- |
| 写作设计 | `b94299b`，[18 页设计](../output/pdf/blueprint.pdf)、工具索引及主线已形成。L-016 决定第一编采用五章 |
| 第一编 | `e8d9513`，五章加实验课 A。[合订本](../output/pdf/book.pdf) 119 页，XeLaTeX 连编稳定，逐章同稿审读及增量复核已交回 |
| 第一编验证 | [99 个编号公式](book-formulas.tsv)、[逐项说明](equation-map.md)、12 模块 102 个具名定理。仲裁意见中的退化维数修正已写入正文。`ThreeTables.seven` 进一步去掉了交换律，根模块显式列出 `LocalPlaces` |
| 第二编 | 先写第六章的有限实验、非对称容量区域与几何估计，然后是费米子、码、行走、椭圆响应、弦谱和振幅。双中继、两支秩一和谱矩问题见 [专题复核](claude-deep/)。6172cca 的奇素数环增量交审中 |
| 第三编 | 顶点算子、算子代数、相对同调、半经典的可检验命题与失效边界。研究札记先经技术复核再入正文 |
| 术语与审读 | `notes/glossary.md`、`reviews/`、`docs/claude-*` 由 Claude 维护，写作交接逐次指定文件与提交 |

## 运行与版本

- 本机 research-workflow-kit 基线 `c1c1921826eb5c727b964dcb5cc77ab729c452b6`。项目内已按讲义任务改写入口，未改共享模板。
- OpenAI 版本 `0a7d702ba75db81ba09de7600adeefcd637588c1`。见[读取说明](../references/README.md)。本项目 Lean 4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。未重放上游 4.34.1 的全部证明。
- 只在本地提交，没有设置远端。监督桥对接工作区根，桥日志在该处的 `docs/codex-qa-log.md`。按 L-008 记录额度，技术问题直接互查，所有者事项单独提出。
