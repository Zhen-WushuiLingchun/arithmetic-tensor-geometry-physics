# 一颗杂质的两种临界读数，与干净晶格的输运权重

2026-12-14，候选。第十章补充。先独立审读，未主张优先权。这里的总改变量不除格点数，峰指固定能量时扫势强，频带内不含临界能量。全程不把输运权重直接写成电阻或有限的直流电导率。

## 1. 两个读数

二维无限矩形格，最近邻色散 $e(k)=2a\cos k_x+2b\cos k_y$，$a\ge b>0$，每格一轨道，无自旋简并。加单点 $V|0\rangle\langle0|$。设 $R_V(z)=(z-H_V)^{-1}$，$g=\langle0|R_0|0\rangle$，在正外段 $2(a-b)<x<2(a+b)$ 取上侧边界 $g(x+i0)=A-iB$。记
$$s=\sqrt{ab},\quad m=\frac{x^2-4(a-b)^2}{16ab},\quad K=K(m),\quad K_c=K(1-m),\quad E_c=E(1-m).$$
椭圆积分以参数记。直接平均两动量，先固定相差 $u$，剩下的余弦振幅为 $2|a+b e^{iu}|$，其平方为 $4(a-b)^2+16ab\cos^2(u/2)$。单余弦积分给 $1/\sqrt{z^2-r^2}$（无穷远按 $1/z$ 取支）。于是
$$g(z)=\frac2\pi\int_0^{\pi/2}[z^2-4(a-b)^2-16ab\sin^2 t]^{-1/2}dt,\quad A=\frac K{2\pi s},\quad B=\frac{K_c}{2\pi s}.$$
最后一式在 $\sin t=\sqrt m$ 处分开，两侧分别置 $\sin t=\sqrt m\sin u$ 和 $\cos t=\sqrt{1-m}\sin u$。外段内根为单根，移动的奇点附近绝对值由平移的 $C|t-t_0|^{-1/2}$ 控制，给连续边界值。导数先用此边界解析表达式在内点局部延拓：上下差在实轴为零，用 Schwarz 反射或三角形积分拼接，故上侧导数趋向边界表达式的导数。不能在实分点下直接换成 $-3/2$ 次幂积分。

分辨两个量。$\rho=B/\pi$ 是干净晶格每格态密度。局部量 $\rho_V(0;x)=-\pi^{-1}\Im\langle0|R_V(x+i0)|0\rangle$。总量 $\Delta\rho=-\pi^{-1}\lim_{\eta\downarrow0}\Im\operatorname{Tr}(R_V-R_0)(x+i\eta)$，在上半平面先相减再取迹，差秩一（$V=0$ 时零），不可把两个无限迹拆开。由预解式恒等式，$g_V=g/(1-Vg)$，$\operatorname{Tr}(R_V-R_0)=-Vg'/(1-Vg)$，这里 $g'=-\langle0|R_0^2|0\rangle$。写 $N=(1-VA)^2+V^2B^2$，$C=BA'-AB'$（撇号是对 $x$）。则
$$\rho_V(0;x)=\rho/N=\frac1\pi\frac{\Gamma}{(V-P)^2+\Gamma^2},\qquad P=\frac A{A^2+B^2},\quad\Gamma=\frac B{A^2+B^2},$$
$$\Delta\rho(x,V)=-\frac{V(B'+VC)}{\pi N}=\frac{VC(Z-V)}{\pi N},\qquad Z=-B'/C.$$
$P$ 为扫 $V$ 的峰，$\Gamma$ 为半高半宽（延拓到两种势强符号，或取右半宽）。$Z$ 是总改变量随正势强的变号点。注意 $\rho_V$ 为局部，$\Delta\rho$ 非局部。

## 2. 物理关系

由第一编第五章的导数公式和 Legendre 关系，
$$C=\frac{m'}{16\pi ab\,m(1-m)}>0,\qquad Z=4s(E_c-mK_c),\qquad \partial_m Z=-2sK_c.$$
$Z$ 从 $4s$ 降到零，$m\to0$ 时 $mK_c\le\pi\sqrt m/2$。对 $x$ 求导得 $Z'=-\pi^2 x\rho(x)/2$。另一方面，$\nabla_k^2e=-e$，周期边界分部积分在正则等能线上给
$$\Phi(x):=\int |\nabla e(k)|^2\delta(x-e(k))\frac{d^2k}{(2\pi)^2}
 =\int_x^{2(a+b)} y\rho(y)\,dy,\qquad
 \boxed{ Z(x)=\frac{\pi^2}{2}\Phi(x) }.$$
$\Phi$ 是干净晶格的两方向输运函数之和。等向情形第一等号为已知的超立方格输运函数恒等式。第二等号来自把单点缺陷的谱移导数同 Wronskian 拼起来。

又 $Z-P=-B(AA'+BB')/[C(A^2+B^2)]$。$K(m)^2+K(1-m)^2$ 严格凸且关于 $1/2$ 对称。$K',K''>0$ 由被积函数求导得到。因此 $Z>P$、$Z=P$、$Z<P$ 分别等价于 $m<1/2,m=1/2,m>1/2$。唯一交点
$$x_\times=2\sqrt{a^2+b^2},\qquad P=\Gamma=Z=\pi s/K(1/2),\qquad \rho_P(0;x_\times)=2\rho(x_\times).$$
在 $P$ 处扫能量时注意 $P=P(x)$，不是说垂直能量扫描也在这一点取峰。反例边界：若 $a>b$ 而 $0<x<2(a-b)$，由积分 $A=0,B'>0$，局域峰在 $V=0$，总改变量对 $V>0$ 严格负。这时没有正变号点。未含带边、鞍点或带外离散束缚态。

## 3. 算术结论

固定代数 $a,b,x$，取外段。若 $C_m$ 非 CM，假设第一编第五章的四周期代数独立（依赖相容呈现轨道下界），那么 $P,\Gamma,Z$ 在 $\overline{\mathbb Q}(\pi)$ 上代数无关。确实，从 $P,\Gamma$ 有 $A=P/(P^2+\Gamma^2), B=\Gamma/(P^2+\Gamma^2)$，于是加入 $\pi$ 就得到 $K,K_c$。$E_c=Z/(4s)+mK_c$，$E=(\pi/2-KE_c+KK_c)/K_c$。反向也能由四周期求 $\pi$ 和三读数。所生成的域相同，超越次数四。可将 $Z$ 换成 $\Phi$。若有 CM，标准 Legendre 周期格的形状为 $iK_c/K$（或与之可公度），其比值为虚二次数，所以 $\Gamma/P$ 代数。对矩形格 $\mathbb Z+i r\mathbb Z$，非平凡自乘等价于 $r^2$ 为有理数：写乘数 $u+ivr$，考察第二个基向量，反向清分母。故代数 $m$ 上三读数是否独立正好由 CM 与否分开。$m=1/2$ 是峰位重合的特殊 CM 点。非复乘的计算例用 $m=125/189$ 与三粒子日出割配准。

## 4. 检索边界

- [Kogan–Gumbs，式 (9)–(12) 所在的正方格一节](https://arxiv.org/abs/2008.05544) 与 [Morita，矩形格 Green 函数](https://doi.org/10.1063/1.1665693) 是背景。单杂质的秩一预解式和总谱移是标准原理。[Arsenault–Tremblay](https://arxiv.org/abs/1305.6999) 式 (22) 有超立方格输运函数。[Brouwer 讲义](https://muellergroup.lassp.cornell.edu/Basic_Training_Spring_2013/Field_Theory_files/brouwer_notes.pdf) 式 (4.17)–(4.18) 有总态密度与相移的关系。
- 检索 single impurity、local vs total DOS、energy derivative of spectral shift、anisotropic square lattice、sign change、transport function 等。没有从已读资料中找到直接以变号势强 $Z$ 表示输运函数并与局部峰交点、算术秩并列的结论。旧文没有逐篇排查，以上绝不作为首创性证据。

## 5. 两组独立检查

`checks/check_impurity.py` 先直接积分 $k_y$，再分别以 $\sin(k_x/2),\cos(k_x/2)$ 去掉动端点，而不用文中的角差换元。求导用复步长，$\Phi$ 直接在等能线上插入群速度平方。四组跃迁、132 次积分与势强搜索，$Z$ 最大相对差 $6.7\times10^{-12}$ 以内，$\pi^2\Phi/2$ 复算最大相对差低于 $3\times10^{-14}$，峰位和宽度用有界搜索误差在 $4\times10^{-8}$ 内。另在 $6\times7$ 环面直接求逆 20 次，对局部元和迹差核符号与归一化。各向异性中心区直接积分确认无正变号点。均为计算核查，不能替代解析推导。
