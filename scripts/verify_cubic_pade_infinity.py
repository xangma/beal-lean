"""Exact rational checks for CubicPadeInfinity.md."""
from fractions import Fraction as Q
from math import comb, factorial, prod


def logs(x):
    # Bound log via atanh with a geometric tail after binary reduction.
    def series(y):
        t = (y-1)/(y+1)
        s = 2*sum(t**j/j for j in range(1, 29, 2))
        return s, s+2*t**29/(29*(1-t*t))

    x = Q(x)
    assert x >= 1
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    return tuple(a+k*b for a, b in zip(series(x), series(Q(2))))


P = 2**23-1
assert 203**3 < P < Q('203.2')**3 and 115**2*3 < 202**2
assert logs(P)[0]/3 > Q('5.314')
b = logs(Q('204.2'))[1]
assert b < Q('5.32') and logs(2)[1] < Q('.694')
assert 11*b+logs(2)[1] < 23*Q('2.58') < 60
assert 60+logs(23*3**22)[1] < 90
assert logs(114)[0] > 4 and logs(16*115*114)[0] > Q('12.25')
a, r = Q('9.986'), Q('12.25')
assert b+logs(4)[1]+Q(23, 22)*logs(23)[1] < a
gap = 1-a/r-Q(1, 23)
assert gap > 0 and 1/(23*gap) < Q('.31')
assert (a*(1-4/r)+Q('2.58')+Q('.694'))/gap < 72
assert (Q(3, 8)-Q('.31'))*210*Q('5.314') > 72
assert 22*logs(2)[1]+23*logs(15)[1] < 80
assert 21*Q(440, 23) > 178
print('Certified contact 12.25, cost 9.986, slope 0.31, intercept 72 and twist cutoff 500')

units = set(range(1, 23))
for t in range(23):
    k = (0, -t, t)
    phase = [(k[j]-k[(j+1) % 3]) % 23 for j in range(3)]
    assert phase == [t, -2*t % 23, t]
    for e in phase:
        for l in units:
            assert sum(h*l % 23 == e for h in units) == int(t != 0)
for size in (1, 2, 11, 22):
    subgroup = {h for h in units if pow(h, size, 23) == 1}
    assert len(subgroup) == size
    orbit = {frozenset(h*l % 23 for l in subgroup) for h in units}
    assert len(orbit)*size == 22
    assert all(sum(e in part for part in orbit) == 1 for e in units)
print('All 23 phase vectors, 22 linear twists and four subgroup orbit sizes verified')


def choose(x, n):
    return Q(prod(x-j for j in range(n)), factorial(n))


def mul(p, q, j):
    return sum(x*q[j-i] for i, x in enumerate(p) if 0 <= j-i < len(q))


count = 0
for i in range(-11, 12):
    if not i:
        continue
    v = Q(i, 23)
    for n in range(9):
        p, q = [[comb(2*n-l, n)*choose(n+t, l) for l in range(n+1)]
                for t in (v, -v)]
        series = [choose(v, j) for j in range(2*n+6)]
        for j in range(2*n+6):
            rem = mul(q, series, j)-(p[j] if j <= n else 0)
            l = j-2*n-1
            assert rem == (0 if l < 0 else
                           (-1)**n*choose(n+v, j)*comb(n+l, n))
        if n:
            det = [mul(p, old_q, j)-mul(q, old_p, j) for j in range(2*n)]
            assert det[-1] and not any(det[:-1])
        old_p, old_q = p, q
        count += 1
print(count, 'signed exponent and degree pairs, including five remainder coefficients each')
