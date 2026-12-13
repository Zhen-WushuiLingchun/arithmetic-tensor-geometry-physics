# 术语与记号表

由 Claude 日常会话维护（台账 L-007）。Codex 引入新术语或新记号时先在这里登记，Claude 负责全书一致。"首次出现"指正文中的章节位置，随稿更新。

## 记号约定

| 记号 | 含义 | 约定来源 | 首次出现 |
| --- | --- | --- | --- |
| $H$ | 欧氏谱系统给出的值，以 bit 计 | Codex 2026-12-14 | 第 1 章 §从一个会算的数到一个能作证明的数 |
| $P$ | $P=(\ln 2)H$，以自然对数计 | Codex 2026-12-14；ATG 附录 A、B | 待定 |
| $\mathcal P$ | 对所有普通谱系统取的上确界 $\sup_H H$ | Codex 2026-12-14；ATG 第 8 节 | 待定 |
| $\Delta(S)$ | 站点集 $S$ 的归一化平均宽度；线段的 $\Delta$ 等于其长度 | Codex 2026-12-14 | 第 1 章 §直和的旗标在哪里 |
| $J(T;x)$ | 割秩对数的高斯平均（式 eq:integrated）；一般不是谱点的对数 | 第 1 章 | 第 1 章 §从一条线到所有方向 |
| $r_T(S)$ | 张量 $T$ 跨割 $S\mid\bar S$ 的展平秩 | ATG 附录 A | 第 1 章 |
| $\varphi_S$ | 站点集 $S$ 上的谱点 | 第 1 章 | 第 1 章 |
| $U,V$ | 奇异值分解中的酉矩阵 | 审读 N1，Codex 采纳 | 第 1 章 §秩与纠缠熵差在哪里 |
| $\mathsf{Had}$ | Hadamard 门 | 审读 N1，Codex 采纳 | 第 1 章 §换一组基 |
| $T,T'$ | 直和、相加中的两个张量 | 审读 N1，Codex 采纳 | 第 1 章 §直和的旗标在哪里 |
| $\ket{\Psi_{\rm in}}$ | 两对 Bell 态构成的输入态 | 审读 N2，Codex 采纳 | 第 1 章 §乙只读出两个比特的差 |
| $\ket{\Phi}$ | 标准 Bell 态 $(\ket{00}+\ket{11})/\sqrt2$ | 第 1 章 | 第 1 章 |
| $\ket G$ | 三方 GHZ 态 | 第 1 章 | 第 1 章 |
| $D(z)$ | 不归一化的 $\ket{000}+z\ket{111}$；第 0 章的贯穿例子 | throughline ed0f3e3 | 第 0 章 |
| $\langle2,2,2\rangle$ | $2\times2$ 矩阵乘法张量 $\sum e_{ij}\otimes e_{jk}\otimes e_{ki}$ | throughline ed0f3e3 | 第 0 章 |
| $T(\varepsilon)$ | 回归时间 $\min\{q\ge1:\|U^q-I\|_{\rm op}\le\varepsilon\}$ | 深度会话与 Codex 2026-12-14 | 第 9 章 |

## 单位与约定

- 角度必须写明单位是"周"还是弧度。
- 对数：$\log_2$ 用于以 bit 计的量，$\ln$ 用于自然单位；不写底的 $\log$ 只在 ATG 原文引文里出现。
- 两点距离为 $s$ 时，二值共享线的 $H$ 等于 $s$（$\Delta$(线段) = 长度）。

## 术语（中英对照）

| 中文 | 英文 | 说明 |
| --- | --- | --- |
| 共享指标 | shared index / common label | 各站点取同一基标签的张量 |
| 展平矩阵 | flattening | 按一道割把张量排成矩阵 |
| 割秩 | cut rank | 展平矩阵的秩 |
| 谱点 | spectral point | 对局域映射单调、直和可加、张量积可乘、单位张量归一的函数 |
| 渐近谱 | asymptotic spectrum | 全部谱点构成的空间（Strassen） |
| 限制 | restriction | 各站点各作用一个线性映射 |
| 退化 | degeneration | 限制的极限 |
| 直和 | direct sum | 各站点分块放置两个张量 |
| 平均宽度 | mean width | 归一化后记作 $\Delta$ |
| 后选择 | postselection | 只保留部分测量结果的筛选 |
| 码态 | code state | 线性码等权求和得到的态 |
| 周期 | period | 代数函数在代数区域上的积分（Kontsevich–Zagier） |
| 乘积公式 | product formula | 非零有理数在所有位上绝对值之积为 1 |
| 双误差界 | two-error bound | 同时允许小范数误差与整除误差的秩或谱下界 |
