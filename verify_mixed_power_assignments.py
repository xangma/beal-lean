"""Replay the finite Frobenius comparisons and list the remaining coefficient equations."""

import argparse
from collections import Counter
from itertools import product
from math import isqrt


def trace(ell, equation):
    """ell minus the number of affine points (one point at infinity)."""
    return ell - sum(
        equation(x, y) % ell == 0 for x, y in product(range(ell), repeat=2)
    )


def square_parameter_traces(ell, twist):
    traces = set()
    for a, b in product({u*u % ell for u in range(ell)}, range(ell)):
        if (a*a + b**3) % ell:
            traces.add(trace(ell, lambda x, y: y*y - x**3 - 3*twist**2*b*x + 2*twist**3*a))
    return traces


def check_frobenius():
    # (|square root of the square term|, target base) in the nonzero PSS list.
    seventh_powers = [(3, 1), (71, 2), (2213459, 65), (15312283, 113), (21063928, 17)]
    assert all(isqrt(a)**2 != a and c % 3 for a, c in seventh_powers)
    assert [a for a, c in seventh_powers if c % 2 == 0] == [71]
    reference = trace(7, lambda x, y: y*y + x*y - x**3 + x*x - 12*x - 8)
    good = square_parameter_traces(7, 1)
    assert reference == -1 and good == {-5, -3, 0, 1, 2, 4}
    assert 2**2 % 7 == (-3) % 7 and square_parameter_traces(7, -3) == good
    assert {abs(t-reference) for t in good | {-8, 8}} == {1, 2, 3, 4, 5, 7, 9}
    print("At 7: 54a1 trace", reference, "and good square-parameter traces", sorted(good))

    reference = trace(17, lambda x, y: y*y - x**3 - x*x + 2*x)
    differences = {abs(t-reference) for t in square_parameter_traces(17, 6) | {-18, 18}}
    assert reference == -6
    assert differences == {1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 13, 14, 24}
    for p in (13, 17):
        assert pow(-6, (p-1)//2, p) == p-1
    print("At 17: 96a1 trace", reference, "and absolute differences", sorted(differences))


def assignments(labels):
    yield (0, 0, 0)
    for owner, degree in enumerate(labels):
        for residue in range(1, degree):
            yield tuple(residue if i == owner else 0 for i in range(3))


def restrictions(a, b, g, i, j):
    """P labels the even term E, p the odd multiple M of 3. See MixedPowerAssignments.md."""
    if b == g == 4 or a == g:
        return None
    force_p_five = a == 4 and i == 2 and g == 3
    force_P_five = b == 4 and j == 2 and g == 3
    if force_p_five and force_P_five:
        return None
    if force_p_five:
        return "p=5, P>5"
    if force_P_five:
        return "P=5, p>5"
    return "distinct primes P,p>=5"


def check_local_depths(row, extra_label):
    a, b, g, i, j, height, restriction = row
    P, p = {"p=5, P>5": (7, 5), "P=5, p>5": (5, 7)}.get(restriction, (11, 13))
    k = i * pow(P, -1, a) % a
    h = j * pow(p, -1, b) % b
    coefficients = [2**(P*k), 3**(p*h), 1]
    coefficients["EMO".index(height)] *= -1
    degrees = (a*P, b*p, g*extra_label)
    for ell, depth in ((2, P*k), (3, p*h)):
        units = [1, 1, 1]
        if ell == 2:
            varying = 1 if b == 3 else 2
        else:
            varying = 0 if a == 4 else 2
            cube = 2 - varying
            if sum(coefficients) % 3:
                units[cube] = -1
        modulus = ell
        for _ in range(depth + 3):
            next_modulus = ell * modulus
            root = units[varying]
            lifts = []
            for digit in range(ell):
                units[varying] = root + digit*modulus
                defect = sum(c*pow(t, d, next_modulus) for c, t, d in zip(coefficients, units, degrees))
                if defect % next_modulus == 0:
                    lifts.append(units[varying])
            assert len(lifts) == 1
            units[varying] = lifts[0]
            modulus = next_modulus


def coefficient_inventory():
    before, after = Counter(), Counter()
    rows = Counter()
    for ds in product((3, 4), repeat=3):
        if len(set(ds)) == 1:
            continue
        for twos, threes in product(assignments(ds), repeat=2):
            before[sum(ds)] += 1
            if not any(twos) or not any(threes):
                continue
            even = next(index for index, residue in enumerate(twos) if residue)
            multiple = next(index for index, residue in enumerate(threes) if residue)
            if even == multiple:
                continue
            other = 3 - even - multiple
            a, b, g = ds[even], ds[multiple], ds[other]
            i, j = twos[even], threes[multiple]
            height = {even: "E", multiple: "M", other: "O"}[2]
            condition = restrictions(a, b, g, i, j)
            if condition is not None:
                after[sum(ds)] += 1
                rows[a, b, g, i, j, height, condition] += 1
    return before, after, rows


def check_inventory(list_rows):
    before, after, rows = coefficient_inventory()
    assert before == {10: 192, 11: 243} and after == {10: 60, 11: 48}
    assert set(rows.values()) == {2}  # exchanging positive summands
    counts = Counter(row[:3] for row in rows)
    assert counts == {(3, 3, 4): 12, (4, 3, 3): 18, (4, 4, 3): 24}
    for row in rows:
        for extra_label in (1, 19):
            check_local_depths(row, extra_label)
    print("Ordered patterns: 192+243 before, 60+48 after the stated tests.")
    print("Up to exchanging summands:", len(rows), "signed equations", sorted(counts.items()))
    print("All 54 rows lift four digits beyond both depths, also with an extra label 19 on O.")
    if list_rows:
        print("a b g i j height exponent-restriction")
        for row in sorted(rows):
            print(*row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="print all signed coefficient rows")
    check_frobenius()
    check_inventory(parser.parse_args().list)
