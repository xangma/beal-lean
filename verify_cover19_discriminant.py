# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the characteristic-zero branch locus of the degree-20 map to s."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import json
from itertools import count
from math import factorial
from pathlib import Path

from flint import (
    fmpz,
    fmpz_poly,
    fmpz_mod_poly_ctx,
    fq_default_ctx,
    fq_default_poly_ctx,
    nmod_mpoly_ctx,
    nmod_poly,
)


def scaled_rows():
    data = json.loads(Path(__file__).with_name("IsogenyCover19.json").read_text())
    rows = []
    for j, row in enumerate(data["coefficients"]):
        d = 253125 ** (20 - j)  # G(s,253125Y)/253125^20
        assert all(a % d == 0 and b % d == 0 for a, b in row)
        rows.append([(a // d, b // d) for a, b in row])
    return rows


def modular_discriminant(rows, p, w):
    ring = nmod_mpoly_ctx.get(("Y", "s"), p, "lex")
    poly = ring.from_dict(
        {(j, i): (a + w * b) % p for j, row in enumerate(rows) for i, (a, b) in enumerate(row)}
    )
    disc = poly.discriminant("Y")
    assert disc.degrees() == (0, 1360)
    coeffs = [0] * 1361
    for (_, i), c in disc.to_dict().items():
        coeffs[int(i)] = int(c)
    return coeffs


def integer_discriminant(rows):
    # The l1-norm of every row coefficient of either binary partial is at
    # most 20H in both real embeddings. Their Sylvester determinant has size
    # 38, and is ±20^18 times the discriminant. This bounds even coefficients
    # above degree 1360, whose residues are zero at every reconstruction prime.
    height = max(sum(abs(a) + 3 * abs(b) for a, b in row) for row in rows)
    bound = factorial(38) * (20 * height) ** 38
    coefficients = [0] * (2 * 1361)
    modulus = 1
    used = 0
    for p in count(2**61 - 1, -2):
        if p % 5 not in (1, 4) or not fmpz(p).is_prime():
            continue
        w = int(fmpz(5).sqrtmod(p))
        positive = modular_discriminant(rows, p, w)
        negative = modular_discriminant(rows, p, -w)
        half, invw = (p + 1) // 2, pow(2 * w, -1, p)
        residues = [(x + y) * half % p for x, y in zip(positive, negative)]
        residues.extend((x - y) * invw % p for x, y in zip(positive, negative))
        inv = pow(modulus, -1, p)
        for i, r in enumerate(residues):
            coefficients[i] += modulus * (((r - coefficients[i]) * inv) % p)
        modulus *= p
        used += 1
        if modulus > 2 * bound:
            break
    print(f"CRT: {used} primes, {modulus.bit_length()} bits, bound {bound.bit_length()} bits")
    lifted = [c if 2 * c < modulus else c - modulus for c in coefficients]
    return fmpz_poly(lifted[:1361]), fmpz_poly(lifted[1361:])


def verify_square(real, irrational):
    x = fmpz_poly([0, 1])
    known = x**16 * (x - 1) ** 14
    a, r = divmod(real, known)
    b, s = divmod(irrational, known)
    assert not r and not s
    # Scale by a nonzero field constant to give square leading coefficient.
    c, d = a[1330], b[1330]
    norm = c * c - 5 * d * d
    assert norm
    u, v = norm * (c * a - 5 * d * b), norm * (c * b - d * a)
    root_norm = (u * u - 5 * v * v).sqrt()
    assert root_norm**2 == u * u - 5 * v * v
    for sign in (root_norm, -root_norm):
        try:
            h = (2 * (u + sign)).sqrt()
            radicand, rem = divmod(2 * (u - sign), 5)
            if rem:
                continue
            k = radicand.sqrt()
        except ValueError:
            continue
        if h * k == -2 * v:
            k = -k
        if h * h + 5 * k * k == 4 * u and h * k == 2 * v:
            assert max(h.degree(), k.degree()) == 665
            return
    raise ArithmeticError("The residual discriminant is not a square up to a field constant")


def verify_double_roots(rows):
    p, w = 1009, 244
    disc = nmod_poly(modular_discriminant(rows, p, w), p)
    x = nmod_poly([0, 1], p)
    remainder, rem = divmod(disc, x**16 * (x - 1) ** 14)
    factors = remainder.factor()[1]
    assert not rem and sum(h.degree() for h, _ in factors) == 665
    assert all(e == 2 and h(0) and h(1) for h, e in factors)
    data = [nmod_poly([(a + w * b) % p for a, b in row], p) for row in rows]
    for h, _ in factors:
        modulus = fmpz_mod_poly_ctx(p)(list(map(int, h)))
        field = fq_default_ctx(modulus=modulus, fq_type="FQ_NMOD")
        ring = fq_default_poly_ctx(field)
        coeffs = [field(list(map(int, row % h))) for row in data]
        fibre = ring(coeffs)
        if fibre.degree() < 20:
            fibre = ring(coeffs[::-1])  # avoid a root at infinity
        assert fibre.degree() == 20 and fibre.gcd(fibre.derivative()).degree() == 1
    print("665 off-branch discriminant roots, each a single unramified double crossing")


if __name__ == "__main__":
    rows = scaled_rows()
    verify_square(*integer_discriminant(rows))
    verify_double_roots(rows)
