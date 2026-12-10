"""Replay the rational image and local cubics at n=2540 with cypari==2.5.7."""

from itertools import combinations, product

from cypari import pari

from verify_cube_product_partition import partition_rows, rank_mod_three


def check_rank_and_saturation(n):
    curve = pari.ellinit([0, 0, n, 0, 0])
    point = pari([-7 * 13, -(7**3)])
    assert 7**3 + 13**3 == n and curve.ellisoncurve(point)
    lower, upper, _, _ = curve.ellrank(0, [point])
    assert (int(lower), int(upper)) == (1, 1)
    assert int(curve.elltors()[0]) == 3 and int(point[1]) == -(7**3)

    prime = 17
    assert int(curve.disc()) % prime and prime % 9 == 8
    reduced = pari.ellinit([0, 0, n, 0, 0], prime)
    reduced_point = pari([int(value) % prime for value in point])
    assert int(reduced.ellcard()) == prime + 1
    assert list(map(int, reduced.ellmul(reduced_point, 3))) == [0, 0]
    six_point = list(map(int, reduced.ellmul(reduced_point, (prime + 1) // 3)))
    assert six_point == [0, 10]
    print(f"PARI {pari('version()')}: rank bounds [{lower},{upper}], torsion order 3")
    print(f"mod 17: group order 18, 6G = {six_point}, index prime to 3 modulo torsion")


def has_hensel_seed(coefficients, prime):
    """Set one coordinate to zero and solve for a unit with the other fixed at 1."""
    modulus = 27 if prime == 3 else prime
    for a, b in combinations(coefficients, 2):
        if a % prime and b % prime:
            for root in range(1, modulus):
                if root % prime and (a * root**3 + b) % modulus == 0:
                    return True
    return False


def check_partitions(n):
    blocks = (4, 5, 127)
    assert n == 4 * 5 * 127
    primes, rows = partition_rows(n)
    assert primes == [2, 5, 127] and rows == {127: [0, 0, 0]}
    assert len(primes) - rank_mod_three(rows.values(), len(primes)) == 3
    inverse_weights = [pow(int(pari.valuation(n, q)), -1, 3) for q in primes]
    types = set()
    checked = 0
    for labels in product(range(3), repeat=len(blocks)):
        coefficients = [1, 1, 1]
        for block, label in zip(blocks, labels):
            coefficients[label] *= block
        descent_class = coefficients[0] * coefficients[1]**2
        vector = tuple(int(pari.valuation(descent_class, q)) * weight % 3
                       for q, weight in zip(primes, inverse_weights))
        assert vector == tuple((label + 1) % 3 for label in labels)
        if len(set(vector)) > 1:
            types.add(tuple(sorted(coefficients)))
        coefficients[2] *= -1
        for prime in (2, 3, 5, 127):
            assert has_hensel_seed(coefficients, prime), (coefficients, prime)
        checked += 1
    assert checked == 27 and len(types) == 4 and (1, 20, 127) in types
    print(f"matrix nullity 3, Hensel seeds for {checked} assignments at 2, 3, 5, 127")
    print("everywhere locally soluble nonconstant types:", sorted(types))


if __name__ == "__main__":
    check_rank_and_saturation(2540)
    check_partitions(2540)
