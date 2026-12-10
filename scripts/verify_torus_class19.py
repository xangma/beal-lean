# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the strict upper bound on the incidence torus class number."""

from math import factorial, isqrt

from flint import arb, arb_series, ctx, fmpq, fmpq_poly, nmod_poly
from torus_euler19 import characteristic, good, model_indices, representation
from verify_torus_local19 import verify as verify_components
from verify_canonical19 import check

EPSILON = fmpq(1, 2)
WEIGHTS = (fmpq(10, 11), fmpq(1, 3), fmpq(1, 16), fmpq(1, 4))
CUTOFF = 100_000
CONDUCTOR = 5**6 * 2**16 * 3**8 * 19**10


def check_zero_inequality():
    """Prove the paired-zero minorant on the strip by a rational polynomial on each quarter of [0,1]."""
    x = fmpq_poly([0, 1])
    one = fmpq_poly([1])
    e = EPSILON
    d = e**2 + (1 + 2 * e) * x
    c = e**2 + (1 - e**2) * x
    numerator = d - (1 - x) * c
    denominator = d + (1 - x) * c
    # On the strip boundary x = Re(w) = |w|². For the reflected zero,
    # z = e*w/(e+w), Re(z) = e*(1+e)*x/d and |z|² = e²*x/d.
    re_w = [one, x]
    re_z_scaled = [one, e * (1 + e) * x]
    degree = len(WEIGHTS)
    for k in range(2, degree + 1):
        re_w.append(2 * x * re_w[-1] - x * re_w[-2])
        re_z_scaled.append(2 * e * (1 + e) * x * re_z_scaled[-1] - e**2 * x * d * re_z_scaled[-2])
    # atanh(numerator/denominator) >= sum of its first eight nonnegative terms.
    lower = sum((numerator**k * denominator ** (15 - k) / k for k in range(1, 16, 2)), fmpq_poly())
    right = sum(
        (a * (re_w[k] * d**degree + re_z_scaled[k] * d ** (degree - k)) for k, a in enumerate(WEIGHTS, 1)),
        fmpq_poly(),
    )
    remainder, constant = divmod(lower * d**degree - denominator**15 * right, x)
    check(not constant and remainder.degree() == 37, "Zero-minorant polynomial")
    for j in range(4):
        # x = (j+(j+1)u)/(4(1+u)), u >= 0; clear the factor (1+u)^37.
        linear = (j + (j + 1) * x) / 4
        transformed, scale = fmpq_poly(), one
        for coefficient in reversed(list(remainder)):
            transformed = transformed * linear + coefficient * scale
            scale *= 1 + x
        check(all(t >= 0 for t in transformed), "Negative coefficient on a zero-kernel interval")


def weighted_jet(series):
    return series[0] + sum(
        (-1) ** k * k * arb(a) * arb(EPSILON) ** k * series[k] for k, a in enumerate(WEIGHTS, 1)
    )


def arch_and_zeta(log_scale):
    s = arb_series([1 + arb(EPSILON), 1])
    arch = weighted_jet(s * log_scale + 6 * s.lgamma()) - log_scale
    # The quadratic characters of Q(sqrt(5),sqrt(-19)) are the Legendre
    # symbols modulo 5 and 19 and their product. Use exact periodic Hurwitz sums.
    log_zeta = s.zeta().log()
    for factors in ((5,), (19,), (5, 19)):
        conductor = 95 if len(factors) == 2 else factors[0]
        values = arb_series([0])
        for k in range(1, conductor):
            character = 1
            for prime in factors:
                symbol = pow(k, (prime - 1) // 2, prime)
                character *= -1 if symbol == prime - 1 else symbol
            if character:
                values += character * s.zeta(arb(k) / conductor)
        log_zeta += (values * (-s * arb(conductor).log()).exp()).log()
    return arch, weighted_jet(log_zeta)


def primes_up_to(bound):
    sieve = bytearray(b"\1") * (bound + 1)
    for n in range(2, isqrt(bound) + 1):
        if sieve[n]:
            sieve[n * n :: n] = b"\0" * ((bound - n * n) // n + 1)
    return (p for p in range(2, bound + 1) if sieve[p])


def local_polynomials(p, bound):
    """Yield (norm, target Euler denominator, Frobenius trace on the quadratic permutation invariants)."""
    if p in (2, 3):
        yield p * p, (1, -2, 1), 2
    elif p == 5:
        yield 5, (1, 0, 0, 1, 0, 0, 1), 2
    elif p == 19:
        for _ in range(2):
            yield 19, (1, -1), 1
    elif p % 5 in (2, 3):
        if p * p <= bound:
            yield p * p, characteristic(good(p, None)), 2
    else:
        trace = 2 if pow(-19, (p - 1) // 2, p) == 1 else 0
        roots = nmod_poly([-1, -1, 1], p).roots()
        check(len(roots) == 2, "Split base prime")
        for root, _ in roots:
            yield p, characteristic(good(p, int(root))), trace


def finite_correction():
    correction = arb(0)
    powers_used = 0
    for p in primes_up_to(CUTOFF):
        for q, poly, trace in local_polynomials(p, CUTOFF):
            log_q = arb(q).log()
            power, k = q, 1
            traces = [0]
            while power <= CUTOFF:
                t = -sum(poly[j] * traces[k - j] for j in range(1, min(k, len(poly))))
                if k < len(poly):
                    t -= k * poly[k]
                traces.append(t)
                permutation_trace = 2 if trace == 0 and k % 2 == 0 else trace
                delta = t - 3 * permutation_trace
                check(delta <= 0, "Local majorant")
                if delta:
                    y = k * log_q
                    z = arb(EPSILON) * y
                    weight = 1 + sum(arb(a) * z**i / factorial(i - 1) for i, a in enumerate(WEIGHTS, 1))
                    correction += delta * (-(1 + arb(EPSILON)) * y).exp() * weight / k
                powers_used += 1
                k += 1
                power *= q
    return correction, powers_used


def verify():
    verify_components()
    representation()
    model_indices()
    check_zero_inequality()
    with ctx.workprec(160):
        prior_cap = ctx.cap
        try:
            ctx.cap = len(WEIGHTS) + 1
            scale = arb(CONDUCTOR).sqrt() / (2 * arb.pi()) ** 6
            arch, zeta = arch_and_zeta(scale.log())
        finally:
            ctx.cap = prior_cap
        correction, count = finite_correction()
        # verify_torus_units19 proves R_H' > 40366917690/2187.
        c_upper = scale * 2187 / (12 * 40366917690)
        upper = c_upper * (arch + 3 * zeta + correction).exp()
        check(upper < arb(181282) / 100000, "Torus class-number upper bound")
        check(count == 9680, "Wrong prime-power count")
        print(f"Verified {count} prime ideal powers up to {CUTOFF}.")
        print(f"Arch {arch.str(18)}; weighted log zeta {zeta.str(18)}; correction {correction.str(18)}.")
        print(f"Computed upper bound {upper.str(20)}. With the certified full unit group, h < 1.81282.")


if __name__ == "__main__":
    verify()
