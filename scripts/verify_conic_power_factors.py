"""Replay the six conic denominators, the strict radical threshold and a neighboring-square control."""

from fractions import Fraction
from math import gcd

from cypari import pari


def check_radical_threshold():
    k = Fraction(7, 2)
    delta = 2/k - Fraction(1, 2)
    assert delta == Fraction(1, 14)
    assert (4/delta, 2/delta) == (56, 28)
    reciprocal_bound = Fraction(1, 2) + Fraction(2, 56)
    assert reciprocal_bound == Fraction(15, 28)
    assert 2/k - reciprocal_bound == Fraction(1, 28)


def check_neighboring_squares():
    # The written argument allows arbitrary p and M. This checks the p=3 exception to h=3.
    p, divisor, h = 3, 15, 5
    t = (-(3*p-2)*pow(2*p, -1, h)) % h
    u = 2**t * divisor**h
    k = 2**(3*p-2) * u**(2*p)
    assert u % divisor == 0 and 4*k == (8*u**2)**p
    assert k == (2**((3*p-2+2*p*t)//h) * divisor**(2*p))**h
    assert 4*k == 2*(2**((3*p-1)//2) * u**p)**2
    assert (k-1)**2+4*k == (k+1)**2 and gcd((k-1)**2, 4*k) == 1
    ispower = pari("ispower")
    assert ispower(k-1) == 0 and ispower(k+1) == 0


def check_primitive_scale():
    # (F,G,C)=(2,1,1) has the coefficient-only axis point (0,1,1).
    for r, s, content in ((25, -7, 1), (14, 25, 2)):
        forms = (-2*r*s, r*r-2*s*s, r*r+2*s*s)
        assert gcd(*forms) == content and 8 % content == 0
        assert tuple(abs(v)//content for v in forms) == (350, 527, 723)
    assert 2*350**2 + 527**2 == 723**2 and gcd(2*350**2, 527**2) == 1
    assert 350 == 2*5**2*7 and 527 == 17*31 and 723 == 3*241
    assert all(pari.isprime(q) for q in (2, 3, 5, 7, 17, 31, 241))


def check_quadratic_pair(discriminant, x, y, z, good_primes):
    """Take i at x, signed A_j=2 at y, and λ²=discriminant."""
    polynomial = pari("x^2") - discriminant
    field = pari.nfinit(polynomial)
    root = pari.Mod(pari("x"), polynomial)
    denominators = []
    for sign in (1, -1):
        tangent = 2*y + sign*root*z
        coordinate = x/tangent
        denom = pari.idealnumden(field, coordinate)[1]
        assert pari.idealnorm(field, denom) == 2*x
        primes, depths = pari.idealfactor(field, denom)
        good_depths = {int(p[0]): (int(p[2]), int(p[3]), int(n))
                       for p, n in zip(primes, depths) if int(p[0]) != 2}
        assert good_depths == {q: (1, 1, 1) for q in good_primes}
        denominators.append(denom)
    # The two signs select opposite degree-one places at every good divisor prime.
    common = pari.idealadd(field, *denominators)
    assert pari.idealnorm(field, common) == 2


def main():
    check_radical_threshold()
    check_neighboring_squares()
    check_primitive_scale()
    split = [Fraction(350, 527+sign*723) for sign in (1, -1)]
    assert split == [Fraction(7, 25), Fraction(-25, 14)]
    check_quadratic_pair(2, 527, 350, 723, (17, 31))
    check_quadratic_pair(-2, 723, 350, 527, (3, 241))
    print("PARI", pari("version()"))
    print("At K=7/2 the median cutoff is 56 and the strict height exponent is 28.")
    print("The fixed-D=2 control at p=3 and 15 dividing u has both odd terms of maximal exponent two.")
    print("Primitive scales 1 and 2 recover the same term magnitudes.")
    print("Rational pole denominators 25 and 14; real and imaginary ideal norms 1054 and 1446.")
    print("All six charts checked, including the degree and depth at every denominator prime outside 2.")


if __name__ == "__main__":
    main()
