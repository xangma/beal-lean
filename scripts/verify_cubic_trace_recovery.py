"""Exact rational enclosures of the 23 limiting trace and pair-sum ratios."""
from fractions import Fraction as Q
from math import gcd
from itertools import combinations


def cube_root_floor(n):
    lo, hi = 0, n+1
    while hi-lo > 1:
        m = (hi+lo)//2
        if m**3 <= n:
            lo = m
        else:
            hi = m
    return lo


def mul(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c)


def certify(z, g, error):
    # Floating point only proposes centers. Use the l1 norm for residuals.
    d = 10**14
    x = (Q(round(z.real*d), d), Q(round(z.imag*d), d))
    assert x[0]**2+x[1]**2 < 1
    a, b = g
    for _ in range(23):
        a, b = mul((a, b), x)
    assert abs(a-1)+abs(b)+error < Q(1, 10**11)
    return x


def phase_bounds():
    from cmath import exp, pi
    from math import isqrt
    P = 8388607
    d = 10**20
    t = Q(cube_root_floor(P*d**3), d)
    s = Q(isqrt(3*d*d), d)
    assert t**3 <= P < (t+Q(1, d))**3
    assert s*s <= 3 < (s+Q(1, d))**2
    g0 = (1+t, Q(0))
    g1 = (1-t/2, t*s/2)
    err = Q(300, d)
    a, zero = certify(float(g0[0])**(-1/23), g0, err)
    assert zero == 0 and a > 0
    z = complex(*g1)**(-1/23)
    values = [certify(z*exp(2j*pi*k/23), g1, err) for k in range(23)]
    for u, v in combinations(values, 2):
        assert sum((x-y)**2 for x, y in zip(u, v)) > Q(1, 100)
    ratios = []
    for b, c in values:
        T = a+2*b
        E = b*b+c*c+2*a*b
        assert abs(T) > Q(1, 2000)
        assert abs(E/T**2) < 7
        ratios.append(E/T**2)
    assert min(abs(x-Q(1, 3)) for x in ratios) > Q(9, 10000)
    assert min(abs(x-y) for x, y in combinations(ratios, 2)) > Q(27, 10000)
    print("23 certified root disks, 253 separated pair-sum ratios")


phase_bounds()
share = Q(9*132, 12167)-Q(4, 1000)
assert share > Q(93, 1000) and share-Q(2, 23) > Q(1, 200)
assert 10**11*1000**2*8 == 8*10**17
assert Q(8, 10**11)*2500**2+7*3*Q(3, 10**11)*2500 < Q(6, 10000)
assert 8*(3+15000)*204 < 10**(12*8)//2
print("Nine-orbit share and rounding margins verified")

P = 8388607
for k in (1, 2, 10, P):
    n = (P-1+k*P)*(P*P-1)
    assert n % P == 1 and n % (P*P-1) == 0
    M = n+P
    Z = 2*(n**3+P)
    assert gcd(M, Z) == gcd(M*Z, P) == 1
    assert Z**23 > 2*M**69
    assert Q(3*n*n, (3*n)**2) == Q(1, 3)
print("Four primitive relaxed controls fail the separated ratio test")
