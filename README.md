# 张量算术几何及其在物理中的应用

**[阅读合订本](output/pdf/lecture.pdf)**　327 页，16 章和一堂实验课。假定读者学过线性代数、微积分和两态量子系统。先翻到 PDF 第 10 页，拿纸笔试一试两条路径上的振幅能不能互相帮忙。第 12 页有四条可点击的阅读路线。

## 想先解决哪个问题

| 从一个实验出发 | 读哪些章 | 要抓住的数学 |
| --- | --- | --- |
| 两条传送纠缠的路径叠加，能否用极低的成功率换高保真度？ | 1–3、6、7、13 | 各按一种分组算的秩没有可加性。给两根线同时定价，再把代价的差换成保真度上界 |
| 一颗粒子在七格环上为什么可能比五格环更早回来？ | 4、5、9、14 | 对数的有理关系、同时逼近、读出的究竟是概率还是振幅 |
| 同一只单摆怎样替晶格、三粒子相空间和超导电路做计算？ | 5、10、15、16 | 改写积分，分清两条闭路和有边界的路径，追踪周期的导数 |
| 从四个低能系数能不能断定至少有几条谱线？ | 5、11、12 | 矩矩阵的正性给一个下界，限定谱线位置的数域会给出另一个下界 |

喜欢格点问题可插读第 8 章。尝试把一次测量后消失的信息找回来，再去第 15 章看更换系数怎样改变闭链。

- [第一编分册](output/pdf/book.pdf)　142 页。正文第 1–6 页用同一张表介绍五层对象。第 119–120 页查证明依赖，第 121–122 页读四个例子与界限，第 123 页自测。每章先讲数学，再讲物理用法，实验课 A 可在第二章之后读。另有[29 条定义和 13 个证明路线框的索引](docs/part1-framework-index.md)。
- [第二、三编分册](output/pdf/studies.pdf)　185 页。第 6 至 16 章，从中继、费米子、量子码、散射振幅一直讲到顶点算子、模流、相对同调与量子隧穿。
- [写作与选题设计](output/pdf/blueprint.pdf)　18 页，保留选例的来由和取舍。[逐节工具表](plan/tool-index.md)和[原提案](plan/atg_physics_lecture_plan.pdf)可供对照，成稿章节以合订本为准。
- [证明与实验对照](docs/equation-map.md)列出每组公式依赖的纸面推导、外部输入、Lean 声明和数值复算。[合订本式号表](docs/lecture-formulas.tsv)可按印刷页码找回源文件与行号。[文献版本](references/README.md)、[进度](docs/status.md)和[审读记录](reviews/)另列。

## 在仓库根目录复算

```powershell
python -m pip install -r checks/requirements.txt
python checks/verify_all.py --examples-only
python checks/verify_all.py
```

第一条复算命令只跑正文的 14 组例子。第二条还会重编四份 PDF 到 `tmp/pdfs`，逐页比较文字、图像、书签、内部链接与公式页码，再构建和检查本地 Lean。逐项日志放在 `tmp/verify/`。若相邻目录已有固定版 `openai-math`，可加 `--upstream` 核对所读文献的源码指纹。常规复算不需要联网或访问上游仓库。书中“实验”指计算、制备方案或可检验的预言，未进行硬件实验。

- **排版。** XeLaTeX、ctexbook、unicode-math、XITS、TikZ。首选思源宋体和 Noto Sans CJK SC，备用 Fandol。脚本使用 MiKTeX 的 `-disable-installer`。换字体或 TeX 版本可能改变像素和页码。确认改稿后用 `python checks/build_pdf.py` 写入交付目录，再用 `python checks/index_formulas.py book studies lecture --write` 更新索引。
- **证明。** Lean 和 Mathlib 由 `lean/lean-toolchain` 和 `lean/lake-manifest.json` 固定。通常在 `lean` 下用 Lake 取得依赖和缓存。本机共享构建可先在 PowerShell 7 运行 `./lean/use-cache.ps1`，核对各依赖的提交和已跟踪文件后写入本地路径覆盖。`python checks/check_lean.py` 将证明及其传递公理、源码指纹与[索引](docs/lean-index.tsv)比较。修改后以 `--write` 刷新。索引也包含独立研究札记的模块，不能把统计数读成已经形式化的正文公式数。
- **外部输入。** 本地 Lean 与 OpenAI 预印本所用版本不同。讲义在调用深层结果处写出所用陈述及假设，未重放上游整个证明工程。脚本 `verify_upstream.py` 核的是文献版本。要使用别处的只读检出，可给它传 `--source`。
