"""Formal WKB computation used in chapter 16.

u = dimensionless energy minus 1, c = cos(theta). Work with
P^2 + (hbar/i) P' = 2(u+c). Q_j = P_j * p^(3j-1) has a factor sin(theta)
for odd j. Only the remaining polynomial is stored. Row n multiplies
(J, dJ/du) at order hbar^(2n), for either choice of the classical cycle.
"""
from functools import cache
from math import prod
import sympy as sp

u, c = sp.symbols("u c")
b = 2*(u+c)
pf = 1/(4*(1-u*u))


@cache
def numerator(n):
    if n == 0:
        return sp.Integer(1)
    q = numerator(n-1)
    if n % 2:
        v = -b*sp.diff(q,c)+(3*n-4)*q
    else:
        v = b*(c*q-(1-c*c)*sp.diff(q,c))+(3*n-4)*(1-c*c)*q
    v += sum(numerator(j)*numerator(n-j)*(1-c*c if j%2 and (n-j)%2 else 1)
             for j in range(1,n))
    return sp.expand(-v/2)


@cache
def derivative(n):
    if not n:
        return sp.Integer(1),sp.Integer(0)
    a,b1 = derivative(n-1)
    return sp.factor(a.diff(u)+pf*b1),sp.factor(a+b1.diff(u))


@cache
def row(n):
    p = sp.Poly(numerator(2*n).subs(c,c/2-u),c)
    if p.degree() > 2*n:
        raise ValueError(n)
    def coord(i):
        return sp.factor(sum((-1)**n*p.nth(j)*derivative(3*n-j)[i] /
                             prod(1-2*k for k in range(3*n-j))
                             for j in range(2*n+1)))
    return coord(0),coord(1)
