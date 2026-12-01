"""Compute the two necessary CM boundary divisors at 2 for outside primes q > r."""
from argparse import ArgumentParser
from functools import reduce
from math import gcd

from verify_balanced_characters import is_prime
from verify_signature3511 import FiniteField


def primitive_binary_field(degree):
    """Choose a monic binary polynomial for which X generates the nonzero elements."""
    for tail in range(1, 1 << degree, 2):
        coefficients = [(tail >> i) & 1 for i in range(degree)]
        try:
            return FiniteField(2, coefficients)
        except ValueError:  # The residue of X did not have order 2^degree - 1.
            continue
    raise ArithmeticError("No primitive polynomial found")


def dyadic_boundary_contents(q, r):
    if not (q > r > 2 and is_prime(q) and is_prime(r)):
        raise ValueError("q and r must be primes with q > r > 2")
    n = q * r
    degree = next(f for f in range(1, (q - 1) * (r - 1) + 1) if pow(2, f, n) == 1)
    field = primitive_binary_field(degree)

    def trace_difference_content(pairs):
        # Choose zeta_N = zeta_q*zeta_r. Each Jacobi term adds one monomial.
        counts = [[0] * r for _ in range(q)]
        counts[0][0] = field.size + 1
        for x in range(2, field.size):
            log_x, log_one_minus_x = field.log[x], field.log[1 ^ x]
            for a, b in pairs:
                exponent = a * log_x + b * log_one_minus_x
                counts[exponent % q][exponent % r] += 1

        # Eliminate the last row and column using Phi_q and Phi_r.
        coefficients = (
            counts[i][j] - counts[-1][j] - counts[i][-1] + counts[-1][-1]
            for i in range(q - 1) for j in range(r - 1)
        )
        return reduce(gcd, coefficients, 0)

    zero = trace_difference_content(((q - r, -q - r), (-2 * r, q + r)))
    infinity = trace_difference_content(((q - r, q + r), (2 * q, -q - r)))
    return field.size, zero, infinity


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("q", type=int)
    parser.add_argument("r", type=int)
    args = parser.parse_args()
    size, zero, infinity = dyadic_boundary_contents(args.q, args.r)
    print(f"Q = {size}, D_0 = {zero}, D_infinity = {infinity}")
