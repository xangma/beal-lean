# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the ordered branch cycles of the degree-20 model over Q(sqrt(5)).

At a segment midpoint m each fibre root is enclosed in a fixed disk D in one
of the coordinates Y/253125 and 253125/Y. On its boundary the product of the
midpoint root distances bounds |F(z,m)| from below. Taylor expansion bounds
|F(z,s)-F(z,m)| from above for the whole segment. A strict Rouché inequality
certifies one simple root in D throughout. Isolated endpoint roots identify
its two labels. Conjugation supplies the return legs of the positive loops.
"""

import argparse
import json
from functools import lru_cache
from pathlib import Path

from flint import acb_poly, arb, arb_poly, ctx

from verify_monodromy import check, compose, inverse, frey_pair, point, relabelings


BASE = 0.5 + 0j
LOOPS = ((BASE, 0.5j, -0.5, -0.5j, BASE), (BASE, 1 - 0.5j, 1.5, 1 + 0.5j, BASE))


def absolute_polynomial(p):
    return arb_poly([x.abs_upper() for x in p])


def radii(rr):
    # Only a proposal. Root containment and all inequalities use Arb.
    centers = list(map(complex, rr))
    return [
        0.45 / sum(1 / abs(x - y) for j, y in enumerate(centers) if j != i)
        for i, x in enumerate(centers)
    ]


def embedding(data, sign, verbose):
    degree = len(data) - 1
    identity = tuple(range(degree))
    w = sign * arb(5).sqrt()
    polynomials = []
    for j, row in enumerate(data):
        divisor = 253125 ** (degree - j)
        check(all(a % divisor == b % divisor == 0 for a, b in row), "bad scale")
        polynomials.append(acb_poly([(a // divisor) + w * (b // divisor) for a, b in row]))
    orders = max(p.degree() for p in polynomials) + 1

    @lru_cache(maxsize=128)
    def fibre(z):
        f = acb_poly([p(point(z)) for p in polynomials])
        rr = f.roots(1e-36, maxprec=1250)
        check(f.degree() == degree and len(rr) == degree, "incomplete root isolation")
        check(all(r.abs_lower() > 0 for r in rr), "zero at a chosen endpoint")
        return rr, [1 / r for r in rr]

    segments = 0
    max_depth = 0

    def follow(a, b, depth=0):
        nonlocal segments, max_depth
        middle = (a + b) / 2
        s = point(middle)
        check(2 * s == point(a) + point(b), "inexact dyadic midpoint")
        h = (point(b) - s).abs_upper()
        both = fibre(middle)
        radii_by_chart = list(map(radii, both))
        chart = [
            int(radii_by_chart[1][i] * abs(complex(r)) ** 2 > radii_by_chart[0][i])
            for i, r in enumerate(both[0])
        ]

        # Order i in the parameter increment is a polynomial in the fibre coordinate.
        translated = [p(acb_poly([s, 1])) for p in polynomials]
        first = 4

        def prepare(invert):
            columns = list(reversed(translated)) if invert else translated
            initial = [acb_poly([p[i] for p in columns]) for i in range(first)]
            # Rigorous coefficient majorant for parameter order >= first, divided by h^first.
            tail = arb_poly(
                [arb_poly([p[i].abs_upper() for i in range(first, orders)])(h) for p in columns]
            )
            return initial, tail

        charts = [prepare(j) for j in range(2)]
        disks = []
        for i, j in enumerate(chart):
            roots = both[j]
            c = roots[i].mid()
            radius = arb(radii_by_chart[j][i])
            initial, tail = charts[j]
            # Product formula lower-bounds |F(Y,middle)| on |Y-c|=radius.
            error = (c - roots[i]).abs_upper()
            check(error < radius, "insufficient root accuracy")
            lower = initial[0][degree].abs_lower() * (radius - error)
            for k, r in enumerate(roots):
                if k != i:
                    distance = (c - r).abs_lower()
                    check(radius < distance, "radius includes other root")
                    lower *= distance - radius
            # Translate low parameter orders in Y before taking absolute values.
            # This preserves cancellation among the Y-monomials.
            bound = tail(c.abs_upper() + radius)
            for order in reversed(range(1, first)):
                local = initial[order](acb_poly([c, 1]))
                bound = bound * h + absolute_polynomial(local)(radius)
            if not lower > h * bound:
                break
            disks.append((j, c, radius))

        if len(disks) == degree:
            ends = []
            for z in (a, b):
                roots = fibre(z)
                indices = []
                for j, c, radius in disks:
                    labels = [i for i, r in enumerate(roots[j]) if (c - r).abs_upper() < radius]
                    if len(labels) != 1:
                        break
                    indices.append(labels[0])
                if len(set(indices)) != degree:
                    break
                ends.append(tuple(indices))
            if len(ends) == 2:
                segments += 1
                max_depth = max(max_depth, depth)
                return compose(ends[1], inverse(ends[0]))
        check(depth < 22, f"uncertified segment at {middle!r}")
        left = follow(a, middle, depth + 1)
        right = follow(middle, b, depth + 1)
        return compose(right, left)

    base = fibre(BASE)[0]
    keys = [r.real + r.imag / 8 for r in base]
    order = tuple(sorted(identity, key=lambda i: float(keys[i])))
    check(all(keys[i] < keys[j] for i, j in zip(order, order[1:])), "ambiguous base order")

    def conjugation(z):
        rr = fibre(z)[0]
        result = []
        check(z.imag == 0, "non-real conjugation endpoint")
        for r in rr:
            matches = [i for i, v in enumerate(rr) if v.overlaps(r.conjugate())]
            check(len(matches) == 1, "ambiguous conjugation")
            result.append(matches[0])
        check(compose(result, result) == identity, "not involutive")
        return tuple(result)

    pair = []
    for path in LOOPS:
        check(tuple(complex(z).conjugate() for z in reversed(path)) == path, "loop symmetry")
        outward = identity
        for a, b in zip(path[:2], path[1:3]):
            outward = compose(follow(a, b), outward)
            if verbose:
                print(f"embedding {sign:+} to {b}: {segments} certified subsegments", flush=True)
        # The return path is the reverse of the conjugated outward path.
        loop = compose(
            conjugation(BASE), compose(inverse(outward), compose(conjugation(path[2]), outward))
        )
        pair.append(compose(inverse(order), compose(loop, order)))
    return tuple(pair), segments, max_depth


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=(Path(__file__).resolve().parent.parent / "data" / "IsogenyCover19.json"))
    parser.add_argument("--sign", choices=["+", "-"])
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    model = json.loads(args.model.read_text())
    check(model["field"] == "w^2 = 5" and model["variables"] == ["s", "Y"], "unexpected model")
    ctx.prec = 620
    for sign in [1, -1] if args.sign is None else [1 if args.sign == "+" else -1]:
        pair, segments, depth = embedding(model["coefficients"], sign, args.verbose)
        print(
            f"embedding {sign:+}, outward subsegments {segments}, max depth {depth}, ordered pair {pair}",
            flush=True,
        )
        matches = {u: relabelings(pair, frey_pair(u, 19)) for u in (4, 14)}
        print("equivariant relabelings", matches, flush=True)
        expected = 4 if sign == 1 else 14
        check(len(matches[expected]) == 1 and not matches[18 - expected], "incorrect Frey pair")
        check(relabelings(pair, pair) == [tuple(range(20))], "deck transformation")
        print(f"Certified D_{expected},W with trivial geometric deck group.", flush=True)


if __name__ == "__main__":
    main()
