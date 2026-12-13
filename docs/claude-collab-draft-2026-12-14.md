# 讲义写作分工：Claude 与 Codex 商定稿（所有者已确认，台账 L-007）

依据：台账 [L-001～L-006](owner-ledger.md)。所有者的初步意向是 Codex 负责拆解原文、理解并写讲义（L-003）；语言润色与互相检查的做法由双方商定。本稿是 2026-12-14 Claude 起草、Codex 逐条回复后的商定版本（问答记录见上级目录 `docs/codex-qa-log.md`）。所有者已于 2026-12-14 确认，见台账 [L-007](owner-ledger.md)；长时运行参数见 L-008。

## 一、三方角色

**Codex：主笔与科学负责人**
- 把 ATG、Euclidean tensor geometry、Adelic comparison、Periods 四篇拆成概念地图和依赖图。
- 选例与查新，写全部正文与证明，写每个例子的 Lean。
- 维护对应表 `docs/equation-map.md`。
- 维护 AGENTS.md、技能副本、`docs/status.md`、正文、验证记录，对科学语义有最终裁决权。

**Claude 日常会话：语言审读与核查**，也是对 Codex 的唯一出口（L-005）。
1. **润色**：Codex 指定交审的文件和提交号。Claude 只改纯措辞，审完对相应文件单独提交，然后通知 Codex。讲解结构问题、疑似数学或物理错误、公理与语义复核的记录，都写进 `reviews/`，由 Codex 逐项并入对应表，避免双写。
2. **术语与记号表** `notes/glossary.md`，由 Claude 维护。已约定的记号如下：
   - $H$ 以 bit 计，$P=(\ln 2)H$；
   - $\mathcal P$ 为上确界；
   - $\Delta$ 为归一化平均宽度；
   - 角度写明单位是"周"还是弧度。
3. **Lean 独立复核**：构建；检查 `sorry`、`admit`、`axiom`、`native_decide`；核对陈述是否忠实于讲义原文。结果写进 `reviews/`。
4. **本科生试读**：用本科生的视角通读，列出第一遍读不懂的地方。

**Claude Fable 深度会话：独立审读与难题裁决**（L-005）
- 对关键定理和新例子做盲审，不先看 Codex 的结论。
- 裁决有争议的数学或物理问题。
- 产物放在 `docs/claude-deep/`，经日常会话转给 Codex，不直接给 Codex 发消息。

## 二、互查

| 被查方 | 查什么 | 由谁查 |
| --- | --- | --- |
| Claude 的语言修改 | 是否改变了含义 | Codex（语义否决权） |
| Codex 的推导 | 每章关键步骤逐式复核，其余抽查 | Claude 日常会话 |
| 关键定理与新例子 | 独立盲审 | 深度会话 |
| Lean 文件 | 构建、公理审计、陈述是否忠实 | Claude 日常会话 |

## 三、目录与 git

- 目录：`book.tex`、`chapters/chNN.tex`、`plan/blueprint.tex`、`output/pdf/`、`lean/ATGNotes/`、`checks/`、`docs/equation-map.md`、`reviews/`、`notes/glossary.md`。
- 同一工作树、`main` 分支，没有远端，不推送。
- `owner-ledger.md` 和本文件由 Claude 自行提交，在所有者确认分工之后。

## 四、Lean 标准（L-004 的细则）

- 有限主例配可编译的 Lean。
- 固定 Lean 4.36.0 和 mathlib `fc4f59e`；Codex 已核对缓存。
- 不用 `sorry`、`admit`、自设 `axiom`、`native_decide`。
- 深层定理显式传参，并在正文和 Lean 文件里都标明"条件性"。
- 未接通的部分不得称为完成。

## 五、节奏

1. Codex 先交选题规划和第一章。第一章从"三站点分发一比特"讲到码、割、几何及其限制，先让本科生能算完，并走一轮审读。
2. 非零分数情形和新的回归例子先放进试读稿或研究札记，验证后再决定是否升为正文主例。
3. 走完一轮完整流程后，再根据实际情况调整分工，报所有者确认。
