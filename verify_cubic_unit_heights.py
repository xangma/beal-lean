"""Verify the conjugate quotient and nonzero unit in 3^4 - 7^2 = 2^5."""

from math import gcd

from sympy import Poly, rem, resultant, symbols


def main():
    t, zeta, ratio = symbols("t zeta R")
    cubic = t**3 - 21
    alpha = 9 - t**2
    unit = 4*t**2 + 6*t - 47
    gamma = (t**2 + 3*t + 8) / 2
    target = 2**5
    norm_alpha = 3**2 * target
    assert 3**4 - 7**2 == target and gcd(3, 7) == 1
    assert resultant(cubic, alpha, t) == norm_alpha
    assert resultant(cubic, unit, t) == resultant(cubic, gamma, t) == 1
    assert rem(alpha**3 - norm_alpha*unit**2*gamma**5, cubic, t) == 0

    # t = 16 mod 25 gives a degree-one place. A fifth-power unit has
    # fourth power 1 mod 25 there.
    assert pow(16, 3, 25) == 21
    eta_mod = pow(9-16**2, 3, 25) * pow(norm_alpha, -1, 25) % 25
    assert pow(eta_mod, 4, 25) == 6

    # (ax/(theta*y))^3 = 81/(-49), and its value before cubing is
    # zeta*(1-zeta*R)/(R-1). Eliminate zeta from the cleared equation.
    equation = 81*(ratio-1)**3 + 49*(1-zeta*ratio)**3
    minimal = Poly(resultant(zeta**2+zeta+1, equation, zeta), ratio)
    assert minimal.degree() == 6 and minimal.is_irreducible
    assert minimal.content() == 1 and minimal.LC() == target**2
    assert minimal.gcd(Poly(ratio**6-1, ratio)).degree() == 0
    print("Primitive conjugate polynomial:", minimal.as_expr())
    print("Degree 6, leading coefficient 1024, norm-one unit class nonzero modulo 5.")


if __name__ == "__main__":
    main()
