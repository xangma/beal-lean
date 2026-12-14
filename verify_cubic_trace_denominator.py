"""Exact checks for CubicTraceDenominator.md. Coefficients in ascending order."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt

P = 8388607
F = [0]*24
for k in range(24):
    if (23+k) % 3:
        F[23-k] = comb(23, k)*P**((23+k)//3-7)
assert F[-1] == 1 and F[0] == P**8


def trim(f, p):
    f = [a % p for a in f]
    while f and not f[-1]:
        f.pop()
    return f


def rem(f, g, p):
    f = trim(f, p)
    while len(f) >= len(g):
        c = f[-1]*pow(g[-1], -1, p)
        for i, b in enumerate(g):
            f[i-len(g)] -= c*b
        f = trim(f, p)
    return f


def gcd_degree(f, g, p):
    g = trim(g, p)
    while g:
        f, g = g, rem(f, g, p)
    return len(f)-1


def mul(f, g):
    result = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            result[i+j] += a*b
    return result


def degrees(p):
    f = trim(F, p)
    assert gcd_degree(f, [i*a for i, a in enumerate(f)][1:], p) == 0
    v = [0, 1]
    factors = []
    for d in range(1, 24):
        acc = [1]
        for _ in range(p):
            acc = rem(mul(acc, v), f, p)
        v = acc
        diff = v+[0, 0]
        diff[1] -= 1
        deg = gcd_degree(f, diff, p)-sum(e for e in factors if d % e == 0)
        assert deg >= 0 and deg % d == 0
        factors.extend([d]*(deg//d))
    assert sum(factors) == 23
    return factors


assert degrees(2) == [1, 22] and degrees(5) == [2, 21]
density = sum(Q((-1)**i, factorial(i)) for i in range(24))
assert Q(3678, 10000) < density < Q(3679, 10000)
print("Squarefree degrees (1,22) and (2,21). Forbidden prime density", density)

# Independently expand in the integral cubic basis over Z[X].
def add(f, g):
    return [sum(v[i] for v in (f, g) if i < len(v))
            for i in range(max(len(f), len(g)))]


a, b, c = [1], [1], []
for _ in range(23):
    a, b, c = ([P*v for v in add(b, [0]+c)],
               add([0]+a, [P*v for v in c]), add(a, [0]+b))
assert c == [P**7*v for v in F]
assert all(277 % i for i in range(2, isqrt(277)+1))
roots = [x for x in range(277) if (x**3-P) % 277 == 0]
assert roots == [6, 129, 142]
assert [pow(x+1, 12, 277) for x in roots] == [236, 175, 236]
print("Full quadratic coefficient and split witness at 277 verified")

assert Q(8000, 203) < 40 and 8000*(Q(1, 203)+40)*204 < 7*10**7
assert 5*40**4*7*10**7 < 10**15
assert (2**11*10**15)**2 < (10**13)**3
assert 2**23*10**30 < (4*10**18)**2
assert Q(1, 7500)-Q(204, 10**(13*11)) > Q(1, 8000)
assert Q(13*231, 100) < Q(700, 23)
assert sum(Q(231, 100)**i/factorial(i) for i in range(12)) > 10
assert sum(d+1 for d in range(1, 6)) == 20
print("20 exact-denominator approximation margins verified")
