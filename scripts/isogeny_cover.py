# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the (3,5,11) isogeny cover and test its fibres over Q(√5)."""

import argparse
import ast
import hashlib
import json
import tarfile
from fractions import Fraction
from functools import reduce
from math import gcd, isqrt
from pathlib import Path

from flint import fmpq, fmpq_poly, fmpz_mod_poly_ctx, fmpz_poly

from verify_signature3511 import FiniteField, generic_polynomials


ARCHIVE_SHA256 = "579fd58de7d996d70ef77280651eace9be5d7f650de0894881711b908770563a"


def read_model():
    data = json.loads((Path(__file__).resolve().parent.parent / "data" / "IsogenyCover.json").read_text())
    if data["field"] != "w^2 = 5" or data["variables"] != ["s", "Y"]:
        raise ValueError("Unexpected model coordinates")
    model = []
    for row in data["coefficients"]:
        a, b = zip(*row)
        model.append((fmpz_poly(list(a)), fmpz_poly(list(b))))
    return model


def norm_coefficients(model):
    # (A+wB)(A−wB) for w²=5, with outer variable Y.
    norm = [fmpz_poly() for _ in range(2*len(model)-1)]
    for j, (a, b) in enumerate(model):
        for k, (c, d) in enumerate(model):
            norm[j+k] += a*c-5*b*d
    return norm


def specialize_expression(raw, coordinates=None):
    """Evaluate a published GP polynomial, by default on the plus Frey family."""
    if coordinates is None:
        s = fmpq_poly([0, 1])
        coordinates = {"x": 253125*s**2, "y": 375*s}

    def read(node):
        if isinstance(node, ast.Name):
            return coordinates[node.id]
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return fmpq_poly([node.value])
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -read(node.operand)
        if not isinstance(node, ast.BinOp):
            raise ValueError("Unexpected expression in the coefficient archive")
        left = read(node.left)
        if isinstance(node.op, ast.Pow):
            exponent = node.right
            if not isinstance(exponent, ast.Constant) or type(exponent.value) is not int or exponent.value < 0:
                raise ValueError("Expected a nonnegative integer exponent")
            return left**exponent.value
        right = read(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div) and right.degree() == 0:
            return left / right[0]
        raise ValueError("Unexpected operation in the coefficient archive")

    source = raw.decode("ascii").strip().replace("^", "**")
    return read(ast.parse(source, mode="eval").body)


def verify_archive(model, archive):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("The archive differs from Milio's level-11 data")
    with tarfile.open(archive) as tar:
        def coefficient(name):
            return specialize_expression(tar.extractfile("PolQ5Gundlach-11/" + name).read())

        d = coefficient("DenQ5Gund11")
        source = [coefficient(f"NumPhi/numphi{i}") for i in range(1, 25)]
    source[-1] *= d**2
    source.append(d**4)
    norm = norm_coefficients(model)
    if len(norm) != 25 or max(p.degree() for p in norm) != 48:
        raise ArithmeticError("Unexpected bidegree of the norm")
    if reduce(fmpq_poly.gcd, map(fmpq_poly, norm)).degree() != 0:
        raise ArithmeticError("The model norm has a parameter-only factor")
    if any(a*source[-1] != b*norm[-1] for a, b in zip(norm, source)):
        raise ArithmeticError("The exact norm differs from the published modular polynomial")
    # A rational zero of the leading coefficient would reduce to a
    # projective zero modulo 31. Test every finite point and infinity.
    leading = norm[-1]
    if not int(leading.leading_coefficient()) % 31 or any(not int(leading(x)) % 31 for x in range(31)):
        raise ArithmeticError("The rational-pole certificate failed")
    sample = fmpq_poly([fmpq_poly(p)(fmpq(1, 2)) for p in norm])
    if sample.gcd(sample.derivative()).degree() != 0:
        raise ArithmeticError("The sample at s=1/2 does not certify generic separability")
    print("All 25 coefficient identities hold. The norm is primitive over Q[s], "
          "generically separable, and has no rational leading-coefficient zero.")


def fibre(model, t):
    if t in (0, 1):
        raise ValueError("t=0 and t=1 are branch parameters")
    s = t/(t-1)
    value = fmpq(s.numerator, s.denominator)
    a, b = (fmpq_poly([fmpq_poly(q)(value) for q in part]) for part in zip(*model))
    poly = a*a - 5*b*b
    if poly.degree() != 24:
        raise ArithmeticError("The specialized norm lost degree")
    factors = poly.factor()[1]
    eligible = []
    for factor, _ in factors:
        if factor.degree() == 1:
            eligible.append(str(factor))
        if factor.degree() == 2:
            disc = Fraction(str((factor[1]**2-4*factor[0]*factor[2])/5))
            if disc > 0 and all(isqrt(n)**2 == n for n in (disc.numerator, disc.denominator)):
                eligible.append(str(factor))
    return eligible, all(e == 1 for _, e in factors)


def frobenius_partitions(trace, p):
    """Possible cycle lengths on the 12 lines for determinant p modulo 11."""
    # The companion matrix acts by z ↦ −p/(z+trace), with ∞ encoded by 11.
    image = [11 if (z+trace) % 11 == 0 else -p*pow(z+trace, -1, 11) % 11
             for z in range(11)] + [0]
    seen = set()
    lengths = []
    for z in range(12):
        if z in seen:
            continue
        before = len(seen)
        while z not in seen:
            seen.add(z)
            z = image[z]
        lengths.append(len(seen)-before)
    partitions = {tuple(sorted(lengths))}
    if (trace**2-4*p) % 11 == 0:
        partitions.add((1,)*12)  # A scalar matrix has the same characteristic polynomial.
    return partitions


def verify_frobenius_fibres(model):
    """Compare irreducible factor degrees with independent point counts on the Frey curve."""
    total = 0
    for p, modulus in [(19, (2, 1)), (29, (2, 5)), (31, (3, 2)), (41, (6, 3)),
                       (59, (2, 1)), (61, (2, 1))]:
        ring = fmpz_mod_poly_ctx(p)
        w = next(x for x in range(p) if x*x % p == 5)
        for t, (a, b) in enumerate(generic_polynomials(FiniteField(p, modulus)), 2):
            s = t*pow(t-1, -1, p) % p
            polys = [ring([int(u(s)) + root*int(v(s)) for u, v in model]) for root in (w, -w)]
            norm = polys[0]*polys[1]
            if norm.degree() != 24 or norm.gcd(norm.derivative()).degree() != 0:
                continue
            traces = [r for r in range(11) if (r*r+a*r+b) % 11 == 0]
            if len(traces) == 1:
                traces *= 2
            if len(traces) != 2:
                raise ArithmeticError(f"Unsplit trace polynomial at p={p}, t={t}")
            left, right = (frobenius_partitions(r, p) for r in traces)
            degrees = [tuple(sorted(f.degree() for f, _ in poly.factor()[1])) for poly in polys]
            if not any(l in left and r in right for l, r in (degrees, degrees[::-1])):
                raise ArithmeticError(f"Incorrect Frobenius cycle lengths at p={p}, t={t}")
            total += 1
    if total != 207:
        raise ArithmeticError(f"Unexpected number of separable degree-24 fibres: {total}")
    print(f"Both factor-degree patterns agree with Frey curve point counts in {total} fibres.")


def residue_filter(model, p):
    """Allowed s modulo a split prime. A vanishing leading term permits a pole."""
    w = next(x for x in range(p) if x*x % p == 5)

    def has_root(pairs, root):
        coeffs = [(a + root*b) % p for a, b in pairs]
        if coeffs[-1] == 0:
            return True
        for y in range(p):
            value = 0
            for c in reversed(coeffs):
                value = (value*y+c) % p
            if value == 0:
                return True
        return False

    good = set()
    for s in range(p):
        pairs = [(int(a(s)) % p, int(b(s)) % p) for a, b in model]
        if has_root(pairs, w) and has_root(pairs, -w):
            good.add(s)
    return good


def search_height(model, height):
    filters = []
    for p in range(13, 201):
        if p % 5 in (1, 4) and all(p % d for d in range(2, isqrt(p)+1)):
            good = residue_filter(model, p)
            inverses = [0] + [pow(d, -1, p) for d in range(1, p)]
            filters.append((p, good, inverses))
    count = exact = hits = 0
    for a in range(1, height+1):
        for b in range(1, height+1):
            if gcd(a, b) != 1:
                continue
            count += 1
            # t=−a/b gives s=a/(a+b). Retain s=∞ at each prime.
            if any((a+b) % p and a*inv[(a+b) % p] % p not in good for p, good, inv in filters):
                continue
            exact += 1
            t = Fraction(-a, b)
            factors, separable = fibre(model, t)
            if factors:
                hits += 1
                print("K-root at", t, "separable:", separable, "factors:", factors)
    print(f"{count} reduced negative parameters of height ≤ {height}. "
          f"{exact} required exact factorization. {hits} had a root in Q(√5).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="verify against PolQ5Gundlach-11.tar.gz")
    parser.add_argument("--t", type=Fraction, help="test a nonbranch rational parameter")
    parser.add_argument("--height", type=int, help="test every negative rational up to this height")
    args = parser.parse_args()
    if args.archive is None and args.t is None and args.height is None:
        parser.error("specify --archive, --t or --height")
    if args.height is not None and args.height < 1:
        parser.error("--height must be positive")
    model = read_model()
    if args.archive is not None:
        verify_archive(model, args.archive)
        verify_frobenius_fibres(model)
    if args.t is not None:
        roots, separable = fibre(model, args.t)
        print("Separable fibre:", separable, "factors giving a root in Q(√5):", roots)
    if args.height is not None:
        search_height(model, args.height)
