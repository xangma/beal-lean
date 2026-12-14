"""Finite checks for CubicUnitLattice and CubicRadicalCutoff. Standard library."""

from fractions import Fraction as Q
from math import gcd, isqrt, prod

from verify_binomial_pade import log_interval


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def minus(x, y, a):
    return [u - a * v for u, v in zip(x, y)]


def gram(basis):
    orth = []
    for x in basis:
        for y in orth:
            x = minus(x, y, Q(dot(x, y), dot(y, y)))
        orth.append(x)
    return orth


def reduce_basis(basis):
    # Exact LLL with delta=3/4 gives the two inequalities used in the proof.
    k = 1
    while k < len(basis):
        orth = gram(basis)
        for j in reversed(range(k)):
            v = orth[j]
            mu = Q(dot(basis[k], v), dot(v, v))
            basis[k] = minus(basis[k], basis[j], round(mu))
        v = orth[k - 1]
        w = orth[k]
        mu = Q(dot(basis[k], v), dot(v, v))
        if dot(w, w) >= (Q(3, 4) - mu**2) * dot(v, v):
            k += 1
        else:
            basis[k - 1], basis[k] = basis[k], basis[k - 1]
            k = max(1, k - 1)
    return basis


def model(basis, m, w):
    det2 = prod(dot(v, v) for v in gram(basis))
    reduced = reduce_basis(basis)
    orth = gram(reduced)
    assert prod(dot(v, v) for v in orth) == det2
    assert prod(dot(v, v) for v in reduced) <= 4 * det2
    for i, v in enumerate(orth):
        if i:
            assert 2 * dot(v, v) >= dot(orth[i - 1], orth[i - 1])
        for y in reduced[i + 1 :]:
            assert 2 * abs(dot(y, v)) <= dot(v, v)
    if len(basis) == 2:
        assert 16 * prod(dot(v, v) for v in reduced) <= 25 * det2
    x = [0] * (len(basis) - 1) + [m * w]
    for v, y in reversed(list(zip(orth, reduced))):
        c = Q(dot(x, v), dot(v, v))
        assert c.denominator == 1 and abs(c) <= 5 * m
        x = minus(x, y, c)
    assert not any(x)


def lattices():
    totals = [0, 0]
    for m in (5, 7, 11, 23):
        for r, w in ((1, 1), (10**6, 1), (1, 10**6), (789, 43)):
            for t in range(m):
                model([[r, 0], [-Q(r * t, m), w]], m, w)
                totals[0] += 1
                for j in range(m):
                    for n, a in ((1, 0), (10000, 3), (1, 997)):
                        model(
                            [
                                [r, 0, 0],
                                [a, n, 0],
                                [-Q(r * t + a * j, m), -Q(n * j, m), w],
                            ],
                            m,
                            w,
                        )
                        totals[1] += 1
    print(*totals, "rank two and rank three rational lattice checks")


def constants():
    lo, hi = log_interval(2)
    assert Q(4, 15) * lo > Q(1, 6)
    assert (1 + Q(2, 4)) * (1 + Q(6, 4)) < 4
    assert 20 * Q(1, 6) > 3 and 5 * Q(1, 6) > hi
    assert 1 / lo**3 < Q("3.1")
    assert 24 * 2 * 3 * 81 * Q("3.1") + Q("17.9") * 81 + 1 < 40000
    assert 40000 * 20**2 * Q("1.25") < 4 * 10**7
    assert 20**3 * 2 * 2 < 40000 and 20**2 * 2 * 2 < 2000
    assert 4 * 3000 * 14**3 * 27 * 256 * 3**5 * 2 * 9 * 10 * 3 < 10**22
    assert 132**8 * 16 * 3 * 2 * 27 * 8 / lo**2 < 10**22
    assert 6 * 30**7 * 4**5 * 2 * 3**5 * 3 * 2**3 * 2 + 4 < 10**22
    assert Q("5.2") ** 2 > 27 and log_interval(27)[1] < 4 and Q("5.2") * 16 < 100
    assert 12 * Q("1.5") * 5 * Q("1.5") < 300
    assert 10 + 32 * log_interval(10)[1] + 5 < 128 - log_interval(128)[1]
    assert 10**32 * 128 < 10**35
    print("Coefficient, logarithm, discriminant and cutoff constants passed")


def residues():
    count = 0
    for q in range(2, 201):
        if any(q % d == 0 for d in range(2, isqrt(q) + 1)):
            continue
        for f in [1, 3]:
            # In the cyclic group of order q^f-1 use its generator exponents.
            # For f=3 the norm sends a generator to a generator of F_q^*.
            if f == 1:
                size = sum((6 * t) % (q - 1) == 0 for t in range(q - 1))
                assert size <= 6 and Q(q * size, q - 1) <= 9
            else:
                size = sum((2 * t) % (q - 1) == 0 for t in range(q - 1)) * (
                    q * q + q + 1
                )
                assert (
                    size <= 2 * (q * q + q + 1)
                    and Q(q**3 * size, q**3 - 1) <= 9 * q * q
                )
        count += 1
    print(count, "primes checked for ramified and inert residue bounds")


def norm(x, y, z, n):
    return x**3 + n * y**3 + n**2 * z**3 - 3 * n * x * y * z


def examples():
    # In the algebra with theta^3=N, W=(V-epsilon theta)^3/(delta Z^m).
    cubes = {k**3 for k in range(1101)}
    counts = [0, 0, 0]
    for v in range(2, 31):
        for z in range(2, 21):
            if gcd(v, z) != 1:
                continue
            for m in (5, 7):
                for delta in (-1, 1):
                    a = delta * z**m
                    n = abs(v**3 - a)
                    assert n < 1100**3
                    if n <= 1 or n in cubes:
                        continue
                    epsilon = 1 if v**3 > a else -1
                    assert gcd(n, v * z) == 1
                    assert norm(v, -epsilon, 0, n) == a
                    y = Q(-3 * v * v * epsilon, a)
                    t = Q(3 * v, a)
                    assert norm(1, y, t, n) == 1
                    assert norm(0, y, t, n) == Q(-27 * epsilon * v**3 * n, a * a)
                    if z % 3 == 0:
                        assert epsilon * n % 9 in (1, 8)
                        counts[1 if z in (3, 9) else 2] += 1
                    else:
                        counts[0] += 1
    assert counts == [992, 152, 168]
    print(counts, "signed norm checks with Z prime to 3, a power of 3 or mixed")


if __name__ == "__main__":
    examples()
    constants()
    residues()
    lattices()
