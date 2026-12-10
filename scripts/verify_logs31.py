# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.5.5", "python-flint==0.8.0"]
# ///
"""Compute the first 11-adic digits of three global divisor classes and the cusp tangent."""

import argparse
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import nmod_mat, nmod_poly

from recover_cover19 import recover
from verify_canonical31 import load_adjoints, scaled_plane
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check
from verify_logs19 import DivisorArithmetic, MOD, P, eye, intersect, kernel, mod_matrix, pivot_columns, row_basis


def inverse_matrix(matrix):
    inverse = np.asarray(mod_matrix(matrix).inv().tolist(), dtype=np.int64)
    inverse = inverse @ (2 * eye(len(matrix)) - matrix @ inverse) % MOD
    check(np.array_equal(inverse @ matrix % MOD, eye(len(matrix))), "Unit matrix minor")
    return inverse


def sections_in_chart(plane, mons, forms, a, b, z, precision):
    """Jets for s=u^a W^b, Z=u^z W in the common residue frame at each simple nonzero root."""
    check(abs(a - b * z) == 1, "Unimodular chart")
    lowest = min(a * i + z * j for i, j in plane)
    zero = nmod_poly([], MOD)
    terms = {}
    for (i, j), c in plane.items():
        shift, power = a * i + z * j - lowest, b * i + j
        if shift < precision:
            if power not in terms:
                terms[power] = nmod_poly([], MOD)
            terms[power][shift] = c
    edge = nmod_poly([int(terms.get(k, zero)[0]) for k in range(max(terms) + 1)], MOD)
    derivative = {k - 1: k * f for k, f in terms.items() if k}

    def evaluate(polynomial, w, n):
        value = zero
        for k in range(max(polynomial), -1, -1):
            value = (value * w + polynomial.get(k, zero)).truncate(n)
        return value

    results = []
    for root, multiplicity in nmod_poly(list(map(int, edge)), P).roots():
        if not root or multiplicity != 1:
            continue
        r = int(root)
        r = (r - int(edge(r)) * pow(int(edge.derivative()(r)), -1, MOD)) % MOD
        w, n = nmod_poly([r], MOD), 1
        while n < precision:
            n = min(2 * n, precision)
            w = (w - evaluate(terms, w, n) * evaluate(derivative, w, n).inverse_series_trunc(n)).truncate(n)
        check(not evaluate(terms, w, n), "Lift of the smooth branch")
        powers = [nmod_poly([1], MOD)]
        for _ in range(max(b * i + j for i, j in mons)):
            powers.append((powers[-1] * w).truncate(n))
        jets = []
        for form in forms:
            value = zero
            for (i, j), c in zip(mons, form, strict=True):
                shift = a + z - 1 - lowest + a * i + z * j
                check(shift >= 0, "Integral adjoint in the residue frame")
                if c and shift < n:
                    value += c * powers[b * i + j].truncate(n - shift).left_shift(shift)
            jets.append([int(value[i]) for i in range(n)])
        results.append(np.asarray(jets, dtype=np.int64))
    return results


def local_basis(plane, adjoints, place):
    w = (place - (place**2 - 5) * pow(2 * place, -1, MOD)) % MOD
    check(w * w % MOD == 5, "11-adic coefficient embedding")
    plane = {(i, j): (a + w * b) % MOD for j, row in enumerate(plane) for i, (a, b) in enumerate(row) if a or b}
    mons, denominator, pairs = adjoints
    check(denominator % P, "Unit adjoint denominator")
    forms = [[(a + w * b) % MOD for a, b in row] for row in pairs]
    # 10K has degree 100. Its first 101 Taylor coefficients determine every section.
    (origin,) = sections_in_chart(plane, mons, forms, -1, 0, -10, 101)
    (other,) = sections_in_chart(plane, mons, forms, -31, 3, -10, 1)
    first, second = sections_in_chart(plane, mons, forms, 1, 0, 2, 1)
    inverse = inverse_matrix(origin[:, :6])
    return inverse @ origin % MOD, inverse @ np.column_stack((other, first, second)) % MOD


class Curve(DivisorArithmetic):
    """Represent [A-2K] by H^0(4K-A), with multiplication in the cusp jet basis."""

    def __init__(self, origin, marked):
        self.origin, self.marked = origin, marked
        self.zero = self.multiply(eye(15)[:1], eye(15), 2, 2)

    @lru_cache(maxsize=None)
    def space(self, n):
        if n == 1:
            return self.origin, self.marked, list(range(6))
        previous, points, _ = self.space(n - 1)
        raw = np.asarray([np.convolve(u, v)[:101] % MOD for u in previous for v in self.origin])
        values = np.asarray([x * y % MOD for x in points for y in self.marked])
        independent = pivot_columns(raw.T)
        check(len(independent) == 10 * n - 5, "Full pluricanonical system")
        selected = raw[independent]
        pivots = pivot_columns(selected)
        inverse = inverse_matrix(selected[:, pivots])
        basis, marked = inverse @ selected % MOD, inverse @ values[independent] % MOD
        check(
            np.array_equal(raw, raw[:, pivots] @ basis % MOD)
            and np.array_equal(values, raw[:, pivots] @ marked % MOD),
            "Section coordinates",
        )
        return basis, marked, pivots

    def basis(self, n):
        return self.space(n)[0]

    @lru_cache(maxsize=None)
    def tensor(self, n, m):
        basis, _, pivots = self.space(n + m)
        products = np.asarray([[np.convolve(a, b)[:101] % MOD for b in self.basis(m)] for a in self.basis(n)])
        coordinates = products[:, :, pivots]
        check(np.array_equal(products, coordinates @ basis % MOD), "Product in the canonical ring")
        return coordinates

    def flip(self, a, b):
        products = row_basis(self.multiply(a, b, 4, 4), 35)[0]
        sextics = self.divide(6, 2, eye(15), products, 15)
        jets = sextics @ self.basis(6) % P
        pivot = next(i for i in range(jets.shape[1]) if np.any(jets[:, i]))
        f = sextics[np.flatnonzero(jets[:, pivot])[:1]]
        return self.divide(4, 6, sextics, self.multiply(f, eye(35), 6, 4), 15)

    def at(self, n, point):
        jets, marked, _ = self.space(n)
        if point == "R":
            return marked[:, 0]
        if point == "O":
            return jets[:, 0]
        check(point == "moved", "Unknown point")
        return (jets[:, 0] + P * jets[:, 1]) % MOD

    def difference(self, a, b):
        vanish = kernel(self.at(2, b)[None, :], 14)
        test = self.basis(2)[:, 1] if "R" not in (a, b) else self.at(2, a)
        f = next(v[None, :] for v in vanish if v @ test % P)
        residual = self.divide(4, 2, vanish, self.multiply(f, eye(35), 2, 4), 16)
        return intersect(kernel(self.at(4, a)[None, :], 34), residual, 15)

    def order_five_divisor(self):
        vanish = kernel(self.basis(2)[:, :2].T, 13)
        points = self.space(2)[1][:, 1:]
        f = next(v[None, :] for v in vanish if np.all(v @ points % P))
        residual = self.divide(4, 2, vanish, self.multiply(f, eye(35), 2, 4), 17)
        return intersect(kernel(self.space(4)[1][:, 1:].T, 33), residual, 15)

    def ten_cusps_minus_canonical(self):
        cubics = kernel(self.basis(3)[:, :10].T, 15)
        return self.multiply(eye(6)[:1], cubics, 1, 3)

    def tangent_digit(self, negative):
        """Recover G-6O by the six coefficients of its monic polynomial in tau, divided by 11."""
        if not np.any(negative @ self.basis(4)[:, 0] % P):
            negative = self.flip(self.flip(negative, self.zero), self.zero)
        check(np.any(negative @ self.basis(4)[:, 0] % P), "Representative disjoint from the cusp")
        vanish = kernel(self.basis(2)[:, :6].T, 9)
        for seed in range(1, P):
            weights = np.asarray([pow(seed, i, MOD) for i in range(9)])
            beta = (weights @ vanish % MOD)[None, :]
            if not (beta @ self.basis(2))[0, 6] % P:
                continue
            other = self.divide(4, 2, vanish, self.multiply(beta, eye(35), 2, 4), 21)
            constraints = np.vstack((kernel(negative), kernel(other)))
            if mod_matrix(constraints).rank() != 34:
                continue
            h = kernel(constraints, 1)[0] @ self.basis(4) % MOD
            check(not np.any(h[:6] % P) and h[6] % P, "Residual divisor specializes to 6O")
            unit = nmod_poly(list(map(int, h[6:12])), P)
            low = nmod_poly(list(map(int, h[:6] // P)), P)
            digit = (low * unit.inverse_series_trunc(6)).truncate(6)
            return [int(digit[i]) for i in range(6)]
        raise ArithmeticError("Could not separate the two residual divisors")


def verify(data):
    rows, adjoints = scaled_plane(data), load_adjoints()
    tangent = [0, 0, 0, 0, 0, 10]
    for place, order, expected, det in (
        (4, 2108160, [[4, 0, 10, 4, 6, 0], [3, 3, 8, 8, 4, 9], [3, 0, 4, 10, 2, 0]], 9),
        (7, 1527712, [[7, 7, 1, 8, 2, 0], [7, 4, 3, 9, 0, 0], [4, 6, 6, 5, 2, 3]], 10),
    ):
        curve = Curve(*local_basis(rows, adjoints, place))
        check(curve.tangent_digit(curve.difference("O", "moved")) == tangent, "Cusp displacement by 11")
        reps = [curve.difference("R", "O"), curve.ten_cusps_minus_canonical(), curve.order_five_divisor()]
        multiples = [curve.scale(rep, order) for rep in reps]
        digits = [curve.tangent_digit(rep) for rep in multiples]
        check(digits == expected, "Marked divisor logarithms")
        mixed = curve.tangent_digit(curve.flip(multiples[0], multiples[2]))
        check(
            all((a + b + c) % P == 0 for a, b, c in zip(mixed, digits[0], digits[2], strict=True)),
            "Additivity in the first formal quotient",
        )
        minor = nmod_mat([[row[j] for j in (0, 1, 2, 5)] for row in digits + [tangent]], P)
        check(int(minor.det()) == det, "Three global directions and the cusp tangent")
        print(f"sqrt(5)={place} mod 11. Divisor digits {digits}, cusp {tangent}, determinant {det}.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    verify(recover(primitive_norm(args.archive, level=31)))
