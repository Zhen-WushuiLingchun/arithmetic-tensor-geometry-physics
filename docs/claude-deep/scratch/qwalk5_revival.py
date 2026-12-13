# -*- coding: utf-8 -*-
"""五格点环 Hadamard 量子行走：近似复原的等待步数与误差的标度（数值）。

误差定义：eps(t) = || U^t - I ||_op = max_j |λ_j^t - 1|。
本征值：±1，±e^{±iθ_1}，±e^{±iθ_2}，sin θ_k = sin(2πk/5)/√2。
奇数 t 时本征值 -1 给出误差 2，所以只看偶数 t：
    eps(t) = 2 max_k |sin(t θ_k / 2)|,  t 偶。

对照：C_5 上的连续时间行走 U(τ)=exp(-iAτ)，只有一个独立频率比 (3-√5)/2（二次无理数），
最优复原时间由连分数给出，误差与时间成反比。

输出：记录时间表（每次误差创新低），以及 log eps 对 log t 的最小二乘斜率。
"""
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 50

# ---------- 离散时间 Hadamard 行走 ----------
theta = [mp.asin(mp.sin(2 * mp.pi * k / 5) / mp.sqrt(2)) for k in (1, 2)]
alpha = [th / (2 * mp.pi) for th in theta]  # 复原要求 t*alpha_k 接近整数
print("theta_1/pi =", mp.nstr(theta[0] / mp.pi, 30))
print("theta_2/pi =", mp.nstr(theta[1] / mp.pi, 30))

a = np.array([float(x) for x in alpha])
T_MAX = 200_000_000
CHUNK = 5_000_000

records = []  # (t, eps)
best = 10.0
for start in range(2, T_MAX + 1, 2 * CHUNK):
    t = np.arange(start, min(start + 2 * CHUNK, T_MAX + 1), 2, dtype=np.float64)
    # 距最近整数的距离；float64 下 t*alpha 的舍入误差约 t*1e-16 <= 2e-8，远小于记录误差
    f1 = t * a[0]
    f2 = t * a[1]
    d1 = np.abs(f1 - np.rint(f1))
    d2 = np.abs(f2 - np.rint(f2))
    d = np.maximum(d1, d2)
    # 逐块找前缀最小值的更新点
    run = np.minimum.accumulate(d)
    idx = np.nonzero((d == run) & (d < best / (2 * math.pi) if best < 10 else True))[0]
    for i in idx:
        ti = int(t[i])
        # 高精度复算
        e = 2 * max(abs(mp.sin(ti * th / 2)) for th in theta)
        e = float(e)
        if e < best:
            best = e
            records.append((ti, e))

print("\n离散时间行走的记录复原步数（t 偶）：")
print("        t          eps(t)        eps*sqrt(t)    eps*t")
for ti, e in records:
    print(f"{ti:12d}  {e:13.6e}  {e*math.sqrt(ti):10.4f}  {e*ti:12.4f}")

lt = np.log([r[0] for r in records if r[0] >= 10])
le = np.log([r[1] for r in records if r[0] >= 10])
slope, icpt = np.polyfit(lt, le, 1)
print(f"\n记录点的最小二乘拟合: log eps = {slope:.4f} log t + {icpt:.4f}")
print(f"=> eps ~ t^({slope:.3f})；等待步数 T(eps) ~ eps^({1/slope:.3f})")
print(f"=> 误差缩小十倍，等待步数约乘 10^{-1/slope:.2f} = {10**(-1/slope):.0f}")

# 用“等待步数”直接读：对一串目标误差，找最早达到的 t
print("\n目标误差 -> 最早达到的步数 T(eps)：")
targets = [10.0 ** (-k / 2) for k in range(1, 9)]
prev = None
for eps in targets:
    hit = next((ti for ti, e in records if e <= eps), None)
    ratio = (hit / prev) if (hit and prev) else float("nan")
    print(f"  eps <= {eps:9.3e}:  T = {hit}   与上一档之比 = {ratio:.2f}   T*eps^2 = {hit*eps*eps if hit else float('nan'):.3f}")
    prev = hit

# ---------- 连续时间行走对照 ----------
# A 的本征值 2, (√5-1)/2 (二重), -(√5+1)/2 (二重)。相对整体相位复原要求
# τ(5-√5)/2 与 τ(5+√5)/2 都接近 2π 的整数倍：一个独立无理比 ρ=(3-√5)/2。
rho = (3 - mp.sqrt(5)) / 2
print("\n连续时间行走（对照）：ρ = (3-√5)/2 =", mp.nstr(rho, 20))
w1 = (5 - mp.sqrt(5)) / 2
w2 = (5 + mp.sqrt(5)) / 2
print("        τ               eps(τ)        eps*τ")
recs_ct = []
fa, fb = 1, 1
for _ in range(2, 40):
    fa, fb = fb, fa + fb
    n2 = fb  # 取 τ = 2π n2 / w2，使第二个相位精确复原；第一个相位偏差由 |n2 ρ - n1| 决定
    tau = 2 * mp.pi * n2 / w2
    e = abs(mp.e ** (1j * tau * w1) - 1)
    recs_ct.append((float(tau), float(e)))
for tau, e in recs_ct[::4]:
    print(f"  {tau:16.4f}  {e:13.6e}  {e*tau:10.4f}")
lt2 = np.log([r[0] for r in recs_ct[5:]])
le2 = np.log([r[1] for r in recs_ct[5:]])
s2, _ = np.polyfit(lt2, le2, 1)
print(f"拟合斜率: {s2:.4f}  => 误差缩小十倍，等待时间乘 10^{-1/s2:.2f}")
