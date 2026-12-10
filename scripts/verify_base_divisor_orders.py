"""Exact certificates for the integer controls in BaseDivisorOrders.md."""

from math import gcd, isqrt, prod


def signed_cyclotomic_gcds(left, right, p, modulus):
    gcds = []
    for sign in (1, -1):
        value = sum(pow(left, i, modulus) * pow(sign * right, p - 1 - i, modulus)
                    for i in range(p))
        gcds.append(gcd(value, modulus))
    return gcds


def check_published_sum():
    factors = ((2, 7, 101), (479, 4621), (5, 13))
    for primes in factors:
        assert len(set(primes)) == len(primes)
        for q in primes:
            assert all(q % i for i in range(2, isqrt(q) + 1))
    x, y, w = map(prod, factors)
    assert (x, y, w) == (1414, 2213459, 65)
    assert gcd(x, y) == 1 and x**3 + y**2 == w**7
    assert x % 101 == 0 and gcd(x // 101 * y * w, 101) == 1
    assert all((q - 1) % 7 for q in factors[-1])
    assert signed_cyclotomic_gcds(x**3, y**2, 7, w**7) == [1, 1]
    print("Base 65: maximal exponents 3, 2, 7; retained 101; signed gcds (1, 1).")


def check_local_orders():
    assert 37 % 16 == 5 and 37 * 5 % 23 == 1
    assert pow(5, 11, 23) == 22 and pow(5, 2, 23) != 1
    assert [pow(x, 22, 23**2) for x in (5, 37)] == [323, 24]
    assert 37 % 5 == 92 % 5 == 2
    assert [pow(x, 4, 25) for x in (37, 92)] == [11, 21]
    assert [pow(5, e, 37) for e in (18, 12, 25)] == [36, 10, -92 % 37]
    assert [pow(x, 36, 37**2) for x in (5, -92)] == [1000, 149]
    assert 37 % 11 == pow(5, 3, 11) and pow(5, 5, 11) == 1
    assert pow(37 * 5, 5, 121) == 45
    print("Local group generators, exponent overlaps and the first valuation at 11 checked.")


def check_composite_base():
    p, k = 23, 3
    r = int("1823986799122427737914984466971204990528826633241670335589810"
            "22548860866895540051822390816105424185655981696478442671")
    s = int("1819282526801677234851706998931139709523707437389968615006925"
            "12090679574785223287593248055063838075835622853129011223")
    # Every prime divisor of n has the order of 2 divisible by 7^72.
    # Such a divisor exceeds sqrt(n), proving primality.
    factor = 7**72
    for n in (r, s):
        assert 1 < n < factor**2 and (n - 1) % factor == 0
        assert pow(2, n - 1, n) == 1
        assert gcd(pow(2, (n - 1) // 7, n) - 1, n) == 1
    assert r > s > 2 * p and 37**2 > 2 * 92
    modulus = 92**p * (2 * 5 * 23 * 37)**k
    left, right = pow(37, r, modulus), pow(5, s, modulus)
    assert (left - right - 92**p) % modulus == 0
    assert signed_cyclotomic_gcds(left, right, p, 92**p) == [23, 1]
    first = (pow(37, r, 121) - pow(5, s, 121)) % 121
    assert first % 11 == 0 and first != 0
    assert 92 == 2**2 * 23 and gcd(92, 5 * 37) == 1
    assert gcd(s, 4) == gcd(p, 22) == gcd(r, 36) == 1
    print(f"Base 92, p=23: certified {r.bit_length()}-bit primes r,s; "
          f"full congruence modulo 2^49 * 5^3 * 23^26 * 37^3; "
          f"signed gcds (23, 1); M mod 121 = {first}.")


if __name__ == "__main__":
    check_published_sum()
    check_local_orders()
    check_composite_base()
