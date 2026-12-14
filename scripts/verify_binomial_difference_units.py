"""Finite controls for BinomialDifferenceUnits.md and BinomialUnitHeight.md."""

from itertools import product
from math import gcd, isqrt, prod


def check_prime(p):
    assert p > 1 and all(p % d != 0 for d in range(2, isqrt(p) + 1))


def check_square_control():
    # N is deliberately a square. This is a test of the field argument.
    assert 17**3 + 2**7 == 71**2
    p, zeta, zeta7 = 211, 14, 58
    check_prime(p)
    assert pow(zeta, 3, p) == pow(zeta7, 7, p) == 1
    logs = {pow(zeta7, i, p): i for i in range(7)}
    assert len(logs) == 7
    roots = [x for x in range(p) if (x**3 - 71**2) % p == 0]
    assert roots == [21, 83, 107]
    rows = []
    for alpha in roots:
        f = [(17 - pow(zeta, i, p) * alpha) % p for i in range(3)]
        assert prod(f) % p == (-2**7) % p
        rows.append(tuple(logs[pow(fi * pow(f[0], -1, p), 30, p)] for fi in f[1:]))
    assert rows == [(6, 0), (1, 1), (0, 6)]
    (a, b), (c, d) = rows[:2]
    assert (a * d - b * c) % 7 != 0
    print(f"Square control modulo {p} gives independent columns in {rows}")


def check_conjugates(k, m, p):
    """Check norms, trace and the recovery identity at every split pair."""
    check_prime(p)
    assert (p - 1) % (m * k) == 0
    roots = [r for r in range(2, p) if pow(r, k, p) == 1]
    if k == 4:
        roots.remove(p - 1)
    fibers = {}
    for x in range(1, p):
        fibers.setdefault(pow(x, m, p), []).append(x)
    checked = 0
    for zeta, w in product(roots, range(p)):
        if w in (1, zeta, pow(zeta, 2, p)):
            continue
        a, b = ((w - z) * pow(w - 1, -1, p) % p for z in (zeta, zeta**2))
        if a not in fibers or b not in fibers:
            continue
        lam = 1 + zeta
        assert (b - 1 - lam * (a - 1)) % p == 0
        x, y = fibers[a][0], fibers[b][0]
        t = (y - 1) * pow(x - 1, -1, p) % p
        values = []
        for u, v in product(fibers[a], fibers[b]):
            xi, eta = u * pow(x, -1, p) % p, v * pow(y, -1, p) % p
            other = (v - 1) * pow(u - 1, -1, p) % p
            assert other not in (0, 1)
            # The cross-multiplied identity also holds at collisions modulo p.
            assert ((xi * other - eta * t) * x - other - eta * (1 - t) + 1) % p == 0
            values.append(other)
        assert len(values) == m**2
        assert prod(values) % p == pow(lam, m, p)
        assert prod(1 - z for z in values) % p == pow(1 - lam, m, p)
        assert (sum(values) * (1 - a) - m**2) % p == 0
        assert (sum(values) * (zeta - 1) - m**2 * (w - 1)) % p == 0
        # Fix each first root and take the trace and norms over the second.
        c = pow(1 - a, -1, p)
        traces, units = [], []
        for index, root in enumerate(fibers[a]):
            row = values[index * m : (index + 1) * m]
            z = pow(1 - root, -1, p)
            unit = (pow(z, m, p) - pow(z - 1, m, p)) % p
            assert (z**m - c * unit) % p == 0
            assert (sum(row) - m * z) % p == 0
            assert (prod(row) - lam * unit) % p == 0
            assert (prod(1 - r for r in row) - (1 - lam) * unit) % p == 0
            traces.append(z)
            units.append(unit)
        assert (sum(traces) - m * c) % p == 0
        assert prod(traces) % p == c
        assert prod(units) % p == 1
        checked += 1
    assert checked > 0
    print(f"k={k}, m={m}, p={p} passed for {checked} split pairs and {checked*m*m} root choices")


def check_residue_orbits():
    """Check the finite residue calculation used to bound s log e."""
    cases = orbits = 0
    for m in (3, 4, 5, 7, 11, 13, 17, 19):
        for q in range(2, 129):
            if gcd(q, m) != 1:
                continue
            cases += 1
            # Frobenius on pairs of mth roots is multiplication by q
            # on their indices. This also tests q that are not prime powers.
            unseen = set(product(range(m), repeat=2))
            unseen.remove((0, 0))
            while unseen:
                i, j = start = min(unseen)
                f = 0
                while (i, j) in unseen:
                    unseen.remove((i, j))
                    i, j = q * i % m, q * j % m
                    f += 1
                assert (i, j) == start
                order = m // gcd(i, j, m)
                assert (q**f - 1) % order == 0
                assert order == m or (m, order) == (4, 2)
                assert m <= q ** (2 * f)
                orbits += 1
    assert 5 * (24 + 2 * 9 + 4) == 230
    assert 230 + 1 + 8 + 8 + 1 == 248
    assert 248 + 5 <= 256
    assert 256 * 681 <= 2**18
    assert 2**18 * 3**4 * 2**2 <= 2**27
    print(f"Checked {orbits} nonzero residue orbits for {cases} pairs (m,q)")


if __name__ == "__main__":
    check_square_control()
    for case in [(3, 7, 211), (4, 5, 241), (5, 7, 211), (7, 11, 463)]:
        check_conjugates(*case)
    check_residue_orbits()
