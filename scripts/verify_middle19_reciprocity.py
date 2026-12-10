# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Compute the image of global middle classes and certify its binary linear algebra in Lean."""

import argparse
import json
import subprocess
import sys
from collections import defaultdict
from functools import reduce
from operator import xor
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import nmod_poly

from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_class_relations19 import verify as norm_relations
from verify_compact19 import verify as compact_field
from verify_middle19_valuations import binary_basis
from verify_strict_class_span19 import right_inverse


def gp_output(gp, scratch):
    boundary = scratch / "boundary.json"
    subprocess.run([sys.executable, "-B", str(HERE / "verify_connecting19.py"), "--output", str(boundary)], check=True)
    inputs = scratch / "inputs.gp"
    compact_field(inputs, boundary, rotation=True)
    cert = json.loads((DATA / "StrictClassSpan19.json").read_text())
    with inputs.open("a") as f:
        for name, key in (("certbound", "norm_bound"), ("certbasis", "multiplication_by_xi_columns"),
                          ("certelements", "elements")):
            f.write(f"{name}={cert[key]};\n")
        f.write("certlabels=1;\n")
    run = subprocess.run(
        [gp, "-q", "-f", "-s", "260000000", str(inputs), str(HERE / "verify_bitangent19_arithmetic.gp"),
         str(HERE / "verify_strict_class_span19.gp"), str(HERE / "verify_middle19_reciprocity.gp")],
        stdin=subprocess.DEVNULL, capture_output=True, text=True,
    )
    if run.returncode or "LOCAL ELEMENTS 587" not in run.stdout.splitlines():
        raise RuntimeError(f"Incomplete PARI local calculation.\n{run.stdout[-1500:]}\n{run.stderr[-1500:]}")
    return run.stdout.splitlines()


def support(word):
    return [i for i in range(word.bit_length()) if word & (1 << i)]


def combine(rows, indices):
    return reduce(xor, (rows[i] for i in indices), 0)


def nullspace(rows, width):
    pivots = binary_basis(rows)
    used = {r.bit_length() - 1 for r in pivots}
    basis = []
    for i in range(width):
        if i in used:
            continue
        v = 1 << i
        for r in pivots:
            if (r & v).bit_count() % 2:
                v ^= 1 << (r.bit_length() - 1)
        basis.append(v)
    return basis


def span_certificate(rows):
    """Represent an echelon basis by input rows and each input by that basis."""
    pivots = {}
    for i, row in enumerate(rows):
        mask = 1 << i
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = (row, mask)
                break
            r, m = pivots[j]
            row ^= r
            mask ^= m
    keys = sorted(pivots)
    index = {j: i for i, j in enumerate(keys)}
    backward = []
    for row in rows:
        recipe = []
        while row:
            j = row.bit_length()
            recipe.append(index[j])
            row ^= pivots[j][0]
        backward.append(recipe)
    return [pivots[j][0] for j in keys], [support(pivots[j][1]) for j in keys], backward


def certify(lines, table, scratch, lean):
    def read(prefix):
        return [json.loads(s[len(prefix):]) for s in lines if s.startswith(prefix)]

    check(read("COLUMNS ") == read("ELEMENTS ") == read("LOCAL ELEMENTS ") == [587], "Incomplete factor base")
    principal = read("ROW ")
    local = [int(s.split()[1]) for s in lines if s.startswith("LOCAL ") and not s.startswith("LOCAL ELEMENTS ")]
    check(len(principal) == len(local) == 587 and all(0 < x < 2**587 for x in principal), "Wrong principal rows")
    check(all(0 <= x < 2**93 for x in local), "Wrong local coordinates")
    positions = defaultdict(list)
    places = read("PLACE ")
    check(sorted(x[0] for x in places) == list(range(587)), "Missing prime label")
    for j, p, g in places:
        positions[p, tuple(g)].append(j)
    incidences = []
    for entry in table["places"]:
        columns = [positions[entry["p"], tuple(g)] for g in entry["factors"]]
        check(all(len(c) == 1 for c in columns), "Ambiguous prime ideal in the separable sample")
        incidences.extend([columns[k][0] for k in support(r)] for r in entry["relations_mod_2"])

    inverse = right_inverse(principal)
    # High bits certify invertibility. Low bits express a good Frobenius in the 93 local signs.
    local_primes = [combine(local, support(r)) for r in inverse]
    substitution = [lo | (r << 93) for r, lo in zip(inverse, local_primes, strict=True)]
    relations = [combine(local_primes, s) for s in incidences]
    [generators] = read("GENERATORS ")

    def restrict_dyadic(r):
        return (r >> 66 << 8) | sum(((r & g).bit_count() % 2) << j for j, g in enumerate(generators))

    restricted = list(map(restrict_dyadic, relations))
    [threes] = read("THREES ")
    check(sorted(threes) == [[1, 2]] * 3 + [[2, 4]] * 6, "Wrong absolute factors at 3")
    rational3 = [1 << (8+j) for j, (e, _) in enumerate(threes) if e == 1]
    basis2 = nullspace(restricted, 35)
    basis3 = nullspace(restricted + rational3, 35)

    odd = read("NINETEEN ")
    check(len(odd) == 9 and sorted((e*f for s, e, f, *_ in odd if s == 9)) == [1, 2, 8, 16],
          "Wrong factors at 19+")
    check(sorted((e, f, x) for s, e, f, x, *_ in odd if s == -9) ==
          [(3, 1, 12), (6, 1, 4), (6, 1, 6), (6, 1, 8), (6, 1, 8)], "Wrong factors at 19−")
    plus_mask = minus_mask = minus_line = 0
    for j, (base, _, _, residue, v, unit) in enumerate(odd):
        unram, tame = 1 << (17+j), 1 << (26+j)
        if base == 9:
            plus_mask |= unram | tame
        else:
            minus_mask |= unram | tame
            if residue == 6:
                minus_line |= unram
            if residue == 8:
                check(v == 1 and unit in (0, 1), "Invalid canonical uniformizer at 19−")
                # Ramified with character +1 on xi-8, which has coordinates (1, unit).
                minus_line |= tame | (unit * unram)
    plus_witness = next(v for v in basis2 if v & plus_mask)
    # Adapt the basis to the line so the two minus-zero witnesses can also be read in Lean.
    ramified = next(v for v in basis3 if v & minus_mask)
    basis3 = [v ^ ramified if v != ramified and v & minus_mask else v for v in basis3]
    check(64 in basis3 and [v & minus_mask for v in basis3].count(0) == 2, "Unexpected minus projection")
    check(sorted((v >> 8 & 511).bit_count() for v in basis3 if not v & minus_mask) == [0, 4],
          "The second surviving direction must be detected at 3")
    probes = []
    polynomial = json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"]
    for p, g in [(23, (11, 6, 1)), (23, (17, 8, 1)), (23, (19, 8, 1)), (71, (56, 1))]:
        f, factor = nmod_poly(polynomial, p), nmod_poly(list(g), p)
        check(f % factor == 0 and factor.gcd(f.derivative()) == 1, "Ambiguous Frobenius probe")
        [j] = positions[p, g]
        probes.append(j)
    eta = next(v for v in basis3 if not v & minus_mask and v != 64)
    if (eta & restrict_dyadic(local_primes[probes[-1]])).bit_count() % 2:
        eta ^= 64

    # Compare the normalized class in intrinsic residue coordinates across PARI prime orderings.
    [(octic_labels, root_mod_four)] = read("DYADIC LABELS ")
    mask = eta & 255
    check(sorted(octic_labels) == [0, 2, 3] and root_mod_four in (1, 3), "Wrong dyadic labels")
    negatives = {label for j, label in enumerate(octic_labels, 1) if ((mask & 3) & j).bit_count() % 2}
    check(mask & 60 == 0 and mask >> 6 == 2 + int(root_mod_four == 3) and negatives == {0, 2},
          "The 23/71-normalized eta has a different intrinsic dyadic representative")

    arrays = {"principal": [support(r) for r in principal], "localWords": local, "substitution": substitution,
              "localPrimes": local_primes, "incidences": incidences, "generators": generators}
    proofs = [
        "checkPrincipal principal localWords substitution",
        "(oddRows == relations.map (fun r => r >>> 66))",
        f"checkSubspaces incidences substitution localPrimes generators relations restricted at3 {rational3}",
        f"checkLocal localPrimes generators restricted at3 {plus_mask} {minus_mask} {minus_line} "
        f"{plus_witness} {basis3} {probes} {eta}",
    ]
    for name, rows, width, rank in [("relations", relations, 93, 81), ("restricted", restricted, 35, 30),
                                    ("at3", restricted + rational3, 35, 32),
                                    ("oddRows", [r >> 66 for r in relations], 27, 27)]:
        arrays[name] = rows
        echelon, forward, backward = (name + s for s in ("Basis", "Forward", "Backward"))
        arrays[echelon], arrays[forward], arrays[backward] = span_certificate(rows)
        proofs.append(f"checkRank {width} {rank} {name} {echelon} {forward} {backward}")
    source = scratch / "Reciprocity.lean"
    lines = [(HERE.parent / "lean" / "MiddleReciprocity19.lean").read_text(), "open MiddleReciprocity19",
             "set_option maxRecDepth 16384", "set_option maxHeartbeats 0"]
    for name, entries in arrays.items():
        kind = "(List Nat)" if isinstance(entries[0], list) else "Nat"
        lines.append(f"def {name} : Array {kind} := #{entries}")
    lines.extend(f"theorem verified{i} : {p} = true := by decide +kernel" for i, p in enumerate(proofs))
    source.write_text("\n".join(lines) + "\n")
    subprocess.run([lean, "-j1", str(source)], check=True)
    print("Lean verified the 587 principal substitutions and the local dimensions 12, 5, 3.")
    print("The 27 odd columns have full rank. The relaxed visible profiles inject at 2.")
    print("The visible 19+ projection at the last stage is zero. The 19− projection has dimension one.")
    print("Its ramified character evaluates to +1 on xi-8 at both primes. The surviving kernel has dimension two.")
    print("At the three quadratic primes above 23 and the linear prime above 71 the two profiles are 0001 and 1010.")
    print(f"The normalized eta has dyadic coefficient mask {eta & 255} in this PARI basis, independent of beta (64).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--lean", default="lean")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        scratch = Path(directory)
        output = scratch / "relations.json"
        norm_relations(4314, output)
        certify(gp_output(args.gp, scratch), json.loads(output.read_text()), scratch, args.lean)
