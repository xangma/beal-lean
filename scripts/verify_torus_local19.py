# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Global character cohomology, local Euler polynomials and components of the level-19 torus."""

from flint import fmpq_mat, fmpz_mat, nmod_mat
from verify_canonical19 import check
from verify_incidence_layers19 import SINGULAR_TRIPLES, generated, generators, structure
from verify_middle19 import cycles
from verify_middle19_valuations import IDENTITY, POINTS, compose, cyclic, orbits, spread_group
from verify_torus_units19 import identity, integral_kernel


def rows(values, columns):
    values = list(values)
    return fmpz_mat(values) if values else fmpz_mat(0, columns)


def row_basis(matrix):
    return rows((r for r in matrix.hnf().tolist() if any(r)), matrix.ncols())


def kernel(matrix):
    return rows(integral_kernel(matrix).tolist(), matrix.nrows())


def coordinates(matrix, basis):
    if not basis.nrows():
        check(matrix.is_zero(), "Nonzero element in an empty lattice")
        return fmpz_mat(matrix.nrows(), 0)
    rat = fmpq_mat(matrix * basis.transpose()) * (basis * basis.transpose()).inv()
    result, denominator = rat.numer_denom()
    check(denominator == 1 and result * basis == matrix, "Nonintegral lattice coordinates")
    return result


def factors(matrix):
    smith = matrix.snf()
    return tuple(int(smith[i, i]) for i in range(min(smith.nrows(), smith.ncols())) if abs(smith[i, i]) > 1)


def point_orbits(gens):
    group = generated(gens)
    return sorted({tuple(sorted({g[x] for g in group})) for x in POINTS}, key=lambda x: (len(x), x))


def character_cohomology(actions, lattice):
    """Compute fixed vectors and crossed homomorphisms of the dual lattice modulo three."""

    def character_action(g):
        # If C(g) acts on cocharacter columns, these rows transform by C(g^-1)^t.
        rotated = fmpz_mat([[row[POINTS.index(g[x])] for x in POINTS] for row in lattice.tolist()])
        return coordinates(rotated, lattice)

    kernel3 = [g for g, permutation in actions.items() if permutation == list(range(9))]
    check(len(kernel3) == 3, "Incorrect normal block kernel")
    rotation = character_action(next(g for g in kernel3 if g != IDENTITY))
    check(rotation**2 + rotation + identity(6) == fmpz_mat(6, 6), "Block rotation has fixed characters")
    gens = generators(actions)
    matrices = [nmod_mat(character_action(g).tolist(), 3) for g in gens]
    size = 6 * len(gens)
    slots = [
        nmod_mat([[int(k == 6 * j + i) for k in range(size)] for i in range(6)], 3) for j in range(len(gens))
    ]
    zero = nmod_mat(6, size, 3)
    cocycle = {IDENTITY: zero}
    queue, constraints = [IDENTITY], []
    for g in queue:
        for h, action, slot in zip(gens, matrices, slots, strict=True):
            hg = compose(h, g)
            value = action * cocycle[g] + slot
            if hg not in cocycle:
                cocycle[hg] = value
                queue.append(hg)
            elif value != cocycle[hg]:
                constraints.extend((value - cocycle[hg]).tolist())
    coboundaries = nmod_mat(
        [row for action in matrices for row in (action - nmod_mat(identity(6).tolist(), 3)).tolist()], 3
    )
    check(len(queue) == len(actions) == 1296 and size == 18, "Incomplete Cayley traversal")
    equations = nmod_mat(constraints, 3)
    check(
        equations.rank() == 12 and coboundaries.rank() == 6 and (equations * coboundaries).rank() == 0,
        "Unexpected character cohomology modulo three",
    )


def local_value(lattice, inertia, frobenius, inverse):
    identity6 = identity(6)

    def action(g):
        transformed = fmpz_mat(
            [[row[POINTS.index(inverse[g][s])] for s in POINTS] for row in lattice.tolist()]
        )
        return coordinates(transformed, lattice)

    packets = point_orbits(inertia)
    relations = row_basis(rows((r for t in inertia for r in (action(t) - identity6).tolist()), 6))
    # The map from Lambda_I to permutation coinvariants sums the entries on each inertia orbit.
    sums = fmpz_mat(
        [[sum(row[POINTS.index(s)] for s in part) for part in packets] for row in lattice.tolist()]
    )
    torsion_preimage = row_basis(kernel(sums))
    torsion = factors(coordinates(relations, torsion_preimage))
    F = action(frobenius)
    check(
        (torsion_preimage * (F - identity6)).is_zero()
        or coordinates(torsion_preimage * (F - identity6), relations) * relations
        == torsion_preimage * (F - identity6),
        "Torsion Frobenius action",
    )

    free = row_basis(sums)
    before = [next(j for j, v in enumerate(packets) if inverse[frobenius][u[0]] in v) for u in packets]

    def permute(matrix):
        return rows([[row[j] for j in before] for row in matrix.tolist()], len(packets))

    check(permute(sums) == F * sums, "Incompatible Frobenius action in the permutation lattice")
    free_frob = coordinates(permute(free), free)
    return tuple(map(int, free_frob.charpoly())), torsion


def verify():
    actions = spread_group()
    inverse, dyadic, _, _, _ = structure(actions)
    incidence = fmpz_mat([[int(s in line) for s in POINTS] for line in sorted(SINGULAR_TRIPLES, key=sorted)])
    lattice = kernel(incidence.transpose())
    character_cohomology(actions, lattice)
    square = (1, -2, 1)
    linear = (-1, 1)
    expected = {
        "2": (square, ()),
        "3": (square, (2, 2)),
        "5": ((1, 0, 0, 1, 0, 0, 1), ()),
        "19+": (linear, ()),
        "19-": (linear, (3,)),
    }

    def test(label, inertia, frobenius):
        result = local_value(lattice, inertia, frobenius, inverse)
        check(result == expected[label], f"Local invariants at {label}: {result}")

    test("2", generators(dyadic), IDENTITY)
    # Every order-nine action on a rank-six lattice has characteristic polynomial Phi_9
    # if its cube is the nontrivial scalar rotation.
    rotations = {g for g, p in actions.items() if p == list(range(9)) and g != IDENTITY}
    fifth = [g for g in actions if cycles(g, POINTS) == [9] * 3]
    check(fifth and all(cyclic(g)[3] in rotations for g in fifth), "Frobenius at 5")
    test("5", [], fifth[0])
    specifications = [
        ("3", 9, [1] * 3 + [2] * 12, [1] * 3 + [4] * 6, [1, 4, 4], 3),
        ("19+", 19, [1, 2, 8, 8, 8], [1, 2, 8, 16], [1, 8], 2),
        ("19-", 19, [3] + [6] * 4, [3] + [6] * 4, [3, 6], 1),
    ]
    for label, q, inertia, point_degrees, block_degrees, expected_count in specifications:
        candidates = {g for g in actions if cycles(g, POINTS) == inertia}
        count = 0
        while candidates:
            t = min(candidates)
            powers = cyclic(t)
            tq = powers[q % len(powers)]
            frobs = set()
            for g in actions:
                candidates.discard(compose(compose(g, t), inverse[g]))
                if compose(g, t) == compose(tq, g):
                    frobs.add(g)
            while frobs:
                f = min(frobs)
                frobs.difference_update(compose(f, h) for h in powers)
                if sorted(map(len, orbits(POINTS, t, f))) != point_degrees:
                    continue
                if sorted(map(len, orbits(range(9), actions[t], actions[f]))) != block_degrees:
                    continue
                test(label, [t], f)
                count += 1
        check(count == expected_count, "Missing compatible inertia and Frobenius pairs")
    print("Verified local Euler polynomials and compact/parahoric indices 1, 4, 1, 1, 3.")
    print("The character module modulo three has no fixed vectors and all its cocycles are coboundaries.")


if __name__ == "__main__":
    verify()
