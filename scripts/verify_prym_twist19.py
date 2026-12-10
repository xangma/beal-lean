# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the pointed Prym twist and the three labelled bitangent tests at 23."""

import json
from itertools import product as cartesian_product
from math import isqrt, prod

from flint import fmpq, fmpq_poly, fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_mat, nmod_poly

from verify_bitangent19_field import slope_generator_change
from verify_canonical19 import HERE, check, verify_smooth
DATA = HERE.parent / "data"
from verify_connecting19 import ordinate
from verify_cover19 import product
from verify_prym19 import determinant, mons, quartic_count, smooth_mod, symmetric_matrix, verify_geometry
from verify_tritangent19 import SECOND_TRITANGENT, TRITANGENT, subtract


TWICE_D = (6651, 777)  # Coefficients of 2*(2937+777*phi) in (1,sqrt(5)).


def read(name):
    return json.loads((DATA / name).read_text())


def twist_discriminants(model, data):
    gram = symmetric_matrix(model["quadric"], 4)
    check(model["cusps"]["O"] == [[0, 0]] * 3 + [[1, 0]], "Cusp coordinates changed")
    matrix = symmetric_matrix(data["symmetroid"][3], 3)
    check(all(not any(pair) for pair in matrix[0]), "Wrong conic kernel above O")
    delta = subtract(product(matrix[1][2], matrix[1][2]), product(matrix[1][1], matrix[2][2]))
    disc = determinant(gram)
    check(any(delta) and any(disc), "Degenerate cusp conic or quadric")
    # Test 4*d*disc*delta = (a+b*sqrt(5))^2 by extracting 2a from its trace and norm.
    u, v = product(product((2, 0), TWICE_D), product(disc, delta))
    norm = u*u - 5*v*v
    check(norm > 0 and v != 0, "Unexpected twist norm or rational coefficient")
    n = isqrt(norm)
    check(n*n == norm, "Twist square norm failed")
    for trace in (2*(u+n), 2*(u-n)):
        if trace > 0:
            e = isqrt(trace)
            candidate = (e, 2*v // e)
            if product(candidate, candidate) == (4*u, 4*v):
                return disc, delta
    raise ArithmeticError("Twist square root failed")


def calibration(model, quartic, disc, delta, p, w, expected):
    """Count the pointed double cover independently using the tritangent ratio."""
    verify_smooth(model, p, w)
    smooth_mod(quartic, p, w)

    def red(pair):
        return (pair[0] + w*pair[1]) % p

    q, c, l1, l2 = [list(map(red, rows)) for rows in (model["quadric"], model["cubic"], TRITANGENT, SECOND_TRITANGENT)]
    qmons, cmons = mons(4, 2), mons(4, 3)

    def form(coeff, monomials, point):
        return sum(a * prod(point[i] for i in m) for a, m in zip(coeff, monomials, strict=True)) % p

    def chi(value):
        return {0: 0, 1: 1, p-1: -1}[pow(value % p, (p-1)//2, p)]

    check(q[-1] == c[-1] == 0 and l1[-1]*l2[-1] % p, "Invalid cusp for calibration")
    base, cover = 1, 2  # O and its two marked lifts
    for pivot in range(3):
        for tail in cartesian_product(range(p), repeat=2-pivot):
            t = (0,)*pivot + (1,) + tail
            linear = (q[3]*t[0] + q[6]*t[1] + q[8]*t[2]) % p
            constant = form(q, qmons, t + (0,))
            roots = [(-constant*pow(linear, -1, p)) % p] if linear else (range(p) if constant == 0 else ())
            for z in roots:
                point = t + (z,)
                if form(c, cmons, point):
                    continue
                a, b = [sum(v*x for v, x in zip(plane, point, strict=True)) for plane in (l1, l2)]
                symbol = chi(a*b*l1[-1]*l2[-1])
                check(symbol != 0, "A tritangent contact needs separate evaluation")
                base += 1
                cover += 1 + symbol
    coeff = {(m.count(0), m.count(1)): red(row) for m, row in zip(mons(3, 4), quartic, strict=True)}
    y_count = quartic_count(coeff, p, 1)
    sign = chi(red(TWICE_D)*pow(2, -1, p))
    check((base, cover, y_count, chi(red(disc)), chi(red(delta))) == expected, "Point-count calibration changed")
    check(base-cover == sign*(p+1-y_count) != 0, "Wrong sign on Frobenius trace")


def smooth23(quartic, k):
    # The partials times quartic monomials span the degree-seven piece over F_529.
    columns = {m: i for i, m in enumerate(mons(3, 7))}
    rows = []
    for i in range(3):
        for mult in mons(3, 4):
            row = [k.zero()] * len(columns)
            for m, value in zip(mons(3, 4), quartic, strict=True):
                if i in m:
                    rem = list(m)
                    rem.remove(i)
                    j = columns[tuple(sorted(mult + tuple(rem)))]
                    row[j] += m.count(i) * k(value)
            for scalar in (k.one(), k.gen()):
                rows.append([int(a) for z in row for a in (scalar*z).to_list()])
    check(nmod_mat(rows, 23).rank() == 2*len(columns), "Singular reduction at 23")


def labelled_lines(quartic, ring, w):
    """Follow compact xi -> (phi,theta) -> slope -> ordinate for each marked prime."""
    k = ring.base_field()
    compact, tower = read("CompactBitangent19.json"), read("CubicTower19.json")
    field = tuple(fmpq_poly(list(r)) for r in zip(*read("Bitangents19.json"), strict=True))
    numerator, denominator = ordinate(quartic, field)
    scale, _, mu, center = slope_generator_change()
    phi = (1+w)/2

    def rat(a):
        value = fmpq(a)
        return k(int(value.p)) / k(int(value.q))

    def at_phi(pair):
        return rat(pair[0]) + phi*rat(pair[1])

    def at_s(pair, s):
        a, b = [ring([rat(v) for v in poly.coeffs()])(s) for poly in pair]
        return a + w*b

    result = []
    f = ring(compact["polynomial"])
    for h, xi in [([11, 6, 1], 20+8*w), ([17, 8, 1], 19+20*w), ([19, 8, 1], 19+21*w)]:
        check(ring(h)(xi).is_zero() and f(xi).is_zero() and not f.derivative()(xi).is_zero(), "Wrong compact prime")
        y, theta = [ring(row["numerator"])(xi)/k(row["denominator"]) for row in (compact["y"], compact["theta"])]
        sub = tower["reduced_F"]
        z = ring(sub["z_numerator"])(y)/k(sub["z_denominator"])
        a, b = [ring(list(row))(z) for row in zip(*tower["f"], strict=True)]
        check(-a/b == phi, "Wrong embedding of sqrt(5)")
        slope = at_phi(scale)*(theta + at_phi(center))/at_phi(mu)
        result.append((slope, at_s(numerator, slope)/at_s(denominator, slope)))
    check(result == [(6+w, 17+5*w), (12+8*w, 15+18*w), (8+18*w, 16+11*w)], "The labelled bitangents changed")
    return result


def quadratic_norm(value, h):
    """Norm of a polynomial in k[t]/h for h monic quadratic."""
    r = value % h
    return r[0]**2 - h[1]*r[0]*r[1] + h[0]*r[1]**2


def secant_coordinate(h, numerator, denominator, theta_constant):
    """Evaluate on a quadratic divisor cut out by the binary form h=[C,B,A]."""
    def resultant(linear):
        s, t = -linear[1], linear[0]
        return h[2]*s*s + h[1]*s*t + h[0]*t*t

    a, b = resultant(numerator), resultant(denominator)
    check(not a.is_zero() and not b.is_zero(), "Shared bitangent support needs a tame value")
    return a/(b*theta_constant)


def marked23(quartic):
    k = fq_default_ctx(modulus=fmpz_mod_poly_ctx(23)([-5, 0, 1]), var="w")
    w = k.gen()
    ring = fq_default_poly_ctx(k)
    t = ring.gen()
    check(k(list(TWICE_D))/2 == (2+8*w)**2 != 0, "The pointed twist must split at 23")
    smooth23(quartic, k)
    coeff = {(m.count(0), m.count(1)): k(v) for m, v in zip(mons(3, 4), quartic, strict=True)}
    rows = [ring([coeff[i, j] for j in range(5-i)]) for i in range(5)]

    def section(u):
        return sum((row*u**i for i, row in enumerate(rows)), ring.zero())

    a = rows[0].leading_coefficient()
    h0 = t*t + (11+16*w)*t + 22*w
    check(rows[0] == a*h0**2 and h0.is_irreducible() and a == 14+19*w, "Reference contact divisor changed")
    m, n = k(-2), k(-4)
    factors = [t*t + (1+6*w)*t + 20+9*w, t*t + (12+8*w)*t + 13+20*w]
    check(section(m*t+n) == (7+11*w)*factors[0]*factors[1] and factors[0] != factors[1]
          and all(h.is_irreducible() for h in factors), "Local secant must cut out two disjoint quadratic orbits")
    symbols = []
    for i, (b, c) in enumerate(labelled_lines(quartic, ring, w)):
        u = b*t+c
        marked = section(u)
        am = marked.leading_coefficient()
        hm = (marked/am).sqrt().monic()
        check(hm.degree() == 2 and hm.gcd(hm.derivative()).is_one(), "Marked line is not an ordinary bitangent")
        leading = (u*rows[1]/a) % h0
        c0 = quadratic_norm(leading, h0)
        check(c0 == (5+13*w, 11+3*w, 11+17*w)[i], "Incorrect tame reference constant")
        if i == 0:
            derivative = sum((j*rows[j]*u**(j-1) for j in range(1, 5)), ring.zero())
            cm = am**2 / quadratic_norm(u*derivative, hm)
            check(hm.is_irreducible() and hm == t*t+(9+6*w)*t+11+18*w and am == 13+6*w, "Wrong marked contact pair")
            check(leading == (9+15*w)*t+12+11*w and c0 == 5+13*w == (3+6*w)**2, "Wrong tame pole value")
            check(cm == 15+18*w and cm/c0 == 4+7*w and (cm/c0).is_square(), "Wrong tame zero value")
        values = [secant_coordinate(h, (m-b, n-c), (m, n), c0) for h in factors]
        symbols.append(tuple(int(v.norm()) for v in values))
        check(all(v.is_square() == (i == 1) for v in values), "Wrong quadratic characters")
    check(symbols == [(14, 19), (9, 3), (20, 5)], "Unexpected three-prime profile")

    # The same rational line fails at a split place of K(sqrt(d)).
    p, wp = 29, 11
    x = nmod_poly([0, 1], p)
    f = sum(((a+b*wp)*(-2*x-4)**z.count(0)*x**z.count(1)
             for z, (a, b) in zip(mons(3, 4), quartic, strict=True)), nmod_poly([], p))
    expected = nmod_poly([6, 24, 5, 27, 1], p)
    check(wp*wp % p == 5 and (TWICE_D[0]+TWICE_D[1]*wp)*pow(2, -1, p) % p == 1 and f == 8*expected
          and expected.factor()[1] == [(expected, 1)], "The obstruction at 29 failed")


if __name__ == "__main__":
    model, data = read("Canonical19.json"), read("Prym19.json")
    quartic = verify_geometry(model, data)
    disc, delta = twist_discriminants(model, data)
    calibration(model, quartic, disc, delta, 199, 123, (207, 210, 197, -1, 1))
    calibration(model, quartic, disc, delta, 149, 81, (168, 170, 148, 1, -1))
    marked23(quartic)
    print("Pointed Prym twist d=2937+777*phi. The traces at 199 and 149 check both signs.")
    print("Both local quadratic divisors give 101 at 23. The same line is excluded at 29.")
