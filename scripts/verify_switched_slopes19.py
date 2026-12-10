# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check sparse fractional slopes on the third exponent-19 conic in the full integral basis."""

import argparse
import json
import subprocess
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_canonical19 import HERE, check
from verify_dyadic19_adjoint import modpoly, reference_basis_map
from verify_middle19_minus import load


def gp_input(path):
    to_polynomial = reference_basis_map(load("StrictClassSpan19.json"))
    unit = load("NormUnit19.json")
    basis = [modpoly(to_polynomial([int(i == j) for j in range(54)])) for i in range(54)]
    path.write_text("\n".join([
        f"compactbit=Polrev({load('CompactBitangent19.json')['polynomial']});",
        f"slopebasis=[{','.join(basis)}];",
        f"slopeepsilon={modpoly(to_polynomial(unit['unit_coordinates']))};",
        f"slopealpha={modpoly(to_polynomial(load('NormConic19.json')['alpha']))};",
        f"slopeprobes={unit['unit_probes']};",
    ]) + "\n")


def sparse_coordinates():
    for i in range(54):
        for a in range(1, 9):
            yield i, a, i, 0
    for i, j in combinations(range(54), 2):
        for a in range(1, 9):
            for b in range(-8, 9):
                if b:
                    yield i, a, j, b


def sign_class_9(x, y):
    """Encode {z, -z} for z=x+y*w in F9 with w^2=2."""
    return min(x % 3 + 3*(y % 3), (-x) % 3 + 3*((-y) % 3))


def coordinate_value(coord, values):
    i, a, j, b = coord
    return a * values[i] + b * values[j]


def residue_keys(coord, exceptional):
    left, right = [], []
    for p, ep, values, *other in exceptional:
        x = coordinate_value(coord, values) % p
        if p == 3:
            y = coordinate_value(coord, other[0]) % p
            left.append(sign_class_9(x, y))
            right.append(sign_class_9(2*y, x))
        else:
            root_x = ({5: 9, 6: 5, 11: 7}[ep] * x) % p
            left.append(min(x, (-x) % p))
            right.append(min(root_x, (-root_x) % p))
    return tuple(left), tuple(right)


def verify_residues(lines):
    exceptional = [json.loads(row[4:]) for row in lines if row.startswith("ODD ")]
    probes = [json.loads(row[5:]) for row in lines if row.startswith("GOOD ")]
    check(sorted((r[0], r[1]) for r in exceptional) ==
          [(3, 2), (3, 2), (19, 5), (19, 6), (19, 11), (19, 11)], "Wrong exceptional roots")
    check(len(probes) == 30, "Expected all thirty good primes")
    left, right = defaultdict(list), defaultdict(list)
    for coord in sparse_coordinates():
        key_u, key_v = residue_keys(coord, exceptional)
        left[key_u].append(coord)
        right[key_v].append(coord)
    pairs = [(u, v) for key in left.keys() & right.keys() for u in left[key] for v in right[key]]
    check(sum(map(len, left.values())) == 183600 and len(pairs) == 160717,
          "Incorrect number of sparse coordinates or compatible pairs")
    for p, ep, al, values in probes:
        squares = {i*i % p for i in range((p+1)//2)}
        pairs = [(u, v) for u, v in pairs
                 if al * (coordinate_value(u, values)**2 - ep*coordinate_value(v, values)**2) % p in squares]
    check(not pairs, "A sparse slope survived the finite tests")
    print("Of 33,708,960,000 coordinate pairs up to sign, 160,717 passed the six odd-valuation tests.")
    print("The 30 good primes exclude every remaining pair.")


def verify(gp):
    with TemporaryDirectory() as directory:
        data = Path(directory) / "slopes.gp"
        gp_input(data)
        run = subprocess.run([gp, "-fq", "-s", "160000000", str(data),
                              str(HERE / "verify_bitangent19_arithmetic.gp"),
                              str(HERE / "switched_slope_residues19.gp")],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True)
    lines = run.stdout.splitlines()
    check(run.returncode == 0 and "VERIFIED SLOPE RESIDUES" in lines, run.stdout[-900:] + run.stderr[-900:])
    verify_residues(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    verify(parser.parse_args().gp)
