"""Exact replay for the two primitive square parametrizations and their opposite norms."""

from fractions import Fraction
from itertools import product
from math import gcd

from cypari import pari


def square_row(r, s, twisted):
    if twisted:
        x, y, z = r*r-2*s*s, 2*r*(r-s), 2*s*(r-s)
    else:
        x, y, z = r*r, 2*r*s, -2*s*s
    a, b, c = x*x+4*y*z, 2*(x*y+z*z), y*y+2*x*z
    if twisted:
        assert b == c
        v, u = 2*c-a, a-b
    else:
        assert c == 0
        v, u = a, b
    norm = x**3+2*y**3+4*z**3-6*x*y*z
    assert v**3 + 2*u**3 == norm**2
    return v, u, norm


def factor_degrees(poly, prime):
    factors, exponents = poly.factormod(prime)
    assert all(e == 1 for e in exponents)
    return sorted(int(f.poldegree()) for f in factors)


def check_forms():
    field = pari("K=bnfinit(x^3-2,1); [bnfcertify(K),K.no,K.disc,K.index,K.fu]")
    assert list(map(int, field[:4])) == [1, 1, -108, 1]
    assert list(field[4]) == [pari("Mod(x-1,x^3-2)")]
    x, y = pari("x"), pari("y")
    f = x**6 + 32*y**6
    g = x**6 - 176*x**3*y**3 - 32*y**6
    for twisted in (False, True):
        v, u, _ = square_row(x, y, twisted)
        d = v**3 - 2*u**3
        if not twisted:
            assert d == f*g
        poly = d.subst(y, 1)
        assert abs(int(poly.poldisc())) == 2**134 * 3**57
        a = [int(poly.polcoef(12-i)) for i in range(13)]
        if twisted:
            assert a[0] == 397
            assert factor_degrees(poly, 11) == [4, 4, 4]
            assert factor_degrees(poly, 19) == [3, 3, 3, 3]
            assert 44*a[0]*a[4]-33*a[1]*a[3]+15*a[2]**2 == 30735936
        else:
            assert 330*a[0]*a[6]-55*a[1]*a[5]-20*a[2]*a[4]+18*a[3]**2 == 557568
    for form, obstruction in ((f, 1600), (g, 29376)):
        poly = form.subst(y, 1)
        assert factor_degrees(poly, 7) == [6]
        a = [int(poly.polcoef(6-i)) for i in range(7)]
        assert 50*a[0]*a[6]-2*a[2]*a[4]+a[3]**2 == obstruction

    thue = pari.thueinit(g.subst(y, 1), 1)
    assert {tuple(map(int, p)) for p in pari.thue(thue, 1)} == {(-1, 0), (1, 0)}
    assert len(pari.thue(thue, -1)) == 0
    print("Cubic field certified. Norm identities, factor degrees and four Klein tests passed.")
    print("Unconditional sextic Thue equations for +1 and -1 give only (±1,0).")


def check_integral_rows():
    # mod 16 before division by g²=4, together with mod 3.
    for r, s in product(range(48), repeat=2):
        if gcd(gcd(r, s), 6) != 1:
            continue
        g = 1 if r % 2 else 2
        for twisted in (False, True):
            v, u, norm = square_row(r, s, twisted)
            assert v % g**2 == u % g**2 == norm % g**3 == 0
            v, u = v//g**2, u//g**2
            if twisted:
                assert v % 2 == 1 and u % 4 == (1 if r % 2 else 3)
            else:
                assert v % 2 == r % 2
                if r % 2:
                    assert u % 4 == 0
            assert (u % 3 == v % 3 == 0) == ((r+s if twisted else r-s) % 3 == 0)
            assert (u*v % 3 == 0 and gcd(gcd(u, v), 3) == 1) == (r*s % 3 == 0)
            if r*s % 3 == 0:
                assert (v % 3, u % 3) == ((0, 2) if r % 3 == 0 else (1, 0))
    for r, s, twisted, v0, u0, a0, value in (
        (3, -1, False, 129, -100, 383, 761*5449),
        (3, 1, True, 159, 41, 2039, 3881837),
        (1, 0, True, 7, -3, 17, 397),
        (0, 1, True, 3, -1, 5, 29),
    ):
        g = 1 if r % 2 else 2
        v, u, norm = square_row(r, s, twisted)
        v, u = v//g**2, u//g**2
        assert (v, u, abs(norm)//g**3, v**3-2*u**3) == (v0, u0, a0, value)
        assert gcd(2*u, v) == 1 and a0**4-(2*u*v)**3 == value**2
    assert all(pari.isprime(p) for p in (29, 397, 761, 5449, 3881837))
    print("Primitive local rows modulo 48, both coordinate axes and both nonunit controls passed.")


def check_cm_specializations():
    # All reduced classes modulo 24 which are 2 modulo 3. Kronecker depends
    # only on the displayed class for each of these three discriminants.
    characters = {k: tuple(int(pari.kronecker(d, k)) for d in (3, -2, -6))
                  for k in (5, 11, 17, 23)}
    assert characters == {5: (-1, -1, 1), 11: (1, 1, 1),
                          17: (-1, 1, -1), 23: (1, -1, -1)}
    j = Fraction(-1408000, 243)
    assert Fraction(-4, 11)**2 + 32 == Fraction(3888, 121)
    assert 88**2 + 32 == 7776
    for t in (Fraction(-4, 11), Fraction(88)):
        v3, u3 = t*(t-16)**3, 64*(t+2)**3
        assert -13824*v3*u3/(v3-2*u3)**2 == j
    fixed_j, fixed_disc = pari("my(E=ellinit([0,0,0,-66000,-7436000])); [E.j,E.disc]")
    assert fixed_j == pari(j.numerator)/j.denominator
    assert abs(int(fixed_disc)) == 2**14*3**11*5**6*11**2
    assert (1-176*(-1)**3-32*(-1)**6) % 25 == 20
    print("CM residue classes and common non-CM specialization verified exactly.")


if __name__ == "__main__":
    print("PARI", pari("version()"))
    check_forms()
    check_integral_rows()
    check_cm_specializations()
