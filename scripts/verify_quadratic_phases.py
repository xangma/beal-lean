"""Finite controls for QuadraticPhases.md and QuarticTraceField.md."""

from itertools import product
from math import prod

from verify_quartic_pairs import power_root, prime


def ratio(a, b, q):
    return a * pow(b, -1, q) % q


def character(m):
    squares = {a * a % m for a in range(1, m)}
    return [0] + [1 if j in squares else -1 for j in range(1, m)]


def phase_checks(m, q):
    n = (m - 1) // 2
    chi = character(m)
    xi = next(a for a in range(2, q) if pow(a, m, q) == 1)
    for depth in (1, 2, 3):
        modulus = q ** (depth * (2 * m + 2))
        root = power_root(1, xi, m, q, depth * (2 * m + 2))
        roots = [pow(root, j, modulus) for j in range(m)]
        gauss = sum(c * z for c, z in zip(chi, roots)) % modulus
        assert (gauss * gauss - (-1) ** n * m) % modulus == 0

        def P(t, c, roots=roots, modulus=modulus):
            return prod(t - z for j, z in enumerate(roots) if chi[j] == c) % modulus

        for j, z in enumerate(roots):
            x = (z + q**depth) % modulus
            assert (P(x, 1) * P(x, -1) * (x - 1) - x**m + 1) % modulus == 0
            if not j:
                B = q ** (2 * depth)
                for c in (-1, 1):
                    assert (B**n * P(x, c) ** 2) % modulus != 0
                    assert (B**n * P(x, c) ** 2) % q ** (2 * depth * n + 1)
                    assert (x - 1) ** (2 * n) == B**n
                a, b = P(x, 1), P(x, -1)
                u, v = P(z, 1), P(z, -1)
            else:
                a, b = P(x, -chi[j]), (x - 1) ** n
                u, v = P(z, -chi[j]), (z - 1) ** n
            assert a * b * u * v % q
            assert (a * a * v * v - u * u * b * b) % q**depth == 0
    return 3 * m


def trace_checks(m, q):
    chi = character(m)
    xi = next(a for a in range(2, q) if pow(a, m, q) == 1)
    roots = [pow(xi, i, q) for i in range(m)]
    count = 0
    for x in range(1, q):
        if x in roots:
            continue
        fp = 7
        f = fp * pow(x, m, q) % q
        z = pow(ratio(1, (1 - x) ** m * fp, q), 2, q)
        inverse = pow(x, -1, q)
        assert z == pow(ratio(1, (1 - inverse) ** m * f, q), 2, q)
        twisted = 1
        period = 1
        for i, u in enumerate(roots):
            twisted = (
                twisted * pow(ratio(1, (1 - u * x) ** m * fp, q), 2 * chi[i], q) % q
            )
            period = period * pow(1 - u * x, chi[i], q) % q
        assert twisted == pow(period, -2 * m, q)
        count += 1
    return count


def rank(rows, m):
    basis = {}
    for row in rows:
        y = list(row)
        for j, v in enumerate(y):
            if not v % m:
                continue
            if j not in basis:
                basis[j] = [ratio(b, v, m) for b in y]
                break
            y[:] = [(b - v * c) % m for b, c in zip(y, basis[j])]
    return len(basis)


def dihedral(m):
    # A linear functional on the three-dimensional quotient and its orbit.
    counters = [0] * 4
    for a, b, c in product(range(m), repeat=3):
        t = [a, b, c, (-a - b - c) % m]
        orbit = [
            [t[(i + s * j) % 4] for j in range(4)] for i in range(4) for s in (-1, 1)
        ]
        r = rank(orbit, m)
        assert ((a + c) % m == 0) == (r in (0, 2))
        assert (a == c and b == t[3]) == (r <= 1)
        counters[r] += 1
    assert counters == [1, m - 1, m * m - 1, (m - 1) * (m * m - 1)]
    return sum(counters)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    phases = traces = actions = 0
    for m in (5, 7, 11, 13, 17, 19, 23):
        qs = [1 + m * j for j in range(1, 100) if prime(1 + m * j)][:3]
        assert len(qs) == 3
        for q in qs:
            phases += phase_checks(m, q)
            traces += trace_checks(m, q)
        actions += dihedral(m)
    assert 8192 * 3606 + 3602 < 2**25
    assert 8192 * 2710 + 2703 < 2**25
    print(
        phases,
        "local phases,",
        traces,
        "trace identities,",
        actions,
        "dihedral orbits with repetitions",
    )
