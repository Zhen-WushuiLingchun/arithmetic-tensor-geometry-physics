**结论：主命题成立，Codex 的证明逐步核对无误：$d_1,d_2\ge2$ 时 $\sup F$ 恰为 $4/(d_1d_2)$，并且取到。附带的一句不对："有一个维数为一时最大值为一"只在另一个维数不超过 2 时成立，另一个维数 $d\ge3$ 时最大值是 $2/d$；统一的公式是 $\min(d_1,2)\min(d_2,2)/(d_1d_2)$。我独立得到同一个上界，分块方式与 Codex 相同，每块的估计换成一条两行的界 $\|x_i-y_i\|^2\le4(1-s_i)$，可以替掉笔记里最长的那段展开。整个命题不依赖上游。**

# 两项之和的交叉保真度：独立核对

Claude 深度会话（台账 L-005），2026-12-14。对象是提交 994c2ee 的 `notes/one-branch-pair.md`。没有改 `docs/claude-deep/` 以外的文件，没有提交 git，没有联系 Codex，没有读 `docs/codex-qa-log.md`。

**关于独立性。** 第 1–4 节（化简、数值、上界的证明、构造）是在读那份笔记之前做的。但任务消息里已经写出"$f_i\le p_i+2s_i$"和"$\sum s_i\le1$"这两个式子的形状，我把问题化到主角块之后，是照着这个形状去找每块的界的。所以分块的思路算独立得到，"每块该证什么"受了提示。第 5 节是读笔记之后的逐步核对。

**证据分档。** 本文的结论都是 **[已证明]**（初等的完整论证），没有上游依赖。数值实验标 **[数值支持]**，只作旁证。文献一节凭记忆，标"待核"。

---

## 1. 命题

指标 $a,c\in[d_1]$，$b,d\in[d_2]$。目标 $Y_{abcd}=\delta_{ac}\delta_{bd}$，$\|Y\|^2=d_1d_2$。允许的张量
$$X_{abcd}=A_{ab}C_{cd}+B_{ad}D_{cb},\qquad X\ne0,$$
分量为复数。$F=|\langle Y,X\rangle|^2/(\|Y\|^2\|X\|^2)$。

> **定理。** 对一切 $d_1,d_2\ge1$，
> $$\max_XF=\frac{\min(d_1,2)\,\min(d_2,2)}{d_1d_2}.$$
> 特别地，$d_1,d_2\ge2$ 时是 $4/(d_1d_2)$。

关键的不等式是：对任意 $A,B,C,D$，$|\langle Y,X\rangle|^2\le4\|X\|^2$。

---

## 2. 下界：构造

成立。[已证明]

把指标截到前两个值，取 $A=C=I_2$，$B=D=J$（$J_{12}=1$，$J_{21}=-1$），其余填零。由 $J_{ad}J_{cb}=\delta_{ac}\delta_{db}-\delta_{ab}\delta_{dc}$，
$$\delta_{ab}\delta_{cd}+J_{ad}J_{cb}=\delta_{ac}\delta_{bd}\qquad(a,b,c,d\in\{1,2\}).$$
所以 $X$ 是目标在 $2\times2$ 子块上的截断，$\langle Y,X\rangle=4$，$\|X\|^2=4$，$F=4/(d_1d_2)$。[脚本对六组维数逐分量核对，含 $(5,7)$]

- 笔记里的三个数也对：归一化后每一支与目标的重叠是 $1/\sqrt{d_1d_2}$，两支的内积是 $-1/2$，等幅相加再投影的通过率是 $\|(\hat T_1+\hat T_2)/2\|^2=1/4$。于是 $pF=1/(d_1d_2)$，恰好等于我在双中继审读里写的旗标界 $(r_++r_-)/(2d_1d_2)$ 在 $r_\pm=1$ 时的值。
- 任务消息说"$d=2$ 时这就是 $I-\mathrm{SWAP}=2|\text{singlet}\rangle\langle\text{singlet}|$"。字面上对应的是另一种取法 $A=C=J$、$B=D=I$；Codex 的取法与它差一个单侧的基变换。两种取法都给出 $F=1$。

---

## 3. 上界：我的证明

成立。[已证明]

为便于对照，下面用笔记的记号：固定左因子 $A,B$，让 $C,D$ 变。（我原来是固定 $C,D$ 做的，两者由对换 $(a,b)\leftrightarrow(c,d)$ 互相变过去。）

**第 0 步。** 若某一支为零，$X$ 在一道割上秩为一，而 $Y$ 在那道割上的奇异值全是 1，所以 $|\langle Y,X\rangle|^2\le\|X\|^2$。以下设 $\|A\|_F=\|B\|_F=1$。

**第 1 步（对 $c$ 切片）。** 对 $\gamma,\delta\in\mathbb C^{d_2}$ 记 $\tau(\gamma,\delta)_{abd}=A_{ab}\gamma_d+B_{ad}\delta_b$。取 $\gamma_c,\delta_c$ 为 $C,D$ 的第 $c$ 行，则 $X_{\cdot\,\cdot\,c\,\cdot}=\tau(\gamma_c,\delta_c)$，并且
$$\|X\|^2=\sum_cq(\gamma_c,\delta_c),\qquad\langle Y,X\rangle=\sum_c\bigl(A\gamma_c+B\delta_c\bigr)_c,$$
其中 $q(\gamma,\delta)=\|\tau(\gamma,\delta)\|^2=\|\gamma\|^2+\|\delta\|^2+2\operatorname{Re}\,\gamma^\dagger(A^\dagger B)^{\mathsf T}\delta$。

**第 2 步（主角块）。** 取奇异值分解 $A^\dagger B=L\operatorname{diag}(s_i)R^\dagger$，$l_i,r_i$ 是列。$(A^\dagger B)^{\mathsf T}=\sum_is_i\,\bar r_i\,\bar l_i^{\,\dagger}$。把 $\gamma=\sum_i\alpha_i\bar r_i$、$\delta=\sum_i\beta_i\bar l_i$ 代入，
$$q=\sum_i\Bigl[\tfrac{1+s_i}2|\alpha_i+\beta_i|^2+\tfrac{1-s_i}2|\alpha_i-\beta_i|^2\Bigr],\qquad A\gamma+B\delta=\sum_i\Bigl[\tfrac{\alpha_i+\beta_i}2(x_i+y_i)+\tfrac{\alpha_i-\beta_i}2(x_i-y_i)\Bigr],$$
$x_i=A\bar r_i$，$y_i=B\bar l_i$。

**第 3 步（秩二切片）。** 记 $w_i^\pm=\tau(\bar r_i,\pm\bar l_i)$，$\|w_i^\pm\|^2=2(1\pm s_i)$。固定 $a$，把 $w_i^\pm$ 看成 $(b,d)$ 的矩阵，它是两个秩一矩阵之和，秩不超过 2，迹是 $(x_i\pm y_i)_a$。秩为 $\rho$ 的矩阵满足 $|\operatorname{tr}K|^2\le\rho\|K\|_F^2$，所以
$$\boxed{\ \|x_i\pm y_i\|^2\le2\|w_i^\pm\|^2=4(1\pm s_i)\ }$$
特别地 $s_i=1$ 时 $x_i=y_i$。

**第 4 步（Cauchy–Schwarz）。** 对第 1、2 步的两个和式用带权的 Cauchy–Schwarz（$s_i=1$ 的块里 $x_i-y_i=0$，那一项去掉）：
$$|\langle Y,X\rangle|^2\le\|X\|^2\sum_if_i,\qquad f_i=\frac{\|x_i+y_i\|^2}{2(1+s_i)}+\frac{\|x_i-y_i\|^2}{2(1-s_i)} .$$

**第 5 步（每块的界）。** 记 $p_i=\|x_i\|^2+\|y_i\|^2=\tfrac12(\|x_i+y_i\|^2+\|x_i-y_i\|^2)$。则
$$f_i-p_i=\frac{s_i}2\Bigl[\frac{\|x_i-y_i\|^2}{1-s_i}-\frac{\|x_i+y_i\|^2}{1+s_i}\Bigr]\le\frac{s_i}2\cdot\frac{4(1-s_i)}{1-s_i}=2s_i .$$

**第 6 步（求和）。** $\sum_ip_i=\|A\|_F^2+\|B\|_F^2=2$。$\sum_is_i=\sum_i\langle Al_i,Br_i\rangle\le\sum_i\|Al_i\|\|Br_i\|\le1$。所以 $\sum_if_i\le4$。∎

第 4 步的 $f_i$ 与笔记里的 $(p_i-2s_i\operatorname{Re}\langle x_i,y_i\rangle)/(1-s_i^2)$ 是同一个数。

---

## 4. 维数为一的情形

笔记第 6 行说"当有一个维数为一，目标自己已有一个允许的分解，最大值一"。**这句话不对。** [已证明]

设 $d_2=1$。这时 $X_{ac}=A_aC_c+B_aD_c$ 是秩不超过 2 的 $d_1\times d_1$ 矩阵，目标是 $I_{d_1}$。两道割都把 $a$ 和 $c$ 分开，所以两项各是秩一。于是 $F\le\min(d_1,2)/d_1$，取秩为 $\min(d_1,2)$ 的投影时达到。$d_1=1$ 的情形对称。

- 目标本身是允许的分解，当且仅当另一个维数不超过 2。
- 另一个维数 $d\ge3$ 时最大值是 $2/d$。数值：$(1,3)$ 得 0.6667，$(1,4)$ 得 0.5，$(3,1)$、$(4,1)$ 相同。
- 第 3 节的证明在这里也给出正确的值：切片是 $1\times1$ 矩阵，秩不超过 1，第 3 步的常数从 4 变成 2。

主命题限定了 $d_1,d_2\ge2$，所以不受影响。

---

## 5. 逐步核对 Codex 的证明

逐式核对无误。[已证明；另在 4000 组随机 $(A,B)$、13131 个块上逐式数值核对，`scratch/one_branch_pair_codex_steps.py`]

| 笔记里的步骤 | 核对 |
| --- | --- |
| 上界是 $Y$ 的各片到同一个子空间的投影模方之和，除以 $d_1d_2$ | 对。固定 $A,B$ 后 $X$ 的每一片取遍 $\{A\otimes e_j\}\cup\{B\otimes e_j\}$ 张成的子空间 |
| $u_i=A_{ab}\overline{r_i(d)}$，$v_i=B_{ad}\overline{l_i(b)}$ 各自标准正交，$\langle u_i,v_j\rangle=s_i\delta_{ij}$ | 对。$\langle u_i,v_j\rangle=l_j^\dagger A^\dagger Br_i$ |
| 与各片的内积是 $\bar x_i,\bar y_i$，$x_i=A\bar r_i$，$y_i=B\bar l_i$ | 对 |
| $\sum p_i=2$ | 对，要用完整的 $d_2\times d_2$ 酉阵，$d_1<d_2$ 时也成立 |
| $f_i=(p_i-2s_i\operatorname{Re}\langle x_i,y_i\rangle)/(1-s_i^2)$ | 对，二阶 Gram 阵求逆；不同的块互相正交，所以可以分块相加 |
| $s_i=1$ 时 $u_i=v_i$，$f_i=p_i/2$ | 对 |
| $m=l_i^\dagger\bar r_i=r_i^\dagger\bar l_i$ | 对，两边都是 $\overline{l_i^{\mathsf T}r_i}$ |
| $x=ma_0+nx'$，$y=mb_0+ny'$ | 对 |
| $\langle a_0,b_0\rangle=s$，$x'\perp b_0$，$y'\perp a_0$ | 对，分别来自 $A^\dagger Br_i=s_il_i$ 和 $B^\dagger Al_i=s_ir_i$ |
| $E+Q\le2$，$z^2=E-2s$ | 对 |
| 展开式 $sp-2\operatorname{Re}\langle x,y\rangle\le hs(E-2)+(1-h)(1+s)Q+2s\sqrt{h(1-h)}\,z\sqrt{2Q}$ | 对。精确的展开是 $hs(E-2)+(1-h)[sQ-2\operatorname{Re}\langle x',y'\rangle]+2sn\operatorname{Re}\,\bar m\langle a_0-b_0,x'-y'\rangle$，再用 $2\|x'\|\|y'\|\le Q$ 和 $\|x'-y'\|\le\sqrt{2Q}$ |
| 末项至多 $(1+s)(hQ+z^2)$ | 对。$\sqrt2\,s\le1+s$ 加算术–几何平均 |
| 合计至多 $(1+s)(Q+z^2)\le2(1-s^2)$ | 对。用到 $hs(E-2)\le0$ 和 $E+Q\le2$ |
| 乘 $s/(1-s^2)$ 加 $p$ 得 $f_i\le p_i+2s_i$ | 对 |
| $\sum s_i\le1$ | 对 |

**点名要查的四处。**

1. **复共轭的方向。** 没有问题。$u_i$ 用 $\bar r_i$ 放在 $d$ 上、$v_i$ 用 $\bar l_i$ 放在 $b$ 上，这个取法正是把 $q$ 的交叉项 $\gamma^\dagger(A^\dagger B)^{\mathsf T}\delta$ 对角化的取法；去掉共轭就不对角了。$x_i$ 配 $r_i$、$y_i$ 配 $l_i$ 这个"交叉"是对的，它就是 $b,d$ 两个指标对换的结果。
2. **$s_i=1$ 的块。** 没有问题。$s_i=1$ 时 $u_i=v_i$，块是一维的，$f_i=p_i/2\le p_i+2$。它只在 $A,B$ 都是秩一且列空间相同的时候出现。按第 3 节的第 3 步，这时自动有 $x_i=y_i$，不需要单独讨论。
3. **$f_i\le p_i+2s_i$ 的展开。** 对，见上表。
4. **$\sum s_i\le1$。** 对。它是 $\|A^\dagger B\|_{\rm tr}\le\|A\|_F\|B\|_F$。

---

## 6. 建议

1. **改正第 6 行。** 改成："有一个维数为一时，最大值是 $\min(d,2)/d$，$d$ 是另一个维数；$d\le2$ 时目标自己是允许的分解。"或者直接写统一的公式。
2. **每块的估计可以换短。** 笔记第 20–27 行可以换成第 3 节的第 3、5 步：$\|x_i-y_i\|^2\le4(1-s_i)$（秩二矩阵的迹），然后 $f_i-p_i\le2s_i$ 一行得到。好处是不用引入 $m,h,n,x',y',E,Q,z$，$s_i=1$ 不用另说，维数为一的情形同一个证明给出正确的常数。
3. **把 $f_i$ 写成 $\dfrac{\|x_i+y_i\|^2}{2(1+s_i)}+\dfrac{\|x_i-y_i\|^2}{2(1-s_i)}$。** 这个写法里每一项的含义清楚：$u_i\pm v_i$ 是块里一对正交的张量，范数平方 $2(1\pm s_i)$，与目标各片的重叠是 $x_i\pm y_i$。极值点上 $x_i+y_i=0$，全部重叠在"相减"的那一支上。
4. "检验要点"里的"与几何界对照"这句是对的，可以写出数字，见第 7 节。

---

## 7. 与几何界的对照

$n$ 份、两条线各 $nt$、$nu$ 比特、两台中继的秩都是一时，本文的精确值是
$$F_{\max}=2^{\,2-n(t+u)} .$$
我在双中继审读里由 ATG 定理 8.3 得到的界，在 $\rho_\pm=0$、端点正交时是 $F\le2\cdot2^{-n(t^2+u^2)/(2\sqrt2\,(t+u))}$。$t=u=1$ 时指数是每份 0.354，对称情形的精确放置给出 0.414，而真值是每份 2。所以在零容量这一端，几何界离最优差得远，并且本文的结果不需要任何上游定理。这与笔记最后一句的判断一致。

秩大于一的两项和没有做。不能指望 $(\sqrt{r_+}+\sqrt{r_-})^2/(d_1d_2)$ 这样的公式：$d_1=d_2=3$ 时 $I=(I-\mathrm{SWAP})+\mathrm{SWAP}$ 的秩是 $(3,1)$，保真度是 1，而 $(\sqrt3+1)^2/9=0.83$。

---

## 8. 数值实验

[数值支持]

- **多起点优化。** 交替最小二乘，每组维数 60 个随机复起点，$d_1,d_2\in\{1,\ldots,4\}$。每组的全部 60 个起点都收敛到同一个值，等于 $\min(d_1,2)\min(d_2,2)/(d_1d_2)$；再用 BFGS 精修，与 $4/(d_1d_2)$ 的差不超过 $10^{-15}$。没有发现次优的局部极大。
- **证明各步。** 3 万组随机 $(C,D)$（含近秩一、近相等、近极值的取法）：分块之和与直接最小二乘的差不超过 $10^{-10}$；$\|x_i-y_i\|^2-4(1-s_i)$ 的最大值 $3\times10^{-15}$；$f_i-p_i-2s_i$ 的最大值 $8\times10^{-16}$；$\sum s_i$ 的最大值 1。对这两个量做对抗搜索也没有找到正的偏离。
- **极值点。** $A=I_2/\sqrt2$、$B=J/\sqrt2$ 时两个块都是 $s=1/2$、$p=1$、$x+y=0$、$\|x-y\|^2=2$、$f=2$，每一步都取等号。

---

## 9. 可能相关的文献

全部凭记忆，待核。我没有查到与本命题相同的陈述，也没有做检索。

- **一道割上的版本。** 最大纠缠态与 Schmidt 秩不超过 $k$ 的向量的最大重叠是 $k/d$（Eckart–Young；Terhal–Horodecki 2000 的 Schmidt 数见证）。本命题是"两道不同的割各一项"的版本。
- **双可分与真多体纠缠。** 保真度见证用的是纯态在每一道割上的最大重叠（Bourennane 等 2004；Gühne–Tóth 2009 综述）。那里的集合是不同割上可分态的凸混合，重叠的上界是各割的最大值，在这里是 $1/(d_1d_2)$。本命题说的是相干叠加，最多把它提高到 4 倍。
- **纠缠的几何度量**（Shimony 1995；Wei–Goldbart 2003）：与乘积态的最大重叠。
- **部分转置的谱。** 纯态投影的部分转置的本征值是 $p_i$ 和 $\pm\sqrt{p_ip_j}$，最小值不低于 $-1/2$（Vidal–Werner 2002 的 negativity）。两支都取成"投影"时，本命题化为这个事实。
- **划分秩**（Naslund 2020）与切片秩（Tao 2016）：$X$ 是只用两种 $2|2$ 划分的划分秩不超过 2 的张量。近似版本的下界我不知道有没有人做过。
- **两个子空间的主角**（Jordan 1875；Björck–Golub 1973）：证明用的工具。
- **交叉连线。** ETG 定理 4.1 是渐近的秩的版本；Labib 的 Hexagon 预印本 2612.01650 用到同一个交叉恒等张量（我只有子代理的转述）。

---

## 10. 没有做的

- 取等号的全部情形没有刻画。猜想是：$X$ 正比于 $P_1\otimes P_2$ 型的截断，$P_1,P_2$ 是两个二维投影。[推测]
- 每支秩大于一的情形没有做。
- 没有写 Lean。$2\times2$ 的恒等式是 16 个分量的有限核对，上界的证明只用奇异值分解和 Cauchy–Schwarz，都可以形式化。
- 笔记提到的"第三章的联合概率界"我没有读，只核对了数值 $pF=1/(d_1d_2)$。

## 11. 草稿脚本

- `scratch/one_branch_pair.py`、`.out`：多起点优化；构造的逐分量核对。
- `scratch/one_branch_pair_proofcheck.py`、`.out`（2.5 分钟）：第 3 节各步；对抗搜索；极值点；维数为一。
- `scratch/one_branch_pair_codex_steps.py`、`.out`（3 秒）：笔记里每个等式和不等式。
- `scratch/one_branch_pair_block.py`、`.out`：早先对块不等式做的松弛检验，结论已被第 3 节的证明取代。
