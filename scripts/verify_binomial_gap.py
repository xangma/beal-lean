"""Exact algebra and constant checks for BinomialPowerGap.md."""

from fractions import Fraction
from math import comb, factorial, prod


def binomial(a, n):
    return Fraction(prod(a - i for i in range(n)), factorial(n))


def pade(n, alpha):
    return [comb(2*n - i, n) * binomial(n + alpha, i) for i in range(n + 1)]


def coefficient(left, right, degree):
    return sum(left[i] * right[degree-i] for i in range(len(left))
               if 0 <= degree-i < len(right))


def evaluate(poly, x):
    return sum(value * x**i for i, value in enumerate(poly))


def check_pade(r, j):
    alpha = Fraction(j, r)
    prime = 2 if r == 4 else r
    for n in range(8):
        p, q = pade(n, alpha), pade(n, -alpha)
        p1, q1 = pade(n+1, alpha), pade(n+1, -alpha)
        f = [binomial(alpha, i) for i in range(2*n+2)]
        lead = abs(binomial(n + alpha, 2*n+1))
        assert 0 < lead <= Fraction(1, 4**n)
        for i in range(2*n+2):
            error = coefficient(q, f, i) - (p[i] if i <= n else 0)
            assert error == (lead if i == 2*n+1 else 0)
            det = coefficient(p1, q, i) - coefficient(p, q1, i)
            assert det == (q1[0]*lead if i == 2*n+1 else 0)

        factorial_part = 1
        power = prime
        while power <= n:
            factorial_part *= prime**(n//power)
            power *= prime
        for offset in (-3, 1, 2):
            t = 3**r
            z = Fraction(offset, t)
            scale = (t*r)**n * factorial_part
            pn, qn = scale*evaluate(p, z), scale*evaluate(q, z)
            assert pn.denominator == qn.denominator == 1
            assert qn > 0 and pn > 0
            # Compare after raising to r: no floating roots or logarithms.
            actual = qn**r * (1+z)**j
            m = min(t, t+offset)
            bound = scale * abs(z)**(2*n+1) * Fraction(t, m)**(n+1) / 4**n
            if z > 0:
                assert pn**r < actual <= (pn+bound)**r
            else:
                assert max(0, pn-bound)**r <= actual < pn**r


def check_constants():
    assert 2**5 >= 5**2 and (Fraction(6, 5))**2 < 2
    assert 2**11 >= Fraction(3, 2)*11**3 and Fraction(12, 11)**3 < 2
    assert Fraction(3, 2)**4 >= 5
    assert 4**12 > 1152*11**2 and 22**4 > 4608
    assert 12**2*2 > Fraction(33, 2)**2  # 17 + 12 sqrt(2) > 67/2.
    assert Fraction(13, 5)**11 < Fraction(67, 2)**3
    assert Fraction(26, 5)**7 < 64**3
    assert 244*Fraction(9, 2)/Fraction(13, 5) < 423
    assert 215**2 * 423**5 < 10**18
    assert 21*10**9*6**5 < 10**15 and 2*10**9*6**7 < 10**15
    for r, mu in [(3, Fraction(11, 4)), (4, Fraction(7, 2))]:
        assert Fraction(11, 12) - mu/r >= 0
        assert (r+1)*(Fraction(11, 12) - Fraction(2, r)) >= 1
        assert (2*r-1)*Fraction(11, 12) >= 4


if __name__ == "__main__":
    for r in (3, 4, 5, 7, 11, 13):
        for j in range(1, r):
            check_pade(r, j)
    check_constants()
    print("Exact Padé orders, adjacent determinants, integral scalings, "
          "signed remainders and cutoff inequalities passed.")
