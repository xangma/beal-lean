"""Verify the principal ideals in the strict class quotient and combine their relations over F₂."""

import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_middle19_valuations import binary_basis


HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"


def principal_rows(gp):
    equation = json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"]
    numerators = json.loads((DATA / "Principal19.json").read_text())["trace_dual_numerators"]
    with TemporaryDirectory() as scratch:
        source = Path(scratch) / "witnesses.gp"
        source.write_text(f"compactbit=Polrev({equation});\nprincipalnums={numerators};\n")
        run = subprocess.run(
            [gp, "-q", "-f", str(source), str(HERE / "verify_bitangent19_arithmetic.gp")],
            capture_output=True, text=True,
        )
    lines = [line.removeprefix("PRINCIPAL ") for line in run.stdout.splitlines() if line.startswith("PRINCIPAL ")]
    if run.returncode or len(lines) != len(numerators):
        raise RuntimeError(f"PARI failed to verify the witnesses.\n{run.stdout}\n{run.stderr}")
    return [json.loads(line) for line in lines]


def verify(relations, gp):
    data = json.loads(relations.read_text())
    table = data["places"]
    primes = sorted((p["p"] ** (len(g) - 1), p["p"], tuple(g)) for p in table for g in p["factors"])
    columns = {(p, g): i for i, (_, p, g) in enumerate(primes)}
    incidence = []
    for place in table:
        indices = [columns[place["p"], tuple(g)] for g in place["factors"]]
        incidence.extend(
            sum(1 << j for k, j in enumerate(indices) if (row >> k) & 1)
            for row in place["relations_mod_2"]
        )

    # At primes omitted from the sample, use the prime's index in the common PARI
    # decomposition. Changing this ordering only permutes the extra columns.
    extra = {}
    principal = []
    example = {(109, 72): 1, (229, 45): 1, (619, 459): 1, (881, 184): 1,
               (991, 715): 1, (1181, 818): 2, (1669, 1598): 1}
    example_norm = 2**8 * 3**2 * 19 * 109 * 229 * 619 * 881 * 991 * 1181**2 * 1669
    found_example = False
    for norm, row in principal_rows(gp):
        if norm == example_norm:
            found_example = (
                len(row) == len(example) and all(len(g) == 2 and g[1] == 1 for _, _, g, _ in row)
                and {(p, g[0]): v for p, _, g, v in row} == example
            )
        mask = 0
        for p, position, residue, valuation in row:
            if valuation % 2 == 0:
                continue
            index = columns.get((p, tuple(residue)))
            if index is None:
                index = extra.setdefault((p, position), len(primes) + len(extra))
            mask ^= 1 << index
        principal.append(mask)

    if not found_example:
        raise ValueError("The six-prime relation in the proof was not reproduced")
    before = binary_basis(incidence)
    after = binary_basis(incidence + principal)
    print(f"{len(principal)} verified principal ideals on {len(primes)} sample and {len(extra)} additional columns.")
    print(f"Combined rank {len(after)}. Principal ideals add {len(after) - len(before)} independent relations.")
    reference = {3500: (416, 113), 4314: (534, 151)}
    if data["norm_bound"] == 4314 and (len(principal), len(extra), len(before), len(after)) != (11, 10, 148, 159):
        raise ValueError("The reference principal-ideal matrix changed")
    for bound in reference:
        count = sum(n <= bound for n, _, _ in primes)
        rank = sum(row.bit_length() <= count for row in after)
        if data["norm_bound"] == 4314 and (count, rank) != reference[bound]:
            raise ValueError(f"Unexpected supported rank at norm bound {bound}")
        print(f"Norm <= {bound}: {count} sample columns, {rank} supported relations, span dimension <= {count-rank}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("relations", type=Path, help="verified JSON export of verify_class_relations19.py")
    parser.add_argument("--gp", default="gp", help="PARI/GP executable")
    args = parser.parse_args()
    verify(args.relations, args.gp)
