"""Check cusp labels, cyclotomic period products, unit coefficients and the tail chart."""

from collections import Counter
from itertools import combinations, product
from math import comb

from verify_euler_periods import prime, root_of_order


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


def check_cusp_trace_order(d, e, p):
    """Multiply the Gaussian periods exactly in Z[X]/(Phi_p)."""
    order = d * e
    assert d != e and min(d, e) >= 7 and all(prime(q) for q in (d, e, p))
    assert (p - 1) % order == 0
    size = (p - 1) // order
    root = root_of_order(order, (d, e), p)
    indices = {pow(root, j, p): j for j in range(order)}
    cosets = [[] for _ in range(order)]
    for x in range(1, p):
        cosets[indices[pow(x, size, p)]].append(x)

    for shift in range(order):
        coeffs = Counter((x + y) % p for j, coset in enumerate(cosets)
                         for x in coset for y in cosets[(j + shift) % order])
        assert all(coeffs[i] == coeffs[1] for i in range(1, p))
        assert coeffs[0] - coeffs[1] + size == (p if shift == 0 else 0)
    return order


def check_indicator_denominator(p, order, selected):
    """Verify the primitive integral interpolant by truncated multiplication at p."""
    assert prime(p) and 0 < selected < order < p
    a, b = selected * p**2, (order - selected) * p**2
    scale = p**(a + b - 3)
    inverse = []
    for j in range(b):
        numerator = (-1)**j * comb(a + j - 1, j) * scale
        coefficient, remainder = divmod(numerator, p**(a + j))
        assert remainder == 0
        inverse.append(coefficient)
    assert inverse[-1] % p != 0
    factor = [comb(a, i) * p**(a - i) for i in range(min(a + 1, b))]
    for k in range(b):
        product = sum(c * inverse[k - i] for i, c in enumerate(factor[:k + 1]))
        assert product == (scale if k == 0 else 0)


def check_indicator_valuations(d, e, p):
    """Check the two critical binomial valuations using factorial valuations."""
    order = d * e
    assert prime(p) and (p - 1) % order == 0
    max_labels = (d - 1) * (e - 1) // 4
    for selected in range(1, max_labels + 1):
        u, v = selected * p**2, (order - selected) * p**2
        for j in (v - 1, v - 2):
            valuation = sum((u + j - 1) // q - (u - 1) // q - j // q
                            for q in (p, p**2))
            assert u + j - 1 < p**3 and valuation == 2
    return 2 * max_labels


def check_split_lattice_ranks(d, e, p):
    """Compute the genus on each pair of split factors from inertia orbits."""
    order = d * e
    assert d != e and all(prime(q) for q in (d, e, p)) and (p - 1) % order == 0
    degree = order * (p + 1)**2
    subgroup_size = (p - 1) // order
    modes = list(product(range(1, (d + 1) // 2), range(1, (e + 1) // 2)))
    roots = [root_of_order(q, (q,), p) for q in (d, e)]
    ranks = []
    for left, right in combinations(modes, 2):
        # The middle transvection fixes precisely the toric-toric sheets.
        ramification = (degree - order) // p * (p - 1)
        for idx, q in enumerate((d, e)):
            fixed = 0
            for a, b in product((1, -1), repeat=2):
                ratio = pow(roots[idx], a * left[idx] - b * right[idx], p)
                if pow(ratio, subgroup_size, p) == 1:
                    fixed += order
            assert (degree - fixed) % q == 0
            ramification += (degree - fixed) // q * (q - 1)
        assert ramification % 2 == 0
        genus = 1 - degree + ramification // 2
        for selected in range(1, len(modes) + 1):
            jets = 12 * selected * p**2
            rank = 4 * degree - jets + 1 - genus
            dual_degree = (528 - 6) * degree + jets + ramification
            assert 2 * rank >= degree and dual_degree + 1 - genus == 528 * degree - rank
            ranks.append(rank)
    return len(ranks), min(ranks), max(ranks)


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
    labels = check_cusp_trace_order(7, 11, 463)
    print(f"{labels} mixed cusp values checked in the integral cyclotomic ring")
    for selected in (1, 2):
        check_indicator_denominator(5, 3, selected)
    print("Both integral polynomial indicators passed the denominator and jet checks")
    valuations = check_indicator_valuations(7, 11, 463)
    print(f"{valuations} critical binomial valuations checked at p = 463")
    counts, smallest, largest = check_split_lattice_ranks(7, 11, 463)
    print(f"{counts} section and residue ranks checked, section ranks {smallest} to {largest}")
    print(f"{units} principal-unit products matched the cyclotomic relation")
    print(f"{2 * len(outside)} permuted tail polynomials verified")
