"""Exact character and inertia checks for the full diagonal sextic.

Run with python3 -I -B verify_diagonal_sextic.py.
"""

from itertools import combinations, product
from math import gcd, isqrt


def check_projectors(weights):
    # Representatives of the diagonal automorphism group have last entry zero.
    group = list(product(range(6), repeat=2))
    trace = (2, 1, -1, -2, -1, 1)  # zeta^i + zeta^(-i)
    cohomology = set()
    for r, s, _ in weights:
        pair = {(r, s), (-r % 6, -s % 6)}
        assert len(pair) == 2 and pair.isdisjoint(cohomology)
        cohomology.update(pair)
        coefficients = [trace[(r * i + s * j) % 6] for i, j in group]
        # These coefficients are invariant under inversion. The following sum is
        # twice the Fourier value of 36 times the projector, and is an integer.
        for a, b in group:
            twice_value = sum(
                c * trace[(a * i + b * j) % 6]
                for c, (i, j) in zip(coefficients, group)
            )
            assert twice_value == (72 if (a, b) in pair else 0)
    assert len(cohomology) == 20


def check_seed(weights):
    q = 378569
    assert all(q % divisor for divisor in range(2, isqrt(q) + 1))
    coefficients = (2 * q, 13**5, 5**5)
    coordinates = (2, 1, 5)
    terms = tuple(c * x**6 for c, x in zip(coefficients, coordinates))
    assert terms == (2**7 * q, 13**5, 5**11)
    assert terms[0] + terms[1] == terms[2]
    assert all(gcd(i, j) == 1 for i, j in combinations(terms, 2))
    assert terms[0] % q**2 != 0

    # At each of q,13,5 only one coefficient has positive valuation.
    profiles = set()
    for weight in weights:
        orders = []
        for prime in (q, 13, 5):
            exponent = 0
            for c, w in zip(coefficients, weight):
                while c % prime == 0:
                    exponent += w
                    c //= prime
            orders.append(6 // gcd(6, exponent))
        profiles.add(tuple(orders))
    assert len(profiles) == len(weights)
    print(f"Seed {terms[0]} + {terms[1]} = {terms[2]}, coordinates {coordinates}")
    print(f"{len(profiles)} distinct inertia triples at ({q}, 13, 5): {sorted(profiles)}")


def main():
    weights = [w for w in product(range(1, 6), repeat=3) if sum(w) == 6]
    assert len(weights) == 10
    check_projectors(weights)
    print("10 projector numerators checked on all 36 characters; 20 eigenspaces")
    check_seed(weights)


if __name__ == "__main__":
    main()
