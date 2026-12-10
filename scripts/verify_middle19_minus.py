# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Export the exact bitangent pencil and first contact algebra for the two places above 19."""

import argparse
import json
from math import lcm
from pathlib import Path

from flint import fmpq_poly

from verify_bitangent19_field import slope_generator_change
from verify_canonical19 import HERE, add, check
DATA = HERE.parent / "data"
from verify_compact19 import evaluate, fraction, inverse, pari_poly
from verify_connecting19 import adjugate, determinant, ordinate, symmetric_matrix
from verify_cover19 import product
from verify_prym19 import mons
from verify_tritangent19 import (
    SECOND_TRITANGENT, TRITANGENT, contact_cubic, cubic_remainder, plane_eliminant,
)
from verify_tritangent19_classes import contact_derivative


def load(name):
    return json.loads((DATA / name).read_text())


def two_polynomials(coefficients):
    return tuple(fmpq_poly([row[i] for row in coefficients]) for i in (0, 1))


def compact_line(compact, prym):
    tower = load("CubicTower19.json")
    modulus = fmpq_poly(compact["polynomial"])
    block = tower["reduced_F"]
    block_modulus = fmpq_poly(block["polynomial"])
    z = fmpq_poly(block["z_numerator"]) / block["z_denominator"]
    f0, f1 = two_polynomials(tower["f"])
    phi_block = -evaluate(f0, z, block_modulus) * inverse(evaluate(f1, z, block_modulus), block_modulus)
    phi = evaluate(phi_block % block_modulus, fraction(compact["y"]), modulus)
    w = 2 * phi - 1
    check((w * w - 5) % modulus == 0, "Wrong embedding of the base field")

    def at_phi(pair):
        return pair[0] + pair[1] * phi

    denominator, _, mu, center = slope_generator_change()
    scale = at_phi(denominator) * inverse(at_phi(mu), modulus) % modulus
    slope = scale * (fraction(compact["theta"]) + at_phi(center)) % modulus

    def at_s(pair):
        return (evaluate(pair[0], slope, modulus) + w * evaluate(pair[1], slope, modulus)) % modulus

    bitangents = two_polynomials(load("Bitangents19.json"))
    check(at_s(bitangents) == 0, "The compact slope must satisfy the bitangent polynomial")
    n, d = map(at_s, ordinate(prym["prym_quartic"], bitangents))
    check(bool(d), "The bitangent ordinate denominator vanished")
    return {"rootfive": w, "slope": slope, "ordn": n, "ordd": d}


def contact_matrices(model):
    u, v, eliminant = plane_eliminant(model, TRITANGENT)
    cubic = contact_cubic(eliminant)
    x = (fmpq_poly([0, 1]), fmpq_poly())
    d = TRITANGENT[3]
    fourth = add(
        product(product((-1, 0), add(TRITANGENT[0], product(TRITANGENT[1], x))), u),
        product(TRITANGENT[2], v),
    )
    coords = [product(d, u), product(d, product(x, u)), product(d, (-v[0], -v[1])), fourth]
    coords = [cubic_remainder(point, cubic) for point in coords]

    def form_at(coefficients, exponents):
        result = (fmpq_poly(), fmpq_poly())
        for term, indices in zip(coefficients, exponents, strict=True):
            for i in indices:
                term = cubic_remainder(product(term, coords[i]), cubic)
            result = add(result, term)
        return result

    linear = [(i,) for i in range(4)]
    check(any(coords[0]) and not any(form_at(TRITANGENT, linear)), "The contact coordinates must lie on L1")
    check(any(form_at(SECOND_TRITANGENT, linear)), "The reference planes must have disjoint contacts")
    for key, degree in [("quadric", 2), ("cubic", 3)]:
        check(not any(form_at(model[key], mons(4, degree))), f"The contacts do not satisfy the canonical {key}")

    matrices = []
    for coord in coords:
        columns = [cubic_remainder(tuple(g.left_shift(j) for g in coord), cubic) for j in range(3)]
        matrices.append([[[g[i] for g in column] for column in columns] for i in range(3)])
    common = lcm(*(int(q.q) for matrix in matrices for row in matrix for pair in row for q in pair))
    return [[[[int(q * common) for q in pair] for pair in row] for row in matrix] for matrix in matrices]


def integer_lists(value):
    if isinstance(value, (tuple, list)):
        return [integer_lists(x) for x in value]
    return int(value)


def export(output):
    compact, prym, model = map(load, ["CompactBitangent19.json", "Prym19.json", "Canonical19.json"])
    lines = [f"compactbit=Polrev({compact['polynomial']});"]
    for name, polynomial in compact_line(compact, prym).items():
        lines.append(f"{name}=Mod({pari_poly(polynomial)},compactbit);")
    gram = symmetric_matrix(model["quadric"], 4)
    data = {
        "qconics": prym["symmetroid"], "gramraw": gram, "adjraw": adjugate(gram),
        "detraw": determinant(gram), "cmats": contact_matrices(model), "lref": SECOND_TRITANGENT,
        "widecusp": model["cusps"]["R"],
    }
    for name, value in data.items():
        lines.append(f"{name}={json.dumps(integer_lists(value), separators=(',', ':'))};")
    # The squareclass of the pointed cover at an individual contact is -c times
    # the pencil derivative times the two plane values at O, modulo squares.
    cubic, c, derivative = contact_derivative(model, TRITANGENT, SECOND_TRITANGENT)
    constant = product((-c[0], -c[1]), product(TRITANGENT[3], SECOND_TRITANGENT[3]))
    for name, pair in (("contacth", cubic), ("contactg", product(constant, derivative))):
        entries = [f"[{pair[0][i]},{pair[1][i]}]" for i in range(1 + max(f.degree() for f in pair))]
        lines.append(f"{name}=[{','.join(entries)}];")
    output.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pari-input", type=Path, required=True, help="write the verified field and pencil to this GP file")
    export(parser.parse_args().pari_input)
