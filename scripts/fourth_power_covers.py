"""Print the finite families W² = ±d S(P,Q), d² | R, for a u³ + b v³ = w⁴."""

import argparse
from itertools import product
from math import gcd, lcm

from cypari import pari
from sympy import Matrix, Poly, Rational, expand, rem, resultant, sqrt, symbols


P, Q, theta = symbols("P Q theta")


def square_classes(a, b):
    """Represent all allowed classes in the cubic étale algebra."""
    if (a, b) == (1, 1):
        for rational, constant, linear in [(1, 1, 0), (1, -1, 0), (3, 1, -1), (3, -1, 1)]:
            yield constant + linear*theta + Rational(rational-constant-linear, 3)*(theta**2+theta+1)
        return

    D = a*a*b
    field = pari.bnfinit(pari("x")**3-D, 1)
    if field.bnfcertify() != 1:
        raise ArithmeticError("Class and unit certification failed")
    unit = pari("b -> b.fu")(field)[0]
    if unit.norm() < 0:
        unit = -unit
    invariants = list(map(int, field.bnf_get_cyc()))
    generators = field.bnf_get_gen()
    parity_ideals = [field.idealhnf(1)]
    if D % 9 in (1, 8):
        above_three = field.idealprimedec(3)
        assert sorted((int(pr[2]), int(pr[3])) for pr in above_three) == [(1, 1), (2, 1)]
        parity_ideals.append(field.idealmul(*above_three))
    for J in parity_ideals:
        coordinates = field.bnfisprincipal(J, 0)
        halves = [[i for i in range(m) if (2*i + int(c)) % m == 0]
                  for m, c in zip(invariants, coordinates)]
        for exponents in product(*halves):
            ideal = J
            for prime_ideal, i in zip(generators, exponents):
                ideal = field.idealmul(ideal, field.idealpow(prime_ideal, 2*i))
            principal_class, generator = field.bnfisprincipal(ideal, 3)
            assert not any(principal_class)
            g = field.nfbasistoalg(generator)
            if g.norm() < 0:
                g = -g
            for alpha in (g, g*unit):
                assert sqrt(Rational(str(alpha.norm()))).is_Rational
                yield sum(Rational(str(alpha.lift().polcoef(i)))*theta**i for i in range(3))


def conic_parametrization(D, delta):
    f = theta**3-D
    entries = [Poly(rem(delta*theta**i, f, theta), theta).nth(2) for i in range(5)]
    scale = lcm(*(int(c.q) for c in entries))
    matrix = pari.matrix(3, 3, [int(scale*entries[i+j]) for i in range(3) for j in range(3)])
    point = matrix.qfsolve()
    if point.type() == "t_INT":
        return None
    param = matrix.qfparam(point, 1)
    return Matrix(3, 3, lambda i, j: Rational(str(param[int(i), int(j)])))


def spherical_forms(a, b, delta, matrix):
    """Return quartics U,V and sextic S in the rational scale specified by matrix."""
    f = theta**3-a*a*b
    coefficients = matrix * Matrix([P**2, P*Q, Q**2])
    gamma = sum(c*theta**i for i, c in enumerate(coefficients))
    alpha = Poly(rem(delta*gamma**2, f, theta), theta)
    assert alpha.nth(2) == 0
    norm_root = sqrt(resultant(f, delta, theta))
    assert norm_root.is_Rational
    return expand(alpha.nth(0)/a), alpha.nth(1), expand(norm_root*resultant(f, gamma, theta)/a)


def integral_forms(raw):
    denominators = [int(c.q) for f in raw for c in Poly(f, P, Q, domain="QQ").coeffs()]
    scale = lcm(*denominators)
    forms = [Poly(f*scale**k, P, Q, domain="ZZ") for f, k in zip(raw, (2, 2, 3))]
    common = gcd(int(forms[0].content()), int(forms[1].content()))
    primes, powers = pari.factorint(common)
    sextic_content = int(forms[2].content())
    divisor = 1
    for prime, power in zip(primes, powers):
        exponent = min(int(power)//2, int(pari.valuation(sextic_content, prime))//3)
        divisor *= int(prime)**exponent
    return tuple(f.exquo_ground(divisor**k).as_expr() for f, k in zip(forms, (2, 2, 3)))


def homogeneous_resultant(U, V):
    """Keep all five coefficients of each quartic, including a possible leading zero."""
    rows = []
    for f in (U, V):
        form = Poly(f, P, Q)
        coefficients = [form.nth(4-i, i) for i in range(5)]
        for shift in range(4):
            rows.append([0]*shift + coefficients + [0]*(3-shift))
    return abs(int(Matrix(rows).det()))


def covers(a, b):
    pari("default(factor_proven,1)")
    if min(a, b) < 1 or gcd(a, b) != 1:
        raise ValueError("Coefficients must be coprime positive integers")
    for value in (a, b):
        if any(e >= 3 for e in pari.factorint(value)[1]):
            raise ValueError("Both coefficients must be cube-free")
    for delta in square_classes(a, b):
        matrix = conic_parametrization(a*a*b, delta)
        if matrix is None:
            continue
        U, V, S = integral_forms(spherical_forms(a, b, delta, matrix))
        R = homogeneous_resultant(U, V)
        assert R and expand(a*U**3 + b*V**3 - S**2) == 0
        yield delta, U, V, S, R


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("a", type=int)
    parser.add_argument("b", type=int)
    args = parser.parse_args()
    for delta, U, V, S, R in covers(args.a, args.b):
        print(f"delta = {delta}\nU = {U}\nV = {V}\nS = {S}\n"
              f"Use W² = ±d S for all positive d with d² dividing {R}.\n")
