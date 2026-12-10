# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Locate a Hecke zero forced by a nontrivial quadratic S-class character of E."""

import json
from functools import lru_cache
from math import comb, factorial

from flint import arb, ctx, fmpq, fmpz, nmod_poly

from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_class_generators19 import DISCRIMINANT, EXCEPTIONAL, possible_shapes


NORM_BOUND, HEIGHT, SCALE = 4314, 110, 10**10
DELTA = fmpq(1, 8)


def test_value(x, width):
    """The normalized convolution of boxes of widths a,a,1,1 divided by cosh(x/8)."""
    spline = arb(0)
    for i in range(3):
        for j in range(3):
            y = (1 - i) * width + (1 - j) - x
            if y > 0:
                spline += (-1) ** (i + j) * comb(2, i) * comb(2, j) * y**3
            else:
                check(y <= 0, "Spline breakpoint unresolved")
    return spline / (6 * (width - fmpq(1, 3)) * (DELTA * x).cosh())


def signed_prime_sum(polynomial, width):
    support = int((width + 1).exp().floor().unique_fmpz())

    @lru_cache(maxsize=None)
    def contribution(norm, split):
        total = 0
        power, exponent = norm, 1
        while power <= support:
            value = SCALE * arb(norm).log() * test_value(arb(power).log(), width) / arb(power).sqrt()
            check(value >= 0, "Negative prime weight")
            lower = value.lower().floor() if split or exponent % 2 == 0 else -value.upper().ceil()
            total += int(lower.unique_fmpz())
            exponent += 1
            power *= norm
        return total

    total = 0
    for p in range(2, support + 1):
        if not fmpz(p).is_prime():
            continue
        if p in EXCEPTIONAL:
            shapes = [tuple(d for d, n in EXCEPTIONAL[p].items() for _ in range(n))]
        else:
            h = nmod_poly(polynomial, p)
            if p * p > support and not h.roots():
                continue
            shapes = possible_shapes(h.factor()[1])
        total += min(sum(contribution(p**d, p in EXCEPTIONAL or p**d <= NORM_BOUND) for d in shape)
                     for shape in shapes)
    return fmpq(total, SCALE)


def archimedean_bound(log_disc, value_at, normalization, delta):
    # The first interval contains the singularity of 1/sinh(x/2).
    step = arb(1) / 128
    integral = (54 + 3 * step) * (step / normalization + delta**2 * step**2 / 4)
    end = 16
    for i in range(1, 128 * end):
        x = i * step
        weight = 27 / (x / 2).sinh() + 3 / (x / 2).cosh()
        integral += step * weight * (1 - value_at(x + step))
    integral += 120 * (arb(-end) / 2).exp() / (1 - arb(-end).exp())
    pi = arb.pi()
    return log_disc - 54 * (arb.const_euler() + (8 * pi).log()) - 3 * pi + integral


def zero_tail(width, log_disc):
    radius = 4
    complex_bound = ((width + 1 + radius) / 2).cosh() / (arb(DELTA) * radius).cos()
    variations = [width**2, 2 * width, 4, 8, 16]
    fourth_bound = complex_bound / (width - fmpq(1, 3)) * sum(
        comb(4, k) * factorial(4 - k) * v / radius ** (4 - k) for k, v in enumerate(map(arb, variations))
    )
    check(fourth_bound < fmpq(36816, 10), "Fourth-derivative bound failed")
    h = HEIGHT - 1
    return 4 * fourth_bound / (3 * h**3) * (4 * log_disc + 8 + 108 * (arb(2 * h).log() + fmpq(1, 3)))


def verify():
    polynomial = json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"]
    width, log_disc = arb(13000).log(), arb(DISCRIMINANT).log()
    prime_sum = signed_prime_sum(polynomial, width)
    deficit = 2 * prime_sum - archimedean_bound(
        log_disc, lambda x: test_value(x, width), width - fmpq(1, 3), DELTA
    )
    tail = zero_tail(width, log_disc)
    check(prime_sum >= fmpq(172453221641, 5000000000), "Signed prime sum fell below the published bound")
    check(deficit > fmpq(6379, 1000) and tail < fmpq(6151, 1000), "The finite-height zero test failed")
    print(f"Signed prime sum at least {prime_sum}. Zero-sum deficit exceeds 6.379.")
    print(f"The absolute real-part tail from height {HEIGHT} is below 6.151.")
    print("Every nontrivial quadratic S-class character forces a zero with Re(s)>5/8 and |Im(s)|<110.")


if __name__ == "__main__":
    with ctx.workprec(128):
        verify()
