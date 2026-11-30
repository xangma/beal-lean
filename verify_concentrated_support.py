"""Check the finite cusp labels, first unit coefficients and permuted tail chart."""

from collections import Counter
from itertools import product
from math import comb

from verify_euler_periods import prime


def vector_label(sheet, p):
    """The quotient vector modulo simultaneous prime-field scaling."""
    ys = tuple(a for _, y in sheet for a in y)
    first = next((a for a in ys if a), 0)
    if not first:
        return ys
    scale = pow(first, -1, p)
    return tuple(a * scale % p for a in ys)


def check_cusps(p, f, g):
    elements = tuple(product(range(p), repeat=f))
    vectors = [(x, y) for x, y in product(elements, repeat=2) if any(x) or any(y)]
    weights = Counter()
    seen = set()
    q = p**f
    for sheet in product(vectors, repeat=g):
        if sheet in seen:
            continue
        label = vector_label(sheet, p)
        current = sheet
        width = 0
        while current not in seen:
            assert vector_label(current, p) == label
            seen.add(current)
            width += 1
            current = tuple(
                (tuple((a + b) % p for a, b in zip(x, y)), y) for x, y in current
            )
        assert current == sheet and width == (p if any(label) else 1)
        weights[label] += width
    for label, weight in weights.items():
        nonzero = sum(any(label[i:i + f]) for i in range(0, len(label), f))
        scalars = p - 1 if nonzero else 1
        assert weight == scalars * q**nonzero * (q - 1)**(g - nonzero)
        assert weight <= (p - 1) * q**g
    assert len(weights) == 1 + (q**g - 1) // (p - 1)
    assert sum(weights.values()) == (q**2 - 1)**g
    return len(seen)


def unit_relation(e, p, exponents, scalar):
    """Multiply the units in (Z/e²)[X]/(X^p−1), then reduce modulo Phi_p."""
    modulus = e**2
    coeffs = [1] + [0] * (p - 1)
    for i, count in enumerate(exponents):
        for _ in range(count):
            coeffs = [(x - e * scalar * coeffs[(j - i) % p]) % modulus
                      for j, x in enumerate(coeffs)]
    coeffs[0] = (coeffs[0] - 1) % modulus
    return len(set(coeffs)) == 1


def check_units(e, p):
    if e**p <= 500:
        cases = list(product(range(e), repeat=p))
    else:
        cases = [(b,) * p for b in range(e)]
        cases.extend(tuple((b + (i == j)) % e for i in range(p))
                     for j in range(p) for b in range(e))
        cases.extend(tuple(pow(i + b, k, e) for i in range(p))
                     for b in range(e) for k in range(1, e - 1))
    for row in cases:
        for scalar in range(1, e):
            assert unit_relation(e, p, row, scalar) == (len(set(row)) == 1)
    return len(cases) * (e - 1)


def check_tail(j, copies):
    """Reduce ((1+pi Z)^(copies*j)−1)/pi^j using j/pi^(j−1) = −1 mod pi."""
    result = {}
    for k in range(1, copies * j + 1):
        unit = comb(copies * j, k)
        valuation = 0
        while unit % j == 0:
            valuation += 1
            unit //= j
        depth = k - j + (j - 1) * valuation
        assert depth >= 0
        if depth == 0:
            result[k] = unit * (-1)**valuation % j
    assert result == {1: -copies % j, j: copies % j}


if __name__ == "__main__":
    sheets = sum(check_cusps(*case) for case in
                 [(3, 1, 1), (3, 1, 3), (3, 2, 2), (5, 1, 3), (5, 2, 1), (7, 1, 2)])
    units = sum(check_units(e, p) for e, p in [(7, 3), (3, 5), (7, 13), (11, 17)])
    outside = [j for j in range(7, 50) if prime(j)]
    for j in outside:
        for copies in (1, 2):
            check_tail(j, copies)
    print(f"{sheets} vector sheets counted with their inertia multiplicities")
    print(f"{units} principal-unit products matched the cyclotomic relation")
    print(f"{2 * len(outside)} permuted tail polynomials verified")
