# 讲义进度

本仓库的原提案从 `3c0b25e` 起保留。当前轮按所有者的“先规划”交付选材、可执行的成书方案与样章，研究札记单列，不以试读稿代称整书完稿。台账见 [owner-ledger.md](owner-ledger.md)。项目根为本目录的上一级，监督桥监听工作区根（再上一级）。

| 文件 | 状态 | 当前负责人 | 本轮要核对的问题 |
| --- | --- | --- | --- |
| plan/blueprint.tex | 写作中 | Codex | 从实验问题排序、原文依赖、反例、研究与教学差别 |
| chapters/ch01.tex | 交审 | Claude | 三站点的同一标签、码态的割和读者的第一份证明 |
| chapters/ 与 notes/ 下的专题 | 推导中 | Codex | 交叉纠缠的保真度、费米子与码态、五环与七环的回归 |
| lean/ 与 checks/ | 首章两模块已编译 | Codex | 有限算例的对象与条件推理分列 |
| notes/glossary.md、reviews/、docs/claude-* | 独立维护 | Claude | 术语与同稿交叉复核 |

## 版本与恢复

- 工作流来自本机 research-workflow-kit 的 `c1c1921826eb5c727b964dcb5cc77ab729c452b6`。原始指纹在项目内 kit-source.json。按本任务修改了本地入口，未修改共享模板。
- OpenAI 数学原稿冻结在 `0a7d702ba75db81ba09de7600adeefcd637588c1`，ATG 目录为 12 月 11 日版，内页署期为 12 月 9 日。
- Lean 4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。共享缓存的九个工作树核对通过。上游 4.34.1 项目未在此重放。
- 仅本地，无远端。桥日志见工作区上层 docs/codex-qa-log.md。例子指定提交交审，交回后复查 diff。依 L-008，2026-12-14 00:22（东京）周已用 56% 为起点，上限再用 25 个百分点。
