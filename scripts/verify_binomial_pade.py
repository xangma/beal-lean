"""Rational regressions for the general comparison and rigorous cubic constants."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt, prod


def log_interval(x):
    """atanh series with geometric tail after binary range reduction."""
    assert x >= 1

    def reduced(z):
        assert 1 <= z <= 2
        t = Q(z - 1, z + 1)
        s = 2 * sum(t**j / j for j in range(1, 27, 2))
        return s, s + 2 * t**27 / (27 * (1-t*t))

    k = 0
    x = Q(x)
    while x >= 2:
        x /= 2
        k += 1
    return tuple(a+k*b for a, b in zip(reduced(x), reduced(2)))


def constants():
    P = 2**23 - 1
    assert P == 47*178481 and P % 9 == 4
    for p in (47, 178481):
        assert all(p % i for i in range(2, 1+isqrt(p)))
    assert {pow(i, 3, 9) for i in range(9)} == {0, 1, 8}
    for a in (1, 2):
        for d in range(1, 9):
            if d % 3:
                assert P**a*d**3 % 9 not in (0, 1, 8)
    lo, hi = log_interval(P)
    assert Q("5.314") < lo/3 < hi/3 < Q("5.32")
    assert Q("203.2")**3 > P
    b = log_interval(Q("204.2"))[1]
    l2 = log_interval(2)[1]
    assert b < Q("5.32") and l2 < Q(".694")
    assert b+2*l2+Q(23, 22)*log_interval(23)[1] < Q("9.986")
    assert Q(11, 8)*hi/(3*23) < Q(".319")
    assert (11*b+l2)/23 < Q("2.58")
    assert b/23+l2 < lo/3
    assert Q("9.986")+2*Q(".319") == Q("10.624") < 2*Q("5.314")
    assert Q(".319")*4+Q("2.58")+Q(".694") == Q("4.55") < lo/3
    for a in range(2, 1001):
        j = (a-1)//2
        for n in {max(0, j-1), j}:
            assert 2*n+1 <= a <= 2*n+4
    print("Certified log bounds, cubic residues, slope 10.624 < 10.628, intercept 4.55 < 5.314")


def choose(x, n):
    return Q(prod(x-i for i in range(n)), factorial(n))


def mul(p, q):
    return [sum(p[j]*q[i-j] for j in range(len(p)) if 0 <= i-j < len(q))
            for i in range(len(p)+len(q)-1)]


def check_polys(v):
    prev = None
    for n in range(9):
        p, q = [[comb(2*n-i, n)*choose(n+t, i) for i in range(n+1)] for t in (v, -v)]
        for t, coeffs in ((v, p), (-v, q)):
            hom = [choose(n+t, j)*choose(n-t, n-j) for j in range(n+1)]
            assert all(x > 0 for x in hom) and sum(hom) == comb(2*n, n)
            assert [sum(comb(j, i)*x for j, x in enumerate(hom)) for i in range(n+1)] == coeffs
            if v.denominator == 23:
                D = 23**n  # n < 23
                assert all((x*D).denominator == 1 for x in hom)
        series = [choose(v, j) for j in range(2*n+2)]
        f = mul(q, series)
        assert f[:2*n+1] == p+[0]*n and f[2*n+1]
        if prev:
            ps, qs = prev
            det = [x-y for x, y in zip(mul(p, qs), mul(q, ps))]
            assert not any(det[:-1]) and det[-1]
        prev = p, q


def gaps():
    for m, theta, lo, hi in [(3, Q(7, 8), Q(101, 64), Q(169, 5)),
                              (6, Q(7, 8), Q(133, 32), Q(137, 37)),
                              (5, Q(15, 16), Q(231, 64), Q(239, 71))]:
        x = theta-Q(1, 64)
        assert m*x-1 == lo
        assert (Q(1, 2)+Q(1, m)+Q(3, 64))/(x-Q(1, 2)-Q(1, m)) == hi
        assert (lo**8 if m == 3 else lo) > hi
    for i in range(16, 1601):
        R = Q(i, 16)
        n = (R-1)//2
        for j in (n, n+1):
            for theta in (0, Q(7, 8), Q(15, 16), 1):
                assert theta*min(R, 2*j+1)-j >= (theta-Q(1, 2))*R-Q(1, 2)
    print("Verified three rational thresholds and 1,585 height ratios at four overlaps")


if __name__ == "__main__":
    constants()
    gaps()
    exponents = {Q(i, 23) for i in range(-11, 12) if i} | {Q(1, m) for m in range(3, 24)}
    for v in sorted(exponents):
        check_polys(v)
    print(len(exponents), "exponents, degrees 0 through 8, exact contact and determinants")
