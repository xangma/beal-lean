# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the plane model over Q(sqrt(5)). Uses python-flint 0.8.0."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import argparse
import json
import hashlib
import tarfile
from functools import reduce
from fractions import Fraction
from math import comb, gcd, isqrt, lcm
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_mod_poly_ctx, fmpz_poly, fq_default_ctx, nmod_mpoly_ctx, nmod_poly
from isogeny_cover import specialize_expression
from verify_signature3511 import FiniteField, companion_curve_counts, generic_polynomials

ARCHIVE_SHA256 = "bbcba635c579bc2af0de8044b3a24223003597938df3dedd0f27b1b2a82eb6ff"


def primitive_norm(path, coordinates=None, *, level=19):
    hashes = {19: ARCHIVE_SHA256, 31: "9ab4431cdd87fef07ba6dfc40990f7e3722b133b3e0504813f5b2f82899b5e1c"}
    if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[level]:
        raise ValueError(f"The published level-{level} archive hash differs")
    degree = 2 * (level + 1)
    directory = f"PolQ5Gundlach-{level}"
    prefix = f"{directory}/NumPhi/numphi"
    coefficients = {}
    denominator = None
    with tarfile.open(path, "r|gz") as archive:
        for member in archive:
            if member.name == f"{directory}/DenQ5Gund{level}":
                denominator = specialize_expression(archive.extractfile(member).read(), coordinates)
            elif member.isfile() and member.name.startswith(prefix):
                index = int(member.name[len(prefix) :]) - 1
                coefficients[index] = specialize_expression(archive.extractfile(member).read(), coordinates)
    if set(coefficients) != set(range(degree)) or denominator is None:
        raise ValueError("Incomplete coefficient archive")
    rows = [coefficients[i] for i in range(degree)]
    rows[-1] *= denominator**2
    rows.append(denominator**4)
    content = reduce(fmpq_poly.gcd, rows)
    primitive = [row // content for row in rows]
    common_den = lcm(*(int(row.denom()) for row in primitive))
    integral = [(row * common_den).numer() for row in primitive]
    common_num = reduce(gcd, (int(row.content()) for row in integral))
    if integral[-1].leading_coefficient() < 0:
        common_num = -common_num
    primitive = [row // common_num for row in integral]
    assert all(fmpq_poly(primitive[j]) * rows[-1] == fmpq_poly(primitive[-1]) * rows[j] for j in range(degree + 1))
    return primitive


def product(x, y):
    a, b = x
    c, d = y
    return a * c + 5 * b * d, a * d + b * c


def power(poly, n):
    res = fmpq_poly([1]), fmpq_poly()
    for _ in range(n):
        res = product(res, poly)
    return res


def normalise(poly):
    a, b = poly
    n = max(a.degree(), b.degree())
    u, v = a[n], b[n]
    norm = u * u - 5 * v * v
    return (a * u - 5 * b * v) / norm, (b * u - a * v) / norm


def exact_root(poly, e):
    poly = normalise(poly)
    size = poly[0].degree()
    assert size % e == 0
    d = size // e
    h = fmpq_poly([0] * d + [1]), fmpq_poly()
    for k in range(1, d + 1):
        a, b = power(h, e)
        h[0][d - k] = (poly[0][size - k] - a[size - k]) / e
        h[1][d - k] = (poly[1][size - k] - b[size - k]) / e
    assert power(h, e) == poly
    # Irreducibility of the rational norm implies irreducibility over K.
    shift = (fmpq_poly(), fmpq_poly())
    variable = (fmpq_poly([0, 1]), fmpq_poly([1]))
    for i in reversed(range(d + 1)):
        a, b = product(shift, variable)
        shift = (a + h[0][i], b + h[1][i])
    norm = shift[0] ** 2 - 5 * shift[1] ** 2
    assert [(p.degree(), n) for p, n in norm.factor()[1]] == [(2 * d, 1)]
    return h


def square_in_Q(value):
    f = Fraction(str(value))
    return f >= 0 and all(isqrt(x) ** 2 == x for x in (f.numerator, f.denominator))


def square_in_K(value):
    a, b = map(fmpq, value)
    if not b:
        return square_in_Q(a) or square_in_Q(a / 5)
    norm = a * a - 5 * b * b
    if not square_in_Q(norm):
        return False
    root = fmpq(isqrt(int(norm.p)), isqrt(int(norm.q)))
    return any(square_in_Q((a + s) / 2) for s in (root, -root))


def quadratic_value(real, irrational, root):
    """Evaluate real(Y) + sqrt(5)*irrational(Y) at a point of Q(sqrt(5))."""
    value = (fmpq(0), fmpq(0))
    for i in reversed(range(max(real.degree(), irrational.degree()) + 1)):
        a, b = product(value, root)
        value = a + real[i], b + irrational[i]
    return value


def quadratic_roots(real, irrational):
    norm = real**2 - 5*irrational**2 if irrational else real
    for factor, _ in norm.factor()[1]:
        if factor.degree() == 1:
            candidates = [(-factor[0]/factor[1], fmpq(0))]
        elif factor.degree() == 2:
            disc = (factor[1]**2 - 4*factor[0]*factor[2])/5
            if not square_in_Q(disc):
                continue
            a, b = -factor[1]/(2*factor[2]), disc.sqrt()/(2*factor[2])
            candidates = [(a, b), (a, -b)]
        else:
            continue
        for root in candidates:
            if quadratic_value(real, irrational, root) == (0, 0):
                yield root


def fixed_branches(rows, at):
    """Count K-rational branches above an ordinary, finite, pole-free parameter."""
    offset = fmpq_poly([at, 1])
    initial = [(fmpq_poly(f)(offset), fmpq_poly()) for f in rows]
    if not initial[-1][0][0]:
        raise ValueError("The modular coordinate has a pole at this parameter")
    pending = [initial]
    found = 0
    while pending:
        expansion = pending.pop()
        real, irrational = (fmpq_poly([f[column][0] for f in expansion]) for column in (0, 1))
        for root in quadratic_roots(real, irrational):
            if quadratic_value(real.derivative(), irrational.derivative(), root) != (0, 0):
                found += 1
                continue
            # Y = root + zY' separates colliding unramified sheets by Taylor coefficients.
            powers = [(fmpq(1), fmpq(0))]
            for _ in range(1, len(expansion)):
                powers.append(product(powers[-1], root))
            shifted = []
            for k in range(len(expansion)):
                a, b = fmpq_poly(), fmpq_poly()
                for j in range(k, len(expansion)):
                    x, y = product(expansion[j], powers[j-k])
                    a += comb(j, k)*x
                    b += comb(j, k)*y
                shifted.append((a.left_shift(k), b.left_shift(k)))
            order = min(i for pair in shifted for f in pair for i, c in enumerate(f) if c)
            pending.append([(a.right_shift(order), b.right_shift(order)) for a, b in shifted])
    return found


def companion_archive_rows(archive):
    s = fmpq_poly([0, 1])
    rows = primitive_norm(archive, {"x": 1800000*s*(s-1), "y": -fmpq(4000, 3)*s})
    poles = [-fmpq(f[0])/f[1] for f, _ in rows[-1].factor()[1] if f.degree() == 1]
    assert all(pole == 0 for pole in poles)
    sample = fmpq_poly([fmpq_poly(row)(fmpq(1, 2)) for row in rows])
    assert sample.degree() == 40 and sample.gcd(sample.derivative()).degree() == 0
    return rows


def check_common_fibre(plus, minus, t):
    if t >= 0:
        raise ValueError("The primitive positive-base parameter must be negative")
    s = t/(t-1)
    # Two rational jets, two genuinely quadratic jets, and a collision over Q(sqrt(2)).
    z = fmpq_poly([0, 1])
    for d, count in [(1, 2), (5, 2), (2, 0)]:
        assert fixed_branches([-d*z**2, fmpq_poly(), fmpq_poly([1])], 0) == count
    # The four branches ±sqrt(5) z ± z² separate only at the second Taylor coefficient.
    two_jets = [(5*z**2-z**4)**2, 0, -10*z**2-2*z**4, 0, 1]
    assert fixed_branches(two_jets, 0) == 4
    for label, norm in [("plus", plus), ("minus", minus)]:
        count = fixed_branches(norm, s)
        print(f"{label} at t={t}: {count} K-rational projective sheets across both primes over 19")


def reduction(poly, q, w):
    def reduce(c):
        return int(c.p) * pow(int(c.q), -1, q) % q

    a, b = poly
    return nmod_poly(
        [(reduce(a[i]) + w * reduce(b[i])) % q for i in range(max(a.degree(), b.degree()) + 1)], q
    )


def branch_fibres(rows):
    def coefficients(at, order):
        entries = [
            [
                sum(c * comb(i, order) * at ** (i - order) for i, c in enumerate(p) if i >= order)
                for p in row
            ]
            for row in rows
        ]
        return tuple(fmpq_poly(list(part)) for part in zip(*entries))

    def smoothness(h, ds):
        for q in [1009, 1019, 1021]:
            w = next(i for i in range(q) if i * i % q == 5)
            a, b = reduction(h, q, w), reduction(ds, q, w)
            if a.degree() == h[0].degree() and a.gcd(b).degree() == 0:
                return
        raise ArithmeticError("No coprimality witness")

    # t=0. Each quartic root is a smooth branch of index 5.
    h = exact_root(coefficients(0, 0), 5)
    assert h[0].degree() == 4
    smoothness(h, coefficients(0, 1))

    # t=infinity maps to s=1. Remove the rational double point.
    r = 253125
    line = fmpq_poly([-r, 1])
    f = coefficients(1, 0)
    quot = tuple(divmod(a, line**2) for a in f)
    assert all(rem.is_zero() for _, rem in quot)
    h = exact_root(tuple(div for div, _ in quot), 3)
    assert h[0].degree() == 6 and any(poly(r) for poly in h)
    ds = coefficients(1, 1)
    smoothness(h, ds)
    assert all(poly(r) == 0 for poly in ds)
    sy = tuple(poly.derivative()(r) for poly in ds)
    yy = tuple(poly.derivative().derivative()(r) for poly in f)
    ss = tuple(2 * poly(r) for poly in coefficients(1, 2))
    discr = tuple(u - v for u, v in zip(product(sy, sy), product(yy, ss)))
    assert any(yy) and any(discr)
    assert square_in_K(tuple(-x / 3 for x in discr)) and not square_in_K(discr)

    # t=1 maps to s=infinity. These are the lower Newton-polygon vertices.
    hull = []
    for j, (a, b) in enumerate(rows):
        c = (j, -max(a.degree(), b.degree()))
        while len(hull) >= 2:
            x, y = hull[-2:]
            if (y[1] - x[1]) * (c[0] - y[0]) < (c[1] - y[1]) * (y[0] - x[0]):
                break
            hull.pop()
        hull.append(c)
    assert hull == [(0, -40), (19, -32), (20, -24)]
    print("Branch fibres in s: 0 = 5^4; 1 = 3^6 1^2 (node squareclass -3); infinity = 19,1.")


def inert_genera():
    """Check the inert projective line covers at primes between 13 and 31."""
    for p, counts, genus in [
        (13, (34, 14, 58), 33),
        (17, (58, 18, 98), 59),
        (23, (106, 24, 178), 112),
    ]:
        field = fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)([-1, 1, 1]))
        u = field.gen()
        infinity = p * p

        def label(z):
            return sum(int(c) * p**i for i, c in enumerate(z.to_list()))

        zero, one, third = [], [], []
        for i in range(infinity):
            z = field([i % p, i // p])
            zero.append(infinity if (z + u).is_zero() else label(-1 / (z + u)))
            one.append(label(z - 1 - u))
            third.append(infinity if z.is_zero() else label(1 - 1 / z))
        zero.append(0)
        one.append(infinity)
        third.append(1)
        points = set(range(infinity + 1))
        orbit, todo = {infinity}, [infinity]
        while todo:
            i = todo.pop()
            for j in (zero[i], one[i]):
                if j not in orbit:
                    todo.append(j)
                    orbit.add(j)
        assert orbit == points
        for action, expected in zip((zero, one, third), counts):
            assert set(action) == points
            unseen, n = points.copy(), 0
            while unseen:
                i = next(iter(unseen))
                while i in unseen:
                    unseen.remove(i)
                    i = action[i]
                n += 1
            assert n == expected
        assert all(zero[one[third[i]]] == i for i in points)
        assert 2 * genus - 2 == len(points) - sum(counts)
        print(f"At p={p} the transitive {len(points)}-sheet cover has genus {genus}.")


def cycles(trace, q):
    image = [19 if (z + trace) % 19 == 0 else -q * pow(z + trace, -1, 19) % 19 for z in range(19)] + [0]
    seen = set()
    lengths = []
    for z in range(20):
        if z not in seen:
            before = len(seen)
            while z not in seen:
                seen.add(z)
                z = image[z]
            lengths.append(len(seen) - before)
    allowed = {tuple(sorted(lengths))}
    if (trace * trace - 4 * q) % 19 == 0:
        allowed.add((1,) * 20)
    return allowed


def check_frobenius(rows):
    counts = {}
    for q, modulus in [(29, (2, 5)), (31, (3, 2)), (41, (6, 3)), (59, (2, 1)), (61, (2, 1))]:
        w = next(i for i in range(q) if i * i % q == 5)
        passed = 0
        for t, (a, b) in enumerate(generic_polynomials(FiniteField(q, modulus)), 2):
            s = t * pow(t - 1, -1, q) % q
            factors = [
                nmod_poly([(int(f(s)) + root * int(g(s))) % q for f, g in rows], q) for root in [w, -w]
            ]
            norm = factors[0] * factors[1]
            if norm.degree() != 40 or norm.gcd(norm.derivative()).degree() != 0:
                continue
            traces = [r for r in range(19) if (r * r + a * r + b) % 19 == 0]
            if len(traces) == 1:
                traces *= 2
            assert len(traces) == 2
            x, y = [cycles(r, q) for r in traces]
            deg = [tuple(sorted(f.degree() for f, _ in z.factor()[1])) for z in factors]
            assert any(l in x and r in y for l, r in (deg, deg[::-1]))
            passed += 1
        counts[q] = passed
    assert counts == {29: 23, 31: 22, 41: 35, 59: 49, 61: 54}
    print("Separable ordinary finite-field fibres passing both Frobenius tests:", counts)
    return counts


def check_companion_frobenius(rows):
    counts = {}
    for q, modulus in [(29, (2, 5)), (31, (3, 2)), (41, (6, 3)), (59, (2, 1)), (61, (2, 1))]:
        field = FiniteField(q, modulus)
        passed = 0
        for t, (a, b) in enumerate(generic_polynomials(field, companion_curve_counts), 2):
            s = t*pow(t-1, -1, q) % q
            norm = nmod_poly([int(f(s)) % q for f in rows], q)
            if norm.degree() != 40 or norm.gcd(norm.derivative()).degree() != 0:
                continue
            traces = [r for r in range(19) if (r*r+a*r+b) % 19 == 0]
            assert traces
            observed = sorted(f.degree() for f, _ in norm.factor()[1])
            assert any(observed == sorted(left+right)
                       for left in cycles(traces[0], q) for right in cycles(traces[-1], q))
            passed += 1
        assert passed > 0
        counts[q] = passed
    print("Separable companion fibres matching the genus-two point counts:", counts)


def coefficient_rows(coefficients):
    return [tuple(fmpz_poly(list(part)) for part in zip(*row)) for row in coefficients]


def conjugate_product(rows):
    norm = [fmpz_poly() for _ in range(2 * len(rows) - 1)]
    for j, (a, b) in enumerate(rows):
        for k, (c, d) in enumerate(rows):
            norm[j + k] += a * c - 5 * b * d
    return norm


def verify(data, archive=None):
    assert data["field"] == "w^2 = 5" and data["variables"] == ["s", "Y"]
    rows = coefficient_rows(data["coefficients"])
    assert len(rows) == 21 and max(max(a.degree(), b.degree()) for a, b in rows) == 40
    assert (
        sum(1 for j, row in enumerate(data["coefficients"]) for i, pair in enumerate(row) if any(pair))
        == 756
    )
    norm = conjugate_product(rows)
    if archive is not None:
        assert norm == [4 * f for f in primitive_norm(archive)]
        print("All 41 archive coefficients agree exactly.")
    ring = nmod_mpoly_ctx.get(("s", "Y"), 1009, "lex")
    g = ring.from_dict(
        {
            (i, j): (a + 244 * b) % 1009
            for j, row in enumerate(data["coefficients"])
            for i, (a, b) in enumerate(row)
            if (a + 244 * b) % 1009
        }
    )
    total = max(
        i + j for j, row in enumerate(data["coefficients"]) for i, pair in enumerate(row) if any(pair)
    )
    assert total == g.total_degree() == 51 and g.degrees() == (40, 20)
    assert [(f.degrees(), e) for f, e in g.factor()[1]] == [((40, 20), 1)]
    assert 244**2 % 1009 == 5 and not g(2, 412) and int(g.derivative("Y")(2, 412)) == 680
    leading = nmod_poly(list(map(int, norm[-1])), 31)
    assert leading.degree() == 48 and all(leading(i) for i in range(31))
    f = fmpq_poly([fmpq_poly(row)(fmpq(1, 2)) for row in norm])
    assert f.degree() == 40 and f.gcd(f.derivative()).degree() == 0
    print(
        "G is geometrically irreducible, norm fibre at 1/2 is separable, leading coefficient has no rational zero."
    )
    branch_fibres(rows)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--frobenius", action="store_true")
    parser.add_argument("--common-t", type=Fraction,
                        help="count the projective sheets on both covers at this negative rational t")
    args = parser.parse_args()
    if args.common_t is not None and (not args.archive or args.common_t >= 0):
        parser.error("--common-t requires --archive and a negative rational parameter")
    inert_genera()
    data = json.loads((Path(__file__).resolve().parent.parent / "data" / "IsogenyCover19.json").read_text())
    rows = verify(data, args.archive)
    if args.frobenius:
        check_frobenius(rows)
    if args.archive and (args.frobenius or args.common_t is not None):
        minus = companion_archive_rows(args.archive)
        if args.frobenius:
            check_companion_frobenius(minus)
        if args.common_t is not None:
            check_common_fibre(conjugate_product(rows), minus,
                               fmpq(args.common_t.numerator, args.common_t.denominator))
