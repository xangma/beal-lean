"""Finite regressions for BinomialHeightGap.md, independent of a Beal search."""

from itertools import product
from math import comb, log
from cmath import exp, pi, phase
from fractions import Fraction


def order(n, p):
    assert n
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def local_line():
    # Work with exact fractions. A_1 / A_2 = y^m with A_i=(w_i-zeta)/(w_i-1).
    # Use zeta=-1 for the local comparison, which needs only a unit.
    count = 0
    for p, m, extra, u in product((2, 3, 5, 7, 11), range(3, 41), (1, 2, 3), (1, 2, 3)):
        if u % p == 0:
            continue
        y = 1 + u * p ** (order(m, p) + extra + (p == 2))
        a2 = Fraction(1 + p**5)
        a1 = a2 * y**m
        w1, w2 = ((a + 1) / (a - 1) for a in (a1, a2))
        depth = min(order(w.denominator, p) for w in (w1, w2))
        assert depth > 0
        assert order(y**m - 1, p) == order(m, p) + order(y - 1, p) >= depth
        count += 1
    # At equality in the local precision condition the linear term can tie.
    assert order(3**2 - 1, 2) > order(2, 2) + order(3 - 1, 2)
    return count


def archimedean():
    count = 0
    for k, m, r, i, j in product(range(3, 9), range(3, 17), (16, 17, 64, 1024),
                                 range(6), range(6)):
        if k > m:
            continue
        zeta = exp(2j * pi / k)
        w1, w2 = r * exp(1j * i), 2 * r * exp(1j * j)
        a1, a2 = ((w - zeta) / (w - 1) for w in (w1, w2))
        principal = (a1 / a2) ** (1 / m)
        for l in range(m):
            y = principal * exp(2j * pi * l / m)
            # The unique root in the narrow sector has the claimed estimate.
            if abs(phase(y)) < pi / m:
                assert l == 0 and abs(y - 1) <= 32 / r
                count += 1
            else:
                assert l != 0
    return count


def rounding():
    count = 0
    for n in range(2, 6):
        assert comb(9*n, n) <= 2**(9*n)
        for depths in product(range(7), repeat=n):
            if not sum(depths):
                continue
            labels = [8*n*v // sum(depths) for v in depths]
            assert 7*n <= sum(labels) <= 8*n
            count += 1
    return count


def constants():
    count = 0
    for k, m, primes in product(range(3, 21), range(3, 101),
                                ((2,), (3,), (2, 3, 5), (2, 3, 5, 7, 11, 13))):
        if k > m:
            continue
        d, s = sum(map(log, primes)), len(primes)
        small = 16*k*log(128*m)
        large = (s*log(k) + k*k*(log(8)+d+3*log(k*m)+log(2)+d+2*log(m))
                 + 9*(s+1)*log(2) + log(1+300*m**3*k**4*d))
        assert log(6) + max(small, large) <= 64*k*k*(d+log(k*m))
        assert 680*k*k + 64*1361*k**4 <= 100000*k**4
        assert m*log(64*m) + 2*log(2) <= m*log(128*m)
        assert 3*m/4 - 1 >= 1.25
        count += 1
    return count


if __name__ == "__main__":
    print("finite local, archimedean, rounding, constants:",
          local_line(), archimedean(), rounding(), constants())
