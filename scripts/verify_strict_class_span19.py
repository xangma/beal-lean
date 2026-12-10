"""Verify the principal-ideal certificate in PARI and its binary right inverse in Lean."""

import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"


def principal_rows(gp, scratch):
    f = json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"]
    cert = json.loads((DATA / "StrictClassSpan19.json").read_text())
    bound = cert["norm_bound"]
    basis, elements = cert["multiplication_by_xi_columns"], cert["elements"]
    if bound != 4314 or len(basis) != 54 or len(elements) != 587 or any(
        len(v) != 54 or any(type(c) is not int for c in v) for v in basis + elements
    ):
        raise ValueError("Unexpected principal-ideal certificate dimensions or coefficients")
    source = scratch / "input.gp"
    source.write_text(f"compactbit=Polrev({f});\ncertbound={bound};\ncertbasis={basis};\ncertelements={elements};\n")
    run = subprocess.run(
        [gp, "-q", "-f", "-s", "160000000", str(source), str(HERE / "verify_bitangent19_arithmetic.gp"),
         str(HERE / "verify_strict_class_span19.gp")], capture_output=True, text=True,
    )
    lines = run.stdout.splitlines()
    counts = [s for s in lines if s.startswith(("COLUMNS ", "ELEMENTS "))]
    if run.returncode or counts != ["COLUMNS 587", "ELEMENTS 587"]:
        raise RuntimeError(f"Incomplete PARI verification.\n{run.stdout[-2000:]}\n{run.stderr[-2000:]}")
    rows = [int(s[4:]) for s in lines if s.startswith("ROW ")]
    if len(rows) != len(elements) or any(r <= 0 or r.bit_length() > len(rows) for r in rows):
        raise ValueError("Invalid principal-ideal parity matrix")
    print(f"PARI verified {len(rows)} principal ideals supported outside Σ on the {len(rows)} primes "
          f"of norm at most {bound}.", flush=True)
    return rows


def right_inverse(rows):
    n = len(rows)
    pivots = {}
    for i, row in enumerate(rows):
        combination = 1 << i
        while row:
            j = row.bit_length() - 1
            if j not in pivots:
                pivots[j] = row, combination
                break
            left, right = pivots[j]
            row ^= left
            combination ^= right
        else:
            raise ValueError(f"Dependent principal-ideal row {i + 1}")

    inverse = []
    for j in range(n):
        left, right = pivots[j]
        left ^= 1 << j
        while left:
            k = left.bit_length() - 1
            left ^= 1 << k
            right ^= inverse[k]
        inverse.append(right)
    return inverse


def check_in_lean(lean, scratch, rows, inverse):
    # Each row is a short list of nonzero column indices. One XOR recovers one
    # row of the product A B from the corresponding packed rows of B.
    supports = [[i for i in range(r.bit_length()) if r & (1 << i)] for r in rows]
    def array_source(name, element, values):
        # Large nested literals can exceed the elaborator's recursion limit.
        chunks = [values[i:i + 32] for i in range(0, len(values), 32)]
        declarations = [f"private def {name}{i} : Array ({element}) := #{chunk}"
                        for i, chunk in enumerate(chunks)]
        joined = " ++ ".join(f"{name}{i}" for i in range(len(chunks)))
        return "\n".join([*declarations, f"def {name} : Array ({element}) := {joined}\n"])

    source = scratch / "StrictRank.lean"
    source.write_text(
        "import Init\n\nset_option maxRecDepth 8192\nset_option maxHeartbeats 0\n"
        + array_source("principalRows", "List Nat", supports)
        + array_source("inverseRows", "Nat", inverse)
        + "\n"
        "def productRow (s : List Nat) : Nat :=\n"
        "  s.foldl (fun w j => w ^^^ inverseRows[j]!) 0\n\n"
        "theorem verifiedRightInverse :\n"
        f"    principalRows.size = {len(rows)} ∧ inverseRows.size = {len(rows)} ∧\n"
        f"    (List.range {len(rows)}).all (fun i => productRow principalRows[i]! == (1 <<< i)) = true := by\n"
        "  decide +kernel\n"
    )
    subprocess.run([lean, "-j1", str(source)], check=True)
    print(f"Lean's kernel verified a right inverse over F₂. The rank is {len(rows)}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp", help="PARI/GP executable")
    parser.add_argument("--lean", default="lean", help="Lean 4 executable from the pinned toolchain")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        scratch = Path(directory)
        rows = principal_rows(args.gp, scratch)
        check_in_lean(args.lean, scratch, rows, right_inverse(rows))
