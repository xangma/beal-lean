"""Rational bounds and finite controls for CubicPade23Sharp and CubicUnitFamily."""
from fractions import Fraction as Q
from math import isqrt, prod

from verify_binomial_pade import log_interval, check_polys


def sharp_constants():
    p = 2**23-1
    assert 203**3 < p < Q("203.2")**3
    lower, upper = log_interval(p)
    assert Q("5.314") < lower/3 < upper/3 < Q("5.3142")
    assert log_interval(Q("204.2"))[1] < Q("5.32")
    assert log_interval(Q("613.6"))[1] + Q(23,22)*log_interval(23)[1] < Q("9.6974")
    assert log_interval(2)[1] < Q(".694")
    assert log_interval(Q(4,3))[1]/2 < Q(".144")
    slope = Q("9.6974") + 2*Q("2.01")*Q("5.3142")/23
    intercept = ((4*Q("2.01")*Q("5.3142")+11*Q("5.32")+Q(".694"))/23
                 + Q(".694")+Q(".144"))
    assert slope < Q("10.627") < 2*Q("5.314")
    assert intercept < Q("5.271") < Q("5.314")
    print("Exponent 23 verified with slope below 10.627 and intercept below 5.271")


def unit_bounds():
    low, high = log_interval(2)
    x = 48*high
    assert 48*low-Q(".01") > 33
    assert log_interval(Q(2**48, 2**48-1))[1] < Q(".01")
    assert log_interval(Q(2**49, 2**48-1))[1] < 1
    assert 24*high/(2**24-1) < Q(".01")
    assert 1+2*high+Q(".01")+Q(2,3)*Q(".01") < 3
    assert Q(1,2)+high/2**24+high < Q("1.21")
    assert Q(17,9)*33 + 3 < 2*33 and Q(17,18)*33+Q("1.21") < 33
    assert 6*(1+log_interval(6)[1]+3*x)**2 < 2**24
    assert all((7**a*d**3) % 9 not in (0, 1, 8)
               for a in (1, 2) for d in range(1, 9) if d % 3)
    assert all((b**3-1) % 9 == 7 for b in range(2, 20, 6))
    for a in range(2, 1001):
        j = (a-1)//2
        for n in {j, max(0, j-1)}:
            assert 2*n+1 <= a <= 2*n+4
    assert (Q(1,4)-Q(2,73)-Q(1,24))*Q(2,3)*log_interval(511)[0] > Q(".751")
    assert (1+Q(6,73))*high < Q(".751")
    assert (Q("2.01")-Q("1.31")*Q("1.345"))*70*Q("5.314") > 72
    print("Moving-base endpoints, class number bound, residues and degree ranges verified")


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n)+1))


def example():
    b = 281474976710690
    factors = [13,13,17,19,67,97,139,313,997,17239,380567531,220894810580893]
    assert b >= 2**48 and b % 6 == 2 and prod(factors) == b**3-1
    assert all(prime(p) and factors.count(p) <= 2 for p in set(factors))
    assert 380567531**2 >= b and 380567531**3 <= b*b
    # A direct lower bound on the number of applicable prime exponents.
    start = isqrt(b)+1
    primes = [m for m in range(start, start+2048) if prime(m)]
    assert primes[-1]**3 <= b*b
    print("b =", b, "first 2048 integers above sqrt(b):", len(primes),
          "primes, at least", len(primes)-6, "covered")
    for m in [primes[0], primes[-1], 380567531]:
        for i in (1, (m-1)//2, -(m-1)//2):
            check_polys(Q(i, m))
    print("9 moving-base Padé exponents tested through degree 8")


if __name__ == "__main__":
    sharp_constants()
    unit_bounds()
    example()
