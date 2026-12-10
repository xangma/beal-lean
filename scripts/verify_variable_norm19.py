# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the six tests for variable scalar norms and their three unit corrections."""

import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


from flint import fmpq, fmpz_mat

from verify_canonical19 import HERE, check
from verify_dyadic19_adjoint import modpoly, reference_basis_map
from verify_norm_conic19 import conic_input
from verify_norm_units19 import gp_input, pivots
from verify_scalar_transfer19 import export, load


ALL_UNIT_MASKS = [398666949, 316350255, 351748389]


def residual_bits(word):
    return ((word ^ (word >> 1)) & 1) | (((word >> 3) ^ (word >> 4)) & 1) << 1 | (word >> 5) << 2


def reduce_with_value(basis, word, value):
    while word and (i := word.bit_length() - 1) in basis:
        w, v = basis[i]
        word ^= w
        value ^= v
    return word, value


def check_ranks(lines):
    def records(prefix):
        return [json.loads(line[len(prefix) :]) for line in lines if line.startswith(prefix)]

    (extra,) = records("VARIABLE ROWS ")
    (p0,) = records("VARIABLE P0 ")
    atoms, units = records("UNITROW "), records("UNITSIGN ")
    check(len(extra) == 587 and len(atoms) == 700 and len(units) == 12, "Incomplete unit data")
    # The remaining 113 witnesses and 12 units are pulled back from F. Their adjoint,
    # and the difference of their two rational-place valuations, vanish identically.
    extra.extend([0] * 125)
    rows = []
    valuations = fmpz_mat(700, 614)
    for j, (divisor, norm_symbols, probes) in enumerate(atoms):
        for i, exponent in divisor:
            valuations[j, i] = exponent
        parity = sum((v % 2) << i for i, v in divisor)
        rows.append((parity, norm_symbols, probes, extra[j]))
    rows.extend((0, s, w, 0) for s, w in units)
    hnf = valuations.hnf()
    check(all(hnf[i, i] == 1 for i in range(614)), "Principal-ideal lattice has positive index")
    for only_norms, dimension in ((False, 30), (True, 24)):
        words = [
            ((div | ((s << 614) if only_norms else 0)) << 36) | (w << 6) | bits for div, s, w, bits in rows
        ]
        kernel = [(v >> 6, v & 63) for v in pivots(words).values() if v.bit_length() <= 36]
        check(
            len(kernel) == dimension and len(pivots(w for w, _ in kernel)) == dimension,
            "Wrong unit dimension",
        )
        check(len(pivots(bits for _, bits in kernel)) == 3, "Wrong correction rank")
        for w, h in kernel:
            check(residual_bits(h) == 0, "Unexpected unit correction")
            check(
                all((w & m).bit_count() % 2 == (h >> i) & 1 for m, i in zip(ALL_UNIT_MASKS, (0, 2, 3))),
                "Incorrect unit test mask",
            )
    # These three bits factor through the principal divisor parity. Evaluate them
    # at P0 by expressing that particular coordinate as a sum of principal rows.
    basis = {}
    for div, _, _, bits in rows:
        w, h = reduce_with_value(basis, div, residual_bits(bits))
        if w:
            basis[w.bit_length() - 1] = w, h
        else:
            check(h == 0, "Residual bits depend on a choice of principal generator")
    check(len(basis) == 614 and reduce_with_value(basis, 1 << p0, 0) == (0, 4), "Unexpected P0 residual")
    print("Verified correction rank 3 on the 30 ordinary unit classes and the 24 field norm classes.")
    print("The two residual unit constraints vanish on P0 and its distinguishing parity is one.")


def verify(gp, point):
    with TemporaryDirectory() as temp:
        base, conic, unit, choice = [
            Path(temp) / name for name in ("base.gp", "conic.gp", "unit.gp", "choice.gp")
        ]
        export(base)
        conic_input(conic)
        gp_input(unit, load("NormUnit19.json"))
        settings = f"variablepoint={int(point is not None)};\n"
        if point is not None:
            raw = json.loads(point.read_text())
            check(isinstance(raw, dict) and set(raw) == {"u", "v"}, "Expected u and v in u+v*theta")
            convert = reference_basis_map(load("StrictClassSpan19.json"))
            for k in ("u", "v"):
                check(
                    isinstance(raw[k], list)
                    and len(raw[k]) == 54
                    and all(type(v) in (int, str) for v in raw[k]),
                    "Expected 54 integral-basis coefficients, with rational numbers as strings",
                )
                settings += f"variable{k}={modpoly(convert(list(map(fmpq, raw[k]))))};\n"
        choice.write_text(settings)
        names = (
            "verify_bitangent19_arithmetic.gp",
            "verify_strict_class_span19.gp",
            "verify_middle19_minus.gp",
            "verify_middle19_reciprocity.gp",
            "verify_scalar_transfer19.gp",
            "dyadic_reference19.gp",
            "verify_norm_conic19.gp",
            "verify_norm_units19.gp",
        )
        sources = [base, conic, unit, choice, *(HERE / name for name in names), HERE / "variable_dual19.gp"]
        run = subprocess.run(
            [gp, "-fq", "-s", "260000000", *map(str, sources)],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
        )
    lines = run.stdout.splitlines()
    check(
        run.returncode == 0
        and "VERIFIED VARIABLE COEFFICIENT" in lines
        and "VERIFIED NORM UNIT ROWS" in lines,
        f"Variable norm verification failed.\n{run.stdout[-600:]}\n{run.stderr[-400:]}",
    )
    check_ranks(lines)
    for line in lines:
        if line.startswith(("VARIABLE PAIRING FACTORS", "VARIABLE CASSELS-TATE SIGN")):
            print(line)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--point", type=Path, help="Variable u+v*theta, with no prescribed global norm")
    args = parser.parse_args()
    verify(args.gp, args.point)
