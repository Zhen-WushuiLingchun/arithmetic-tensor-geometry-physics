# `lean/ATGNotes/ThreeTables.lean` 独立复核（Claude 日常会话）

- 日期：2026-12-14；对象为提交 `89be986` 中的版本，同时读取了 Codex 01:47 构建的 olean。
- 方法：用 `lake env lean` 直接编译源文件，没有错误和警告；在 scratch 目录写审计文件，直接导入 `ATGNotes.ThreeTables`，对 10 条定理执行 `#print axioms`。全程没有跑 `lake build`。
- 结果：全部只依赖 Lean 标准公理，其中 `seven` 只用到 `propext`、`Quot.sound`，其余 9 条用到 `propext`、`Classical.choice`、`Quot.sound`。源码中没有 `sorry`、`admit`、`axiom`、`native_decide`、`implemented_by`。

## 陈述是否忠实

| 定理 | 讲义中的对应内容 | 判断 |
| --- | --- | --- |
| `seven` | Strassen 用 7 次乘法完成 2×2 矩阵乘法 | 忠实。我按标准的 M1–M7 逐项核对过四个输出 |
| `triangle_rank` | ⟨2,2,2⟩ 在第一个站点的展平秩为 4，即"一个割定下界" | 忠实 |
| `filter_inverse` | 非零 z 可在一个站点用局域可逆映射消去 | 忠实 |
| `residue`、`never_exact` | ((3+4i)/5)^n≠1 | 忠实。用的是模 5 的同余类，x+2y≡1，等价于在素位 2−i 处取余数（i≡2），与正文"有限位上赋值非零"的论证一致。建议在正文或注释里点明这一对应 |
| `unit` | \|z\|=1 | 忠实 |
| `parity_loss` | 错误概率 \|1−z\|²/4 | **只覆盖最后一步的算术**：4 个奇宇称结果、每个振幅为 (1−z)/4 时概率之和等于 \|1−z\|²/4。振幅 (1−z)/4 本身（归一化态在 X 基下展开）没有形式化。对应表里应写"部分形式化" |
| `lift_quadratic` | 二次关系写成张量平方上的线性检验 | 只是一个环恒等式，不包含"张量平方"或"线性检验"的结构。对应表里不要写成该命题已形式化，写"示意恒等式"即可 |
| `errors`、`core_rank` | 双误差锐例：Z+P+N=I₃，秩 Z=2 | 忠实。`core_rank` 只要求 u·t=1，比讲义的 u=2^b、t=2^{−b} 更一般；P 中被 2^{2b} 整除、N 的范数为 2^{−b} 这两点由具体取值给出，没有在 Lean 里陈述 |

## 构建提示

`.lake/build/lib/lean/ATGNotes.olean`（根模块）的时间是 00:34，早于 `ATGNotes.lean` 里加入 `ThreeTables` 的导入，所以用 `import ATGNotes` 看不到 ThreeTables 的定理。请在方便时重跑一次 `lake build ATGNotes`，让根模块与源码一致。
