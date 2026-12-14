"""Finite arithmetic and lattice checks for PrimeDegreeLattice.md."""

from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, prod

from verify_cubic_unit_lattice import dot, gram, minus


def primes(bound):
    return [
        p for p in range(2, bound + 1) if all(p % i for i in range(2, isqrt(p) + 1))
    ]


def local_models():
    depths = places = 0
    for k in [4, *primes(101)[1:]]:
        for a in range(1, 3 * k + 1):
            g = gcd(a, k)
            assert 2 * sum(i * a % k for i in range(k)) == k * (k - g)
            assert 2 <= k - g + 2 * (g - 1) <= 2 * (k - 1)
            depths += 1
        for g in {gcd(i, k) for i in range(k)}:
            for f in range(1, g + 1):
                if g % f:
                    continue
                # Unique place with ef=k. Count elements whose residue norm
                # raised to e lies in the signs, in a cyclic group.
                e = k // f
                for q in primes(97)[1:]:
                    order = q**f - 1
                    subgroup = gcd(order, 2 * e * (order // (q - 1)))
                    assert q**f * subgroup <= 8 * k * q ** (g - 1) * order
                    places += 1
        n, c = k + 1, 100 * k
        # Integer overestimates. Replace logarithms by arguments and log 2 by 1/2.
        yu = (
            (n + 1)
            * 3000
            * 14**n
            * n**n
            * (n + 1) ** (n + 1)
            * k ** (n + 3)
            * 8
            * k
            * c**6
        )
        finite = (
            (44 * k) ** (2 * n + 2)
            * n**3
            * (2 * n * k)
            * (2 * k)
            * k**n
            * 2**k
            * c**4
            * 4
        )
        arch = (
            6 * 30 ** (n + 4) * (n + 1) ** 6 * k ** (n + 2) * (3 * k) * 2**n * 2 * c**4
        )
        assert 3 * max(yu, finite, arch) < c ** (12 * k)
        assert 2 * c ** (8 * n) * n**n * k**2 <= c ** (15 * k)
    print(depths, "depths,", places, "unique-place models, constants through k=101")


def adapted_basis(rows, shortest):
    # Euclidean row operations on coefficients put the primitive part first
    # in each successive quotient. Only the remaining rows may change.
    n = len(rows)
    for i, (x, coeff) in enumerate(shortest):
        for h in range(i):
            x = minus(x, rows[h], coeff[h])
        assert x == [sum(coeff[j] * rows[j][t] for j in range(i, n)) for t in range(n)]
        for j in range(i + 1, n):
            while coeff[j]:
                a, b = divmod(coeff[i], coeff[j])
                coeff[i], coeff[j] = coeff[j], b
                rows[i], rows[j] = minus(rows[j], rows[i], -a), rows[i]
                for _, v in shortest[i + 1 :]:
                    v[i], v[j] = v[j], v[i] - a * v[j]
        assert coeff[i]
        orth = gram(rows[:i])
        for j in reversed(range(i)):
            u = orth[j]
            a = round(Q(dot(rows[i], u), dot(u, u)))
            rows[i] = minus(rows[i], rows[j], a)
            for _, v in shortest[i + 1 :]:
                v[j] += a * v[i]
    return rows


def lattice(m, shift):
    n = len(shift) + 1
    rows = [[m * int(i == j) for j in range(n)] for i in range(n - 1)] + [[*shift, 1]]
    # All successive minima are <=m by m times the coordinate vectors.
    candidates = []
    for j in range(m + 1):
        options = [range(-((m + j * s) // m), (m - j * s) // m + 1) for s in shift]
        for a in product(*options):
            x = [m * t + j * s for t, s in zip(a, shift)] + [j]
            if 0 < dot(x, x) <= m * m:
                candidates.append((dot(x, x), x, [*a, j]))
    chosen = []
    orth = []
    for _, x, coeff in sorted(candidates):
        y = x
        for u in orth:
            y = minus(y, u, Q(dot(y, u), dot(u, u)))
        if any(y):
            chosen.append((x, coeff))
            orth.append(y)
            if len(chosen) == n:
                break
    assert len(chosen) == n
    basis = adapted_basis(rows, chosen)
    orth = gram(basis)
    det2 = m ** (2 * (n - 1))
    assert prod(dot(u, u) for u in orth) == det2
    assert prod(dot(x, x) for x, _ in chosen) <= n**n * det2
    assert prod(dot(x, x) for x in basis) <= n ** (2 * n) * det2
    target = [0] * (n - 1) + [m]
    for (x, _), u, b in reversed(list(zip(chosen, orth, basis))):
        assert dot(x, x) <= n**n * dot(u, u)
        assert dot(b, b) <= n * dot(x, x)
        a = Q(dot(target, u), dot(u, u))
        assert a.denominator == 1 and a * a <= 4**n * n**n * m * m
        target = minus(target, b, a)
    assert not any(target)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local_models()
    count = 0
    for m in [5, 7, 11]:
        for n in range(2, 7):
            for seed in range(m):
                lattice(m, [(seed * i * i + i - 1) % m for i in range(1, n)])
                count += 1
    print(count, "successive-minimum lattices in ranks 2 to 6")
