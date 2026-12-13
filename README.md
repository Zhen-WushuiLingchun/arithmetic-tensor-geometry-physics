# 张量算术几何及其在物理中的应用

一份从矩阵乘法起步的中文物理讲义。预备知识是线性代数、微积分和两态量子系统。

- [第一编　数学工具与实验](output/pdf/book.pdf)　从七次乘法到相位回归，五章和一堂实验课。第一次阅读可在第二章后转读实验课 A。想先看一个完整的物理优化问题，读第三章末的“两个负号能买到多少保真度”。
- [物理应用与前沿](output/pdf/studies.pdf)　现含第六至十三章。可从一次测量的成功次数、纠错码丢掉的方向，或一颗粒子沿七格环走了 2156 步的读数开始。偏爱散射的读者可直达第十章和第十一章，试用单摆的周期表计算三粒子相空间，再从前四个低能系数猜共振的位置。第十二章把角分布与全息相关函数接起来。第十三章末只用前 101 个能级，算高温下未知部分占多大比例。
- [写作与选题设计](output/pdf/blueprint.pdf)　全书的读者路线、选例理由和研究题目。[逐节工具表](plan/tool-index.md)解释各章为什么要引入这些构造。[原提案](plan/atg_physics_lecture_plan.pdf)另存。
- [讲义与证明的对应](docs/equation-map.md)说明纸面推导、局部形式化和引用定理各管哪一步。[原稿阅读入口](references/README.md)列固定版本。[进度](docs/status.md)与[审读记录](reviews/)记录已经交叉检查过的部分。

## 在仓库根目录复算

```powershell
python checks/build_pdf.py book studies blueprint
python checks/index_formulas.py book studies
python checks/check_foundations.py
python checks/check_relay.py
python checks/check_border.py
python checks/check_crossing.py
python checks/check_collinear.py
python checks/check_codes.py
python checks/check_walk.py
python checks/check_period_match.py
python checks/check_impurity.py
python checks/check_moments.py
python checks/check_resolution.py
python checks/check_channels.py
python checks/check_angular.py
python checks/check_chiral.py
python checks/check_lean.py
python checks/verify_upstream.py
```

- 排版使用 XeLaTeX、ctexbook、unicode-math、XITS、TikZ。首选思源宋体和 Noto Sans CJK SC，备用 Fandol。编译脚本使用当前 MiKTeX 的 `-disable-installer` 选项，缓存和逐次日志位于 `tmp/pdfs`，稳定后的文件复制到 `output/pdf`。切换字体可能改变页码，核对版面后再用 `index_formulas.py book --write` 更新索引。
- 算例使用 Python、NumPy、SciPy、SymPy、mpmath，不需要外部账号。已验证版本在 `checks/requirements.txt`。数学题里的“实验”指计算、制备方案或可以测量的预言，未进行硬件实验。
- Lean 使用 `lean/lean-toolchain`、`lean/lake-manifest.json` 固定的版本。一般环境用 Lake 在 `lean` 下取依赖及 Mathlib 缓存。本机共享构建可先在 PowerShell 7 运行 `./lean/use-cache.ps1`，它逐个核对依赖的 Git 提交与已跟踪文件，再写本项目忽略目录下的路径覆盖。`check_lean.py` 通过后比较具名结论、公理和源码指纹，改动证明后用 `--write` 刷新。
- 原文比对单独运行，默认查上一级的 `openai-math`，也可传 `--source` 指定已检出目录。其余步骤均不修改也不读取这个仓库。本地工程与上游 Lean 版本不同。
- 研究推论有专门的 [札记](notes/) 和 [复核目录](docs/claude-deep/)。把一个候选推导写入其中不代表讲义已收录，也不表示首创性已经确定。
