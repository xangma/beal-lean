# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the characteristic-zero branch locus of the degree-20 map to s."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import json
from concurrent.futures import ProcessPoolExecutor
from functools import partial, reduce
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
    data = json.loads((Path(__file__).resolve().parent.parent / "data" / "IsogenyCover19.json").read_text())
    return scale_model(data["coefficients"])


def scale_model(data):
    degree = len(data) - 1
    rows = []
    for j, row in enumerate(data):
        divisor = 253125 ** (degree - j)
        assert all(a % divisor == b % divisor == 0 for a, b in row)
        rows.append([(a // divisor, b // divisor) for a, b in row])
    return rows


def modular_discriminant(rows, p, w, disc_degree):
    ring = nmod_mpoly_ctx.get(("Y", "s"), p, "lex")
    poly = ring.from_dict({
        (j, i): (a + w * b) % p
        for j, row in enumerate(rows) for i, (a, b) in enumerate(row) if a or b
    })
    disc = poly.discriminant("Y")
    assert disc.degrees() == (0, disc_degree)
    coeffs = [0] * (disc_degree + 1)
    for (_, i), c in disc.to_dict().items():
        coeffs[int(i)] = int(c)
    return coeffs


def combine(left, right):
    m, a = left
    n, b = right
    inverse = pow(m, -1, n)
    return m * n, [x + m * (((y - x) * inverse) % n) for x, y in zip(a, b, strict=True)]


def reconstruct_block(rows, disc_degree, primes):
    # Merge blocks of comparable size to keep the CRT inverses and products small.
    blocks = {}
    for p in primes:
        w = int(fmpz(5).sqrtmod(p))
        positive = modular_discriminant(rows, p, w, disc_degree)
        negative = modular_discriminant(rows, p, -w, disc_degree)
        half, invw = (p + 1) // 2, pow(2 * w, -1, p)
        residues = [(x + y) * half % p for x, y in zip(positive, negative)]
        residues.extend((x - y) * invw % p for x, y in zip(positive, negative))
        block = p, residues
        k = 0
        while k in blocks:
            block = combine(blocks.pop(k), block)
            k += 1
        blocks[k] = block
    return reduce(combine, (blocks[k] for k in sorted(blocks)))


def integer_discriminant(rows, disc_degree=1360, *, shift=0, workers=1):
    # Substitute Y -> 2^shift Y. The discriminant scales by 2^(shift*d*(d-1)).
    # In both embeddings each partial of the binary form has row norm <= d*height.
    # The Sylvester determinant of size 2*d-2 is ±d^(d-2) times the discriminant.
    degree = len(rows) - 1
    size = 2 * degree - 2
    height = max(sum(abs(a) + 3 * abs(b) for a, b in row) << (shift * j) for j, row in enumerate(rows))
    bound = (factorial(size) * (degree * height) ** size) >> (shift * degree * (degree - 1))
    modulus, primes = 1, []
    for p in count(2**61 - 1, -2):
        if p % 5 in (1, 4) and fmpz(p).is_prime():
            primes.append(p)
            modulus *= p
            if modulus > 2 * bound:
                break
    assert 1 <= workers <= len(primes)
    blocks = [primes[i::workers] for i in range(workers)]
    compute = partial(reconstruct_block, rows, disc_degree)
    if workers == 1:
        full, coefficients = compute(blocks[0])
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            full, coefficients = reduce(combine, pool.map(compute, blocks))
    assert full == modulus
    print(f"CRT: {len(primes)} primes, {modulus.bit_length()} bits, bound {bound.bit_length()} bits", flush=True)
    lifted = [c if 2 * c < modulus else c - modulus for c in coefficients]
    width = disc_degree + 1
    return fmpz_poly(lifted[:width]), fmpz_poly(lifted[width:])


def verify_square(real, irrational, orders=(16, 14), root_degree=665):
    x = fmpz_poly([0, 1])
    known = x**orders[0] * (x - 1) ** orders[1]
    a, r = divmod(real, known)
    b, s = divmod(irrational, known)
    assert not r and not s
    content = a.content().gcd(b.content())
    a, b = a // content, b // content
    # Scale by a nonzero field constant to give square leading coefficient.
    c, d = a[2 * root_degree], b[2 * root_degree]
    norm = c * c - 5 * d * d
    assert norm
    u, v = norm * (c * a - 5 * d * b), norm * (c * b - d * a)
    norm_poly = u * u - 5 * v * v
    root_norm = norm_poly.sqrt()
    assert root_norm**2 == norm_poly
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
            assert max(h.degree(), k.degree()) == root_degree
            return
    raise ArithmeticError("The residual discriminant is not a square up to a field constant")


def verify_double_roots(rows, orders=(16, 14), root_degree=665):
    p, w = 1009, 244
    disc = nmod_poly(modular_discriminant(rows, p, w, 2 * root_degree + sum(orders)), p)
    x = nmod_poly([0, 1], p)
    remainder, rem = divmod(disc, x**orders[0] * (x - 1) ** orders[1])
    factors = remainder.factor()[1]
    assert not rem and sum(h.degree() for h, _ in factors) == root_degree
    assert all(e == 2 and h(0) and h(1) for h, e in factors)
    data = [nmod_poly([(a + w * b) % p for a, b in row], p) for row in rows]
    for h, _ in factors:
        modulus = fmpz_mod_poly_ctx(p)(list(map(int, h)))
        field = fq_default_ctx(modulus=modulus, fq_type="FQ_NMOD")
        ring = fq_default_poly_ctx(field)
        coeffs = [field(list(map(int, row % h))) for row in data]
        fibre = ring(coeffs)
        if fibre.degree() < len(rows) - 1:
            fibre = ring(coeffs[::-1])  # avoid a root at infinity
        assert fibre.degree() == len(rows) - 1 and fibre.gcd(fibre.derivative()).degree() == 1
    print(f"{root_degree} off-branch discriminant roots, each a single unramified double crossing")


if __name__ == "__main__":
    rows = scaled_rows()
    verify_square(*integer_discriminant(rows))
    verify_double_roots(rows)
