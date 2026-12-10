"""Replay the signed square classes, descent bounds and bounded point check."""

from itertools import product
from math import gcd, isqrt

from cypari import pari


def check_square_classes():
    # u = alpha*m², v = beta*n²; v is odd and gcd(u,v) = 1.
    rows = {}
    for d in (2, 3, 6):
        kernel = (2*d)//gcd(2, d)**2
        rows[d] = {(kernel//beta, beta) for beta in (1, 3) if kernel % beta == 0}
    assert rows == {2: {(1, 1)}, 3: {(6, 1), (2, 3)}, 6: {(3, 1), (1, 3)}}

    squares = {i*i % 24 for i in range(24)}
    for pair in set.union(*rows.values()):
        alpha, beta = pair
        for m, n in product(range(24), range(1, 24, 2)):
            u, v = alpha*m*m, beta*n*n
            if (u % 3 == 0) == (v % 3 == 0):
                continue
            for eps, delta in ((1, 1), (1, -1), (-1, 1)):
                if (eps*v**3 + delta*2*u**3) % 24 not in squares:
                    continue
                if beta == 1:
                    assert eps == 1
                elif alpha == 2:
                    assert delta == 1
                else:
                    assert (eps, delta) == (1, -1) and m % 2 == 1
    assert {pow(i, 3, 9) for i in range(9)} == {0, 1, 8}
    assert {(27-2*m**6) % 9 for m in range(9) if m % 3} == {7}
    assert {(27+2*m**6) % 9 for m in range(9) if m % 3} == {2}
    assert all(x*x-y**4 == t**5 for x, y, t in ((122, 11, 3), (7, 3, -2)))
    assert 43**8+96222**3 == 30042907**2
    assert 96222 == 6*16037 and 126**2 < 16037 < 127**2
    print("Five square-class rows, signed residues mod 24, cube test mod 9 and Bruin's exceptions checked.")


def check_curves():
    for d, rank, torsion, point in (
        (4, 0, 3, (0, 2)), (16, 0, 3, (0, 4)),
        (108, 1, 1, (-2, 10)), (-2, 1, 1, (3, 5)),
    ):
        curve = pari.ellinit([0, 0, 0, 0, d])
        assert curve.ellisoncurve(point)
        descent = curve.ellrankinit()
        field, = descent[2]  # Actual cubic bnf used by PARI 2.15.4.
        assert pari.bnfcertify(field) == 1
        lower, upper, _, _ = descent.ellrank(0, [point] if rank else [])
        assert (int(lower), int(upper), int(curve.elltors()[0])) == (rank, rank, torsion)
        assert curve.ellorder(point) == (0 if rank else 3)
        print(f"y²=x³+({d}), certified 2-descent field, rank [{lower},{upper}], torsion order {torsion}.")

    # The last two are the two supplementary models in Bianchi–Padurariu's database.
    models = (
        ("27-2*x^6", 2**19*3**21),
        ("x^6+6*x^5+39*x^4+52*x^3+39*x^2+6*x+1", -2176782336),
        ("[x^6-3*x^5+x^4+2*x^3-3*x,x^2+x+1]", 28880000),
    )
    for model, expected in models:
        assert pari(f"hyperelldisc(hyperellminimalmodel({model}))") == expected
    print("Minimal discriminants of the residual curve and both supplementary models checked.")


def check_points(bound):
    found = []
    for m, n in product(range(1, bound+1), repeat=2):
        if gcd(m, n) != 1:
            continue
        value = 27*n**6-2*m**6
        if value < 0:
            continue
        z = isqrt(value)
        if z*z == value:
            found.append((m, n, z, 27*n**6+2*m**6))
    assert found == [(1, 1, 5, 29)] and pari.isprime(29)
    assert 5**4+6**3 == 29**2
    print(f"Positive coprime m,n ≤ {bound}: (m,n,z,c) = {found}; 29 is prime.")


if __name__ == "__main__":
    print("PARI", pari("version()"))
    check_square_classes()
    check_curves()
    check_points(200)
