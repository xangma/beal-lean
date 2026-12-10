# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the sparse power-basis search for a monic quadratic with the exponent-19 target norm."""

import argparse
import json
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_canonical19 import HERE, check
from verify_quartic_norm19 import gp_input


def sparse_coefficients(bound):
    values = [c for c in range(-bound, bound + 1) if c]
    vectors = [()]
    vectors.extend(((i, c),) for i in range(18) for c in values)
    vectors.extend(
        ((i, c), (j, d))
        for i in range(18) for j in range(i + 1, 18)
        for c in values for d in values
    )
    return vectors


def surviving_rows(vectors, probes):
    """Bit j in row i represents the ordered coefficient pair (i,j)."""
    n = len(vectors)
    rows = [(1 << n) - 1] * n
    for p, y, s1, s2, target in probes:
        powers = [pow(y, i, p) for i in range(18)]
        residues = [sum(c * powers[i] for i, c in v) % p for v in vectors]
        by_residue = [0] * p
        for i, r in enumerate(residues):
            by_residue[r] |= 1 << i
        squares = {r * r % p for r in range(p)}
        allowed = [0] * p
        for a in set(residues):
            for b, mask in enumerate(by_residue):
                if mask:
                    linear = -a**3 + 2*a*b + 2*s1*a - 8
                    constant = b*b - a*a*b + 2*s1*b + s1*s1 - 4*s2
                    norm = constant**2 - a*linear*constant + b*linear**2
                    if target * norm % p in squares:
                        allowed[a] |= mask
        rows = [row & allowed[r] for row, r in zip(rows, residues)]
    return rows


def verify(gp):
    with TemporaryDirectory() as directory:
        model = Path(directory) / "model.gp"
        gp_input(model)
        check(shutil.which(gp) is not None, f"PARI/GP executable unavailable: {gp}")
        run = subprocess.run(
            [gp, "-fq", "-s", "150000000", model, HERE / "quadratic_norm19.gp"],
            input="iferr(q_discriminant_identity(); q_sieve_probes(31),e,print(e);quit(1));\n",
            capture_output=True, text=True, check=True,
        )
    probes = [json.loads(s[6:]) for s in run.stdout.splitlines() if s.startswith("PROBE ")]
    primes = {row[0] for row in probes}
    check(len({(p, y) for p, y, *_ in probes}) == 31 and len(primes) == 15 and max(primes) == 181,
          f"Unexpected degree-one places. {run.stderr[-500:]}")
    controls = [(), ((0, -2),), ((0, 1),)]
    square_probes = [(*row[:-1], 1) for row in probes]
    control_rows = surviving_rows(controls, square_probes)
    check(control_rows[0] & 1 and control_rows[1] & 4, "Lost a polynomial square")
    vectors = sparse_coefficients(4)
    check(len(vectors) == 9937 and not any(surviving_rows(vectors, probes)),
          "Sparse quadratic sieve did not close")
    print(f"Excluded all {len(vectors)**2:,} sparse monic quadratics at 31 places over 15 primes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    verify(parser.parse_args().gp)
