"""Verify the dyadic kernel of the bitangent squareclass map at level 19."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from collections import Counter
from functools import reduce
from itertools import combinations, product

from verify_middle19_valuations import POINTS, SPREAD, binary_basis, compose, cyclic, pairing, spread_group


def reduce_word(x, words):
    for pivot in reversed(words):
        if x & (1 << (pivot.bit_length() - 1)):
            x ^= pivot
    return x


def verify_units():
    # In Z[phi]/8, phi²=phi+1. Hensel lifting detects unit squares modulo 8.
    def multiply(left, right):
        a, b = left
        c, d = right
        return (a * c + b * d) % 8, (a * d + b * c + b * d) % 8

    units = [x for x in product(range(8), repeat=2) if any(i % 2 for i in x)]
    squares = {multiply(x, x) for x in units}
    generators = [(7, 0), (0, 1), (1, 4)]
    assert len(units) == 8 * len(squares)
    for n in range(1, 4):
        assert all(reduce(multiply, v) not in squares for v in combinations(generators, n))


def verify():
    verify_units()
    full = spread_group()
    assert len({action[0] for action in full.values()}) == 9
    block = SPREAD[0]
    stabilizer = sorted(g for g in full if all(g[s] == s for s in block))
    orders = {g: len(cyclic(g)) for g in stabilizer}
    quaternion = [g for g, n in orders.items() if n.bit_count() == 1]
    assert len(stabilizer) == 24
    # The kernel of the action on the nine blocks rotates each triple.
    rotations = [g for g, action in full.items() if action == list(range(9))]
    assert len(rotations) == 3
    r, s = (g for g in rotations if len(cyclic(g)) == 3)
    assert all(compose(r, g) == compose(g, r) for g in stabilizer)
    assert all((x ^ r[x] ^ s[x]) == 0 for x in range(64))
    assert all({i, r[i], s[i]} == line for line in SPREAD for i in line)
    perpendicular = {x for x in range(64) if all(pairing(x, a) == 0 for a in block)}
    assert {r[x] for x in perpendicular} == perpendicular
    # Identify the two matrices in the Lean certificate and check generation.
    def columns(g):
        return tuple(g[1 << i] for i in range(6))

    assert (29, 44, 23, 35, 53, 26) in (columns(r), columns(s))
    generators = [g for g in stabilizer if columns(g) in {(1, 2, 60, 4, 36, 20), (1, 43, 60, 45, 13, 25)}]
    assert len(generators) == 2
    subgroup = set(cyclic(generators[0]))
    todo = list(subgroup)
    for g in todo:
        for h in generators:
            gh = compose(g, h)
            if gh not in subgroup:
                subgroup.add(gh)
                todo.append(gh)
    assert subgroup == set(stabilizer)
    assert Counter(orders[g] for g in quaternion) == {1: 1, 2: 1, 4: 6}
    assert all(compose(g, h) in quaternion for g in quaternion for h in quaternion)
    # An eight-point orbit forces group order divisible by eight. Every subgroup
    # of order eight lies in the displayed eight-element Sylow subgroup.

    words = binary_basis(sum(pairing(1 << j, s) << i for i, s in enumerate(POINTS)) for j in range(6))
    assert len(words) == 6
    for group, quotient_invariants, kernel in ((quaternion, 6, 2), (stabilizer, 4, 0)):
        point_orbits = sorted({tuple(sorted({g[s] for g in group})) for s in POINTS}, key=lambda x: (len(x), x))
        block_orbits = {tuple(sorted({full[g][i] for g in group})) for i in range(9)}
        assert sorted(map(len, point_orbits)) == [1, 1, 1, 8, 8, 8]
        assert sorted(map(len, block_orbits)) == [1, 8]
        fixed = {w for w in range(64) if all(g[w] == w for g in group)}
        assert fixed == block | {0}
        if group == stabilizer:
            assert {w for w in range(64) if all((g[w] ^ w) in fixed for g in group)} == fixed
        # The common kernel of x -> (g x - x mod W)_g is the inverse
        # image in P of (P/W)^G. Each column below is the image of one e_s.
        columns = []
        for i, s in enumerate(POINTS):
            columns.append(
                sum(
                    reduce_word((1 << i) ^ (1 << POINTS.index(g[s])), words) << (27 * j)
                    for j, g in enumerate(group)
                )
            )
        assert len(POINTS) - len(binary_basis(columns)) - len(words) == quotient_invariants
        assert quotient_invariants - len(point_orbits) + (len(fixed).bit_length() - 1) == kernel
        # An unramified class evaluates on one Frobenius per totally ramified field.
        marks = {tuple(pairing(w, orbit[0]) for orbit in point_orbits) for w in fixed}
        assert marks == {(0, 0, 0, a, b, a ^ b) for a in range(2) for b in range(2)}
        print(
            f"Group order {len(group)}, quotient invariants {quotient_invariants}, "
            f"cohomology kernel {kernel}, unramified image rank 2."
        )


if __name__ == "__main__":
    verify()
