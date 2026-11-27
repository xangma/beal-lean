"""Verify the cubic twists, incidence composition factors and local lifting tests for the exponent-19 descent."""

from itertools import combinations

from verify_dyadic19_kernel import reduce_word
from verify_middle19 import cycles
from verify_middle19_valuations import (
    IDENTITY,
    POINTS,
    SPREAD,
    binary_basis,
    compose,
    cyclic,
    orbits,
    pairing,
    spread_group,
)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def generated(gens):
    queue = [IDENTITY]
    seen = {IDENTITY}
    for g in queue:
        for h in gens:
            gh = compose(g, h)
            if gh not in seen:
                seen.add(gh)
                queue.append(gh)
    return seen


def generators(elements):
    result, seen = [], {IDENTITY}
    for g in sorted(elements):
        if g not in seen:
            result.append(g)
            seen = generated(result)
    return result


def derived(group, inverse):
    commutators = [
        compose(compose(a, b), compose(inverse[a], inverse[b])) for a, b in combinations(generators(group), 2)
    ]
    conjugates = {compose(compose(g, c), inverse[g]) for g in group for c in commutators}
    return generated(generators(conjugates))


def mask(point_set):
    return sum(1 << POINTS.index(s) for s in point_set)


def structure(actions):
    """Identify the block rotation and construct a twisting automorphism of the spread stabilizer."""
    group = set(actions)
    inverse = {g: bytes(g.index(i) for i in range(64)) for g in group}
    sequence = [group]
    while len(sequence[-1]) > 1:
        sequence.append(derived(sequence[-1], inverse))
    check([len(g) for g in sequence] == [1296, 648, 216, 54, 27, 3, 1], "Derived orders")
    heisenberg, centre = sequence[4:6]
    check(
        {g for g in heisenberg if all(compose(g, h) == compose(h, g) for h in heisenberg)} == centre,
        "Heisenberg centre",
    )
    check(all(len(cyclic(g)) == 3 for g in heisenberg - {IDENTITY}), "Heisenberg exponent")
    check({g for g in group if actions[g] == list(range(9))} == centre, "Block kernel")

    lines = {frozenset(cyclic(g)) for g in heisenberg - centre}
    line = next(iter(lines))

    def conjugate(g):
        return frozenset(compose(compose(g, x), inverse[g]) for x in line)

    normalizer = {g for g in group if conjugate(g) == line}
    check({conjugate(g) for g in group} == lines and len(lines) == 12, "Noncentral line conjugacy")
    check((len(normalizer), len(normalizer & heisenberg)) == (108, 9), "Noncentral line normalizers")
    point_orbits = {frozenset(g[x] for g in group) for x in range(1, 64)}
    check(frozenset(POINTS) in point_orbits and sorted(map(len, point_orbits)) == [27, 36], "Irreducibility")

    point = POINTS[0]
    stabilizer = {g for g in group if g[point] == point}
    z = min(centre - {IDENTITY})
    oriented = {g for g in stabilizer if compose(g, z) == compose(z, g)}
    quaternion = derived(oriented, inverse)
    check((len(stabilizer), len(oriented), len(quaternion)) == (48, 24, 8), "Point stabilizers")
    check(
        oriented == {g for g in group if all(g[s] == s for s in next(b for b in SPREAD if point in b))},
        "Pointwise block stabilizer",
    )
    check(sorted(len(cyclic(x)) for x in quaternion) == [1, 2] + [4] * 6, "Quaternion subgroup")
    t = min(g for g in oriented - quaternion if len(cyclic(g)) == 3)
    u = min(stabilizer - oriented)
    check(compose(u, u) in quaternion, "Reflection modulo the quaternion subgroup")
    quotient = {
        compose(compose(r, s), q): j
        for j, r in enumerate(cyclic(t))
        for s in (IDENTITY, u)
        for q in quaternion
    }
    check(set(quotient) == stabilizer, "Six cubic rotation/reflection cosets")
    c = {compose(h, p): v for h in heisenberg for p, v in quotient.items()}
    check(set(c) == group and len(heisenberg & stabilizer) == 1, "Semidirect product")
    powers = cyclic(z)

    def twist(g, k):
        return compose(powers[(k * c[g]) % 3], g)

    simple_generators = generators(group)
    check(
        all(
            compose(twist(g, 1), twist(b, 1)) == twist(compose(g, b), 1)
            for g in group
            for b in simple_generators
        ),
        "Central twist homomorphism",
    )
    check(
        len({twist(g, 1) for g in group}) == len(group)
        and all(twist(twist(twist(g, 1), 1), 1) == g for g in group),
        "Cubic twisting automorphism",
    )
    return inverse, oriented, quaternion, twist, t


def layers(actions, twist, tame):
    """Identify the middle quotient by its Brauer character at every odd-order element."""
    words = [sum(pairing(1 << i, p) << j for j, p in enumerate(POINTS)) for i in range(6)]
    singular = set(POINTS)
    triples = {frozenset((s, t, s ^ t)) for s, t in combinations(POINTS, 2) if not pairing(s, t)}
    residual = [mask(line) for line in triples - set(SPREAD)]
    block = [mask(line) for line in SPREAD]
    basis = [(min(line), x) for line in SPREAD for x in line if x != min(line)]
    check(len(binary_basis(words)) == 6 and len(binary_basis(residual + block)) == 21, "Incidence kernel")
    check(
        all(not ((w & line).bit_count() % 2) for w in words for line in residual + block),
        "W in incidence kernel",
    )

    def dot_image(w):
        a = 0
        for line in residual:
            if (w & line).bit_count() % 2:
                a ^= line
        return a

    for a, b in basis:
        check(
            dot_image(mask([a, b])) == sum(pairing(a ^ b, s) << i for i, s in enumerate(POINTS)),
            "j^T j equals evaluation of the point sum",
        )
    check(len(binary_basis([a ^ b for a, b in basis])) == 6, "Point-sum surjectivity")

    def brauer(g):
        order = len(cyclic(g))
        fixed = sum(g[x] == x for x in range(64)).bit_length() - 1
        if order == 9:
            # The irreducible factor of x^9-1 for primitive ninth roots has degree six.
            check(not fixed, "Primitive ninth roots")
            return 0
        check(order in (1, 3), "Unexpected odd order")
        return (3 * fixed - 6) // 2

    odd = [g for g in actions if len(cyclic(g)) % 2]
    check(len(odd) == 243, "Odd-order elements")
    for g in odd:
        chi = sum(g[i] == i for i in singular) - sum(i == j for i, j in enumerate(actions[g]))
        check(chi == 2 * brauer(g) + brauer(twist(g, 1)), "Middle Brauer character")
    check([brauer(twist(tame, k)) for k in range(3)] == [3, 0, -3], "Distinct tame characters")
    return binary_basis(words), basis


def exceptional_places(actions, inverse, oriented, wild, twist, words, basis):
    def verify_lift(gens):
        # Kernel of the columns (g-1)n modulo W, carrying their point sums π(n).
        pivots = {}
        invariant_image = []
        for a, b in basis:
            w = mask([a, b])
            col = sum(reduce_word(w ^ mask([g[a], g[b]]), words) << (27 * i) for i, g in enumerate(gens))
            v = a ^ b
            while col:
                key = col.bit_length()
                if key not in pivots:
                    pivots[key] = (col, v)
                    break
                c, s = pivots[key]
                col ^= c
                v ^= s
            if not col:
                invariant_image.append(v)
        fixed = [x for x in range(64) if all(g[x] == x for g in gens)]
        rank = len(binary_basis(invariant_image))
        check(
            len(fixed) == 1 << rank and all(x in fixed for x in invariant_image),
            "Nonzero local connecting map",
        )
        return rank

    check(verify_lift(generators(oriented)) == 2, "Dyadic invariants")
    real = [
        g
        for g in actions
        if len(cyclic(g)) == 2
        and cycles(g, POINTS) == [1] * 3 + [2] * 12
        and cycles(actions[g], range(9)) == [1] * 3 + [2] * 3
    ]
    check(len(real) == 108 and all(verify_lift([g]) == 3 for g in real), "Real invariants")
    for k in (1, 2):

        def orbit_sizes(subgroup):
            return sorted(map(len, {frozenset(twist(g, k)[s] for g in subgroup) for s in POINTS}))

        check(
            orbit_sizes(oriented) == [3, 24] and orbit_sizes(wild) == [1] * 3 + [8] * 3,
            "Dyadic cubic ramification",
        )
        check(
            all(cycles(twist(g, k), POINTS) == cycles(g, POINTS) for g in real), "Real conjugation in twists"
        )
    specs = [
        (9, [1] * 3 + [2] * 12, [1] * 3 + [4] * 6, [1, 4, 4], 2, 3),
        (19, [1, 2, 8, 8, 8], [1, 2, 8, 16], [1, 8], 1, 2),
        (19, [3] + [6] * 4, [3] + [6] * 4, [3, 6], 1, 1),
    ]
    for q, inertia, pts, blocks, dimension, expected in specs:
        candidates = {g for g in actions if cycles(g, POINTS) == inertia}
        count = 0
        while candidates:
            t = min(candidates)
            ts = cyclic(t)
            tq = ts[q % len(ts)]
            frobenius = set()
            for g in actions:
                candidates.discard(compose(compose(g, t), inverse[g]))
                if compose(g, t) == compose(tq, g):
                    frobenius.add(g)
            while frobenius:
                f = min(frobenius)
                frobenius.difference_update(compose(f, h) for h in ts)
                if sorted(map(len, orbits(POINTS, t, f))) != pts:
                    continue
                if sorted(map(len, orbits(range(9), actions[t], actions[f]))) != blocks:
                    continue
                check(verify_lift([t, f]) == dimension, "Odd invariants")
                check(all(cycles(twist(t, k), POINTS) == inertia for k in (1, 2)), "Tame twist exponents")
                count += 1
        check(count == expected, "Number of compatible local pairs")


def main():
    actions = spread_group()
    inverse, oriented, wild, twist, tame = structure(actions)
    words, basis = layers(actions, twist, tame)
    exceptional_places(actions, inverse, oriented, wild, twist, words, basis)
    print("Verified the order-27 Heisenberg subgroup, central twists and index obstruction.")
    print("Verified j^T j = evaluation after point-sum on N and layers W, W_1, W.")
    print(
        "Verified vanishing of the exceptional local boundary, and dyadic tame excess of both twisted cubics."
    )


if __name__ == "__main__":
    main()
