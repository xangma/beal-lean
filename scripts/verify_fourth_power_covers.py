"""Verify the two cubic twists and the surviving fourth-power cover at n=588."""

from itertools import product
from math import gcd, isqrt

from cypari import pari
from sympy import Matrix, Poly, Rational, discriminant, expand, lambdify, rem, resultant, symbols

from fourth_power_covers import P, Q, conic_parametrization, covers, theta


def certify_field():
    pari("K=bnfinit(x^3-28,1); t=Mod(x,x^3-28); eps=(t^2-2*t-2)/6; d=8+t^2")
    assert pari("bnfcertify(K)") == 1
    assert pari("K.disc") == -588 and list(pari("K.cyc")) == [3]
    assert pari("K.tu[1]") == 2 and pari("abs(bnfisunit(K,eps)[1])") == 1
    assert pari("norm(eps)") == 1 and pari("d*eps == t^2+2*t-12") == 1
    assert pari("norm(d)") == 36**2
    for q, expected in [(2, [(3, 1, 4)]), (3, [(1, 1, 3), (2, 1, 1)]), (7, [(3, 1, 0)])]:
        values = pari(f"D=idealprimedec(K,{q});vector(#D,i,[D[i].e,D[i].f,idealval(K,d,D[i])])")
        assert sorted(tuple(map(int, row)) for row in values) == expected
    print(f"PARI {pari('version()')}: certified class group C3, fundamental unit and valuations at 2,3,7")


def binary_form(coefficients, x, y):
    degree = len(coefficients) - 1
    return sum(c * x**(degree-i) * y**i for i, c in enumerate(coefficients))


def congruent(f, g, modulus, variables):
    return all(c % modulus == 0 for c in Poly(f-g, *variables, domain="ZZ").coeffs())


def check_general_generator():
    field = pari.bnfinit(pari("x^3-784"), 1)
    root = pari("Mod(x,x^3-784)")
    variable = pari('varhigher("Y",x)')
    expected_classes = (8+root, root+2*root**2/28-12)
    matches = [0, 0]
    for delta, U, V, S, resultant_value in covers(4, 49):
        polynomial = Poly(delta, theta)
        element = sum(pari(str(polynomial.nth(i)))*root**i for i in range(3))
        for index, expected in enumerate(expected_classes):
            roots = field.nfroots(variable**2-expected/element)
            if not len(roots):
                continue
            matches[index] += 1
            if index == 0:
                # Invert the conic parametrization on the actual seed's square root.
                gamma = Matrix([Rational(str(roots[0].lift().polcoef(i))) for i in range(3)])
                r, t, v = conic_parametrization(784, delta).inv() * gamma
                assert t**2 == r*v
                slope = t/v if v else None
                pair = {P: slope.p, Q: slope.q} if slope is not None else {P: 1, Q: 0}
                u, v, s = (int(f.subs(pair)) for f in (U, V, S))
                d = isqrt(gcd(u, v))
                assert (u, v, abs(s)) == (2*d**2, d**2, 9*d**3)
                assert resultant_value % d**2 == 0
    assert matches == [1, 1]
    print("General generator recovers both classes over Q(cuberoot(784)) and the scaled seed")


def main():
    certify_field()
    check_general_generator()
    t, j, A, B = symbols("t j A B")
    matrices = [
        Matrix([[7, 0, 56], [-4, -14, 0], [0, -4, -14]]),
        Matrix([[-28, 0, 112], [-10, -36, 4], [-1, 0, 22]]) / 18,
    ]
    forms = []
    for delta, matrix, res in zip([8+t**2, t**2+2*t-12], matrices,
                                  [2**16*3**38*7**8, 2**16*3**6*7**8]):
        assert matrix.det() != 0
        coordinates = matrix * Matrix([P**2, P*Q, Q**2])
        gamma = sum(c*t**i for i, c in enumerate(coordinates))
        product_mod = Poly(rem(delta*gamma**2, t**3-28, t), t)
        assert product_mod.nth(1) == 0
        U = expand(product_mod.nth(0)/4)
        V = product_mod.nth(2)
        S = expand(9*resultant(t**3-28, gamma, t))
        assert all(Poly(f, P, Q, domain="ZZ").total_degree() == degree
                   for f, degree in zip((U, V, S), (4, 4, 6)))
        assert expand(4*U**3 + 49*V**3 - S**2) == 0
        assert abs(resultant(U.subs(Q, 1), V.subs(Q, 1), P)) == res
        assert discriminant(S.subs(Q, 1), P) != 0
        forms.append((U, V, S))
    print("Both rational conics, spherical identities, resultants and separable sextics verified")

    # Residues modulo 32 certify the dyadic statements for every primitive parameter pair.
    dyadic = [lambdify((P, Q), triple, modules="math") for triple in forms]
    for x, y in product(range(32), repeat=2):
        if not (x % 2 or y % 2):
            continue
        U0, V0, S0 = dyadic[0](x, y)
        U1, V1, _ = dyadic[1](x, y)
        if x % 2:
            assert (U0 % 4, V0 % 2, S0 % 8) == (2, 1, 7)
            assert (U1 % 2, V1 % 2) == (1, 0)
        else:
            assert U0 % 32 == 16 and V0 % 16 == 0
            assert U1 % 8 == 4 and V1 % 16 == 8

    U, V, S = forms[0]
    assert congruent(U, 3*(P-Q)**4, 9, (P, Q))
    assert congruent(V, -3*(P-Q)**4, 9, (P, Q))
    for f, x, scale, residue in [(U, 1+3*j, 3**5, j**4), (V, 1+3*j, 3**5, -j**4),
                                 (U, 1+9*j, 3**8, -1), (V, 1+9*j, 3**8, 1),
                                 (S, 1+9*j, 3**13, 1-j)]:
        assert congruent(f.subs({P: x, Q: 1}), scale*residue, 3*scale, (j,))
    assert congruent(U, 0, 7, (P, Q)) and congruent(V, 2*P**4, 7, (P, Q))
    for f, residue in [(U, 2), (V, 4-j)]:
        assert congruent(f.subs({P: 7*j, Q: 1}), 49*residue, 7**3, (j,))
    d = 3**4*7
    assert d == 567 and 7*pow(d**3, -1, 8) % 8 == 1
    print("All dyadic classes and the polynomial reductions at 3,7 give delta_0, d=567, positive sign")

    L = binary_form([1, 50, 276, 3182, 33427], A, B)
    M = binary_form([1, -4, -426, -6916, -8207], A, B)
    N = binary_form([1, 26, 935, 15420, 25615, -443510, -3797527], A, B)
    change = {P: 7*(B-A), Q: 2*A+25*B}
    assert expand(U.subs(change) - 2*d**2*L) == 0
    assert expand(V.subs(change) - d**2*M) == 0
    assert expand(S.subs(change) - 9*d**3*N) == 0
    assert abs(discriminant(N.subs(B, 1), A)) == 2**38*3**25*7**20
    assert [f.subs({A: 1, B: 0}) for f in (L, M, N)] == [1, 1, 1]
    assert 4*2**3 + 49 == 3**4 and pari.valuation(49, 7) == 2
    assert [int(f.subs({A: 1, B: -2})) % modulus
            for f, modulus in [(L, 7), (M, 49), (N, 7)]] == [4, 35, 1]
    print("One genus-two sextic, seed (2,1,3), forced label 5 and the separate 7-adic control verified")


if __name__ == "__main__":
    main()
