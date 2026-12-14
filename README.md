# 张量算术几何及其在物理中的应用

> **状态：未定稿的工作草稿。** 现有内容能编译、推导和数值都经过核对，但写法和结构离一本可读的教材还有明显距离，下文“当前的不足”一节列出了作者自己的判断。引用或转述前请先读那一节。

这是一份中文讲义，取材于 OpenAI 在 2026 年发布的一组预印本：张量渐近谱的欧氏几何（ETG）、张量算术几何（ATG）、跨位比较与 Hodge 过滤（Adelic）、周期的单值群与代数关系（Mono）、奇 zeta 值的代数无关性（Odd）。所用版本固定在 [openai/math 的一个提交](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1)。本仓库与 OpenAI 没有隶属关系，也不是官方材料。

## 写作方式

讲义的正文主要由 AI 写成：

- **起草：** OpenAI Codex 写出各章初稿、配套的 Python 数值检验和 Lean 证明。
- **复核：** Anthropic Claude 独立重推公式，重算数值，构建 Lean 并做公理审计，核对引文原文，并修改措辞。复核记录在 [reviews/](reviews/)，较深的独立复核在 [docs/claude-deep/](docs/claude-deep/)。
- **作者：** 仓库所有者决定选题、写法和取舍。这些决定逐条记在 [docs/owner-ledger.md](docs/owner-ledger.md)。

复核能保证推导和数字可以复查，却不能保证讲法好读、重点得当。下面列出的不足主要就出在这一层。

**关于提交号。** 作者本地的工作仓库用 SHA-1，本仓库的历史是从那里转换成 SHA-256 的副本，文件内容、提交说明和先后顺序都不变。复核记录和决定记录里提到的提交号（如 `d68f4ae`）都是本地的 SHA-1 编号。每个提交的说明末尾有一行 `Original-commit:`，记着对应的 SHA-1 编号，可按此对照。

## 当前的不足

以下是作者对现稿的评估，也是下一轮修订要解决的问题。

1. **AI 写作的痕迹太重。** 句子短而密，概念常常一个接一个抛出来，缺少教材应有的铺垫、取舍和节奏。不少段落读起来像核对清单，而不像讲解。
2. **第一编的数学主线还不清楚。** 第 1–5 章要介绍的是张量算术几何这个工具本身：它的对象是什么，怎样定义，有哪些性质，哪些结论依赖它。现稿虽然已补上 29 条编号定义、依赖图和自测，但叙述仍靠例子推动，概念之间的层次和动机不够清晰，深度也不够。记号和术语离专业教材还有差距。
3. **数学工具和物理之间的衔接很弱。** 各物理章大多是直接从某个对象出发推导，没有交代物理问题怎样自然地引出这个工具，读者看不出“为什么要这样算”。
4. **第二、三编（第 6–16 章）几乎全是推导和例子。** 既没有显出物理的特色，也没有显出数学的特色。重点不突出，专业程度偏低。
5. **与前沿课题的衔接处理得差。** 以第 13、14 章为例（手征场、顶点算子与算子代数中的模流）：读者进去只看到一个“钟”的计算，看不出拓扑序、顶点算子代数是怎样出现的，结果是怎样算出来的，也看不出和自己的领域有什么关系。其他前沿章节也有类似问题。

## 修订方向

下面是计划，尚未开始执行，具体安排可能调整。

- **第一编改为专门讲清数学工具。** 可能删去前几章里的物理内容，按“对象、定义、性质、证明”的顺序把张量算术几何讲完整，并改用该领域通行的记号和语言，争取在专业程度上与同类教材看齐。
- **重写数学通向物理的路径。** 参照 R. Shankar《Principles of Quantum Mechanics》和 J. Schwichtenberg《Physics from Symmetry》的写法：先把数学工具讲透，再一步步说明物理怎样从这个工具出发。每个物理章都要写明，这个问题为什么需要这个工具，换成别的工具会缺什么。
- **前沿章节先交代背景。** 先介绍相关领域的问题和标准框架，例如拓扑序、顶点算子代数和模流各自的来历，再说明本书的工具在其中起什么作用，并标出这一章的重点与边界。

## 现有内容

- [合订本](output/pdf/lecture.pdf)：327 页，16 章和一堂实验课。读者需要学过线性代数、微积分和两态量子系统。
- [第一编分册](output/pdf/book.pdf)：142 页，第 1–5 章。另附[定义与证明路线索引](docs/part1-framework-index.md)。
- [第二、三编分册](output/pdf/studies.pdf)：185 页，第 6–16 章，内容包括中继、费米子、量子码、散射振幅、顶点算子、模流、相对同调与量子隧穿。
- [写作与选题设计](output/pdf/blueprint.pdf)：18 页。另有[逐节工具表](plan/tool-index.md)和[最初的提案](plan/atg_physics_lecture_plan.pdf)。
- [证明与实验对照](docs/equation-map.md)：列出每组公式依赖的纸面推导、外部输入、Lean 声明和数值复算。
- [合订本式号表](docs/lecture-formulas.tsv)：可按印刷页码找回源文件和行号。
- [文献版本](references/README.md)和[进度](docs/status.md)。

[notes/](notes/) 下是尚未经过独立复核的研究候选，不属于正文。`notes/pending/research.pdf` 的封面也注明了这一点。

## 复算

在仓库根目录运行：

```powershell
python -m pip install -r checks/requirements.txt
python checks/verify_all.py --examples-only
python checks/verify_all.py
```

- 第一条命令只跑正文的 14 组例子。
- 第二条命令还会重编四份 PDF 到 `tmp/pdfs`，逐页比较文字、图像、书签、内部链接和公式页码，再构建并检查本地 Lean 工程。日志写在 `tmp/verify/`。
- 常规复算不需要联网。相邻目录有固定版本的 `openai-math` 时，可加 `--upstream` 核对文献源码的指纹。
- 书中所说的“实验”指计算、制备方案或可检验的预言，没有做过硬件实验。

**排版。** 用 XeLaTeX，宏包有 ctexbook、unicode-math、XITS 和 TikZ。中文字体首选思源宋体和 Noto Sans CJK SC，备选 Fandol。换字体或换 TeX 版本可能改变页码。改稿后用 `python checks/build_pdf.py` 写入交付目录，再用 `python checks/index_formulas.py book studies lecture --write` 更新索引。

**Lean。** Lean 和 Mathlib 的版本由 `lean/lean-toolchain` 和 `lean/lake-manifest.json` 固定，在 `lean/` 下用 Lake 取得依赖。`python checks/check_lean.py` 把各条证明及其依赖的公理与[索引](docs/lean-index.tsv)比对。工程里没有 `sorry`，也没有自设的公理。索引还包括研究札记的模块，所以其中的条目数不等于已经形式化的正文公式数。

**外部输入。** 本地 Lean 工程与上游预印本所用的版本不同。讲义在调用深层结果的地方写出所用的陈述和假设，没有重放上游的整个证明工程。

## 目录

| 路径 | 内容 |
| --- | --- |
| `book.tex`、`studies.tex`、`lecture.tex` | 三份书的入口文件 |
| `chapters/` | 各章正文 |
| `tex/` | 宏包与参考文献 |
| `checks/` | 数值检验、构建与复核脚本 |
| `lean/` | Lean 4 工程 |
| `docs/` | 索引、进度、作者决定记录和深度复核 |
| `reviews/` | 逐章复核记录 |
| `notes/` | 未经复核的研究候选 |
| `plan/` | 最初的提案和选题设计 |
| `output/pdf/` | 编好的 PDF |

## 许可

尚未选定。
