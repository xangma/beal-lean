# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.5.5", "python-flint==0.8.0"]
# ///
"""Select the global signed-line two-torsion point at two good primes by canonical divisor arithmetic."""

import argparse
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import nmod_poly

import verify_logs19 as arithmetic
import verify_logs31 as logs
from recover_cover19 import recover
from verify_canonical31 import load_adjoints, scaled_plane
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check

eye, kernel, intersect = arithmetic.eye, arithmetic.kernel, arithmetic.intersect


@contextmanager
def residue_field(p):
    # The underlying ring routines use the same scalar modulus at every order of the canonical ring.
    old = arithmetic.P, arithmetic.MOD, logs.P, logs.MOD
    arithmetic.P = arithmetic.MOD = logs.P = logs.MOD = p
    try:
        yield
    finally:
        arithmetic.P, arithmetic.MOD, logs.P, logs.MOD = old


def marked_jets(raw_plane, adjoints, p, w):
    check(w * w % p == 5, "Chosen coefficient-field embedding")
    plane = {
        (i, j): (a + w * b) % p
        for j, row in enumerate(raw_plane)
        for i, (a, b) in enumerate(row)
        if a or b
    }
    mons, den, coeffs = adjoints
    check(den % p, "Good adjoint denominator")
    forms = [[(a + w * b) % p for a, b in row] for row in coeffs]
    (origin,) = logs.sections_in_chart(plane, mons, forms, -1, 0, -10, 101)
    (other,) = logs.sections_in_chart(plane, mons, forms, -31, 3, -10, 1)
    # Z = s²x. At s=0 the quadratic component is a single closed point.
    edge = nmod_poly([plane.get((4 - 2 * j, j), 0) for j in range(3)], p)
    edge *= pow(int(edge[2]), -1, p)
    check(not edge.roots() and edge.degree() == 2, "Unramified quadratic point at zero")
    at_u = []
    for form in forms:
        values = {j: c for (i, j), c in zip(mons, form, strict=True) if i + 2 * j == 2}
        value = nmod_poly([values.get(j, 0) for j in range(2)], p) % edge
        at_u.append([int(value[0]), int(value[1])])
    inv = logs.inverse_matrix(origin[:, :6])
    marked = inv @ np.column_stack((other, np.array(at_u, dtype=np.int64))) % p
    return inv @ origin % p, marked, (int(edge[0]), int(edge[1]))


class Curve(logs.Curve):
    """In each degree include one rational and one quadratic closed point alongside the cusp jets."""

    def __init__(self, p, origin, marked, edge):
        self.p, self.edge = p, edge
        super().__init__(origin, marked)

    def marked_product(self, x, y):
        a, b = self.edge
        r, c, d = x
        s, e, f = y
        return (r * s, c * e - a * d * f, c * f + d * e - b * d * f)

    @lru_cache(maxsize=None)
    def space(self, n):
        p = self.p
        if n == 1:
            return self.origin, self.marked, list(range(6))
        previous, points, _ = self.space(n - 1)
        raw = np.asarray(
            [np.convolve(u, v)[:101] % p for u in previous for v in self.origin]
        )
        values = (
            np.asarray([self.marked_product(x, y) for x in points for y in self.marked])
            % p
        )
        selected = arithmetic.pivot_columns(raw.T)
        check(len(selected) == 10 * n - 5, "Pluricanonical dimension")
        independent = raw[selected]
        pivots = arithmetic.pivot_columns(independent)
        inv = logs.inverse_matrix(independent[:, pivots])
        basis, marked = inv @ independent % p, inv @ values[selected] % p
        check(
            np.array_equal(raw, raw[:, pivots] @ basis % p)
            and np.array_equal(values, raw[:, pivots] @ marked % p),
            "All chart evaluations respect the same basis",
        )
        return basis, marked, pivots

    def order_five_divisor(self):
        vanish = kernel(self.basis(2)[:, :2].T, 13)
        point = self.space(2)[1][:, 1:]
        f = next(v[None, :] for v in vanish if np.any(v @ point % self.p))
        residual = self.divide(4, 2, vanish, self.multiply(f, eye(35), 2, 4), 17)
        return intersect(kernel(self.space(4)[1][:, 1:].T, 33), residual, 15)

    def iszero(self, A):
        return bool(len(self.divide(2, 2, eye(15), A, None)))

    def quartic(self, A):
        squares = arithmetic.row_basis(self.multiply(A, A, 4, 4), 35)[0]
        return self.divide(4, 4, eye(35), squares, 1)[0]

    def pairings(self, f):
        p = self.p
        o = int(f @ self.basis(4)[:, 0] % p)
        r, x, y = map(int, f @ self.space(4)[1] % p)
        a, b = self.edge
        norm = (x * x - b * x * y + a * y * y) % p
        check(o and r and norm, "No evaluation meets the zero divisor of the quartic")
        chars = tuple(pow(z % p, (p - 1) // 2, p) for z in (o * r, norm))
        return (o, r, x, y), chars

    def normalized_function(self, A, f):
        """First 13 Laurent coefficients of g²/(f b²), normalized to leading coefficient one."""
        p = self.p
        vanish = kernel(self.basis(2)[:, :6].T, 9)
        b = np.ones((1, 9), dtype=np.int64) @ vanish % p
        bjets = (b @ self.basis(2) % p)[0]
        check(bjets[6], "A bicanonical section with exactly six zeros at the cusp")
        residual = self.divide(4, 2, vanish, self.multiply(b, eye(35), 2, 4), 21)
        g = intersect(A, residual, 1)
        gjets = (g @ self.basis(4) % p)[0]
        fjets = f @ self.basis(4) % p
        check(
            gjets[0] and fjets[0], "Effective degree-six divisor disjoint from the cusp"
        )

        def aspoly(row):
            return nmod_poly(list(map(int, row)), p)

        denom = aspoly(fjets) * aspoly(bjets[6:]) ** 2
        h = (aspoly(gjets) ** 2 * denom.inverse_series_trunc(13)).truncate(13)
        h *= pow(int(h[0]), -1, p)
        return tuple(int(h[i]) for i in range(13))


def verify(data):
    plane, adjoints = scaled_plane(data), load_adjoints()
    for p, w, n in ((19, 9, 54452664), (79, 59, 228213032354)):
        with residue_field(p):
            c = Curve(p, *marked_jets(plane, adjoints, p, w))
            odd = n // (n & -n)
            d = c.scale(c.difference("R", "O"), odd)
            u = c.scale(c.order_five_divisor(), odd)
            check(
                c.iszero(c.zero) and not c.iszero(d),
                "Nonzero cusp class after removing the odd part",
            )
            if p == 19:
                dd = c.flip(d, d)
                check(
                    not c.iszero(dd) and c.iszero(c.flip(dd, dd)),
                    "The cusp 2-primary component has order four",
                )
                ds = [dd, u, c.flip(dd, u)]
                values = [(1, 8, 7, 13), (4, 11, 0, 18), (6, 12, 9, 18)]
                characters = [(18, 18), (1, 18), (18, 1)]
                for s, v, ch in zip(ds, values, characters, strict=True):
                    check(
                        not c.iszero(s) and c.iszero(c.flip(s, s)),
                        "Distinct nonzero two-torsion classes",
                    )
                    check(
                        c.pairings(c.quartic(s)) == (v, ch),
                        "Scalar Tate characters of the three candidates",
                    )
                selected = u
                expected = (1, 14, 0, 6, 0, 8, 4, 12, 13, 15, 1, 5, 3)
            else:
                check(
                    c.iszero(c.flip(d, d)) and c.iszero(u),
                    "Sole nontrivial two-torsion class",
                )
                selected = d
                expected = (1, 76, 72, 19, 29, 19, 78, 59, 27, 52, 68, 70, 12)
            target = [
                pow(z % p, (p - 1) // 2, p)
                for z in (-31, 31 * ((1 + w) * pow(2, -1, p) + 2))
            ]
            quartic = c.quartic(selected)
            check(
                tuple(target) == c.pairings(quartic)[1], "Signed-cover Tate character"
            )
            check(
                c.normalized_function(selected, quartic) == expected,
                "Normalized rational-function coordinates",
            )
            print(
                f"p={p}, sqrt(5)={w}. T is {odd} times {'U5−2O' if p == 19 else 'R−O'}. Kummer coordinates {expected}."
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    verify(recover(primitive_norm(parser.parse_args().archive, level=31)))
