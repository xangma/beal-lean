"""Verify exceptional odd-place valuation restrictions on the 27 squareclass coordinates."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from functools import reduce
from itertools import product
from operator import xor

from verify_middle19 import cycles, quadratic

POINTS = tuple(i for i in range(1, 64) if quadratic(i) == 0)
# The two entries generate a totally singular plane. The stabilizer order below
# explicitly puts this representative in the global orbit of 40 spreads.
SPREAD = tuple(
    frozenset((x, y, x ^ y))
    for x, y in ((1, 28), (2, 44), (4, 19), (5, 10), (6, 59), (8, 35), (9, 55), (27, 39), (30, 45))
)
IDENTITY = bytes(range(64))


def binary_basis(rows):
    """Highest pivots first, so retaining rows of length <=k eliminates all later columns."""
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return [pivots[j] for j in sorted(pivots)]


def pairing(x, y):
    return quadratic(x) ^ quadratic(y) ^ quadratic(x ^ y)


def compose(g, h):
    return h.translate(g + bytes(192))


def cyclic(g):
    powers = [IDENTITY]
    x = g
    while x != IDENTITY:
        powers.append(x)
        x = compose(g, x)
    return powers


def spread_group():
    generators = [bytes(x ^ v if pairing(x, v) else x for x in range(64)) for v in range(1, 64) if quadratic(v)]
    group, seen = [IDENTITY], {IDENTITY}
    for g in group:
        for h in generators:
            x = compose(h, g)
            if x not in seen:
                seen.add(x)
                group.append(x)
    assert len(group) == 51840 and set.union(*(set(line) for line in SPREAD)) == set(POINTS)
    lines = {line: i for i, line in enumerate(SPREAD)}
    result = {}
    for g in group:
        action = [frozenset(g[x] for x in line) for line in SPREAD]
        if all(line in lines for line in action):
            result[g] = [lines[line] for line in action]
    assert len(result) == 1296
    return result


def orbits(points, t, f):
    unseen, result = set(points), []
    while unseen:
        s = min(unseen)
        part = [s]
        unseen.remove(s)
        for x in part:
            for y in (t[x], f[x]):
                if y in unseen:
                    part.append(y)
                    unseen.remove(y)
        result.append(part)
    return result


def tame_values(t, f, q, parts):
    # c(t)=a, c(f)=b. The relation ftf^-1=t^q gives
    # b + t^q b = (1+...+t^(q-1))a + f a.
    ts, fs = cyclic(t), cyclic(f)

    def norm(n, a):
        return reduce(xor, (ts[i % len(ts)][a] for i in range(n)), 0)

    tq = ts[q % len(ts)]
    packets = []
    for part in parts:
        s = part[0]
        e = len({h[s] for h in ts})
        degree = len(part) // e
        # t^e and t^k f^degree are inertia and Frobenius for this point field.
        fsd = fs[degree % len(fs)][s]
        k = next(i for i in range(e) if ts[i][fsd] == s)
        packets.append((s, e, degree, k))
    images, valuations, unramified = set(), set(), set()
    for a, b in product(range(64), repeat=2):
        if b ^ tq[b] != norm(q, a) ^ f[a]:
            continue
        v = u = 0
        for i, (s, e, degree, k) in enumerate(packets):
            value_f = reduce(xor, (fs[j % len(fs)][b] for j in range(degree)), 0)
            v |= pairing(norm(e, a), s) << i
            u |= pairing(norm(k, a) ^ ts[k][value_f], s) << i
        images.add((v, u))
        valuations.add(v)
        if a == 0:
            unramified.add(u)
    return images, valuations, unramified


def verify():
    group = spread_group()
    specs = [
        (9, [1] * 3 + [2] * 12, [1] * 3 + [4] * 6, [1, 4, 4], (16, 1, 4)),
        (19, [1, 2, 8, 8, 8], [1, 2, 8, 16], [1, 8], (2, 2, 1)),
        (19, [3] + [6] * 4, [3] + [6] * 4, [3, 6], (4, 2, 2)),
    ]
    for q, inertia, point_degrees, block_degrees, expected in specs:
        candidates = {t for t in group if cycles(t, POINTS) == inertia}
        checked = 0
        while candidates:
            t = min(candidates)
            ts = cyclic(t)
            tq = ts[q % len(ts)]
            frobs = set()
            for f in group:
                f_inv = bytes(f.index(i) for i in range(64))
                candidates.discard(compose(compose(f, t), f_inv))
                if compose(f, t) == compose(tq, f):
                    frobs.add(f)
            while frobs:
                f = min(frobs)
                frobs.difference_update(compose(f, i) for i in ts)
                parts = orbits(POINTS, t, f)
                blocks = orbits(range(9), group[t], group[f])
                if sorted(map(len, parts)) != point_degrees or sorted(map(len, blocks)) != block_degrees:
                    continue
                image, vals, ur = tame_values(t, f, q, parts)
                assert (len(image), len(vals), len(ur)) == expected
                for v in vals - {0}:
                    support = [part for i, part in enumerate(parts) if v >> i & 1]
                    if point_degrees == [1, 2, 8, 16]:
                        assert sorted(map(len, support)) == [1, 2]
                    else:
                        assert sorted(map(len, support)) == [6, 6]
                        six_blocks = next(o for o in blocks if len(o) == 6)
                        allowed = set.union(*(set(SPREAD[i]) for i in six_blocks))
                        assert all(set(part) <= allowed for part in support)
                checked += 1
        assert checked
        print(
            f"Verified orbit degrees {point_degrees}, image/valuation/unramified ranks "
            f"{tuple(n.bit_length() - 1 for n in expected)}."
        )


if __name__ == "__main__":
    verify()
