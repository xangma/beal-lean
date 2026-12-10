# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the low-height obstruction and the zero-free edge for strict characters."""

import json
from functools import lru_cache
from math import comb, isqrt

from flint import acb, arb, ctx, fmpq, fmpz, nmod_poly

from verify_canonical19 import HERE, check
DATA = HERE.parent / "data"
from verify_class_generators19 import DISCRIMINANT, EXCEPTIONAL, possible_shapes
from verify_middle19_valuations import POINTS, spread_group
from verify_strict_zeros19 import NORM_BOUND, archimedean_bound


SCALE = 10**10
DELTA = fmpq(1, 6)
SUPPORT = 14
# Convolve the width-10 triangle with four uniform boxes on [-1,1].
KNOTS = [(shift - 2 * j, c * (-1)**j * comb(4, j))
         for shift, c in ((14, 1), (4, -2)) for j in range(5) if shift - 2 * j > 0]
AT_ZERO = sum(c * k**5 for k, c in KNOTS)
NORMALIZATION = fmpq(AT_ZERO, 16 * 120)


def value_at(x):
    value = arb(0)
    for knot, coefficient in KNOTS:
        if x < knot:
            value += coefficient * (knot - x)**5
        else:
            check(x >= knot, "Unresolved spline breakpoint")
    return value / (AT_ZERO * (DELTA * x).cosh())


def rounded_down(x):
    return int((SCALE * x).lower().floor().unique_fmpz())


def rounded_up(x):
    return int((SCALE * x).upper().ceil().unique_fmpz())


def negative_counts():
    """Maximum number of negative degree-one signs at two split places of K."""
    group = spread_group()
    representatives = {(): 0, (1,): 1, (1, 4, 5): 2, (1, 28, 29): 2,
                       (1, 2, 28, 29, 30, 44, 45, 46, 51): 6, POINTS: 16}
    covered = set()
    relative = {}
    for fixed, bound in representatives.items():
        covered.update(tuple(sorted(g[s] for s in fixed)) for g in group)
        largest = max(sum((a & s).bit_count() % 2 for s in fixed) for a in range(64))
        check(largest == bound, "Incorrect representative sign bound")
        relative[len(fixed)] = max(relative.get(len(fixed), 0), bound)
    check(covered == {tuple(s for s in POINTS if s == g[s]) for g in group}, "Missing fixed-point type")
    absolute = {}
    for n, a in relative.items():
        for m, b in relative.items():
            absolute[n + m] = max(absolute.get(n + m, 0), a + b)
    return absolute


def prime_bounds():
    poly = json.loads((DATA / "CompactBitangent19.json").read_text())["polynomial"]
    limit = int(arb(SUPPORT).exp().floor().unique_fmpz())
    negative = negative_counts()

    @lru_cache(maxsize=None)
    def weights(norm):
        # Positive signed weights, odd-power weights and the full-strip ceiling.
        total = odd = ceiling = arb(0)
        power, exponent = norm, 1
        log_norm = arb(norm).log()
        while power <= limit:
            w = log_norm * value_at(exponent * log_norm) / arb(power).sqrt()
            check(w >= 0, "Negative prime weight")
            total += w
            if exponent % 2:
                odd += w
            ceiling += 4 * log_norm / (1 + power)
            power *= norm
            exponent += 1
        return total, odd, ceiling

    lower = upper = 0
    root = isqrt(limit)
    for p in range(2, limit + 1):
        # The inert quadratic base precludes degree-one primes.
        if p > root and p % 5 in (2, 3):
            continue
        if not fmpz(p).is_prime():
            continue
        if p > root:
            roots = nmod_poly(poly, p).roots()
            if not roots:
                continue
            simple = sum(e == 1 for _, e in roots)
            degree = sum(e for _, e in roots)
            counts = [n for n in range(simple, degree + 1) if n in negative]
            check(counts, "No compatible count of degree-one primes")
            coefficient = min(counts) if p <= NORM_BOUND else min(n - 2 * negative[n] for n in counts)
            total, _, ceiling = weights(p)
            lower += rounded_down(coefficient * total)
            upper += rounded_up(max(counts) * ceiling)
            continue
        if p in EXCEPTIONAL:
            shapes = [tuple(d for d, n in EXCEPTIONAL[p].items() for _ in range(n))]
        else:
            shapes = possible_shapes(nmod_poly(poly, p).factor()[1])
        signed_sums, ceilings = [], []
        for shape in shapes:
            signed = ceiling = arb(0)
            for d in shape:
                norm = p**d
                if norm <= limit:
                    total, odd, top = weights(norm)
                    signed += total if p in EXCEPTIONAL or norm <= NORM_BOUND else total - 2 * odd
                    ceiling += top
            signed_sums.append(rounded_down(signed))
            ceilings.append(rounded_up(ceiling))
        lower += min(signed_sums)
        upper += max(ceilings)
    return fmpq(lower, SCALE), fmpq(upper, SCALE)


def high_transform_bound():
    """Bound (1+t²)|Phi| for |t| >= 3 by convolving a box-transform bound with sech."""
    a = arb(5) / 2
    half = arb(1) / 2
    c = 4 * a.cosh()**2 / NORMALIZATION
    mass = (4 * a.sinh())**2 * (2 * half.sinh())**4 / NORMALIZATION
    pi = arb.pi()
    grid = 128
    h = arb(1) / grid

    @lru_cache(maxsize=None)
    def envelope(j):
        # |u - j/grid| <= h. Bound the undamped transform first by its mass at Re z=1/2.
        if j <= 1:
            return rounded_up(mass)
        y = j * h
        sine = min(rounded_up(abs(y.sin()) + h), SCALE)
        upper = c * (fmpq(sine, SCALE)**2 + half.sinh()**2)**2 / (y - h)**6
        return min(rounded_up(mass), rounded_up(upper))

    density = [(i, rounded_up(3 * h / (3 * pi * h * min(abs(i), abs(i + 1))).cosh()))
               for i in range(-3 * grid, 3 * grid)]
    tail = 4 * mass / pi * (-9 * pi).exp()
    maximum = 0
    for j in range(3 * grid, 10 * grid):
        enclosure = sum(prob * envelope(abs(j - i)) for i, prob in density)
        end = (j + 1) * h
        maximum = max(maximum, rounded_up((1 + end**2) * (fmpq(enclosure, SCALE**2) + tail)))

    # At t >= 10, split the frequency integral at |v| = t/3. Both bounds decrease with t.
    t = arb(10)
    far = (1 + t**2) * (c * half.cosh()**4 / (2 * t / 3)**6 + 4 * mass / pi * (-pi * t).exp())
    return fmpq(max(maximum, rounded_up(far)), SCALE)


def log_derivative_mass(log_disc):
    pi, euler = arb.pi(), arb.const_euler()
    arch = 3 * (-euler - pi.log()) + 24 * (1 - euler - (2 * pi).log())
    remainder = 54 * (1 + arb(NORM_BOUND).log()) / NORM_BOUND
    return log_disc / 2 + arch + remainder


def zero_free_edge(log_disc):
    # The log derivative for the zeta and strict characters has the same gamma factor.
    h = fmpq(1, 1550)
    sigma = 1 + h
    pi = arb.pi()

    def arch(t):
        s = acb(sigma, t)
        return 3 * ((s / 2).digamma().real - pi.log()) + 24 * (s.digamma().real - (2 * pi).log())

    r = arb(4)**(-sigma)
    dyadic = 12 * arb(4).log() * (4 * r**2) * fmpq(9, 32)
    bound = 4 * log_disc + 3 * arch(0) + 4 * arch(3) + arch(6) + 4 / sigma + 25 * h - dyadic
    check(bound < fmpq(71783, 100) < 4 / (h + fmpq(1, 10000)) - 3 / h, "Zero-free edge failed")


def verify():
    log_disc = arb(DISCRIMINANT).log()
    prime_sum, ceiling = prime_bounds()
    deficit = 2 * prime_sum - archimedean_bound(log_disc, value_at, NORMALIZATION, DELTA)
    high = high_transform_bound()
    mass = log_derivative_mass(log_disc)
    floor = log_disc - 54 * (arb.const_euler() + (4 * arb.pi()).log()) - 6
    check(ceiling < fmpq(6216, 100) and floor > fmpq(7543, 100), "Full-strip test ceiling failed")
    check(high < fmpq(67, 1000) and mass < 86, "High transform or zero-mass bound failed")
    check(deficit > fmpq(923, 100) and high * mass < fmpq(566, 100), "Low-height localization failed")
    zero_free_edge(log_disc)
    print(f"Signed prime sum >= {prime_sum}.")
    print("Zero-sum deficit > 9.23. Total absolute high-zero contribution < 5.66.")
    print(f"Full-strip prime ceiling {ceiling}, archimedean floor > 75.43. Zero-free edge verified.")
    print("Every nontrivial strict character forces a zero with 2/3 < Re(s) < 9999/10000 and pi/28 < |Im(s)| < 3.")


if __name__ == "__main__":
    with ctx.workprec(128):
        verify()
