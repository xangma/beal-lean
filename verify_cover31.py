# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Identify the two level-31 Frey line covers and their marked reductions."""

import argparse
from functools import reduce
from pathlib import Path

from flint import ctx, fmpz_poly, nmod_mpoly_ctx, nmod_poly

from recover_cover19 import recover
from verify_cover19 import primitive_norm
from verify_cover19_discriminant import integer_discriminant, scale_model, verify_double_roots, verify_square
from verify_cover19_monodromy import embedding
from verify_cover19_reduction import check, count_points, frobenius, ramification
from verify_cusp31 import PARTITIONS
from verify_monodromy import frey_pair, relabelings
from verify_torsion31 import compact_counts, map_sections


def horizontal(data, p, w, cusp):
    check(w * w % p == 5, "Invalid coefficient embedding")
    rows = [nmod_poly([(a + w * b) % p for a, b in row], p) for row in data]
    content = reduce(nmod_poly.gcd, rows)
    check(content == nmod_poly([-1, 1], p) ** (6 if p == 11 else 0), "Vertical content")
    rows = [h // content for h in rows]
    ring = nmod_mpoly_ctx.get(("Y", "s"), p, "lex")
    f = ring.from_dict({(j, i): int(c) for j, row in enumerate(rows) for i, c in enumerate(row) if c})
    check(
        f.degrees() == (32, 64 - content.degree()) and f.factor()[1] == [(f / f.leading_coefficient(), 1)],
        "Horizontal factor",
    )
    # Substitute s=1/tau, Y=W/tau^10 and remove the common power of tau.
    weight = max(h.degree() + 10 * j for j, h in enumerate(rows) if h)
    edge = nmod_poly([int(h[weight - 10 * j]) for j, h in enumerate(rows)], p)
    check(sorted((int(r), e) for r, e in edge.roots()) == [(0, 31), (cusp, 1)], "Width-one cusp")
    return f, rows


DECIC19 = [
    [4, 7, 17, 18, 11, 14, 5, 11, 3],
    [12, 1, 0, 11, 12, 2, 10, 7, 8, 14],
    [6, 15, 2, 18, 13, 17, 4, 18, 15],
    [16, 16, 3, 16, 0, 6, 12, 1],
    [2, 3, 10, 12, 18, 4, 2],
    [14, 9, 3, 13, 14],
    [12, 3, 13, 11],
    [15, 9, 4, 8],
    [9, 14, 12],
    [13, 1],
]


def decic_map_at_19(f):
    ring = f.context()
    plane = ring.from_dict({(j, i): c for j, row in enumerate(DECIC19) for i, c in enumerate(row) if c})
    check(plane.degrees() == (9, 9) and plane.factor()[1] == [(plane, 1)], "Irreducible plane decic")
    sections = map_sections(f, 19, (([9, 1], 1), ([17, 10, 0, 5, 12, 1], 5)))
    coordinates = [
        ring.from_dict({(j, i): row[i * 31 + j] for i in range(63) for j in range(31)}) for row in sections
    ]
    # A nonzero differential of A/C gives a separable map of normalizations.
    a, _, c = coordinates
    point = (2, 9)
    ds = a.derivative(1)(*point) * c(*point) - a(*point) * c.derivative(1)(*point)
    dy = a.derivative(0)(*point) * c(*point) - a(*point) * c.derivative(0)(*point)
    check(
        not f(*point)
        and c(*point)
        and f.derivative(0)(*point)
        and (ds * f.derivative(0)(*point) - dy * f.derivative(1)(*point)) % 19,
        "Separable projection at the chosen smooth point",
    )

    # Pack s=x, Y=x^1024. The homogeneous substitution has s-degree at most 620.
    # The final degree check makes the packed quotient an exact bivariate quotient.
    stride = 1024

    def pack(poly):
        packed = nmod_poly([], 19)
        for (j, i), coeff in poly.to_dict().items():
            packed[j * stride + i] = int(coeff)
        return packed

    up, vp, cp = [[pack(g) ** i for i in range(11)] for g in coordinates]
    zero = nmod_poly([], 19)
    pullback = sum(
        (
            sum((e * up[i] * cp[10 - i - j] for i, e in enumerate(row) if e), zero) * vp[j]
            for j, row in enumerate(DECIC19)
        ),
        zero,
    )
    quotient, remainder = divmod(pullback, pack(f))
    check(
        not remainder and max(k % stride for k, e in enumerate(quotient) if e) + f.degrees()[1] < stride,
        "Exact pullback of the decic equation",
    )


def frobenius_at_19(data):
    f, rows = horizontal(data, 19, 9, 7)
    ramification(rows, 19, PARTITIONS, splitting_degree=60)
    decic_map_at_19(f)
    counts = compact_counts(DECIC19, 19, 5)
    check(counts == [22, 394, 6781, 130462, 2477172, 47080459], "Counts on the normalized decic")
    check([count_points(rows, i, 19) for i in (1, 2, 3)] == counts[:3], "Direct counts on the line cover")
    # In genus at most three, the fourth Newton coefficient is divisible by 19.
    # A separable map from genus six to genus at least four must be birational.
    weil = frobenius(counts, 19)
    check(weil[8] == 143 and weil[8] % 19 != 0, "Target genus lower bound")
    x = nmod_poly([0, 1], 2)
    h = x**5 + x**2 + 1
    check(
        h != h.reverse()
        and h.factor()[1] == [(h, 1)]
        and nmod_poly(weil.coeffs(), 2) == (x + 1) ** 2 * h * h.reverse(),
        "Two irreducible quintics",
    )
    order = int(weil.resultant(fmpz_poly([-1] + [0] * 30 + [1])))
    check(weil(1) == 54452664 and order % 16384 == 8192, "Jacobian orders over F19 and F19^31")
    print(f"Counts at 19: {counts}. Frobenius {weil}. The Jacobian over F19^31 has 2-part 8192.", flush=True)


def verify(archive, workers):
    data = recover(primitive_norm(archive, level=31))
    check(len(data) == 33 and all(len(row) == 65 for row in data), "Global bidegree")
    rows = scale_model(data)
    orders, root_degree = (28, 22), 1799
    verify_double_roots(rows, orders, root_degree)
    disc = integer_discriminant(rows, 3648, shift=6, workers=workers)
    verify_square(*disc, orders, root_degree)
    print("Exact binary discriminant has 1799 double zeros away from 0 and 1.", flush=True)
    ctx.prec = 620
    for sign, expected in ((1, 18), (-1, 12)):
        pair, segments, depth = embedding(data, sign, False)
        matches = relabelings(pair, frey_pair(expected, 31))
        check(
            len(matches) == 1 and not relabelings(pair, frey_pair(30 - expected, 31)), "Ordered Frey generators"
        )
        print(f"Embedding {sign:+}: u={expected}, {segments} outward segments, depth {depth}.", flush=True)
    for p, w, cusp in ((11, 4, 3), (11, 7, 4), (79, 20, 21), (79, 59, 45)):
        horizontal(data, p, w, cusp)
    frobenius_at_19(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Milio's PolQ5Gundlach-31.tar.gz")
    parser.add_argument("--workers", type=int, default=1, help="Parallel CRT workers (default 1)")
    args = parser.parse_args()
    verify(args.archive, args.workers)
