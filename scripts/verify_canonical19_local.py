# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Construct smooth canonical equations at both places above 11 and compute the cusp tangent."""

import json
from itertools import product as cartesian_product

from flint import fmpz_mpoly_ctx

from verify_canonical19 import HERE, check, exponent, forms_at, indices, jacobian_ideal, verify_smooth
DATA = HERE.parent / "data"
from verify_cover19 import product


def root_at_11(residue, precision):
    check(residue in (4, 7) and precision > 0, "Invalid place or precision")
    w, modulus = residue, 11
    for _ in range(1, precision):
        correction = -((w * w - 5) // modulus) * pow(2 * w, -1, 11) % 11
        w += modulus * correction
        modulus *= 11
    check((w * w - 5) % modulus == 0, "Square-root lift failed")
    return w


def local_forms(model, residue):
    """Return exact pairs of coefficient numerators and the local denominators."""
    check(residue in (4, 7), "Unknown place")
    ring = fmpz_mpoly_ctx.get(("z0", "z1", "z2", "z3"), "lex")
    a, b, c, d = ring.gens()
    old = (a, b, c, d) if residue == 4 else (a, -5 * a + 11 * b, a + 11 * c, a + 11 * d)
    evaluate = forms_at([(z, 0) for z in old])
    q = evaluate(model["quadric"], indices(2))
    cubic = evaluate(model["cubic"], indices(3))
    if residue == 4:
        linear = -57 * a - 2 * b + 44 * c - 33 * d
        cubic = tuple(v - linear * u for u, v in zip(q, cubic))
        divisors = (1, 121)
    else:
        divisors = (1331, 1331)
    forms = {}
    for name, d, f, div in zip(("quadric", "cubic"), (2, 3), (q, cubic), divisors):
        forms[name] = ([(int(f[0][exponent(t)]), int(f[1][exponent(t)])) for t in indices(d)], div)
    return forms


def local_equations(forms, residue, precision=1):
    """Reduce the exact forms at the selected place to arbitrary 11-adic precision."""
    w = root_at_11(residue, precision + 3)
    rows = {}
    for name, (numerators, denominator) in forms.items():
        values = [a + w * b for a, b in numerators]
        check(all(v % denominator == 0 for v in values), "A local equation is nonintegral")
        rows[name] = [v // denominator % 11**precision for v in values]
    return rows


def reduce_cusp(point, residue):
    w = root_at_11(residue, 8)
    a, b, c, d = [u + w * v for u, v in point]
    coords = [a, b, c, d] if residue == 4 else [11 * a, b + 5 * a, c - a, d - a]
    check(any(x % 11**8 for x in coords), "Insufficient precision for the projective cusp")
    while all(x % 11 == 0 for x in coords):
        coords = [x // 11 for x in coords]
    first = next(x for x in coords if x % 11)
    return tuple(x * pow(first, -1, 11) % 11 for x in coords)


def tangent_minor(forms):
    # At O in z3=1, only the linear terms contribute to d(Q,C)/d(z0,z1).
    entries = []
    denominator = 1
    for name, d in (("quadric", 2), ("cubic", 3)):
        numerators, div = forms[name]
        coefficients = dict(zip(indices(d), numerators, strict=True))
        entries.append([coefficients[(i,) + (3,) * (d - 1)] for i in (0, 1)])
        denominator *= div
    (a, b), (c, d) = entries
    left, right = product(a, d), product(b, c)
    check(left[1] == right[1] and (left[0] - right[0]) % denominator == 0, "Cusp minor is not an integer")
    return (left[0] - right[0]) // denominator


def check_cusp_parameter(adjoint):
    mons = [tuple(v) for v in adjoint["monomials"]]
    denominator = adjoint["denom"]
    check(denominator % 11 == 0 and denominator % 121 != 0, "Unexpected coordinate denominator")
    # In these projective frames division by the common denominator is integral.
    # After multiplication by tau^174 the fourth coordinate has a unit constant term.
    for w in (4, 7):
        for column in zip(*adjoint["coefficients"], strict=True):
            a, b, c, d = [(r + w * q) % 11 for r, q in column]
            local = (a, b, c, d) if w == 4 else (11 * a, b + 5 * a, c - a, d - a)
            check(all(n % 11 == 0 for n in local), "Nonintegral coefficient in the local cusp frame")
    # The top two weights at O each give one monomial, with the same X power.
    for weight, index, s_exp in [(174, 3, 30), (173, 2, 29)]:
        positions = [j for j, (i, k) in enumerate(mons) if i + 8 * k == weight]
        check(len(positions) == 1 and mons[positions[0]] == (s_exp, 18), "Bad leading monomial")
        for i, row in enumerate(adjoint["coefficients"]):
            check(tuple(row[positions[0]]) == (adjoint["denom"] if i == index else 0, 0), "Bad pivot")
    check(max(i + 8 * j for i, j in mons) == 174, "Unexpected larger cusp weight")


def main():
    model = json.loads((DATA / "Canonical19.json").read_text())
    adjoint = json.loads((DATA / "Canonical19Map.json").read_text())
    check_cusp_parameter(adjoint)
    O = (0, 0, 0, 1)
    for residue, expected_R, expected_count in [(4, (1, 3, 4, 4), 17), (7, (1, 1, 7, 5), 11)]:
        forms = local_forms(model, residue)
        integral = local_equations(forms, residue)
        mod = {key: [[v % 11, 0] for v in values] for key, values in integral.items()}
        verify_smooth(mod, 11, residue)
        check(reduce_cusp(model["cusps"]["O"], residue) == O, "Wrong width-one cusp")
        check(reduce_cusp(model["cusps"]["R"], residue) == expected_R, "Wrong width-19 cusp")
        # Distinct projective representatives have first nonzero entry 1.
        q, c = [f for f, _ in jacobian_ideal(mod, 11, residue)[:2]]

        def on_curve(point):
            return not q(*point) and not c(*point)

        points = [
            (0,) * i + (1,) + tail
            for i in range(4)
            for tail in cartesian_product(range(11), repeat=3 - i)
            if on_curve((0,) * i + (1,) + tail)
        ]
        check(len(points) == expected_count and O in points and expected_R in points, "Local fibre changed")
        minor = tangent_minor(forms)
        check(
            minor == -513780914524428054157184079549660527549593448638916015625000,
            "The two canonical frames must give the same exact cusp minor",
        )
        slope = pow(minor, -1, 11**19)
        check(slope % 11 == 2, "Wrong residue tangent")
        print(
            f"sqrt(5)={residue} mod 11: smooth, {len(points)} points, R={expected_R}, "
            f"eta_3/dtau={slope} mod 11^19"
        )


if __name__ == "__main__":
    main()
