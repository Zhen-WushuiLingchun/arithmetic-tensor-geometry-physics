# 两条路径各只有一项时的精确保真度

2026-12-14。独立推导的研究记录。本命题不用上游输入，尚不判断首创性。设 $a,c$ 的长度为 $d_1$，$b,d$ 的长度为 $d_2$，两者至少二。目标是 $Y_{abcd}=\delta_{ac}\delta_{bd}$。允许的非零和是
$X_{abcd}=A_{ab}C_{cd}+B_{ad}D_{cb}$，所有分量可以是复数。

**命题**　最大的条件保真度恰为 $4/(d_1d_2)$。若有一维为一，另一维为 $d$，两支都成为同一切割上的秩一矩阵，目标为 $I_d$，最优值为 $\min(2,d)/d$，可用对角截断达到。故通式为 $k/(d_1d_2)$，$k=\min(d_1,2)\min(d_2,2)$。初稿 994c2ee 误把该边界的值写成了一，深度复核时用 $(1,3)$ 发现反例，已更正。

下界。截到各自头两个字，令 $J_{12}=1,J_{21}=-1$，其余为零。取 $A=C=I_2$，$B=D=J$，全部零填充。检查
$\delta_{ab}\delta_{cd}+J_{ad}J_{cb}=\delta_{ac}\delta_{bd}$ 在二值标号上成立（也可由 $J_{ad}J_{cb}=\delta_{ac}\delta_{db}-\delta_{ab}\delta_{dc}$）。于是和等于目标在二乘二子块上的截断，共四个一。归一化的两支各有目标重叠 $1/\sqrt{d_1d_2}$，互相内积 $-1/2$，等幅通过率 $1/4$。所以也能饱和第三章的联合概率界。

上界。以 $A,B$ 的 Frobenius 范数均为一为约定，若一路为零，任取归一的左因子，右因子取零。固定这两个矩阵，对每个 $c$ 考察 $(a,b,d)$ 空间中由 $A\otimes e_j$ 和 $B\otimes e_j$ 生成的子空间，后一个的 $e_j$ 放在 $b$。上界是 $Y$ 到这些子空间的正交投影模方之和除以 $d_1d_2$。

取 $A^\dagger B=L\operatorname{diag}(s_i)R^\dagger$，记 $l_i,r_i$ 为两酉阵的列。选
$u_i(a,b,d)=A_{ab}\overline{r_i(d)}$ 和 $v_i(a,b,d)=B_{ad}\overline{l_i(b)}$。各自标准正交，交叉内积 $\langle u_i,v_j\rangle=l_j^\dagger A^\dagger B r_i=s_i\delta_{ij}$。与各片 $Y_c$ 的内积排成列分别是 $\bar x_i,\bar y_i$，其中 $x_i=A\bar r_i,\ y_i=B\bar l_i$。记 $p_i=\|x_i\|^2+\|y_i\|^2$，则 $\sum p_i=2$。当 $s_i<1$，该二维块投影模方对 $c$ 求和给出
\[
 f_i=(p_i-2s_i\Re\langle x_i,y_i\rangle)/(1-s_i^2).
\]
这是二阶 Gram 阵求逆。$s_i=1$ 时两基向量相等，$f_i=p_i/2$。

断言 $f_i\le p_i+2s_i$。去下标，写 $a_0=Al_i,\ b_0=Br_i,\ m=l_i^\dagger\bar r_i=r_i^\dagger\bar l_i,\ h=|m|^2,\ n=\sqrt{1-h}$。设 $\bar r_i=m l_i+n l'$，$\bar l_i=m r_i+n r'$，余向量与相应主向量正交且单位，$n=0$ 时余项置零。于是
$x=m a_0+n x',\ y=m b_0+n y'$，$x'=Al',\ y'=Br'$。由奇异向量关系有 $\langle a_0,b_0\rangle=s,\ x'\perp b_0,\ y'\perp a_0$。记 $E=\|a_0\|^2+\|b_0\|^2$，$Q=\|x'\|^2+\|y'\|^2,\ z=\|a_0-b_0\|$，则 $E+Q\le2$，$z^2=E-2s$。展开得
\[
 sp-2\Re\langle x,y\rangle
 \le hs(E-2)+(1-h)(1+s)Q
       +2s\sqrt{h(1-h)}\,z\sqrt{2Q}.
\]
交叉项来自 $\langle a_0,x'\rangle+\langle b_0,y'\rangle=\langle a_0-b_0,x'-y'\rangle$。因 $\sqrt2s\sqrt{1-h}\le1+s$，末项至多 $(1+s)(hQ+z^2)$。合计至多 $(1+s)(Q+z^2)\le2(1-s^2)$。乘 $s/(1-s^2)$ 并加 $p$ 即得断言。最后 $\sum s_i=\sum\langle Al_i,Br_i\rangle\le1$，因此 $\sum f_i\le2+2=4$。

**检验要点**　零支、$s_i=0,1$、复共轭方向、矩形维数，条件保真度与通过率的差别。无关乎一般容量时的强逆。把此处精确结果与几何界对照，能指出后者绝非一切有限维问题的最优解。

## 固定控制寄存器通过率的整条最优曲线

增加操作约定为第三章式 eq:pf。制备 $a|0\rangle U+b|1\rangle V$，两支单位、自身指定割秩一，$|a|^2+|b|^2=1$。向单位向量 $v$ 投影，$p$ 是通过的概率，不额外丢弃数据。$D=d_1d_2$。则所有 $0<p\le1$ 上，

$$F_{\max}(p)=\frac{\min(k,1/p)}{D}.$$

上界分别来自无条件系数的两支定理，以及 $pF\le1/D$。可达性不需要随机混合。$k=4$ 取前述 $I,J$ 两支各归一化，$k=2$ 取两个正交的单格对角投影，$k=1$ 取两支均为那个唯一的标号。这样三种情况下共同成立
$\langle\hat Y,U\rangle=\langle\hat Y,V\rangle=1/\sqrt D$，$\langle U,V\rangle=2/k-1$。

若 $p\ge1/k$，取 $a=\sqrt r,b=\sqrt{1-r},v=(a,b)$，$0\le r\le1/2$。得 $X=rU+(1-r)V$，$p=1-4(1-1/k)r(1-r)$，取遍 $[1/k,1]$ 且 $pF=1/D$。$k>1$ 时显式取 $r=(1-\sqrt{(kp-1)/(k-1)})/2$。

若 $0<p\le1/k$，改取 $v=(b,a)$。于是 $X=\sqrt{r(1-r)}(U+V)$，$p=4r(1-r)/k$，取遍所需区间，$F=k/D$，显式取 $r=(1-\sqrt{1-kp})/2$。对 $k=1$ 仍然成立。$p=0$ 没有条件态。

另一个简证来自深度复核文档 2026-12-14 第 3 节，用 $w_i^\pm=u_i\pm v_i$ 在固定 $a$ 后的 $(b,d)$ 切片秩至多二，得到 $\sum_c|\langle w_i^-,Y_c\rangle|^2\le2\|w_i^-\|^2$。这能替去上面最长的标量展开。正文拟用简证，原证和标量不等式的 Lean 记录均保留。
