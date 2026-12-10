"""Exact residue tests, published exceptional coordinates and two signed controls."""

from itertools import product
from math import gcd, isqrt


def square_residues(modulus):
    return {k*k % modulus for k in range(modulus)}


def check_cubic_residues():
    squares = square_residues(9)
    rows = set()
    for u, v in product(range(9), repeat=2):
        if gcd(gcd(u, v), 3) != 1:
            continue
        plus, minus = (v**3 + 2*u**3) % 9, (v**3 - 2*u**3) % 9
        if plus not in squares or minus in (3, 6):
            continue
        rows.add((u % 3, v % 3, plus))
    assert rows == {(0, 1, 1), (2, 0, 7)}

    rows = set()
    for u, v in product(range(8), range(1, 8, 2)):
        if (v**3 + 2*u**3) % 8 != 1:
            continue
        rows.add((u % 4, (-2*u*v) % 8))
    assert rows == {(0, 0), (1, 2), (2, 4), (3, 6)}
    print("All primitive residues at 3 modulo 9 and all odd-square residues modulo 8 checked.")


def check_exceptions():
    assert (3**5 + (-1)**5, 3**5 - (-1)**5) == (2*11**2, 2*122)
    assert all(x*x-y**4 == t**5 for x, y, t in ((122, 11, 3), (7, 3, -2)))
    assert 122 % 4 == 2 and all(7 % d for d in range(2, isqrt(7)+1))
    for x in (3, 71, 2213459, 15312283, 21063928):
        assert isqrt(x)**2 < x
    assert 43**8 + 96222**3 == 30042907**2
    assert all(109 % d for d in range(2, isqrt(109)+1))
    assert 30042907 % 109 == 0 and 30042907 % 109**2 != 0
    print("Bennett–Skinner and Bruin exceptions and all off-axis (2,3,7) square coordinates checked.")


def check_controls():
    for u, v, a, root, c in ((-1, 3, 5, 29, 6), (-100, 129, 383, 4146689, 25800)):
        assert gcd(2*u, v) == gcd(a, root) == gcd(a*root, c) == 1
        assert (v**3 + 2*u**3, v**3 - 2*u**3, 2*abs(u*v)) == (a*a, root, c)
        assert a**4 + c**3 == root**2
    assert all(29 % d for d in range(2, isqrt(29)+1))
    assert all(761 % d for d in range(2, isqrt(761)+1))
    assert 4146689 % 761 == 0 and 4146689 % 761**2 != 0
    assert 2*100**3 == 2**7 * 5**6 and gcd(7, 6) == 1
    print("Both primitive controls reconstruct. The larger complementary root has valuation one at 761.")


if __name__ == "__main__":
    check_cubic_residues()
    check_exceptions()
    check_controls()
