# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Exact finite controls for QuarticTraceSquares.md."""

from math import isqrt

from flint import nmod_poly as poly

PAIRS = {
    3: [5, 29, 41, 53, 73, 97, 101, 149, 173, 193, 197],
    5: [13, 31, 67, 71, 127, 181, 191],
    7: [181, 193],
    11: [61],
    13: [17, 61, 157],
    17: [13, 29, 71, 101],
    19: [181],
    23: [53],
    29: [67, 181],
    31: [37, 181],
    37: [43, 67, 89, 137, 191, 199],
    41: [109, 137, 191],
    43: [37, 193],
    47: [97],
}


def prime(q):
    return q > 1 and all(q % j for j in range(2, isqrt(q) + 1))


def dickson(m, z, q):
    x = poly([0, 1], q)
    a, b = poly([2], q), x
    for _ in range(1, m):
        a, b = b, x * b - z * a
    assert b.degree() == m and b[1] == (m * pow(-z, (m - 1) // 2, q)) % q
    return b


def filter_pair(q, m):
    assert prime(q) and prime(m) and q != m
    # Scaling t by r^2 scales z by r^4 and V by r^m. All square
    # classes of roots and the test of vanishing discriminant persist.
    todo = set(range(1, q))
    count = 0
    squares = {i * i % q for i in range(q)}
    while todo:
        z = min(todo)
        todo -= {z * pow(i, 4, q) % q for i in range(1, q)}
        p = dickson(m, z, q)
        for v in sorted(squares):
            count += 1
            g = p - 2 * v
            mult, factors = g.factor()
            assert mult == 1
            remaining = g
            witness = False
            singular = (v * v - pow(z, m, q)) % q == 0
            for f, e in factors:
                degree = f.degree()
                remaining, rem = divmod(remaining, f**e)
                assert not rem
                if not f[0] or int(f[0]) * (-2) ** degree % q in squares:
                    continue
                # Certify irreducibility with Frobenius and gcd.
                x = poly([0, 1], q)
                if degree > 1:
                    assert x.pow_mod(q**degree, f) == x
                    for l in range(2, degree + 1):
                        if degree % l == 0 and prime(l):
                            assert (x.pow_mod(q ** (degree // l), f) - x).gcd(
                                f
                            ).degree() == 0
                assert e == (2 if singular else 1)
                if singular:
                    assert pow(q, degree, m) in (1, m - 1)
                witness = True
            assert remaining == 1 and witness, (q, m, z, v)
    return count


def local_controls(m):
    # Half exponents in the group ring modulo 4, with X^m=1.
    half = pow(2, -1, m)
    for i in range(1, m):
        j = half * i % m
        d = poly([0] * j + [1], 4) + poly([0] * (m - j) + [1], 4)
        p = poly([-1] + [0] * (m - 1) + [1], 4)
        u = poly([0] * i + [1], 4)
        v = poly([0] * (m - i) + [1], 4)
        assert d * d % p == u + v + 2
        assert ((u - v) - d * d) % p == (-2 * v - 2) % p
    # Check distinctness at every nontrivial mth root in characteristic two.
    phi = poly([1] * m, 2)
    x = poly([0, 1], 2)
    for j in range(2, m):
        if j != m - 1:
            assert (x + x ** (m - 1) + x**j + x ** (m - j)).gcd(phi).degree() == 0
        assert (x + x**j).gcd(phi).degree() == 0
    # The adjacent difference of each possible nonconstant sign block has
    # precisely the constant kernel under shifts.
    for i in range(1, m):
        assert (1 + x**i).gcd(phi).degree() == 0
    assert m - 2 < 2 * m and (m - 2) % 2 and 3 * m - 2 > 2 * m


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    primes = [m for m in range(5, 200) if prime(m)]
    for m in primes:
        local_controls(m)
    print(len(primes), "prime degrees through 199, dyadic and sign checks passed")
    count = sum(filter_pair(q, m) for q, row in PAIRS.items() for m in row)
    print(
        sum(map(len, PAIRS.values())),
        "pairs,",
        count,
        "normalized models,",
        sum(len(row) * (q - 1) * (q + 1) // 2 for q, row in PAIRS.items()),
        "models before scaling",
    )
