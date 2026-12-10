# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.5.5", "python-flint==0.8.0"]
# ///
"""Count the level-31 Frey line cover and its pointed signed cover at the dyadic place."""

from itertools import product
from math import isqrt

import numpy as np
from flint import fmpz_poly, nmod_poly

from verify_cover19_reduction import absolute_simplicity, check, frobenius


class BinaryField:
    """F_(4^n) in a polynomial basis, vectorized over all values of one coordinate."""

    def __init__(self, degree, modulus):
        self.order = q = 1 << degree
        powers = []
        x = 1
        for _ in range(q - 1):
            powers.append(x)
            x <<= 1
            if x >= q:
                x ^= modulus
        check(x == 1 and set(powers) == set(range(1, q)), "Primitive binary modulus")
        self.exp = np.array(powers * 2, dtype=np.int32)
        self.log = np.zeros(q, dtype=np.int32)
        self.log[powers] = np.arange(q - 1)
        self.elements = np.arange(q, dtype=np.int32)
        self.trace = self.elements.copy()
        for _ in range(degree - 1):
            self.trace = self.elements ^ self.square(self.trace)
        check(set(self.trace) == {0, 1}, "Absolute trace")
        self.delta = int(np.flatnonzero(self.trace)[0])
        self.dual_indices = sum(self.trace[self.mul(self.elements, 1 << i)] << i for i in range(degree))

    def mul(self, a, b):
        return np.where((a == 0) | (b == 0), 0, self.exp[self.log[a] + self.log[b]])

    def square(self, a):
        return self.mul(a, a)

    def inverse_square(self, a):
        return self.exp[self.order - 1 - self.log[self.square(a)]]  # Ignore entries with zero denominator.


def bucket_sums(coefficients, trace, valid, q):
    positive = np.bincount(coefficients[valid & (trace == 0)], minlength=q)
    negative = np.bincount(coefficients[valid & (trace == 1)], minlength=q)
    return positive - negative


def quadratic_buckets(field, lam2, lam3, lam4):
    # x=a+b*T with T^2=T+delta. The coefficient of T is the relative trace.
    a = field.elements
    mul, square = field.mul, field.square
    a2 = square(a)
    sums = np.zeros(field.order, dtype=np.int64)
    for b in range(field.order):
        b2 = square(b)
        square_real = a2 ^ mul(field.delta, b2)
        h = mul(a, square_real) ^ mul(field.delta, mul(b, b2)) ^ lam2
        k = mul(a, b2) ^ mul(b, square_real ^ b2)
        # h+k*T = x^3+lambda^2. Invert by conjugating and dividing by its norm.
        k2 = square(k)
        norm = square(h) ^ mul(h, k) ^ mul(field.delta, k2)
        scale = field.inverse_square(norm)
        u = mul(square(h ^ k) ^ mul(field.delta, k2), scale)
        v = mul(k2, scale)  # u+v*T = (h+k*T)^(-2)
        coeff = mul(lam3, mul(a, v) ^ mul(b, u ^ v))
        sums += bucket_sums(coeff, field.trace[mul(lam4, v)], norm != 0, field.order)
    return sums


def fibre_traces(field, quadratic):
    # z=lambda*r^3, u=r^2*x. Trace f/h^2 is affine-linear in 1/r.
    q = field.order
    mul, square = field.mul, field.square
    traces = np.zeros(q, dtype=np.int32)
    for j in range(3):
        lam = field.exp[j]
        lam2 = square(lam)
        lam3, lam4 = mul(lam, lam2), square(lam2)
        if quadratic:
            sums = quadratic_buckets(field, lam2, lam3, lam4)
        else:
            a = field.elements
            h = mul(a, square(a)) ^ lam2
            scale = field.inverse_square(h)
            sums = bucket_sums(mul(lam3, mul(a, scale)), field.trace[mul(lam4, scale)], h != 0, q)
        # Walsh transform over the additive group. At a zero denominator the fibre has one point.
        width = 1
        while width < q:
            blocks = sums.reshape(-1, 2 * width)
            left = blocks[:, :width].copy()
            right = blocks[:, width:].copy()
            blocks[:, :width], blocks[:, width:] = left + right, left - right
            width *= 2
        indices = np.arange((q - 1) // 3)
        parameters = field.exp[j + 3 * indices]
        traces[parameters] = -1 - sums[field.dual_indices[field.exp[q - 1 - indices]]]
    return traces


def sign31(value):
    return 1 if pow(value % 31, 15, 31) == 1 else -1


def branch_counts(n):
    # Both cusps split after pointing. At order 5 the square of 4-Frobenius is scalar -4.
    twist = (-1) ** n
    count, difference = 2, 2
    if n % 2 == 0:
        count += 8
        difference += 8 * sign31((-4) ** (n // 2)) * twist
    a, b = [i for i in range(1, 31) if (i * i + i + 4) % 31 == 0]
    ratio = (a * pow(b, -1, 31)) % 31
    fixed = 2 + 10 * int(pow(ratio, 3 * n, 31) == 1)
    return count + fixed, difference + fixed * sign31(a**n) * twist


def verify_branch_traces():
    for degree, modulus, expected in ((2, 7, 7), (4, 19, 31)):
        field = BinaryField(degree, modulus)
        a = field.elements
        h = field.mul(a, field.square(a)) ^ 1
        trace = field.trace[field.inverse_square(h)]
        count = 2 + np.count_nonzero(h == 0) + 2 * np.count_nonzero((h != 0) & (trace == 0))
        check(count == expected, "Order-three special fibre")


def cover_counts(n, modulus):
    field = BinaryField(2 * n, modulus)
    q = field.order
    traces = fibre_traces(field, False)
    traces2 = fibre_traces(field, True)
    count, difference = (2 * x for x in branch_counts(n))  # Both conjugate coefficient covers.
    uncertain = []
    seen = {0, 1}
    for z in range(2, q):
        if z in seen:
            continue
        orbit = []
        a = z
        while a not in seen:
            seen.add(a)
            orbit.append(a)
            a = int(field.square(a))
        s, s2 = int(traces[z]), int(traces2[z])
        check(np.all(traces[orbit] == s) and np.all(traces2[orbit] == s2), "Conjugate parameter traces")
        h = (s * s - s2) // 2 - 2 * q
        b = isqrt((s * s - 4 * h) // 5)
        check((s * s - s2) % 2 == 0 and s * s - 4 * h == 5 * b * b and (s - b) % 2 == 0, "RM traces")
        for root in (397, 564):
            trace = (s + b * root) * pow(2, -1, 961) % 961
            roots = [i for i in range(1, 31) if (i * (i - trace) + q) % 31 == 0]
            if not roots:
                continue
            sign = (-1) ** n * sign31(roots[0])
            fixed = len(roots)
            if fixed == 1 and (trace * trace - 4 * q) % 961 == 0:
                if b == 0 and s * s == 16 * q:
                    fixed = 32  # Frobenius is already scalar in characteristic zero.
                else:
                    uncertain.append((31 * len(orbit), sign))
            count += len(orbit) * fixed
            difference += len(orbit) * fixed * sign
    possibilities = set()
    for choices in product((0, 1), repeat=len(uncertain)):
        extra = [take * weight for take, (weight, _) in zip(choices, uncertain)]
        c = count + sum(extra)
        d = difference + sum(x * sign for x, (_, sign) in zip(extra, uncertain))
        if c % 2 == 0 and d % 2 == 0:
            possibilities.add((c // 2, d // 2))
    return possibilities


def main():
    verify_branch_traces()
    counts, differences = [], []
    for n, modulus in enumerate((7, 19, 67, 285, 1033, 4179), 1):
        possibilities = cover_counts(n, modulus)
        if n == 6:
            # Y-X is minus the Prym trace. The first five traces determine the sixth.
            prym = frobenius([4**i + 1 + d for i, d in enumerate(differences, 1)], 4)
            x = fmpz_poly([0, 1])
            check(prym == (x**2 + 3 * x + 4) ** 2 * (x**6 + 15 * x**3 + 64), "Pointed Prym polynomial")
            expected = 6 * int(prym[4]) - sum(int(prym[10 - i]) * differences[5 - i] for i in range(1, 6))
            check(
                possibilities == {(4138, -104), (4231, -197), (4324, -290), (4417, -383)},
                "Scalar alternatives",
            )
            possibilities = {(c, d) for c, d in possibilities if d == expected}
        check(len(possibilities) == 1, "Unique normalized point count")
        c, d = possibilities.pop()
        counts.append(c)
        differences.append(d)
    check(
        counts == [6, 22, 81, 230, 936, 4231] and differences == [6, -2, 27, 62, -114, -197],
        "Dyadic counts",
    )
    jac = frobenius(counts, 4)
    check(jac(1) == 6456 and prym(1) == 5120, "Jacobian orders")
    absolute_simplicity(jac)
    factors = nmod_poly(jac.coeffs(), 11).factor()[1]
    check(sorted((f.degree(), e) for f, e in factors) == [(1, 1), (1, 1), (10, 1)], "No quadratic subfield")
    check(next(k for k in range(1, 31) if pow(3, k, 31) == 1) == 30, "Order of 3 modulo 31")
    print(f"X point counts {counts}. Signed cover minus X {differences}.")
    print(f"J order {jac(1)}, absolutely simple. Pointed Prym order {prym(1)}.")


if __name__ == "__main__":
    main()
