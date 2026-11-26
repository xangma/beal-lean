"""Verify the order-six inertia fixed dimension in the global bitangent spread."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from collections import Counter
from itertools import combinations


def quadratic(x):
    a, b, c, d, e, f = [(x >> i) & 1 for i in range(6)]
    return (a * b) ^ (c * d) ^ e ^ (e * f) ^ f


def cycles(action, points):
    remaining = set(points)
    lengths = []
    while remaining:
        start = remaining.pop()
        x, length = action[start], 1
        while x != start:
            remaining.remove(x)
            x, length = action[x], length + 1
        lengths.append(length)
    return sorted(lengths)


def verify():
    singular = [x for x in range(1, 64) if quadratic(x) == 0]
    for w in range(1, 64):
        weight = sum(quadratic(w) ^ quadratic(u) ^ quadratic(w ^ u) for u in singular)
        assert weight == (12 if quadratic(w) else 16)
    lines = [
        frozenset((x, y, x ^ y)) for x, y in combinations(singular, 2) if y < (x ^ y) and (x ^ y) in singular
    ]
    line_index = {line: i for i, line in enumerate(lines)}
    through = {x: [i for i, line in enumerate(lines) if x in line] for x in singular}

    def partitions(points):
        if not points:
            yield frozenset()
            return
        for i in through[min(points)]:
            if lines[i] <= points:
                for rest in partitions(points - lines[i]):
                    yield rest | {i}

    spreads = set(partitions(frozenset(singular)))
    assert (len(singular), len(lines), len(spreads)) == (27, 45, 200)
    # Orthogonal transvections for all nonsingular vectors. Padding permits fast
    # composition of byte permutations via translate. The full isometry group has
    # order 27*16*5*4*3*2, by successively choosing hyperbolic pairs and an anisotropic basis.
    identity = bytes(range(64))
    generators = []
    for v in range(1, 64):
        if quadratic(v):
            generators.append(
                bytes(x ^ v if quadratic(x) ^ quadratic(v) ^ quadratic(x ^ v) else x for x in range(64))
            )
    tables = [g + bytes(192) for g in generators]
    group, seen = [identity], {identity}
    for g in group:
        for table in tables:
            h = g.translate(table)
            if h not in seen:
                seen.add(h)
                group.append(h)
    assert len(group) == 27 * 16 * 5 * 4 * 3 * 2

    def on_lines(g):
        return [line_index[frozenset(g[x] for x in line)] for line in lines]

    gen_lines = [on_lines(g) for g in generators]
    remaining, types = spreads.copy(), {}
    while remaining:
        seed = min(remaining, key=sorted)
        orbit, reached = [seed], {seed}
        for sp in orbit:
            for h in gen_lines:
                new = frozenset(h[i] for i in sp)
                if new not in reached:
                    reached.add(new)
                    orbit.append(new)
        remaining -= reached
        types[len(orbit)] = seed
    assert sorted(types) == [40, 160]
    # The first place over 19 has an 8-cycle on blocks. Only the 40-spread
    # orbit has stabilizer order divisible by eight.
    assert (len(group) // 160) % 8 and (len(group) // 40) % 8 == 0
    spread = types[40]
    counts = Counter()
    for g in group:
        if cycles(g, singular) != [3, 6, 6, 6, 6]:
            continue
        h = on_lines(g)
        if frozenset(h[i] for i in spread) == spread and cycles(h, spread) == [3, 6]:
            counts[sum(g[x] == x for x in range(64))] += 1
    assert counts == {2: 216}
    print("Both spread orbits checked. All 216 matching inertia generators fix exactly two vectors.")


if __name__ == "__main__":
    verify()
