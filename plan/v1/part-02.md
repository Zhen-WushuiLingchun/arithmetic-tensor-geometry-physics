# II　对称、守恒与约化

[章级提纲](outline.md) · [篇级骨架](skeleton.md) · [文献图谱](references.md) · 待所有者审定

一条轨道先后在实验室和随轨道转动的坐标系中记录。先分辨主动转动物体、改坐标和改变时刻，才让群作用及取商出场。

<a id="ii1"></a>

## II.1　连续对称性与 Noether 守恒量

- **先修**　I.1。篇内补 Lagrangian、正则动量和 Legendre 变换的正则条件。
- **目标**　在一个实际系统中分清对称作用、守恒律与把状态视作等价的决定。
- **读者路径**　从两体相对坐标和平面中心力出发。转动实验初态，比较势能与轨迹。用圆群的乘法、轨道和稳定子说明原点为什么特殊。对无穷小变换保留作用量边界项。
- **核心结果与性质**　已知。在变换不改时间、$\delta L=dB/dt$ 时，沿运动方程有 $d(p_i\delta q^i-B)/dt=0$。哈密顿量不变给相应生成荷守恒。不能把守恒自动当成消去一个坐标的理由。
- **算例**　平面约化质量取 $\mu$，由 $L=\mu(\dot r^2+r^2\dot\phi^2)/2-V(r)$ 求 $J=\mu r^2\dot\phi$。取同一圆轨道的两个初相位，比较绝对方位和 $J$。
- **撤去工具**　拉格朗日力学可独立完成。引入生成元是为了让 III 把同一个实验问题搬到复振幅上。
- **文献**　[Tong，Classical Dynamics，式 (2.108)–(2.113)](https://www.damtp.cam.ac.uk/user/tong/dynamics/dynhtml/S2.html#S4.EGx112)。[Cannas da Silva，Lectures on Symplectic Geometry，定义 22.1–22.2、定理 24.1](https://people.math.ethz.ch/~acannas/Papers/lsg.pdf#page=155)。边界项在本章由分部积分推。
- **旧稿**　第 16 章的能量曲线与 `Pendulum`、`check_mathieu.py` 仅作轨道图的参照。此处的 Noether 推导另写。

<a id="ii2"></a>

## II.2　矩映射与中心力问题的辛约化

- **先修**　II.1。
- **目标**　把约束层和商空间分别算一次，掌握矩映射的定义、符号与正则约化的条件。
- **读者路径**　先给两名观察者不同的仪器，一名能读绝对方向，一名只能测相对位置。沿等角动量层找辛形式退化的方向，再说明二形式、收缩、拉回和下降。
- **核心结果与性质**　已知。取 $dJ_X=\iota_{X_M}\omega$。在本例将 $J$ 平移为 $J-\ell$，紧群在零水平集上自由作用，限制的辛形式从商上拉回。非自由作用需另查稳定子。第一类约束的一般 Dirac 计数另作延伸。
- **算例**　$r>0$，$\omega=dr\wedge dp_r+d\phi\wedge dp_\phi$。限制到 $p_\phi=\ell$ 后核为转角方向，再取商得 $dr\wedge dp_r$ 及 $V_{\rm eff}=V+\ell^2/(2\mu r^2)$。分别列出 4、3、2 维空间中的坐标。
- **撤去工具**　无需张量谱理论。把对称当冗余是观测任务决定的，不能随意把 III 的局域酉滤掉。
- **文献**　[Cannas da Silva，定理 23.1、第 23.2、24.4 节](https://people.math.ethz.ch/~acannas/Papers/lsg.pdf#page=149) 给零层约化及环面平移。[Tong，式 (2.112)–(2.113)](https://www.damtp.cam.ac.uk/user/tong/dynamics/dynhtml/S2.html#S4.EGx112) 对照径向能量。
- **旧稿**　无直接旧章、Lean 模块或脚本。把 II.1 的同一条轨道送给 III.2 作符号对照。
