"""Finite controls for BinomialFactorGrid and BinomialGridHeight. Standard library."""

from itertools import combinations, product
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def rem(a, b, p):
    a = a[:]
    bi = pow(b[-1], -1, p)
    while len(a) >= len(b):
        v = a[-1] * bi % p
        if v:
            shift = len(a) - len(b)
            for i, t in enumerate(b):
                a[shift + i] = (a[shift + i] - v * t) % p
        while a and a[-1] == 0:
            a.pop()
    return a


def common(r, s, p):
    n = r * s
    h, t = divmod(p, n)
    if h == 0:
        if (r, s, p) == (3, 5, 7):
            # H_1=H_2=0. Inspect all H_9 and nonzero w.
            assert all(
                not (h9 == 0 and (-w * h9) % 7 == 1)
                for h9 in range(7)
                for w in range(1, 7)
            )
        else:
            assert any(gcd(a * (p - a), n) == 1 for a in range(1, p))
        return None
    if (r - 2) * (s - 2) > 2 * h - 1:
        return None
    js = [j for j in range(1, n) if gcd(j * (j - t), n) == 1]
    if sum(j < t for j in js) > h or sum(j > t for j in js) > h - 1:
        return None
    a = []
    for j in js:
        b = [pow(i, -1, p) for i in range(j, p, n)]
        while b:
            a, b = b, rem(a, b, p)
        if len(a) == 1:
            return []
    roots = [
        w
        for w in range(1, p)
        if sum(c * pow(w, j, p) for j, c in enumerate(a)) % p == 0
    ]
    return roots


def screen(maxp=3000):
    ps = [p for p in range(3, maxp + 1, 2) if prime(p)]
    total = 0
    for i, r in enumerate(ps):
        for j in range(i + 1, len(ps)):
            s = ps[j]
            if (r - 2) * (s - 2) > 2 * (maxp // (r * s)) - 1:
                break  # monotone in s, all remaining signatures fail (3)
            for p in ps[j + 1 :]:
                roots = common(r, s, p)
                if roots is not None:
                    assert roots == [], (r, s, p, roots)
                    total += 1
    assert total == 3654
    assert common(3, 5, 7) is None
    print(len(ps), "odd primes,", total, "gcd tests after (3), zero surviving inputs")


def rank(columns, p):
    pivots = {}
    for col in columns:
        for i in range(len(col)):
            v = col[i]
            if v % p:
                if i not in pivots:
                    pivots[i] = [x * pow(v, -1, p) % p for x in col]
                    break
                col = [(x - v * y) % p for x, y in zip(col, pivots[i])]
    return len(pivots)


def rectangles(x, r, s):
    return [
        x[i * s + j] - x[i * s] - x[j] + x[0] for i in range(1, r) for j in range(1, s)
    ]


def coordinates(x, r, s):
    rows = [sum(x[i * s : (i + 1) * s]) for i in range(r)]
    cols = [sum(x[j::s]) for j in range(s)]
    return (
        [sum(x)]
        + [a - rows[0] for a in rows[1:]]
        + [b - cols[0] for b in cols[1:]]
        + rectangles(x, r, s)
    )


def field_check(r, s, p, q):
    n = r * s
    assert prime(q) and (q - 1) % n == 0
    assert (
        rank((coordinates([int(i == j) for j in range(n)], r, s) for i in range(n)), p)
        == n
    )

    def root(a):
        return next(x for x in range(2, q) if pow(x, a, q) == 1)

    def divide(x, y):
        return x * pow(y, -1, q) % q

    omega, eta = root(r), root(s)
    tests = 0
    for z in range(1, q):
        if pow(z, n, q) == 1:
            continue
        grid = [[(omega**i - eta**j * z) % q for j in range(s)] for i in range(r)]
        for i, row in enumerate(grid):
            assert prod(row) % q == (omega ** (i * s) - z**s) % q
        for j, col in enumerate(zip(*grid)):
            assert prod(col) % q == (1 - (eta**j * z) ** r) % q
        for i, h in combinations(range(r), 2):
            for j, l in combinations(range(s), 2):
                det = (grid[i][j] * grid[h][l] - grid[i][l] * grid[h][j]) % q
                assert det and det == (omega**i - omega**h) * (eta**j - eta**l) * z % q
        y = [
            pow(divide(grid[0][j], grid[1][j]), pow(p, -1, q - 1), q) for j in range(4)
        ]
        for j, v in enumerate(y):
            assert pow(divide(v, y[0]), p, q) == divide(
                grid[0][j] * grid[1][0], grid[1][j] * grid[0][0]
            )
        a, b, c, d = y
        t = divide((a - c) * (b - d), (a - d) * (b - c))
        assert t not in (0, 1) and (1 - t) % q == divide(
            (a - b) * (d - c), (a - d) * (b - c)
        )
        tests += 1
    assert tests == q - 1 - n
    return tests


def orbit_check(r, s, p):
    d = (r - 1) * (s - 1)
    coords = list(product(range(r), range(s)))
    count = 0
    for a, b, c, e in product(range(1, r), range(r), range(1, s), range(s)):
        if (a, b, c, e) == (1, 0, 1, 0):
            continue
        perm = [((a * i + b) % r, (c * j + e) % s) for i, j in coords]
        cols = [rectangles([int(x == y) for x in perm], r, s) for y in coords if all(y)]
        sizes = []
        for lam in range(1, p):
            matrix = [
                [x - lam * (i == j) for i, x in enumerate(col)]
                for j, col in enumerate(cols)
            ]
            sizes.append(d - rank(matrix, p))
        assert max(sizes) <= d // 2
        assert sum(p**x - 1 for x in sizes) <= 2 * (p ** (d // 2) - 1)
        count += 1
    assert count == r * s * d - 1 and 4 * count <= p ** (d // 2) + 1
    return count


if __name__ == "__main__":
    cases = [(3, 5, 7, 31), (3, 7, 11, 43), (5, 7, 11, 71)]
    print(
        sum(field_check(*args) for args in cases),
        "finite field grids and three coordinate ranks",
    )
    print(sum(orbit_check(3, 5, p) for p in (7, 11)), "nonidentity affine actions")
    screen()
