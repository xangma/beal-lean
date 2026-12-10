# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify 614 principal ideals, the unit norm index, and unit detection at principal primes."""
import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import fmpz_mat
from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_strict_class_span19 import check_in_lean, right_inverse


def gp_input(path, witness):
    def read(name):
        return json.loads((DATA / name).read_text())

    compact = read("CompactBitangent19.json")
    field = read("NormFields19.json")
    cert = read("StrictClassSpan19.json")
    subfield = read("CubicTower19.json")["reduced_F"]["polynomial"]
    y = compact["y"]
    data = {
        "certbound": cert["norm_bound"],
        "certbasis": cert["multiplication_by_xi_columns"],
        "certelements": cert["elements"],
        "certlabels": 0,
        "unitbetacoords": field["tritangent"]["square_coordinates"],
        "unitkapcoords": field["kappa"]["square_coordinates"],
        "unitdenom": witness["denominator"],
        "unitnumer": witness["numerator"],
        "ordinaryunit": witness["unit_coordinates"],
        "ordinarynum": witness["multiplier_numerator"],
        "ordinaryden": witness["multiplier_denominator"],
        "unitprobes": witness["unit_probes"],
    }
    with path.open("w") as f:
        f.write(f"compactbit=Polrev({compact['polynomial']});\n")
        f.write(f"unitsubpol=Polrev({subfield});\n")
        f.write(f"unitsuby=Mod(Polrev({y['numerator']})/{y['denominator']},compactbit);\n")
        for name, value in data.items():
            f.write(f"{name}={value};\n")


def pivots(rows, selected=None):
    basis = {}
    for word in rows:
        original = word
        while word and word.bit_length() in basis:
            word ^= basis[word.bit_length()]
        if word:
            basis[word.bit_length()] = word
            if selected is not None:
                selected.append(original)
    return basis


def cubic_norm_masks(data, units):
    # Reduce unit words modulo units pulled back from the cubic subfield.
    subfield = pivots(word for _, word in units)
    check(len(subfield) == 12 and len(pivots(s for s, _ in units)) == 4,
          "Wrong dimension or norm index for subfield units")

    def reduce_subfield(word):
        for k in sorted(subfield, reverse=True):
            if (word >> (k - 1)) & 1:
                word ^= subfield[k]
        return word

    # The high bits impose even divisors and trivial local norm symbols.
    rows = [(constraints << 30) | reduce_subfield(word) for constraints, word in data]
    positions = sorted(k - 1 for k in pivots(rows) if k <= 30)
    check(len(positions) == 16, "Wrong dimension for projected unit norms")
    images = [reduce_subfield(1 << i) for i in range(30)]
    return [sum(((image >> j) & 1) << i for i, image in enumerate(images)) for j in positions]


def projected_word(word, masks):
    return sum(((word & mask).bit_count() % 2) << i for i, mask in enumerate(masks))


def unit_relations(gp, witness):
    with TemporaryDirectory() as temp:
        input_file = Path(temp) / "input.gp"
        gp_input(input_file, witness)
        with input_file.open("a") as f:
            f.write(f"principalunitprobes={witness['principal_unit_probes']};\n")
        run = subprocess.run(
            [gp, "-fq", "-s", "190000000", str(input_file),
             str(HERE / "verify_bitangent19_arithmetic.gp"),
             str(HERE / "verify_strict_class_span19.gp"), str(HERE / "verify_norm_units19.gp")],
            stdin=subprocess.DEVNULL, text=True, capture_output=True,
        )
    lines = run.stdout.splitlines()
    if run.returncode or "VERIFIED NORM UNIT ROWS" not in lines:
        raise RuntimeError(f"Incomplete PARI verification.\n{run.stdout[-1000:]}\n{run.stderr[-1000:]}")
    data = [json.loads(line.removeprefix("UNITROW ")) for line in lines if line.startswith("UNITROW ")]
    units = [json.loads(line.removeprefix("UNITSIGN ")) for line in lines if line.startswith("UNITSIGN ")]
    check(len(data) == 700 and len(units) == 12, "Incorrect relation count")
    check(f"UNITCOORD {witness['unit_signature']}" in lines, "Wrong target unit signature")
    return data, units


def verify(gp, lean=None):
    witness = json.loads((DATA / "NormUnit19.json").read_text())
    data, units = unit_relations(gp, witness)
    integers = fmpz_mat(len(data), 614)
    constrained = []
    residue_rows = []
    principal_rows = []
    mask = (1 << 30) - 1
    for i, (row, signs, combined) in enumerate(data):
        word = combined & mask
        parity = 0
        for column, exponent in row:
            integers[i, column] = exponent
            parity |= (exponent % 2) << column
        constrained.append((parity | (signs << 614), word))
        residue_rows.append(parity | (word << 614))
        principal_rows.append(parity | ((combined >> 30) << 614))
    hnf = integers.hnf()
    check(all(hnf[i, i] == 1 for i in range(614)), "Principal divisors have positive index")
    principal_rows.extend((combined >> 30) << 614 for _, combined in units)
    units = [(sign, combined & mask) for sign, combined in units]
    constrained.extend((sign << 614, word) for sign, word in units)
    residue_rows.extend(word << 614 for _, word in units)
    check(len(pivots(residue_rows)) == 644, "Unit residue coordinates are not independent")
    selected = []
    check(all(0 <= r < 1 << 644 for r in principal_rows) and len(pivots(principal_rows, selected)) == 644,
          "Unit residues at principal primes do not span all 30 coordinates")
    if lean:
        with TemporaryDirectory() as temp:
            check_in_lean(lean, Path(temp), selected, right_inverse(selected))
    check(len(pivots(c for c, _ in constrained)) == 620, "Wrong ordinary unit norm index")
    masks = cubic_norm_masks(constrained, units)
    target = projected_word(witness["unit_signature"], masks)
    check(masks == witness["cubic_projection_masks"] and target == witness["cubic_projection_target"],
          "Cubic projection masks or target changed")
    print(f"Verified the cubic projection target {target:#06x}.")
    print("Verified 614 principal primes, the ordinary-unit norm index 64, and the 30 and 16 unit coordinates.")
    print("The 30 principal primes detect every nontrivial unit squareclass.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--lean", help="Also check the principal-prime rank certificate with Lean 4")
    args = parser.parse_args()
    verify(args.gp, args.lean)
