# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the restrictions on 2-descent and endomorphisms of the genus-four Jacobian."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from collections import Counter
from itertools import combinations

from flint import fmpz_mpoly_ctx, fmpz_poly, nmod_mat, nmod_poly

from verify_cover19_reduction import POINT_COUNTS, absolute_simplicity, frobenius


def frobenius_fields():
    """Certify linear disjointness by the minimal degree of a sum of two roots."""
    left, right = (frobenius(POINT_COUNTS[11, w], 11) for w in (4, 7))
    for poly in (left, right):
        absolute_simplicity(poly)
    ring = fmpz_mpoly_ctx.get(("x", "z"), "lex")
    x, z = ring.gens()
    f = sum(int(c) * x**i for i, c in enumerate(left))
    g = sum(int(c) * (z - x) ** i for i, c in enumerate(right))
    resultant = f.resultant(g, "x")
    assert resultant.degrees() == (0, 64)
    sums = fmpz_poly([int(resultant[0, i]) for i in range(65)])
    assert sums.factor()[1] == [(sums, 1)]
    print("The two degree-eight Frobenius fields have tensor product of degree 64, a field.")


def theta_orbits():
    """Determine Frobenius on the 119 odd theta characteristics other than the given one."""
    polynomial = frobenius(POINT_COUNTS[31, 6], 31)
    x = nmod_poly([0, 1], 2)
    assert nmod_poly(list(map(int, polynomial)), 2) == (x + 1) ** 8
    assert int(polynomial(1)) == 663558 and int(polynomial(1)) % 4 == 2

    # A unique fixed line and characteristic polynomial (x+1)^8 give one Jordan block.
    def action(v):
        return v ^ (v >> 1)

    # Encode all nonconstant squarefree linear and quadratic monomials in eight bits of input.
    pairs = list(combinations(range(8), 2))
    values = []
    for v in range(256):
        data = v
        for k, (i, j) in enumerate(pairs, start=8):
            if v & (1 << i) and v & (1 << j):
                data |= 1 << k
        values.append(data)

    equations = []
    for v in range(256):
        difference = values[v] ^ values[action(v)]
        equations.append([(difference >> j) & 1 for j in range(36)])
    kernel, dimension = nmod_mat(equations, 2).nullspace()
    assert dimension == 5
    forms = [0]
    for j in range(dimension):
        basis_vector = sum(int(kernel[i, j]) << i for i in range(36))
        forms += [q ^ basis_vector for q in forms]

    minus_forms = 0
    for q in forms:
        zeros = {v for v in range(256) if (values[v] & q).bit_count() % 2 == 0}
        if len(zeros) != 120:
            continue
        zeros.remove(0)
        assert {action(v) for v in zeros} == zeros
        partition = Counter()
        while zeros:
            v = next(iter(zeros))
            length = 0
            while v in zeros:
                zeros.remove(v)
                length += 1
                v = action(v)
            partition[length] += 1
        assert partition == {1: 1, 2: 1, 4: 1, 8: 14}
        minus_forms += 1
    assert minus_forms == 8
    print("At 31 with sqrt(5)=6, the other 119 odd thetas have cycles 1, 2, 4 and fourteen 8s.")


if __name__ == "__main__":
    theta_orbits()
    frobenius_fields()
