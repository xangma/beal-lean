# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Recover the stored quadratic-field factor directly from Milio's level-19 archive."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import argparse
import json
from itertools import count
from math import isqrt
from pathlib import Path

from flint import fmpz, nmod_mpoly_ctx

from verify_cover19 import coefficient_rows, conjugate_product, primitive_norm


def recover(rows):
    # Order the coefficients as in the JSON file. Work with the sum of each
    # pair of conjugates and its difference times one fixed difference / 5.
    # Both integers are invariant under swapping modular factors.
    monomials = [(j, i) for j in range(21) for i in range(41)]
    expected = [4 * f for f in rows]
    terms = {(j, i): int(c) for j, f in enumerate(rows) for i, c in enumerate(f) if c}
    leading = isqrt(int(rows[-1].leading_coefficient()))
    assert leading**2 == rows[-1].leading_coefficient()
    sums = [0] * len(monomials)
    products = [0] * len(monomials)
    modulus, anchor = 1, None
    for p in count(2**61 - 1, -2):
        if p % 5 not in (1, 4) or not fmpz(p).is_prime():
            continue
        ring = nmod_mpoly_ctx.get(("Y", "s"), p, "lex")
        polynomial = ring.from_dict({m: c % p for m, c in terms.items()})
        factors = polynomial.factor()[1]
        if len(factors) != 2 or any(f.degrees() != (20, 40) or e != 1 for f, e in factors):
            continue
        left, right = [
            [leading * int(f.get(m, 0)) % p for m in monomials] for f in (g.to_dict() for g, _ in factors)
        ]
        if anchor is None:
            anchor = max(i for i, (a, b) in enumerate(zip(left, right)) if a != b)
        delta = (left[anchor] - right[anchor]) * pow(5, -1, p) % p
        inverse = pow(modulus, -1, p)
        for i, (a, b) in enumerate(zip(left, right)):
            sums[i] += modulus * ((a + b - sums[i]) * inverse % p)
            products[i] += modulus * (((a - b) * delta - products[i]) * inverse % p)
        modulus *= p
        root = isqrt(products[anchor])
        if not root or root**2 != products[anchor]:
            continue

        def balanced(c):
            return c if 2 * c <= modulus else c - modulus

        differences = list(map(balanced, products))
        if any(b % root for b in differences):
            continue
        pairs = [(balanced(a), b // root) for a, b in zip(sums, differences)]
        data = [pairs[41 * j : 41 * (j + 1)] for j in range(21)]
        if conjugate_product(coefficient_rows(data)) == expected:
            return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    data = recover(primitive_norm(args.archive))
    print(
        json.dumps(
            {"field": "w^2 = 5", "variables": ["s", "Y"], "coefficients": data}, separators=(",", ":")
        )
    )
