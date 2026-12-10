# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the exponent-19 norm-torus units, their square roots and their log covolume."""

import argparse
import json
import subprocess
from functools import reduce
from math import prod
from operator import xor
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import acb_mat, acb_poly, arb, arb_mat, ctx, fmpq_mat, fmpq_poly, fmpz, fmpz_mat, nmod_poly
from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_dyadic19_adjoint import reference_basis_map
from verify_middle19_incidence import conjugate_models, read_data
from verify_norm_units19 import unit_relations


def identity(n):
    return fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])


def log_matrix(values):
    return arb_mat([[abs(z).log() for z in row] for row in values.tolist()])


def integral_kernel(matrix):
    h, transform = matrix.hnf(transform=True)
    return fmpz_mat([v for v, r in zip(transform.tolist(), h.tolist(), strict=True) if not any(r)])


def real_lattice(model, lines):
    incidence = fmpz_mat([[int(i in line) for i in range(27)] for line in lines])
    smith = incidence.snf()
    check([smith[i, i] for i in range(27)] == [1]*21 + [0]*6, "Disconnected common norm kernel")
    lattice = integral_kernel(incidence.transpose())
    conjugation = []
    for z in model.compact:
        (j,) = [j for j, w in enumerate(model.compact) if (z.conjugate() - w).contains(0)]
        conjugation.append(j)
    reflected = fmpz_mat([[row[j] for j in conjugation] for row in lattice.tolist()])
    action = fmpq_mat(reflected * lattice.transpose()) * (lattice * lattice.transpose()).inv()
    involution, denominator = action.numer_denom()
    check(denominator == 1 and involution*lattice == reflected and involution**2 == identity(6),
          "Invalid conjugation action on cocharacters")
    fixed = integral_kernel(involution - identity(6))
    characters = integral_kernel(involution.transpose() - identity(6))
    embedded = fixed * lattice
    gram = (embedded * embedded.transpose()).det()
    pairing = abs((fixed * characters.transpose()).det())
    check((fixed.nrows(), gram, pairing) == (3, 5184, 8), "Incorrect archimedean normalization")
    for sign in (1, -1):
        image = (involution + sign*identity(6)).snf()
        check([image[i, i] for i in range(6)] == [1]*3 + [0]*3,
              "Nonprimitive real norm or coboundary lattice")
    return 18*identity(27) - 3*incidence.transpose()*incidence + fmpz_mat([[1]*27]*27)


def residue_words(polys, modulus, probes):
    check(len(probes) == len(set(map(tuple, probes))) == 30, "Expected 30 distinct unit probes")
    words = [0]*len(polys)
    for k, (p, r) in enumerate(probes):
        f = nmod_poly([int(a) for a in modulus.numer()], p)
        check(fmpz(p).is_prime() and f(r) == 0 and f.derivative()(r) != 0, "Invalid simple residue")
        for i, poly in enumerate(polys):
            numerator = nmod_poly([int(a) for a in poly.numer()], p)
            value = int(numerator(r))*pow(int(poly.denom()), -1, p) % p
            symbol = pow(value, (p-1)//2, p)
            check(symbol in (1, p-1), "Zero unit residue")
            words[i] |= int(symbol == p-1) << k
    return words


def zero_masks(words):
    return [m for m in range(1, 64) if not reduce(xor, (w for j, w in enumerate(words) if m >> j & 1), 0)]


def lean_products(lean, projected, saturated):
    source = f"""import Init

def zeroProducts (w : List Nat) : List Nat :=
  (List.range 64).filter (fun m => (1 ≤ m) && ((List.range 6).foldl
    (fun s i => if m.testBit i then s ^^^ w[i]! else s) 0 == 0))

theorem torusSquareProducts :
    zeroProducts {projected} = [31, 42, 53] ∧ zeroProducts {saturated} = [] := by
  decide +kernel
"""
    with TemporaryDirectory() as directory:
        path = Path(directory) / "TorusSquares.lean"
        path.write_text(source)
        subprocess.run([lean, "-j1", str(path)], check=True)


def divisor_kernel(gp, rows):
    # A pivot minor at 2 gives a rational graph [-X^t | I]. HNF of the
    # columns of its denominator-cleared matrix makes its row lattice primitive.
    program = """
torus_kernel(D) = {
  my(C=Set(matindexrank(Mod(1,2)*D)[2]), J=setminus([1..matsize(D)[2]],C));
  if(#C!=614 || #J!=86,error("Incorrect divisor rank"));
  my(X=matsolve(vecextract(D,C),vecextract(D,J)), d=denominator(X), Z=-(d*X)~);
  my(H=mathnfmodid(Z,d), V=matsolve(H,concat(Z,d*matid(#J))));
  V=vecextract(V,vecsort(concat(Vec(C),J),,1));
  if(denominator(V)!=1 || V*D~!=matrix(86,614),error("Invalid integral divisor kernel"));
  for(i=1,86,print("KERNEL ",Vec(V[i,])));
};
{my(D=matrix(614,700));for(i=1,#torusrows,foreach(torusrows[i],b,D[b[1]+1,i]=b[2]));torus_kernel(D);}
"""
    source = "torusrows=" + json.dumps([row for row, _, _ in rows]) + ";\n" + program
    process = subprocess.run([gp, "-fq", "-s", "240000000"], input=source, text=True, capture_output=True)
    kernel = [json.loads(line[7:]) for line in process.stdout.splitlines() if line.startswith("KERNEL ")]
    check(process.returncode == 0 and len(kernel) == 86 and all(len(r) == 700 for r in kernel),
          f"Incomplete divisor kernel. {process.stderr[-400:]}")
    return fmpz_mat(kernel)


def check_projection(gp, source, witness, polynomial, models, projectors, basis_logs):
    rows, _ = unit_relations(gp, witness)
    kernel = divisor_kernel(gp, rows)
    # The last 113 atoms come from F and their projections are identically one.
    projected = []
    basis_polys = [acb_poly(polynomial(row)) for row in identity(54).tolist()]
    for model, projector in zip(models, projectors, strict=True):
        embeddings = acb_mat([[f(z) for z in model.compact] for f in basis_polys])
        projected.append(log_matrix(fmpz_mat(source["elements"])*embeddings)*projector)
    logs = arb_mat([left + right for left, right in zip(projected[0].tolist(), projected[1].tolist(), strict=True)])
    products = fmpz_mat([row[:587] for row in kernel.tolist()])*logs
    coordinates = products*basis_logs.transpose()*(basis_logs*basis_logs.transpose()).inv()
    rows = [[c.unique_fmpz() for c in r] for r in coordinates.tolist()]
    check(all(c is not None for r in rows for c in r), "Projected-unit coordinates were not isolated")
    coords = fmpz_mat(rows)
    # A unit this close in log modulus to 1 at all embeddings has |N(u²-1)|<1.
    check(all(abs(c) < arb(1)/4096 for c in (products - coords*basis_logs).entries()),
          "Projected-unit relation exceeds the integrality bound")
    check(coords.hnf().tolist() == identity(6).tolist() + [[0]*6]*80, "Units do not generate the projected image")


def verify(gp, lean):
    source, witness, units = [json.loads((DATA / name).read_text()) for name in
                              ("StrictClassSpan19.json", "NormUnit19.json", "TorusUnits19.json")]
    basis, roots = units["projected_basis"], units["square_roots"]
    check(len(basis) == 6 and [r["mask"] for r in roots] == [31, 42], "Invalid unit basis or root masks")
    vectors = basis + [r["coordinates"] for r in roots] + units["enlarged_basis"]
    check(len(vectors) == 14, "Expected six enlarged units")
    check(all(len(v) == 54 and all(type(n) is int for n in v) for v in vectors), "Invalid integral coordinates")
    polynomial = reference_basis_map(source)
    polys = [polynomial(v) for v in vectors]
    data = read_data()
    modulus = fmpq_poly(data[-1]["polynomial"])
    for j, root in enumerate(roots):
        target = fmpq_poly([1])
        for i, u in enumerate(polys[:6]):
            if root["mask"] >> i & 1:
                target = target*u % modulus
        check(polys[6+j]**2 % modulus == target, "Incorrect square root in E")
    words = residue_words(polys, modulus, witness["unit_probes"])
    saturated = [6, 1, 2, 3, 4, 7]
    new_words = [words[i] for i in saturated]
    check(zero_masks(words[:6]) == [31, 42, 53] and zero_masks(new_words) == [], "Wrong square products")
    change = fmpz_mat(units["old_in_enlarged"])
    check(change.nrows() == change.ncols() == 6 and abs(change.det()) == 3**7,
          "Wrong index for the enlarged subgroup")
    for i, exponents in zip(saturated, change.tolist(), strict=True):
        left, right = polys[i], fmpq_poly([1])
        for u, e in zip(polys[8:], map(int, exponents), strict=True):
            if e < 0:
                left = left * (u**(-e) % modulus) % modulus
            elif e > 0:
                right = right * (u**e % modulus) % modulus
        check(left == right, "Failed exact relation between the two unit bases")
    if lean:
        lean_products(lean, words[:6], new_words)

    with ctx.workprec(12000):
        models = conjugate_models(data)
    with ctx.workprec(1536):
        evaluated, projectors = [], []
        for model in models:
            lines = [t for t, _ in model.spread + model.residual]
            projectors.append(real_lattice(model, lines))
            values = [[f(z) for z in model.compact] for f in map(acb_poly, polys)]
            # Each difference is integral and its conjugates run over these same checks.
            check(all(abs(prod(row[i] for i in t)-1) < 1 for row in values for t in lines),
                  "A triple product differs from one")
            evaluated.append(values)
        logs = log_matrix(acb_mat([left + right for left, right in zip(*evaluated, strict=True)]))
        basis_logs = arb_mat(logs.tolist()[:6])
        unit_logs = arb_mat([logs.tolist()[i] for i in saturated])
        covolume = (unit_logs*unit_logs.transpose()).det().sqrt()
        cocharacter = covolume/5184
        character = 64*cocharacter
        check(arb("40366917690.85200") < character < arb("40366917690.85201"),
              "Wrong saturated unit regulator")
        enlarged = arb_mat(logs.tolist()[8:])
        enlarged_volume = (enlarged * enlarged.transpose()).det().sqrt()
        check((enlarged_volume * abs(change.det())).overlaps(covolume),
              "Regulators disagree with the exact change of basis")
        # Every nonidentity torus unit generates E/K. Hadamard on its two
        # relative Vandermonde matrices bounds the shortest nonzero log vector.
        disc = arb(2**72 * 3**24 * 19**44)
        shortest = (disc.log() - 54*arb(27).log()) / (26*arb(54).sqrt())
        index_bound = covolume / (arb.pi()**3/6 * (shortest/2)**6)
        check(shortest > 0 and index_bound < 422*10**16 < 2**62, "The unit index bound was not certified")
        if gp:
            check_projection(gp, source, witness, polynomial, models, projectors, basis_logs)
            print("Verified that the 86 divisor relations generate the displayed projected unit group.")
        print("Square masks among the 63 products: 31, 42, 53. The two extracted roots give six independent classes.")
        print(f"Saturated subgroup regulators: cocharacter {cocharacter.str(24)}, character {character.str(24)}.")
        print("The full ordinary unit index is odd and below 2^62.")
        print(f"After adjoining cube roots the index drops by 2187. Character regulator {(enlarged_volume/81).str(23)}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", help="Also certify generation of the full projected witness group using PARI/GP")
    parser.add_argument("--lean", help="Check the two 63-product enumerations in the Lean kernel")
    args = parser.parse_args()
    verify(args.gp, args.lean)
