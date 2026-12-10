"""Exact normalization controls and the three Mordell groups for the cube step."""

from functools import cache
from itertools import combinations
from math import gcd, prod

from cypari import pari


@cache
def multiplicities(n):
    assert n > 0
    return {int(q): int(e) for q, e in zip(*pari.factor(n))}


def odd_depth_gcd(n):
    return gcd(*(e for q, e in multiplicities(n).items() if q != 2))


def odd_squarefree_part(n):
    return prod(q for q, e in multiplicities(n).items() if q != 2 and e % 2)


def check_move(U, V, a, b):
    A, B = a * U, b * V
    low, high = sorted(((A-B)**2, (A+B)**2))
    product = abs(4*A*B)
    assert low + product == high
    content = gcd(low, product, high)

    def dyadic_part(value):
        value = abs(value)
        return value & -value

    first, second = dyadic_part(A), dyadic_part(B)
    u, v = abs(A)//first, abs(B)//second
    if first < second:
        first, second, u, v = second, first, v, u
    ratio = first//second
    t = ratio.bit_length()-1
    h = 2 if t == 0 else 1
    L, C = abs(ratio*u-v)//h, (ratio*u+v)//h
    M = 2**(t+2)*u*v//h**2
    assert content == (second*h)**2
    assert (low//content, product//content, high//content) == (L**2, M, C**2)
    assert gcd(L**2, M) == 1
    if M > 1:
        g = odd_depth_gcd(u*v)
        assert gcd(*multiplicities(M).values()) == (g if t == 0 else gcd(g, t+2))
    omitted = abs(U+V)
    assert odd_squarefree_part(M)*odd_squarefree_part(omitted) == odd_squarefree_part(abs(U*V)*omitted)
    return L, M, C


def check_normalizations():
    count = 0
    for X, Y in combinations(range(1, 17), 2):
        if gcd(X, Y) != 1:
            continue
        H = X+Y
        for U, V in ((X, Y), (H, -X), (H, -Y)):
            for sign in (1, -1):
                for k in range(7):
                    for a, b in ((1, 2**k), (2**k, 1)):
                        check_move(sign*U, sign*V, a, b)
                        count += 1
    assert check_move(1, -8, 8, 1) == (0, 1, 1)
    assert check_move(2, 3, 1, 1) == (1, 24, 5)
    assert check_move(1, 8, 1, 1) == (7, 32, 9)
    print(f"{count} signed ordinary-sum normalizations, plus zero, unit and pure-dyadic controls")


def check_mordell_groups():
    for d, expected in (
        (1, {(0,), (-1, 0), (0, 1), (0, -1), (2, 3), (2, -3)}),
        (4, {(0,), (0, 2), (0, -2)}),
        (16, {(0,), (0, 4), (0, -4)}),
    ):
        curve = pari.ellinit([0, 0, 0, 0, d])
        descent = curve.ellrankinit()
        fields = descent[2]
        if d == 1:
            # The reducible cubic gives two nf structures in PARI 2.15.4.
            assert [str(field[0]) for field in fields] == ["x + 1", "x^2 - x + 1"]
            assert all(pari.bnfinit(field[0]).bnfcertify() == 1 for field in fields)
        else:
            field, = fields
            assert pari.bnfcertify(field) == 1
        assert tuple(map(int, descent.ellrank()[:2])) == (0, 0)
        order, invariants, generators = curve.elltors()
        assert int(order) == len(expected) and list(invariants) == [len(expected)]
        points = {tuple(map(int, curve.ellmul(generators[0], i))) for i in range(int(order))}
        assert points == expected
        print(f"y²=x³+{d}: certified fields, rank [0,0], all {len(points)} rational points")


def check_two_power_control():
    terms = (1414**3, 2213459**2, 65**7)
    assert terms[0]+terms[1] == terms[2] and gcd(terms[0], terms[1]) == 1
    assert [odd_depth_gcd(n) for n in terms] == [3, 2, 7]
    assert all(gcd(odd_depth_gcd(u), odd_depth_gcd(v)) == 1 for u, v in combinations(terms, 2))
    print("The (2,3,7) control fails the product-power test in all three pairings for every weight")


if __name__ == "__main__":
    print("PARI", pari.version())
    check_normalizations()
    check_mordell_groups()
    check_two_power_control()
