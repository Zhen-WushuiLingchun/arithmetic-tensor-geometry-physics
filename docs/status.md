# 讲义进度

## 2026 年 12 月 15 日　新版提纲第一阶段检查点

**两个里程碑均已通过审查，提案待所有者审定。** 从[章级提纲](../plan/v1/outline.md)进入十篇 59 个候选章。见[任务书及 L-032 更新](codex-task-2026-12-15-outline-core.md)与[台账 L-029 至 L-033](owner-ledger.md)。章号、分卷、书名和后续写作顺序仍可调整。

- **核心准备。** `014536b` 交付[篇级骨架](../plan/v1/skeleton.md)、[三条试点](../plan/v1/pilots.md)及[文献图谱](../plan/v1/references.md)。[第一轮审查](../reviews/plan-v1-milestone1-claude.md)含恢复次序更正。两种次序的辐射熵都相同，只有先交 C 再交 B、D 时，两个编码首次完全恢复的时刻不同。
- **章级提纲。** `a54df40` 细分十篇，列出每章的读者路径和撤去工具后的对照。第四篇的[定义与证明安排](../plan/v1/part-04.md#iv-defs)分列谱点、欧氏相容性、模比较和各位比较。V.4 的码态定值用 ATG 附录 A，V.5 与 IX.3 沿用此结论。VI.2、VI.4、VII.2 的算术输入依次来自曲线周期子空间定理、Adelic H.1、奇 zeta 值预印本。VII.5 的局部积分可直接求和，VIII.7 的新转换障碍尚待研究。
- **检查范围。** `a54df40` 的 96 条直接先修无环，318 个本地链接中含 239 个锚点，所指 42 个旧 Lean 模块与 14 个脚本可查。OpenAI 固定提交 `0a7d702` 的 28 处文件或行号可回查。`9c49268` 的[第二轮审查](../reviews/plan-v1-milestone2-claude.md)独立复核先修图、选题落点、IV.7 与 V.4 的数值等。`4c2fd8c` 补正审查第 4 节的工具归因。Claude 对 I–III、VI、IX、X 只抽查标题、先修及性质，未逐章复审全部文献与推导。
- **执行范围。** 14:10 至约 15:10，共约一小时。15:07 周额度读数从起点 1% 到 3%，约用 2 个百分点，上限 15 个百分点。三条只读资料线分别覆盖 I–III，V、VIII，IX–X，均已停止，详见[成员交接](../SUBAGENTS.md)。本阶段只在本地提交，未推送、建分支或打标签。未动旧稿、验证数据或输出，未编译，未运行 Lean，未启动后台计算。
- **恢复位置。** 先等所有者审定章纲、正式书名和后续顺序。建议的试写线为 III.3 至 IV.1–7。IV.10 的共轭制备与 VIII.7 的融合转换各为独立候选研究题，不作后文前提。均未开工。

## 旧稿交接记录

截至 2026 年 12 月 14 日，已形成全书初稿。与本仓库并列的 `openai-math` 是只读稀疏检出。[所有者台账](owner-ledger.md)由 Claude 维护。[书稿约定](../AGENTS.md)及[分工](claude-collab-draft-2026-12-14.md)适用。`plan/atg_physics_lecture_plan.*` 自 `3c0b25e` 起原样保留。

## 交付与证据

| 对象 | 版本及已核对的范围 |
| --- | --- |
| [合订本](../output/pdf/lecture.pdf) | 初订 `b307589`，导读审读版 `880bdc3`。第一编重排后 327 页，三编 16 章，实验课 A。前言接三页入门实验和四条可点击路线 |
| [第一编](../output/pdf/book.pdf) | 五章与实验课 A，142 页，较 119 页增 23 页。新增[29 条定义、13 个证明路线框与分章对照](part1-framework-index.md)，含两页依赖图、四个例子与界限、一页自测。[99 条编号公式](book-formulas.tsv) |
| [第二、三编](../output/pdf/studies.pdf) | `d4fc655`，第 6 至 16 章，185 页。此次正文只同步 17 处跨册编号。[226 条编号公式](studies-formulas.tsv)。包含第 13 章双温度推导与[专题复核](claude-deep/chiral-shell-review-2026-12-14.md) |
| [写作设计](../output/pdf/blueprint.pdf) | `b94299b`，18 页。`28d32c5` 同步书目。工具部分依 L-016 分五章，具体取舍以成稿为准 |
| 排版复算 | [325 条编号公式](lecture-formulas.tsv)，连同其余标号共 436 项跨版核对，20 个分册手填引用。四份 PDF 检查目录、页内链接、页码、文字边界并以 72 dpi 逐页比较。未自动验证外网链接可达性 |
| 语义与算例 | [逐项说明](equation-map.md)、[逐章审读](../reviews/)和[专题复核](claude-deep/)。正文 14 组复算，涉及代数符号、有限穷举、有理区间和浮点对照。含假设的定理仍保留输入 |
| 本地形式化 | `bad3034`，54 个模块加根模块，486 个[具名结果](lean-index.tsv)，含辅助声明 1065 项。只允许 `propext`、`Classical.choice`、`Quot.sound`。统计包含札记，范围以每条声明的类型和逐项说明为准 |
| 研究事项 | `f2a0be6`，七篇未经独立复核的研究候选，独立底稿 68 页。原始推导在 `notes/`，[复核目录与命令](../notes/pending/README.md)在 `notes/pending/`。对应数值对照用 `--research` 另行执行。未写进正文、导读或主书公式索引，未作首创性认定 |

## 复算与交接

本轮按[第一编框架任务及修订一](codex-task-2026-12-14-part1-framework.md)增补正文。`python checks/verify_all.py` 默认 18 项通过。`verify_print.py` 对照出版件和新编预览，四份 PDF 的目录、标号、文字、链接和逐页渲染一致，合订本含 1181 个页内链接。五章数学主线对物理节的编号引用为零。[跨册引用表](part1-framework-index.md#cross-references)同时列出分册和合订本的来源页、目标页。第一编 99 条编号公式在[逐式对照](equation-map.md)中均可回查。第五章首次回归步数表的数值与校验脚本未变。此次只跑默认检查，未执行独立札记计算，也未重建上游 Lean 工程。

### 此前的复算记录

2026 年 12 月 14 日按 `f2a0be6` 的源文件作交付复算。`python -I -X utf8 checks/verify_all.py --upstream --research` 的 26 项全部通过。四份正式 PDF 重编后与交付件逐页一致，合订本含 819 个页内链接。上游九篇固定稿核对 52 份文件的文本指纹。独立底稿另以 `python -I -X utf8 notes/pending/curves.py` 和 `python -I -X utf8 notes/pending/build.py --verify` 核对坐标、七篇的标识、链接、逐页文字和渲染。通过这些检查仍不能代替独立的数学与物理复核。

- 在根目录用 `python checks/verify_all.py --upstream --research` 复算，详见[入口说明](../README.md)。逐次输出在忽略目录 `tmp/verify/`。维护正文时同时检查合订、分册和选题设计的共享文献。
- 本机 research-workflow-kit 基线 `c1c1921826eb5c727b964dcb5cc77ab729c452b6`。项目内按讲义任务改写入口，未改共享模板。
- OpenAI 版本 `0a7d702ba75db81ba09de7600adeefcd637588c1`。见[读取说明](../references/README.md)。本项目 Lean 4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。未重放上游 4.34.1 的全部证明。
- 只在本地提交，没有设置远端。`notes/glossary.md`、`reviews/`、`docs/claude-*` 由 Claude 维护。监督桥对接工作区根，桥日志在该处的 `docs/codex-qa-log.md`。按 L-008 记录额度，技术问题直接互查，所有者事项单独提出。
