# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Exclude strict squareclasses with sum of squared embedding moduli at most 400."""

import json
import os
from math import factorial, isqrt, lcm
from pathlib import Path
import subprocess
import tempfile

from flint import arb, ctx, fmpq, fmpq_mat, fmpq_poly, fmpz_mat, fmpz_poly
from verify_dyadic19_adjoint import reference_basis_map

if not __debug__:
    raise RuntimeError("These checks use assertions. Run without optimization.")

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
N = 54
CAP = 400


def positive_definite(matrix):
    """Rational symmetric LDL decomposition without pivoting."""
    n = matrix.nrows()
    assert matrix == matrix.transpose()
    lower = [[fmpq(int(i == j)) for j in range(n)] for i in range(n)]
    diagonal = []
    for i in range(n):
        pivot = matrix[i, i] - sum(lower[i][k] ** 2 * diagonal[k] for k in range(i))
        assert pivot > 0
        diagonal.append(pivot)
        for j in range(i + 1, n):
            cross = sum(lower[i][k] * lower[j][k] * diagonal[k] for k in range(i))
            lower[j][i] = (matrix[j, i] - cross) / pivot


def integral_basis(change):
    compact = json.loads((DATA / "CompactBitangent19.json").read_text())
    previous = json.loads((DATA / "StrictClassSpan19.json").read_text())
    multiplication = fmpz_mat(previous["multiplication_by_xi_columns"]).transpose()
    polynomial = fmpz_poly(compact["polynomial"])
    assert multiplication.charpoly() == polynomial
    assert abs(change.det()) == 1
    convert = reference_basis_map(previous)
    basis = [convert(row) for row in change.tolist()]
    denominator = lcm(*(int(poly.denom()) for poly in basis))
    return polynomial, compact["y"], [(poly * denominator).numer() for poly in basis], denominator


def verify_lower_bound(polynomial, basis, denominator, scale, weights, lower):
    roots = [z for z, e in polynomial.complex_roots() if e == 1 and (z.imag.is_zero() or z.imag > 0)]
    multiplicity = [1 if z.imag.is_zero() else 2 for z in roots]
    assert (sum(multiplicity), multiplicity.count(1)) == (54, 6)
    values = [[poly(z) / denominator for z in roots] for poly in basis]
    precision = 2**27
    gram = []
    for row in values:
        entries = []
        for other in values:
            value = precision * sum(m * (x * y.conjugate()).real for m, x, y in zip(multiplicity, row, other))
            integer = int((value + arb(1) / 2).floor().unique_fmpz())
            assert abs(value - integer) < 1
            entries.append(integer)
        gram.append(entries)
    # The rounding error has operator norm at most N. Subtract that amount.
    certified = fmpq_mat([[entry - N * int(i == j) for j, entry in enumerate(row)]
                           for i, row in enumerate(gram)]) / precision
    diagonal = fmpq_mat([[weights[i] * int(i == j) for j in range(N)] for i in range(N)])
    factor = fmpq_mat(lower)
    positive_definite(certified - factor * diagonal * factor.transpose() / scale**3)
    return roots


def enumerate_vectors(scale, weights, lower):
    assert scale == 2**25 and min(weights) > scale
    # Bound the entire recursion before using fixed-size integers in C++.
    largest = [0] * N
    for i in reversed(range(N)):
        shift = sum(abs(lower[j][i]) * largest[j] for j in range(i + 1, N))
        radius = isqrt(CAP * scale**3 // weights[i])
        largest[i] = (radius + shift) // scale
        assert shift + radius < 2**62
        assert scale * largest[i] + shift < 2**62
    assert CAP * scale**3 < 2**126 and CAP * scale**3 // min(weights) < 2**64
    data = " ".join(map(str, [scale, *weights, *[entry for row in lower for entry in row]]))
    with tempfile.TemporaryDirectory() as temporary:
        program = Path(temporary) / "enumerate"
        subprocess.run([os.getenv("CXX", "c++"), "-std=c++17", "-O3", str(HERE / "verify_hunter_lattice19.cpp"),
                        "-o", str(program)], check=True)
        output = subprocess.run([str(program)], text=True, input=data, stdout=subprocess.PIPE, check=True)
    return [[int(v) for v in line.split()] for line in output.stdout.splitlines()]


def classify(vectors, polynomial, generator, basis, denominator, roots):
    # The eighteen powers of the certified generator y span F over Q.
    element = fmpq_poly(generator["numerator"]) / generator["denominator"]
    powers = []
    current = fmpq_poly([1])
    for _ in range(18):
        powers.append([current[i] for i in range(N)])
        current = current * element % fmpq_poly(polynomial)
    assert fmpq_mat(powers).rank() == 18
    assert len(vectors) == len(set(map(tuple, vectors))) == 21 and [0] * N in vectors
    inside = mixed = 0
    for vector in vectors:
        assert len(vector) == N
        numerator = sum((a * b for a, b in zip(vector, basis)), fmpz_poly([]))
        values = [numerator(z) / denominator for z in roots]
        energy = sum((1 if z.imag.is_zero() else 2) * abs(v)**2 for z, v in zip(roots, values))
        assert energy <= CAP
        if fmpq_mat([*powers, [numerator[i] for i in range(N)]]).rank() == 18:
            inside += 1
        else:
            signs = [v.real for z, v in zip(roots, values) if z.imag.is_zero()]
            assert any(value > 0 for value in signs) and any(value < 0 for value in signs)
            mixed += 1
    assert (inside, mixed) == (10, 11)
    print(f"Up to sign, {inside} elements lie in F (including zero) and {mixed} have mixed real signs.")


def verify_height_bounds():
    discriminant = 2**72 * 3**24 * 5**27 * 19**44
    # Blichfeldt's Hermite bound and AM-GM for the norm of the half-ideal.
    height = 2 * arb(factorial(28)).root(27) * arb(discriminant).root(N) / arb.pi()
    ideal_norm = arb(factorial(28)) * arb(discriminant).sqrt() / (27 * arb.pi())**27
    assert height < arb(795692) / 1000 and ideal_norm < 352 * 10**29 < 4314**9
    # H1 <= 86.4 and |N(h)| > 4314² force T2 < 400.
    b, s, t = arb(13) / 10, arb(432) / 5, arb(25) / 2
    assert s / b - N - 2 * arb(4314).log() + N * b.log() < t - (1 + t).log()
    assert 2 * b * s - N * b**2 + (b * t)**2 < CAP
    # A translate of the box in the six real coordinates and complex ball
    # contains at least its volume divided by the Minkowski covolume.
    points = 2**6 * arb.pi()**24 * (arb(675) / 2)**48 / (factorial(48) * arb(discriminant).sqrt())
    assert 2**6 * fmpq(75, 4)**12 < 9**18 and points - 9**18 > 7 * 10**19
    print("Verified the height endpoints 86.4 and 795.692 and the half-ideal norm bound 3.52e31.")
    print("More than 7e19 totally positive integral elements outside F have height below 795.")


def verify():
    ctx.prec = 768
    verify_height_bounds()
    cert = json.loads((DATA / "HunterLattice19.json").read_text())
    scale, weights = cert["scale"], cert["weights"]
    lower = [row + [scale] + [0] * (N - i - 1) for i, row in enumerate(cert["lower_rows"])]
    assert len(weights) == len(lower) == N and all(len(row) == N for row in lower)
    polynomial, generator, basis, denominator = integral_basis(fmpz_mat(cert["basis"]))
    roots = verify_lower_bound(polynomial, basis, denominator, scale, weights, lower)
    vectors = enumerate_vectors(scale, weights, lower)
    classify(vectors, polynomial, generator, basis, denominator, roots)


if __name__ == "__main__":
    verify()
