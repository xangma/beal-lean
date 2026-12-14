"""Exact checks for CubicNormExclusion and CubicRamifiedPrimeBound, using the existing rational log bounds."""

from fractions import Fraction as Q
from math import isqrt, prod

from verify_binomial_pade import log_interval


def general_bounds():
    lo, hi = log_interval(2)
    assert 1 / lo**3 < Q("3.1")
    # m=5 is immediate. For m>=7 use H>=2 log(2) and H/m>=2 log(2)/7.
    assert 5 < 240000 * (10 + log_interval(5)[0])**2
    hm = 2 * lo / 7
    assert 3 + 1 / (2 * hm) < 6
    local = 24 * 2 * 3 * 3**4 * Q("3.1")
    real = Q("17.9") * 3**4
    assert local + real + 5 / Q(50) < 40000
    assert log_interval(Q("1.11"))[0] > Q(".1")
    assert Q(".11") * Q("2.1") ** 2 < 1 and log_interval(80)[1] < 5
    # If t=0 the bound is 5+6(A+log2)+ell, with A>=B/2.
    assert 10 + 6 + 12 * hi + 2 < 40000 * 100
    print("One-prime exponent bound and height absorption margins passed")


def bounds():
    lo, hi = log_interval(2)
    small, large = 2**24, 2**32
    # L>33, J-L=log(1+b/theta)<0.70.
    assert 48 * lo - log_interval(Q(2**48, 2**48 - 1))[1] > 33
    assert log_interval(1 + Q(2**48, 2**48 - 1))[1] < Q(".70")
    assert Q(".05") * 33 > Q(".70") + (1 + Q(1, small)) * hi
    assert 2 + (Q(1, 3) + 2 * hi / (small * 33)) / Q(".45") < Q("2.75")
    assert Q(1, 2) + Q(1, 6) / (Q(".9") + Q(1, 3)) < Q(".64")
    assert Q("17.9") * 3**4 * Q(2, 3) * Q("2.75") < 2660
    h_low = Q(".45") * small * 33
    assert 3 * hi < Q(".001") * h_low
    assert 3 * (Q("2.75") / small + hi / h_low) + log_interval(24)[1] / h_low < Q(".01")
    for m, x, limit in [(small, 490000, Q(".923")), (large, 125000000, Q(".0074"))]:
        assert m > 49 * hi * x
        lower, upper = log_interval(Q(".64") * x)
        assert lower > 10
        assert 2660 * (upper + Q(".38")) ** 2 / x < limit
    assert Q(9, small) + Q(27, 450) < Q(".07")
    assert small**7 > 450**8
    print("Real logarithms and finite Pade cutoff passed at both endpoints")

    primes = [n for n in range(5, 59) if all(n % i for i in range(2, isqrt(n) + 1))]
    assert prod(primes) ** 2 < 2**144 - 1
    assert log_interval(59)[0] > 4 and Q(59, 58) < Q("1.02")
    assert log_interval(Q("1.28"))[1] + Q(".4") < Q("1.1")
    assert Q("1.1") < Q(".05") * 32 * lo
    assert Q("1.05") * 32 * lo / 16 > max(Q(10, 3) / 4, Q(10, 16))
    assert Q(3, 2) + Q(1, 32) < Q("1.54")
    factor = (
        3
        * 24
        * Q("1.02")
        * 3
        * 81
        * Q(2, 3)
        * Q("2.75")
        * (Q("1.05") * Q("1.54") / 16) ** 2
    )
    assert factor < 340
    assert 3 * (3 * (Q("2.75") + hi / (Q(".45") * 33)) / 4 + 1 / (Q(".45") * 33)) < 8
    assert 340 * (32 * hi) ** 4 / large + Q(1020, 1100) < Q(".95")
    assert 2**28 > 1100 * (32 * hi) ** 4 and Q(7, 8) * 32 * lo > 4
    print("Ramified prime, local logarithms and eighth-root comparison verified")


def cubic_checks():
    # N(x+y theta+z theta^2) in the cubic algebra theta^3=P.
    count = 0
    for b in range(8, 501, 6):
        P = b**3 - 1

        def norm(x, y, z, P=P):
            return x**3 + y**3 * P + z**3 * P**2 - 3 * x * y * z * P

        assert norm(b, -1, 0) == 1
        for q in range(5, 100):
            if P % q or any(q % i == 0 for i in range(2, isqrt(q) + 1)):
                continue
            assert pow(b, 3, q) == 1
            for x in range(1, 6):
                for y, z in [(-3, 2), (1, 0), (4, -7)]:
                    assert (norm(x, y, z) - x**3) % q == 0
                    count += 1
    for v in range(1, 11):
        for z in range(-10, 11):
            assert (v - z) ** 3 - (v**3 - z**3) == -3 * v * z * (v - z)
    for m in [5, 7, 23, 73, 211]:
        for i in range(-(m // 2), m // 2 + 1):
            j, t = divmod(3 * i + m // 2, m)
            t -= m // 2
            assert 3 * i == t + m * j and abs(t) * 2 < m
            assert (t == 0) == (i == 0)
    print(
        count,
        "finite norm reductions, 210 difference identities and centered exponents passed",
    )


if __name__ == "__main__":
    general_bounds()
    bounds()
    cubic_checks()
