# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.8.0", "numpy==2.5.5"]
# ///
"""Compute first 11-adic Jacobian logarithm digits by divisor arithmetic modulo 121."""

import json
from functools import lru_cache
from itertools import combinations, product
from math import prod

import numpy as np
from flint import nmod_mat

from verify_canonical19 import HERE, check, exponent, indices
DATA = HERE.parent / "data"
from verify_canonical19_local import local_equations, local_forms, root_at_11

P = 11
MOD = P**2


def eye(n):
    return np.eye(n, dtype=np.int64)


def mod_matrix(a):
    return nmod_mat((a % P).tolist(), P)


def pivot_columns(a):
    rref, rank = mod_matrix(a).rref()
    return [next(i for i, x in enumerate(row) if x) for row in rref.tolist()[:rank]]


def row_basis(matrix, expected=None):
    """Saturated row space over Z/121. Verify both inclusions using a unit minor."""
    a = np.asarray(matrix, dtype=np.int64) % MOD
    rows = pivot_columns(a.T)
    if expected is not None:
        check(len(rows) == expected, f"Row rank {len(rows)}, expected {expected}")
    u = a[rows]
    if not rows:
        check(not np.any(a), "Non-free row module")
        return u, []
    piv = pivot_columns(u)
    block = u[:, piv]
    inv = np.asarray(mod_matrix(block).inv().tolist(), dtype=np.int64)
    inv = inv @ (2 * eye(len(rows)) - block @ inv) % MOD
    basis = inv @ u % MOD
    check(np.array_equal(basis[:, piv], eye(len(rows))), "Nonunit minor")
    check(np.array_equal(a, a[:, piv] @ basis % MOD), "Row module has nonunit elementary divisor")
    return basis, piv


def kernel(matrix, expected=None):
    basis, piv = row_basis(matrix, None if expected is None else matrix.shape[1] - expected)
    free = [i for i in range(matrix.shape[1]) if i not in piv]
    out = np.zeros((len(free), matrix.shape[1]), dtype=np.int64)
    out[:, free] = eye(len(free))
    out[:, piv] = -basis[:, free].T % MOD
    return out


def intersect(a, b, expected):
    return kernel(np.vstack((kernel(a), kernel(b))), expected)


@lru_cache(maxsize=None)
def mons(n):
    return tuple(exponent(t) for t in indices(n))


def add_exponents(a, b):
    return tuple(x + y for x, y in zip(a, b))


def values(exponents, point):
    return np.array([prod(int(z) ** e for z, e in zip(point, m)) % MOD for m in exponents], dtype=np.int64)


def gradient(exponents, coefficients, point):
    def term(m, j):
        if m[j] == 0:
            return 0
        return m[j] * prod(int(z) ** (e - (k == j)) for k, (z, e) in enumerate(zip(point, m)))

    return np.array(
        [sum(int(a) * term(m, j) for m, a in zip(exponents, coefficients)) % MOD for j in range(4)],
        dtype=np.int64,
    )


class DivisorArithmetic:
    """Section multiplication, division and signed scalar multiplication for divisor representatives."""

    def multiply(self, u, v, n, m):
        table = self.tensor(n, m)
        a, b, c = table.shape
        action = (u @ table.reshape(a, b * c) % MOD).reshape(len(u), b, c)
        return (v @ action % MOD).reshape(-1, c)

    def divide(self, n, m, u, w, expected):
        """All degree-n forms whose products with u are contained in w."""
        identity = eye(len(self.basis(n)))
        action = self.multiply(u, identity, m, n).reshape(len(u), len(identity), -1)
        constraints = (action @ kernel(w).T % MOD).transpose(0, 2, 1)
        return kernel(constraints.reshape(-1, len(identity)), expected)

    def scale(self, point, n):
        """Signed binary chain, using flip to double and to add digits."""
        check(n > 0, "Positive multiplier expected")
        neg = self.flip(point, self.zero)
        q, sign = point, 1
        for bit in bin(n)[3:]:
            q, sign = self.flip(q, q), -sign
            if bit == "1":
                q, sign = self.flip(q, point if sign == 1 else neg), -sign
        return q if sign == 1 else self.flip(q, self.zero)


class Curve(DivisorArithmetic):
    """Sections of nK_X in the canonical ring and degree-12 divisor representatives."""

    def __init__(self, model, place):
        self.place = place
        constants = local_equations(local_forms(model, place), place, 2)
        self.equations = [np.asarray(constants[key], dtype=np.int64) for key in ("quadric", "cubic")]
        self.cusps = {}
        w = root_at_11(place, 8)
        for key, point in model["cusps"].items():
            a, b, c, d = (i + w * j for i, j in point)
            z = [a, b, c, d] if place == 4 else [11 * a, b + 5 * a, c - a, d - a]
            depth = 0
            while all(x % P == 0 for x in z):
                z = [x // P for x in z]
                depth += 1
            check(depth + 2 <= 8, "Projective precision exhausted")
            unit = next(x for x in z if x % P)
            self.cusps[key] = np.asarray([x * pow(unit, -1, MOD) % MOD for x in z], dtype=np.int64)
            check(not np.any(self.evaluate(self.cusps[key])), "Lifted cusp misses curve")
        quadrics = eye(len(self.basis(2)))
        self.zero = self.multiply(quadrics[:1], quadrics, 2, 2)

    def evaluate(self, point):
        return np.array([c @ values(mons(n), point) % MOD for n, c in enumerate(self.equations, 2)])

    @lru_cache(maxsize=None)
    def quotient(self, n):
        """Monomial basis and reduction map in degree n modulo (Q,C)."""
        monomials = mons(n)
        index = {m: i for i, m in enumerate(monomials)}
        relations = []
        for d, coeff in enumerate(self.equations, 2):
            if d <= n:
                for t in mons(n - d):
                    row = np.zeros(len(monomials), dtype=np.int64)
                    row[[index[add_exponents(t, m)] for m in mons(d)]] = coeff
                    relations.append(row)
        expected = len(monomials) - (4 if n == 1 else 6 * n - 3)
        if relations:
            rows, piv = row_basis(relations, expected)
        else:
            rows, piv = np.empty((0, len(monomials)), dtype=np.int64), []
        free = [i for i in range(len(monomials)) if i not in piv]
        reduce = np.zeros((len(monomials), len(free)), dtype=np.int64)
        reduce[free] = eye(len(free))
        reduce[piv] = -rows[:, free] % MOD
        return tuple(monomials[i] for i in free), reduce

    def basis(self, n):
        return self.quotient(n)[0]

    @lru_cache(maxsize=None)
    def tensor(self, n, m):
        index = {v: i for i, v in enumerate(mons(n + m))}
        idx = [[index[add_exponents(a, b)] for b in self.basis(m)] for a in self.basis(n)]
        return self.quotient(n + m)[1][idx]

    def flip(self, a, b):
        """For representatives of D-D0 and E-D0 return one of 2D0-D-E."""
        # D0=2K_X, so W_D and W_E consist of quartics.
        prod_space = row_basis(self.multiply(a, b, 4, 4), 21)[0]
        sextics = self.divide(6, 2, eye(9), prod_space, 9)
        f = ((np.arange(1, 10) @ sextics) % MOD).reshape(1, -1)
        multiple = self.multiply(f, eye(21), 6, 4)
        return self.divide(4, 6, sextics, multiple, 9)

    def difference(self, a, b):
        """An effective representative of D0 + a - b, keeping the residual divisor away from a."""
        at_b = kernel(values(self.basis(2), b)[None, :], 8)
        za, zb = self.frame(a)[0], self.frame(b)[0]
        if np.array_equal(za % P, zb % P):
            tangent = self.frame(zb)[3]
            f = next(row[None, :] for row in at_b if gradient(self.basis(2), row, zb) @ tangent % P)
        else:
            f = next(row[None, :] for row in at_b if row @ values(self.basis(2), a) % P)
        residual = self.divide(4, 2, at_b, self.multiply(f, eye(21), 2, 4), 10)
        at_a = kernel(values(self.basis(4), a)[None, :], 20)
        return intersect(at_a, residual, 9)

    def frame(self, point):
        """Affine chart, free variable, implicit minor and tangent for dt=1."""
        c = next(i for i in reversed(range(4)) if point[i] % P)
        point = point * pow(int(point[c]), -1, MOD) % MOD
        jac = np.array([gradient(mons(n), coeff, point) for n, coeff in enumerate(self.equations, 2)])
        for a, b in combinations((k for k in range(4) if k != c), 2):
            minor = int(jac[0, a] * jac[1, b] - jac[0, b] * jac[1, a])
            if minor % P:
                t = next(k for k in range(4) if k not in (a, b, c))
                inv = (
                    np.array([[jac[1, b], -jac[0, b]], [-jac[1, a], jac[0, a]]]) * pow(minor, -1, MOD) % MOD
                )
                tangent = np.zeros(4, dtype=np.int64)
                tangent[t] = 1
                tangent[[a, b]] = -inv @ jac[:, t] % MOD
                perm = (a, b, t, c)
                sign = (-1) ** sum(i > j for i, j in combinations(perm, 2))
                return point, (a, b), inv, tangent, sign * pow(minor, -1, MOD) % MOD
        raise ArithmeticError("Singular curve point")

    @lru_cache(maxsize=None)
    def residue_points(self):
        lifted = []
        for i in range(4):
            for tail in product(range(P), repeat=3 - i):
                point = np.array((0,) * i + (1,) + tail)
                if not np.any(self.evaluate(point) % P):
                    z, ab, inv, _, _ = self.frame(point)
                    z[list(ab)] = (z[list(ab)] - inv @ self.evaluate(z)) % MOD
                    check(not np.any(self.evaluate(z)), "Hensel lift failed")
                    lifted.append(self.frame(z))
        check(len(lifted) == (17 if self.place == 4 else 11), "Wrong special fibre")
        return lifted

    def logarithm_digit(self, negative):
        """For the representative of -P, express P as four tiny differences of points."""
        points = [
            data for data in self.residue_points() if np.any(negative @ values(self.basis(4), data[0]) % P)
        ]
        for four in combinations(points, 4):
            if mod_matrix(np.array([d[0] for d in four])).rank() != 4:
                continue
            evaluations = np.array([values(self.basis(2), d[0]) for d in four])
            vanish = kernel(evaluations, 5)
            for seed in range(P):
                weights = [pow(seed, i, P) for i in range(5)]
                beta = (weights @ vanish % MOD)[None, :]
                if any(gradient(self.basis(2), beta[0], z) @ tan % P == 0 for z, _, _, tan, _ in four):
                    continue
                # Divide out the four reference points from div(beta).
                other = self.divide(4, 2, vanish, self.multiply(beta, eye(21), 2, 4), 13)
                constraints = np.vstack((kernel(negative), kernel(other)))
                if mod_matrix(constraints).rank() != 20:
                    continue
                h = kernel(constraints, 1)[0]
                digit = np.zeros(4, dtype=np.int64)
                for z, _, _, tan, differential in four:
                    f = int(h @ values(self.basis(4), z) % MOD)
                    df = int(gradient(self.basis(4), h, z) @ tan % MOD)
                    check(f % P == 0 and df % P != 0, "Class does not lie in the formal disk")
                    delta = -f * pow(df, -1, MOD) % MOD
                    moved = (z + delta * tan) % MOD
                    check(
                        not np.any(self.evaluate(moved)) and h @ values(self.basis(4), moved) % MOD == 0,
                        "Incorrect residual displacement",
                    )
                    digit += delta // P * differential * z
                return digit % P
        raise ArithmeticError("No nonspecial four-point reference divisor found")

    def six_cusps_minus_canonical(self):
        """Use 6O + div(z3) as the representative of 6O - K_X."""
        origin, ab, inv, tangent, _ = self.frame(self.cusps["O"])
        length = 6
        jet = np.zeros((4, length), dtype=np.int64)
        jet[:, 0], jet[:, 1] = origin, tangent

        def expansion(m):
            poly = np.array([1] + [0] * (length - 1), dtype=np.int64)
            for i, e in enumerate(m):
                for _ in range(e):
                    poly = np.convolve(poly, jet[i])[:length] % MOD
            return poly

        def residual():
            return np.array(
                [
                    coeff @ np.array([expansion(m) for m in mons(n)]) % MOD
                    for n, coeff in enumerate(self.equations, 2)
                ]
            )

        for k in range(2, length):
            jet[list(ab), k] = -inv @ residual()[:, k] % MOD
        check(not np.any(residual()), "Cusp jet misses curve")
        cubics = kernel(np.array([expansion(m) for m in self.basis(3)]).T, 9)
        linear = eye(4)[[self.basis(1).index((0, 0, 0, 1))]]
        check(int(origin[3]) % P != 0, "Chosen hyperplane meets O")
        return self.multiply(cubics, linear, 3, 1)


def compute(model, place, order):
    curve = Curve(model, place)
    origin, other = (curve.cusps[k] for k in ("O", "R"))
    z, _, _, tan, differential = curve.frame(origin)
    moved = (z + P * tan) % MOD
    check(not np.any(curve.evaluate(moved)), "Cusp displacement failed")
    tangent = curve.logarithm_digit(curve.difference(z, moved))
    check(np.array_equal(tangent, differential * z % P), "Cusp tangent calibration failed")
    # logarithm_digit takes a representative of the negative of the desired class.
    minus_d = curve.difference(other, origin)
    minus_twice_h = curve.six_cusps_minus_canonical()
    d = curve.logarithm_digit(curve.scale(minus_d, order))
    h = curve.logarithm_digit(curve.scale(minus_twice_h, order)) * pow(2, -1, P) % P
    if place == 7:
        # Independently combine the classes before scaling, using half the multiplier.
        plus_d = curve.difference(origin, other)
        twice_sum = curve.flip(curve.flip(plus_d, plus_d), minus_twice_h)
        combined = curve.logarithm_digit(curve.scale(twice_sum, order // 2))
        check(not np.any((combined + d + h) % P), "Mixed divisor logarithm disagrees")
    return d, h, tangent


def main():
    model = json.loads((DATA / "Canonical19.json").read_text())
    expected = {
        4: (27720, [1, 1, 3, 2], [6, 6, 7, 1]),
        7: (13032, [8, 2, 9, 8], [6, 8, 4, 5]),
    }
    for place, (order, expected_d, expected_h) in expected.items():
        d, h, tangent = compute(model, place, order)
        check(np.array_equal(d, expected_d) and np.array_equal(h, expected_h), "Logarithm digit changed")
        check(np.array_equal(tangent, [0, 0, 0, 2]), "Unexpected cusp tangent")
        print(f"sqrt(5)={place} mod 11, n={order}: log(nD)/11={d}, log(nH)/11={h} mod 11")
        if place == 7:
            d, h = (v * pow(order, -1, P) % P for v in (d, h))
            check(
                np.array_equal(d, [1, 3, 8, 1]) and np.array_equal(h, [9, 1, 6, 2]),
                "Unexpected normalized vectors",
            )
            minor = int(d[0] * h[1] - d[1] * h[0]) % P
            check(minor == 7, "Lost transversality")
            print(f"Normalized first two coordinates have determinant {minor} mod 11.")


if __name__ == "__main__":
    main()
