# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Exclude prime divisors of the torus unit index using degree-one residue fields."""

import argparse
import json
import math
import subprocess
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations_with_replacement
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import acb_mat, acb_poly, arb, ctx, fmpz, fmpz_mat, nmod_mat, nmod_poly
from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_dyadic19_adjoint import reference_basis_map
from verify_middle19_incidence import conjugate_models, read_data
from verify_torus_units19 import identity, integral_kernel, log_matrix, real_lattice


MAX_INDEX = 162990


def fourth_identity(lines):
    incidence = fmpz_mat([[int(i in line) for i in range(27)] for line in lines])
    basis = integral_kernel(incidence.transpose())
    gram = basis * basis.transpose()
    projector = 18 * identity(27) - 3 * incidence.transpose() * incidence + fmpz_mat([[1] * 27] * 27)
    check(
        basis.nrows() == 6
        and projector * projector == 18 * projector
        and projector.transpose() == projector
        and basis * projector == 18 * basis
        and projector.rank() == 6
        and all(projector[i, i] == 4 for i in range(27)),
        "Wrong incidence projector",
    )
    for i, j, k, m in combinations_with_replacement(range(6), 4):
        moment = sum(basis[i, s] * basis[j, s] * basis[k, s] * basis[m, s] for s in range(27))
        pairings = gram[i, j] * gram[k, m] + gram[i, k] * gram[j, m] + gram[i, m] * gram[j, k]
        check(36 * moment == pairings, "Incorrect polarized fourth moment")


def bound_index():
    # The height-400 certificate in verify_hunter_lattice19 excludes totally
    # positive elements outside F. At both real places every fixed character
    # is a norm, hence all torus units are totally positive.
    data = read_data()
    field, units = field_data()
    with ctx.workprec(12000):
        models = conjugate_models(data)
    with ctx.workprec(1536):
        for model in models:
            triples = [t for t, _ in model.spread + model.residual]
            real_lattice(model, triples)
            fourth_identity(triples)
        radius = arb(31) / 5
        maximum = radius * (arb(2) / 9).sqrt()
        trace = 54 + 2 * radius**2 + arb(27) / 16 * ((2 * maximum).cosh() - 1 - 2 * maximum**2)
        check(trace < 400, "Short torus unit exceeds the certified Hunter enumeration")
        roots = [z for m in models for z in m.compact]
        values = acb_mat([[acb_poly(a)(z) / d for z in roots] for a, d in units])
        logs = log_matrix(values)
        covolume = (logs * logs.transpose()).det().sqrt()
        blichfeldt = arb.pi() ** 3 * radius**6 / 192
        check((covolume / blichfeldt).floor().unique_fmpz() == MAX_INDEX, "Wrong bound on unit index")
        print(f"Nonidentity log length > 6.2, T2 bound {trace.str(14)}. Unit index <= {MAX_INDEX}.")
    return field, units


def field_data():
    def read(name):
        return json.loads((DATA / name).read_text())

    to_power = reference_basis_map(read("StrictClassSpan19.json"))
    units = [to_power(row) for row in read("TorusUnits19.json")["enlarged_basis"]]
    return read("CompactBitangent19.json")["polynomial"], [
        (list(map(int, u.numer())), int(u.denom())) for u in units
    ]


def residue_rows(ell, field, units):
    """Six independent residue characters on the six units, modulo ell."""
    rows = []
    for exponent in range(2, 10000, 2):
        p = exponent * ell + 1
        if not fmpz(p).is_prime() or any(d % p == 0 for _, d in units):
            continue
        roots = sorted(int(r) for r, multiplicity in nmod_poly(field, p).roots() if multiplicity == 1)
        if not roots:
            continue
        polys = [nmod_poly(a, p) * pow(d, -1, p) for a, d in units]
        base = next(t for a in range(2, p) if (t := pow(a, exponent, p)) != 1)
        step = math.isqrt(ell) + 1
        baby, power = {}, 1
        for j in range(step):
            baby[power] = j
            power = power * base % p
        inverse = pow(power, -1, p)

        def logarithm(value):
            x = pow(value, exponent, p)
            for j in range(step):
                if x in baby:
                    return (j * step + baby[x]) % ell
                x = x * inverse % p
            raise ValueError(f"Missing discrete logarithm modulo {p}")

        for r in roots:
            row = [logarithm(int(u(r))) for u in polys]
            if nmod_mat(rows + [row], ell).rank() > len(rows):
                rows.append(row)
                if len(rows) == 6:
                    return rows
    raise ValueError(f"Incomplete residue rank {len(rows)} at {ell}")


def check_batch(args):
    lo, hi, field, units = args
    count = 0
    for ell in range(lo, hi + 1):
        if fmpz(ell).is_prime():
            residue_rows(ell, field, units)
            count += 1
    return count


def lean_cubes(lean, rows):
    source = f"""import Init

def characters (rows : List (List Nat)) (m : Nat) : Bool :=
  rows.all (fun r => (List.range 6).foldl
    (fun s j => s + r[j]! * (m / 3^j % 3)) 0 % 3 == 0)

theorem jointCubicResidues : (List.range 729).filter (characters {rows}) = [0] := by
  decide +kernel
"""
    with TemporaryDirectory() as tmp:
        file = Path(tmp) / "TorusCubes.lean"
        file.write_text(source)
        subprocess.run([lean, "-j1", str(file)], check=True)


def verify(limit, jobs, lean):
    check(2 <= limit <= 470000 and jobs >= 1, "Invalid sieve range or worker count")
    field, units = bound_index()
    if lean:
        lean_cubes(lean, residue_rows(3, field, units))
    batches = [(lo, min(lo + 1999, limit), field, units) for lo in range(2, limit + 1, 2000)]
    if jobs == 1:
        count = sum(map(check_batch, batches))
    else:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            count = sum(pool.map(check_batch, batches))
    print(f"Six independent characters at all {count} primes up to {limit}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=MAX_INDEX)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--lean", help="Also kernel-check every product of the six cubic residue columns")
    args = parser.parse_args()
    verify(args.limit, args.jobs, args.lean)
