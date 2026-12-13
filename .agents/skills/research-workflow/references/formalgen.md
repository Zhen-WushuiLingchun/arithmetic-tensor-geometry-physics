# 用 FormalGen 筛查组合

已有可溯源的模型或推导模块、需要判断哪些输入输出可以相连时，先做离线筛查。给每条候选接口记录量的含义、单位、载体、定义域和原文位置。适用于物理机制、数学构造或其他有明确接口的模型。筛查结果用来决定哪些连接值得继续推导，随后按本项目的标准检查物理解释、定理和数值证据。

准备把候选关系用于论文时，先写明它描述的物理过程及对应的数学映射，再对已核查、即将复用的关系建立本地 Lean 引理。在 [paper–Lean–CAS 对应表](verification.md) 中分别记录筛查回执、实际 Lean 声明及其内核检查结果。

## 运行

项目根目录下运行下列命令。第一条使用 FormalGen 随附的竹子与向日葵父模型记录。第二条读取本项目的三份 JSON。默认输出简短 JSON，`--full` 增加图、逐对状态、投影区间、保留和省略的条件及输入哈希。

```powershell
python .agents/skills/research-workflow/scripts/formalgen_screen.py
python .agents/skills/research-workflow/scripts/formalgen_screen.py --inputs checks/formalgen --full
```

脚本只读取输入和固定版本的上游文件，在临时目录运行 `benchmark/connection_screen.py`，把结果写到标准输出。它使用 Python 3.11+ 和 `z3-solver==5.1.0.0`。默认检出位置为 `~/.codex/tools/FormalGen`，可传 `--checkout` 或设 `FORMALGEN_CHECKOUT`。脚本优先用检出目录下的 `.venv`，也可传 `--python` 指定装好 Z3 的解释器。首次在 Windows 安装所需文件时可执行以下命令。其他系统使用相应的 `.venv/bin/python` 路径。

```powershell
$formalGen = python .agents/skills/research-workflow/scripts/formalgen_screen.py --print-checkout
git clone -c core.autocrlf=false https://github.com/lamm-mit/FormalGen.git $formalGen
git -C $formalGen switch --detach 84c9d2a565a9c4be022d13d3ca33522b044030e4
python -m venv "$formalGen/.venv"
& "$formalGen/.venv/Scripts/python.exe" -m pip install --no-deps --only-binary=:all: z3-solver==5.1.0.0
```

## 写入项目接口

参考固定检出的 `benchmark/interfaces/`。给项目自己的记录单独选目录，把原文式号、定义和单位变换写在相邻研究笔记。保留入选与排除的对照。

| 输入文件 | 内容 |
| --- | --- |
| `interfaces.json` | `nodes` 按对象 ID 记录 `owner`、`object`、`mutation`、`changed`。`object` 含 `name` 和字段名到单位的 `fields`，可加 `conditions` 及 `bounds`。`incoming`、`outgoing` 给每个对象列端口，空者填 `{}`。端口含 `kind`、`unit`、`dimension`、`carrier`。`maps` 可记录已知 `source`、`target`、`name` 和 `record`，`port_wires` 可记录内部同字段连接。单测直接连线时两者可为 `[]`。上游只提议跨 `owner` 的连接。 |
| `models.json` | 每个 `owner` 关联模型的 `params` 与 `conditions`。用声明过的变量和单个比较式，例如 `x + y <= 1`。没有全局条件时可填 `{ "params": {}, "conditions": [] }`。不可代入标量的历史、边界条件及一般关系另随研究证据记录。 |
| `aliases.json` | 已论证同一物理量或数学量的别名到标准量名的对应。没有别名时填 `{}`。 |

筛查先用量名及记录中的依赖提出连接，再核对标准量名、量纲向量和载体，最后检查是否覆盖接收方的所有端口和联合线性约束。不同数值单位须先统一或补显式换算映射。量纲向量沿用上游的顺序 m、kg、s、K、A、mol，无量纲时用六个字符串 `"0"`。端口有多个候选时，线性可满足性只要求每个接收端口存在一个值相等的候选。

`marginal_domain_exclusion` 和 `joint_linear_exclusion` 给出所声明约束下的排除。在 `linear_relaxation_feasible` 情况下仍需论证所需映射、非线性约束及项目特有的分析条件。`domain_not_exposed` 表示没有可用标量域。`--full` 中的 `upstream_results.domains` 可查看被省略的约束，`joint_pairs` 和 `field_pairs` 可回溯到对象及字段。需要单位转换、定向变换或其他中间映射时，把它写成单独的待验证步骤。文献的等价性和查新结论继续按[选题和推导](discovery.md)复核。

## 本地 Python 库

需要复用 FormalGen 的 Python 函数时，在同一共享虚拟环境安装固定检出的包与 `pyproject.toml` 所列依赖。使用 editable 安装可让上游函数找到同一固定检出内的 `lean/` 和 `examples/`。第二条命令可从任意工作目录检查导入。

```powershell
& "$formalGen/.venv/Scripts/python.exe" -m pip install -e $formalGen
& "$formalGen/.venv/Scripts/python.exe" -I -B -c "from importlib.metadata import version; from formalgen import composition, discovery, simulation; print(version('formalgen'))"
```

例如 `composition.evaluate_path` 可在指定点求已有的可信静态映射，`discovery.compare_outputs` 可比较指定端点的数值。这些调用在本地工作。`composition.run`、`simulation.loop` 等完整模式会通过 API 上传完整 PDF 并产生模型调用费用，还可能执行模型生成的模拟脚本。依项目授权选择资料和调用预算，在隔离环境内使用，给运行保留独立输出。带 supervisor 的流程也会写入源码，应使用单独的可写副本。[上游工作流](https://github.com/lamm-mit/FormalGen/blob/84c9d2a565a9c4be022d13d3ca33522b044030e4/docs/workflow.md)

## 上游数据与 Lean 回放

固定版本采用 Apache-2.0。`corpus/` 的两张 CSV 是题录与 DOI，分别有 1360 条生物启发和 863 条材料／力学条目。`examples/registry.json` 是两个已归档父模型的文件索引，`examples/sunflower_bamboo/` 含已存候选、证书和模拟结果。作者提供的案例供回放使用，项目自己的论文 PDF 和验证记录由本项目维护。[FormalGen 仓库与说明](https://github.com/lamm-mit/FormalGen/tree/84c9d2a565a9c4be022d13d3ca33522b044030e4)

题录可直接读取，本地筛查只需要上述 Python 和 Z3。回放归档 Lean 证书另需上游 `lean/` 指定的 Lean 4.12.0 和 mathlib。继续核对实际物理／数学对象时使用项目自己的验证工具链。[上游验证说明](https://github.com/lamm-mit/FormalGen/blob/84c9d2a565a9c4be022d13d3ca33522b044030e4/docs/verification.md)
