# 两条路径各只有一项时的精确保真度

2026-12-14。独立推导的研究记录。本命题不用上游输入，尚不判断首创性。设 $a,c$ 的长度为 $d_1$，$b,d$ 的长度为 $d_2$，两者至少二。目标是 $Y_{abcd}=\delta_{ac}\delta_{bd}$。允许的非零和是
$X_{abcd}=A_{ab}C_{cd}+B_{ad}D_{cb}$，所有分量可以是复数。

**命题**　最大的条件保真度恰为 $4/(d_1d_2)$。当有一个维数为一，目标自己已有一个允许的分解，最大值一。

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
