# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check good reductions, geometric simplicity and the cusp difference at level 31."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path

from flint import nmod_mat, nmod_mpoly_ctx, nmod_poly

from verify_cover19 import primitive_norm
from verify_cover19_reduction import (
    absolute_simplicity, check, check_off_branch_nodes, count_points, frobenius, ramification,
)

P = 11
# Label a component by the nonzero root W at the width-one cusp.
COUNTS = {3: (14, 126, 1208, 14906, 162274, 1778094),
          4: (10, 138, 1192, 14742, 161500, 1775214)}
PARTITIONS = ((1, 1) + (5,) * 6, (1, 1) + (3,) * 10, (1, 31))


def horizontal_models(archive):
    norm = primitive_norm(archive, level=31)
    ctx = nmod_mpoly_ctx.get(("Y", "s"), P, "lex")
    plane = ctx.from_dict({(j, i): int(c) % P for j, row in enumerate(norm)
                           for i, c in enumerate(row) if c % P})
    vertical = ctx.gen(1) - 1
    quotient, rest = divmod(plane, vertical**12)
    check(not rest, "Vertical component at s=1")
    factors = quotient.factor()[1]
    check(len(factors) == 2 and all(f.degrees() == (32, 58) and e == 1 for f, e in factors),
          "Two reduced horizontal components")
    components = {}
    for f, _ in factors:
        root = -int(f[(31, 48)]) * pow(int(f[(32, 38)]), -1, P) % P
        coefficients = [[int(f[(j, i)]) for i in range(59)] for j in range(33)]
        check_off_branch_nodes(f, [nmod_poly(row, P) for row in coefficients], P)
        components[root] = coefficients
    check(components.keys() == COUNTS.keys(), "Width-one cusps distinguish the components")
    return components


def reduction_data(item):
    root, coefficients = item
    rows = [nmod_poly(row, P) for row in coefficients]
    ramification(rows, P, PARTITIONS)
    degree = len(rows) - 1
    euler = 2 * degree - sum(degree - len(part) for part in PARTITIONS)
    check(euler == -10, "Riemann–Hurwitz genus of the normalization")
    counts = tuple(count_points(rows, n, P) for n in range(1, 7))
    check(counts == COUNTS[root], f"Normalized point counts at W={root}")
    poly = frobenius(counts, P)
    absolute_simplicity(poly)
    print(f"W={root}, counts {counts}, geometrically simple, Jacobian order {poly(1)}.", flush=True)
    return int(poly(1))


def canonical_forms(terms):
    """Extract the smooth differentials inside the plane dualizing space by Cartier."""
    monomials = [(i, j) for i in range(1, 58) for j in range(1, 32)]
    index = {pair: k for k, pair in enumerate(monomials)}
    plane = nmod_mpoly_ctx.get(("s", "Y"), P).from_dict(terms)
    grouped = {}
    for (a, b), c in (plane**(P - 1)).to_dict().items():
        grouped.setdefault((a % P, b % P), []).append((a, b, int(c)))
    size = len(monomials)
    cartier = nmod_mat(size, size, P)
    for column, (u, v) in enumerate(monomials):
        for a, b, c in grouped.get((-u % P, -v % P), ()):
            row = index.get(((a + u) // P, (b + v) // P))
            if row is not None:
                cartier[row, column] = c

    quadratic = nmod_poly([9, 0, 1], P)
    quartic = nmod_poly([2, 1, 6, 2, 1], P)
    weil = nmod_poly(list(frobenius(COUNTS[3], P)), P)
    check(weil == nmod_poly([0, 1], P)**6 * quadratic * quartic
          and quadratic.gcd(quartic).degree() == 0, "Smooth Hasse–Witt polynomial")
    identity = nmod_mat(size, size, P)
    for k in range(size):
        identity[k, k] = 1
    square = cartier * cartier
    operators = (square + 9*identity, square*square + 2*square*cartier + 6*square + cartier + 2*identity)
    sections = []
    for operator, expected in zip(operators, (2, 4)):
        kernel, dim = operator.nullspace()
        check(dim == expected, "Cartier kernel dimension")
        for k in range(dim):
            sections.append([(i-1, j-1, int(kernel[h, k])) for h, (i, j) in enumerate(monomials)
                             if kernel[h, k]])
    return sections


def cusp_jets(terms, forms, width, precision):
    """Expand residues in the smooth charts s=W^b/u^width, Y=W/u^10."""
    b, weight, root = (0, 358, 3) if width == 1 else (3, 1798, 4)
    by_power = {}
    for (i, j), c in terms.items():
        shift = weight - width*i - 10*j
        check(shift >= 0, "Integral cusp chart")
        if shift < precision:
            by_power.setdefault(b*i + j, nmod_poly([], P))[shift] = c
    zero = nmod_poly([], P)
    special = nmod_poly([int(by_power.get(k, zero)[0]) for k in range(max(by_power) + 1)], P)
    check([(int(r), m) for r, m in special.roots() if r] == [(root, 1)], "Simple nonzero cusp root")

    def evaluate(coefficients, w, n):
        result = zero
        for k in range(max(coefficients), -1, -1):
            result = (result*w + coefficients.get(k, zero)).truncate(n)
        return result

    derivative = {k-1: f*k for k, f in by_power.items() if k % P}
    w = nmod_poly([root], P)
    n = 1
    while n < precision:
        n = min(2*n, precision)
        inverse = evaluate(derivative, w, n).inverse_series_trunc(n)
        w = (w - evaluate(by_power, w, n)*inverse).truncate(n)
    check(not evaluate(by_power, w, precision), "Hensel expansion at cusp")
    powers = [nmod_poly([1], P)]
    for _ in range(max(b*i + j for form in forms for i, j, _ in form)):
        powers.append((powers[-1]*w).truncate(precision))
    jets = []
    for form in forms:
        result = zero
        for i, j, c in form:
            # A common unit from the residue formula trivializes the canonical bundle.
            shift = weight - width - 11 - width*i - 10*j
            check(shift >= 0, "Integral canonical section")
            if shift < precision:
                result += c*powers[b*i + j].left_shift(shift)
        jets.append(result.truncate(precision))
    return jets


def coefficients(f, n):
    return [int(f[i]) for i in range(n)]


def products(forms, indices, n):
    section = nmod_poly([1], P)
    for i in indices:
        section = (section*forms[i]).truncate(n)
    return coefficients(section, n)


def vanishing_space(jets, at_o):
    kernel, dim = nmod_mat(jets, P).transpose().nullspace()
    check(dim == 13, "Dimension of sections vanishing to order 32")
    combinations = nmod_mat([[kernel[i, j] for i in range(kernel.nrows())] for j in range(dim)], P)
    return [nmod_poly(row, P) for row in (combinations*at_o).tolist()]


def cusp_minor(rows):
    terms = {(i, j): c for j, row in enumerate(rows) for i, c in enumerate(row) if c}
    forms = canonical_forms(terms)
    at_o = cusp_jets(terms, forms, 1, 101)
    at_r = cusp_jets(terms, forms, 31, 32)
    check(nmod_mat([coefficients(f, 6) for f in at_o], P).rank() == 6, "Ordinary gap sequence at O")
    sections = [products(at_o, indices, 101) + products(at_r, indices, 32)
                for indices in combinations_with_replacement(range(6), 5)]
    basis, rank = nmod_mat(sections, P).rref()
    check(rank == 45, "Fifth canonical system")
    rows = basis.tolist()[:rank]
    at_o = nmod_mat([row[:101] for row in rows], P)
    v_o = vanishing_space([row[:32] for row in rows], at_o)
    v_r = vanishing_space([row[101:] for row in rows], at_o)
    for first, second in combinations(v_o, 2):
        matrix = nmod_mat([coefficients(f*g, 101) for f in (first, second) for g in v_r], P)
        reduced, rank = matrix.rref()
        if rank == 26:
            pivots = [next(j for j in range(101) if reduced[i, j]) for i in range(rank)]
            minor = nmod_mat([[matrix[i, j] for j in pivots] for i in range(rank)], P)
            check(minor.det() != 0, "Independent product sections")
            return minor
    raise ArithmeticError("No independent pair in the product test")


def write_lean_minor(path, minor):
    def literal(matrix):
        return "!![" + ";\n".join(",".join(str(int(c)) for c in row) for row in matrix.tolist()) + "]"

    path.write_text("import Mathlib.LinearAlgebra.Matrix.Notation\nimport Mathlib.Algebra.Field.ZMod\n"
                    "set_option maxRecDepth 32768\nset_option maxHeartbeats 16000000\n"
                    f"def jets : Matrix (Fin 26) (Fin 26) (ZMod 11) := {literal(minor)}\n"
                    f"def leftInverse : Matrix (Fin 26) (Fin 26) (ZMod 11) := {literal(minor.inv())}\n"
                    "theorem verifiedCuspMinor : leftInverse * jets = 1 := by decide +kernel\n"
                    "#print axioms verifiedCuspMinor\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Milio's PolQ5Gundlach-31.tar.gz")
    parser.add_argument("--lean-minor", type=Path, help="Write the rank certificate as a Lean theorem")
    args = parser.parse_args()
    models = horizontal_models(args.archive)
    with ProcessPoolExecutor(max_workers=2) as pool:
        orders = list(pool.map(reduction_data, models.items()))
    check(sorted(orders) == [1527712, 2108160] and gcd(*orders) == 32, "Global torsion bound")
    minor = cusp_minor(models[3])
    print(f"32[O-R] survives reduction: product rank 26, minor determinant {minor.det()} modulo 11.")
    if args.lean_minor is not None:
        write_lean_minor(args.lean_minor, minor)
