# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the normalized trace bound and all finite prime sieves for the unit norm search."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import acb_poly, arb, arb_mat, ctx, fmpz_poly
from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_dyadic19_adjoint import reference_basis_map
from verify_norm_units19 import gp_input

LOCAL = Path(__file__).resolve().parent


def archimedean(data, witness):
    ctx.prec = 668
    reference = reference_basis_map(json.loads((DATA / "StrictClassSpan19.json").read_text()))
    field = fmpz_poly(json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"])
    roots = [root for root, mult in field.complex_roots() if root.imag == 0 or root.imag > 0]
    check(len(roots) == 30, "Wrong number of archimedean places")
    epsilon = acb_poly(reference(witness["unit_coordinates"]))

    def embeddings(columns):
        rows = []
        for column in columns:
            poly = acb_poly(reference(column))
            row = []
            for root in roots:
                v = poly(root) / abs(epsilon(root)).sqrt()
                if root.imag == 0:
                    row.append(v.real)
                else:
                    row.extend([arb(2).sqrt()*v.real, arb(2).sqrt()*v.imag])
            rows.append(row)
        return arb_mat(rows).transpose()

    scale = data["grid_scale"]
    R = arb_mat(54, 54, [arb(x)/scale for x in data["triangular"]])
    offsets = arb_mat(8, 54, [arb(x)/scale for x in data["offsets"]]).transpose()
    A = R * embeddings(data["basis"]).inv()
    gram = A.transpose()*A
    defect = max(sum(abs(gram[i,j] - int(i == j)) for j in range(54)).upper() for i in range(54))
    err = offsets - A*embeddings(data["cosets"])
    shift = max(sum(err[i,j]**2 for i in range(54)).sqrt().upper() for j in range(8))
    check(((1+defect).sqrt()*arb(399).sqrt()+shift)**2 < min(data["radii"]), "Archimedean bound failed")


def joined(row):
    return " ".join(map(str, row))


def verify(gp, compiler, enumerate_grid):
    data = json.loads((DATA / "UnitTrace19.json").read_text())
    witness = json.loads((DATA / "NormUnit19.json").read_text())
    check(data["grid_scale"] == 2**18, "Unexpected enumeration scale")
    archimedean(data, witness)
    with TemporaryDirectory() as tmp:
        path = Path(tmp)
        inputs = path / "input.gp"
        gp_input(inputs, witness)
        with inputs.open("a") as f:
            for symbol, key in [("tracebasis","basis"),("tracecosets","cosets"),("traceprobes","probes")]:
                f.write(f"{symbol}={data[key]};\n")
        run = subprocess.run(
            [gp,"-fq","-s","190000000",str(inputs),str(HERE/"verify_bitangent19_arithmetic.gp"),
             str(HERE/"verify_strict_class_span19.gp"),str(LOCAL/"verify_unit_trace19.gp")],
            stdin=subprocess.DEVNULL, capture_output=True, text=True,
        )
        if run.returncode or "VERIFIED TRACE LATTICE AND PROBES" not in run.stdout.splitlines():
            raise RuntimeError(f"Incomplete PARI verification.\n{run.stdout[-700:]}\n{run.stderr[-700:]}")
        print("Verified all eight trace cosets, 38 residue tests, and the archimedean bound 399.", flush=True)
        if enumerate_grid:
            grid = path/"grid"
            radii = path/"radii"
            grid.write_text("\n".join(["54 8 38", joined(data["triangular"]), joined(data["offsets"]),
                                        *(joined(rec) for rec in data["probes"])])+"\n")
            radii.write_text(joined(data["radii"])+"\n")
            exe = path/"trace"
            subprocess.run([compiler,"-O3","-std=c++17","-fsanitize=signed-integer-overflow",
                            "-fno-sanitize-recover=signed-integer-overflow",
                            str(LOCAL/"unit_trace19.cpp"),"-o",str(exe)],check=True)
            count = 0
            for shard in range(4):
                process = subprocess.run([str(exe),str(grid),str(radii),str(shard)],
                                         check=True,capture_output=True,text=True)
                rows = [re.fullmatch(r"COSET (\d+) total=(\d+) nodes=(\d+) survivors=(\d+)", line)
                        for line in process.stdout.splitlines()]
                check(len(rows) == 2 and all(rows), "Unexpected trace survivor or missing coset")
                check([int(r[1]) for r in rows] == [shard, shard+4], "Wrong enumeration cosets")
                check(all(int(r[4]) == 0 for r in rows), "Trace passed the finite square tests")
                count += int(rows[-1][2])
            check(count == 2_134_616, "Wrong trace count")
            print(f"Verified {count:,} distinct traces up to sign and zero survivors.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp",default="gp")
    parser.add_argument("--cxx",default="c++")
    parser.add_argument("--enumerate",action="store_true")
    args = parser.parse_args()
    verify(args.gp,args.cxx,args.enumerate)
