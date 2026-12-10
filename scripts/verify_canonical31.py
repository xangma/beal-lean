# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify six characteristic-zero adjoint differentials on the genus-six level-31 curve."""

import argparse
import json
import lzma
from itertools import count
from math import prod
from pathlib import Path

from flint import fmpz, fmpz_poly, nmod_mat, nmod_poly

from recover_cover19 import recover
from verify_cover19 import primitive_norm
from verify_cover19_discriminant import modular_discriminant, scale_model, verify_double_roots
from verify_cover19_reduction import check

POLYGON = ((0, 2), (4, 0), (64, 0), (54, 31), (44, 32), (0, 32))
SYZYGY_DENOMINATOR = 124000
HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"


def oriented_edges(point):
    x, y = point
    return [
        (b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0])
        for a, b in zip(POLYGON, POLYGON[1:] + POLYGON[:1])
    ]


def monomials():
    points = [(i, j) for i in range(63) for j in range(31) if min(oriented_edges((i + 1, j + 1))) > 0]
    return sorted(points, key=lambda pair: (pair[0] + 10 * pair[1], *pair))


def load_adjoints(path=DATA / "Canonical31Adjoints.json.xz"):
    with lzma.open(path, "rt") as handle:
        data = json.load(handle)
    mons = monomials()
    den, forms = data["denominator"], data["coefficients"]
    check(
        data["scale"] == 64 * 253125
        and den > 0
        and len(mons) == 1806
        and len(forms) == 6
        and all(len(form) == len(mons) for form in forms),
        "Adjoint dimensions",
    )
    for i, form in enumerate(forms):
        check(form[-6:] == [[den * int(i == j), 0] for j in range(6)], "Independent adjoint pivots")
    return mons, den, forms


def scaled_plane(data):
    # F(s,Z) = G(s,64*253125*Z)/253125^32. Rows are indexed by the power of Z.
    return [[(a << (6 * j), b << (6 * j)) for a, b in row] for j, row in enumerate(scale_model(data))]


def check_nodes(rows):
    support = {(i, j) for j, row in enumerate(rows) for i, pair in enumerate(row) if any(pair)}
    check(
        set(POLYGON) <= support and all(min(oriented_edges(point)) >= 0 for point in support),
        "Exact toric Newton polygon",
    )
    p, w = 1009, 244
    # The global residual discriminant square is proved by verify_cover31.
    # At this split prime all its zeros are simple as zeros of its square root.
    verify_double_roots(rows, (28, 22), 1799)
    x = nmod_poly([0, 1], p)
    discriminant = nmod_poly(modular_discriminant(rows, p, w, 3648), p)
    residual, rem = divmod(discriminant, x**28 * (x - 1) ** 22)
    edges = [nmod_poly([(a + w * b) % p for a, b in row], p) for row in (rows[0], rows[-1])]
    check(
        not rem and residual.degree() == 3598 and residual.gcd(edges[0] * edges[1]).degree() == 0,
        "All off-branch double points lie in the torus",
    )

    def at_node(ds, dz):
        # 64^32 times the indicated partial at (s,Z)=(1,1/64).
        factors = (
            (64 ** (32 - j) * prod(range(i - ds + 1, i + 1)) * prod(range(j - dz + 1, j + 1)) * 64**dz, pair)
            for j, row in enumerate(rows)
            if j >= dz
            for i, pair in enumerate(row)
            if i >= ds
        )
        answer = [0, 0]
        for c, (a, b) in factors:
            answer[0] += c * a
            answer[1] += c * b
        return answer

    check(all(at_node(ds, dz) == [0, 0] for ds, dz in ((0, 0), (1, 0), (0, 1))), "Marked singular point")

    def reduced(ds, dz):
        a, b = at_node(ds, dz)
        return (a + w * b) * pow(64, -32, p) % p

    check((reduced(2, 0) * reduced(0, 2) - reduced(1, 1) ** 2) % p == 883, "Marked ordinary node")


def syzygies_mod_prime(rows, mons, forms, p, w):
    # Interpolate proposed degree-63 coefficients in s. Exact multiplication below proves the identities.
    plane = [nmod_poly([(a + w * b) % p for a, b in row], p) for row in rows]
    adjoints = []
    for form in forms:
        radial = [nmod_poly([], p) for _ in range(31)]
        for (i, j), (a, b) in zip(mons, form, strict=True):
            radial[j][i] = (a + w * b) % p
        adjoints.append(radial)
    x = nmod_poly([0, 1], p)
    points, values = [], []
    for s in count(2):
        f = nmod_poly([row(s) for row in plane], p)
        fy = f.derivative()
        if fy.degree() != 31:
            continue
        fz = 32 * f - x * fy
        gcd, inv, _ = fz.xgcd(fy)
        if gcd.degree():
            continue
        vector = []
        for form in adjoints:
            a = nmod_poly([row(s) for row in form], p)
            rhs = SYZYGY_DENOMINATOR * s * (s - 1) * a * a
            v = rhs * inv % fy
            u, rem = divmod(rhs - v * fz, fy)
            check(not rem and max(u.degree(), v.degree()) <= 30, "Specialized binary identity")
            vector.extend(int(h[j]) for h in (u, v) for j in range(31))
        values.append(vector)
        points.append(s)
        if len(points) == 64:
            break
    matrix = nmod_mat([[pow(s, k, p) for k in range(64)] for s in points], p)
    result = matrix.solve(nmod_mat(values, p))
    return [int(a) for a in result.entries()]


def integer_syzygies(rows, mons, forms):
    coefficients = None
    modulus = 1
    for p in count(2**61 - 1, -2):
        if p % 5 not in (1, 4) or not fmpz(p).is_prime():
            continue
        w = int(fmpz(5).sqrtmod(p))
        pos, neg = [syzygies_mod_prime(rows, mons, forms, p, v) for v in (w, -w)]
        real = [(a + b) * ((p + 1) // 2) % p for a, b in zip(pos, neg, strict=True)]
        inv = pow(2 * w, -1, p)
        imaginary = [(a - b) * inv % p for a, b in zip(pos, neg, strict=True)]
        values = real + imaginary
        if coefficients is None:
            coefficients = values
        else:
            inv = pow(modulus, -1, p)
            coefficients = [a + modulus * ((b - a) * inv % p) for a, b in zip(coefficients, values, strict=True)]
        modulus *= p
        if modulus.bit_length() >= 1450:
            break
    return [a - modulus if 2 * a > modulus else a for a in coefficients]


def packed(terms):
    # Products in the identities have s-degree <=127. Kronecker substitution is injective.
    a, b = fmpz_poly([]), fmpz_poly([])
    for i, j, v, w in terms:
        a[128 * j + i], b[128 * j + i] = v, w
    return a, b


def product(left, right):
    a, b = left
    c, d = right
    ac, bd = a * c, b * d
    return ac + 5 * bd, (a + b) * (c + d) - ac - bd


def verify(data, adjoint_path=DATA / "Canonical31Adjoints.json.xz"):
    rows = scaled_plane(data)
    mons, _, forms = load_adjoints(adjoint_path)
    check_nodes(rows)
    syzygies = integer_syzygies(rows, mons, forms)
    fy = packed((i, j - 1, j * a, j * b) for j, row in enumerate(rows) if j for i, (a, b) in enumerate(row))
    fz = packed(
        (i, j, (32 - j) * a, (32 - j) * b) for j, row in enumerate(rows) if j < 32 for i, (a, b) in enumerate(row)
    )
    factor = SYZYGY_DENOMINATOR * fmpz_poly([0, -1, 1])
    width = 64 * 6 * 2 * 31
    for k, form in enumerate(forms):
        a = packed((i, j, v, w) for (i, j), (v, w) in zip(mons, form, strict=True))
        square = product(a, a)
        products = []
        for e, partial in enumerate((fy, fz)):

            def coefficients():
                for i in range(64):
                    for j in range(31):
                        index = ((i * 6 + k) * 2 + e) * 31 + j
                        yield i, j, syzygies[index], syzygies[index + width]

            products.append(product(packed(coefficients()), partial))
        check(
            all(factor * square[t] == products[0][t] + products[1][t] for t in (0, 1)),
            "Exact adjoint identity over Q(sqrt(5))",
        )
        check(
            all(
                sum(64 ** (30 - j) * pair[t] for (_, j), pair in zip(mons, form, strict=True)) == 0
                for t in (0, 1)
            ),
            "Adjoint at the marked node",
        )
    print("Six independent adjoints vanish at every one of the 1,800 toric ordinary nodes.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Milio's PolQ5Gundlach-31.tar.gz")
    args = parser.parse_args()
    verify(recover(primitive_norm(args.archive, level=31)))
