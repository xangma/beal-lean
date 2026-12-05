"""Replay the map identities, rational torsion fibers and exact point orders.

uv run --python 3.13 --with sympy==1.14.0 --with cypari==2.5.7 python -B verify_sextic_projections.py
"""

from itertools import product

from cypari import pari
from sympy import Integer, Poly, Rational, cancel, symbols


WEIGHTS = [w for w in product(range(1, 5), repeat=3) if sum(w) == 6]
TORSION_ORDERS = {-1: 2, 0: 3, -4: 3, 8: 6}


def indices(w):
    if 3 in w:
        return tuple(w.index(t) for t in (3, 2, 1))
    i = w.index(4) if 4 in w else 2
    j, k = (t for t in range(3) if t != i)
    return i, j, k


def elliptic_point(w, coeffs, coords):
    i, j, k = indices(w)
    if 3 in w:
        a, b = coeffs[j] / coeffs[k], -coeffs[i] / coeffs[k]
        r, s = coords[j] / coords[k], coords[i] / coords[k]
        return a*b*r**2, a*b**2*s**3, a**2*b**3
    a, b = -coeffs[j] / coeffs[i], -coeffs[k] / coeffs[i]
    r, s = coords[j] / coords[i], coords[k] / coords[i]
    u, v, z, d = a*r**6, b*s**6, r*s, -4*a*b
    if 4 in w:
        return z**-2, (u-v)*z**-3, d
    return d*z**2, d*(u-v), d**2


def ratio(w, terms):
    i, j, k = indices(w)
    if 3 in w:
        return terms[j] / terms[k]
    if 4 in w:
        return -(terms[i]**2) / (4*terms[j]*terms[k])
    return -4*terms[j]*terms[k] / terms[i]**2


def monomials(f, coords):
    num, den = cancel(f).as_numer_denom()
    (pole,) = Poly(den, *coords).monoms()
    return [tuple(a-b for a, b in zip(power, pole)) for power in Poly(num, *coords).monoms()]


def check_maps():
    coords = symbols("x1:4")
    coeffs = symbols("c1:4")
    terms = tuple(c*x**6 for c, x in zip(coeffs, coords))
    for w in WEIGHTS:
        x, y, d = elliptic_point(w, coeffs, coords)
        # Eliminate one coefficient by the defining equation. It occurs linearly.
        on_curve = {coeffs[2]: -(terms[0]+terms[1])/coords[2]**6}
        assert cancel((y**2-x**3-d).subs(on_curve)) == 0
        assert cancel(x**3/d-ratio(w, terms)) == 0

        (x_power,) = monomials(x, coords)
        for y_power in monomials(y, coords):
            assert all(3*t % 6 == 0 for t in x_power)
            assert all(2*t % 6 == 0 for t in y_power)
            assert tuple((a-b) % 6 for a, b in zip(x_power, y_power)) == w
        pole_orders = sorted(-t for t in x_power if t < 0)
        expected = [2] if 3 in w else [2, 2] if 4 in w else [4]
        assert pole_orders == expected and 36 % (3*sum(pole_orders)) == 0
    print("10 symbolic map identities, signed ratios, differential characters and pole divisors")


def check_fibers():
    r = symbols("r")
    exceptions = {}
    for w in WEIGHTS:
        h = cancel(ratio(w, (r, Integer(1), -r-1)))
        for value in TORSION_ORDERS:
            num, den = cancel(h-value).as_numer_denom()
            for root in Poly(num, r, domain="QQ").ground_roots():
                if root > 0 and den.subs(r, root) != 0:
                    assert h.subs(r, root) == value
                    pair = int(root.p), int(root.q)
                    exceptions.setdefault(pair, {})[w] = TORSION_ORDERS[value]
    assert exceptions == {
        (1, 1): {(1, 1, 4): 2, (2, 2, 2): 2},
        (1, 3): {(1, 3, 2): 3}, (3, 1): {(3, 1, 2): 3},
        (1, 8): {(1, 2, 3): 6}, (8, 1): {(2, 1, 3): 6},
    }
    terms = {t for m, n in exceptions for t in (m, n, m+n)}
    powers = {(t, b, e) for t in terms for b in range(2, t+1)
              for e in range(3, t.bit_length()) if t == b**e}
    assert powers == {(8, 2, 3)}
    print("40 complete rational fibers: five ordered exceptional sums; only 8 = 2^3 is a nonunit power of exponent >= 3")
    return exceptions


def check_point_orders(exceptions):
    controls = [((m, n, -m-n), (1, 1, 1)) for m, n in exceptions]
    controls += [((2, 3, -5), (1, 1, 1)),
                 ((2*378569, 13**5, -5**5), (2, 1, 5))]
    for coeffs, coords in controls:
        coeffs, coords = tuple(map(Integer, coeffs)), tuple(map(Integer, coords))
        terms = tuple(c*t**6 for c, t in zip(coeffs, coords))
        assert sum(terms) == 0
        for w in WEIGHTS:
            x, y, d = elliptic_point(w, coeffs, coords)
            assert y**2 == x**3+d and x**3/d == ratio(w, terms)
            curve = pari.ellinit([0, 0, 0, 0, pari(str(d))])
            order = pari.ellorder(curve, [pari(str(x)), pari(str(y))])
            assert order == exceptions.get(terms[:2], {}).get(w, 0)
        if terms[:2] == (2, 3):
            assert ratio((2, 2, 2), terms) == Rational(-24, 25)
    print(f"PARI exact orders on {len(controls)*len(WEIGHTS)} rational points, including 2+3=5 and the nonunit-coordinate seed")


if __name__ == "__main__":
    assert len(WEIGHTS) == 10
    check_maps()
    check_point_orders(check_fibers())
