#!/usr/bin/env python3
"""Exact checks for the real quadratic trace obstruction. Uses only integers."""

from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def check_split_prime():
    ell = 631
    assert prime(ell) and ell - 1 == 7 * 90
    assert pow(2, 90, ell) == 1
    # Both units have norm -1. One nonseventh-power reduction detects the
    # entire unit line. The proof note gives the two class-number bounds.
    for d, root, u, v, den, expected in (
        (5, 219, 1, 1, 2, 427),
        (10, 237, 3, 1, 1, 21),
    ):
        assert root**2 % ell == d and u*u - d*v*v == -den*den
        unit = (u + v * root) * pow(den, -1, ell) % ell
        assert pow(unit, 90, ell) == expected != 1
    assert 2**2 - 10 == -6 and isqrt(40) // 2 == 3
    print("631 detects the unit class in both real fields (427 and 21).")


def check_orientations():
    Z = 2**33
    B = Z*Z - 3
    factors = [(Z, 1)]  # u + v sqrt(3)
    primes = []
    for a, b in ((8, 1), (20, 43), (169, 54)):
        ell = abs(a*a - 3*b*b)
        assert prime(ell) and B % ell == 0 and B % (ell*ell) != 0
        primes.append(ell)
        if (Z*b - a) % ell:
            b = -b
        assert (Z*b - a) % ell == 0
        # Multiplication by sgn(N pi) * bar(pi)/pi = bar(pi)^2 / ell.
        c, d = a*a + 3*b*b, -2*a*b
        switched = []
        for u, v in factors:
            ru, su = divmod(u*c + 3*v*d, ell)
            rv, sv = divmod(u*d + v*c, ell)
            assert su == sv == 0
            switched.append((ru, rv))
        factors += switched

    orientations = set()
    for u, v in factors:
        assert u > 0 and u*u - 3*v*v == B and gcd(2*u, B) == 1
        orientations.add(tuple((u - Z*v) % ell == 0 for ell in primes))
    assert len(orientations) == 8
    print("Eight distinct primitive principal orientations over the same norm.")


def check_index_one():
    # CRT lift of (5 a²)^11 = 2^n - 631^7 mod 631^8, near the middle.
    a = 4875452677409959027282007571
    n, r, p, ell = 2050, 11, 7, 631
    H = 2**n
    A = 5 * a*a
    X = A**r
    Y = H - X
    assert n - 2 == 2**11 and gcd(n, r*p) == 1
    assert a % 2 and gcd(A, Y) == gcd(A*Y, r*p) == 1
    assert 3 * min(X, Y) >= H and 3 * max(X, Y) <= 2*H
    assert Y % ell**(p+1) == ell**p
    assert Y % 49 == pow(6, 7, 49) == 48
    assert X % 8 == 5 and Y % 8 == 3
    print("At n=2050 the balanced complement has valuation 7 at 631,")
    print("unit part 1 mod 631, and a seventh root modulo 49.")


def check_moving_target():
    # eta = 10 + sqrt(15), eta^5 = W² (W Z + x sqrt(15)).
    W, F, B, p, L = 5, 3, 17, 5, 4
    real, radical = 1, 0
    for _ in range(p):
        real, radical = 10*real + W*F*radical, real + 10*radical
    Z, rem_real = divmod(real, W**3)
    x, rem_radical = divmod(radical, W**2)
    assert rem_real == rem_radical == 0
    assert F*x*x + B**p == W*Z*Z and gcd(F*x, B) == 1
    S = W * L*L
    V = S*S - 5*B*S + 5*B*B
    assert L*V == 2*Z and V == 5*11*19
    assert V >= B**2 and V**(2*p) >= (W*Z*Z)**(p-1)
    for ell, sign in ((11, 1), (19, -1)):
        assert prime(ell) and pow(W*F, (ell-1)//2, ell) == sign % ell
        assert (ell-sign) % p == 0
    print("At W=5 the trace quotient is 5*11*19 with split signs +1,-1.")


if __name__ == "__main__":
    check_split_prime()
    check_orientations()
    check_index_one()
    check_moving_target()
