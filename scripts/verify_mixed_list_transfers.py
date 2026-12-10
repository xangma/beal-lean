"""Check the signed rescalings of all 54 mixed rows to Jaswal, Theorem 1.1(d)–(g)."""

from collections import Counter
from itertools import permutations
from math import lcm

from verify_mixed_power_assignments import coefficient_inventory


FORMS = {
    "d": ((4, 4, 3), (2, -1, 1)),
    "e": ((4, 3, 3), (1, 3, 2)),
    "f": ((4, 3, 3), (1, 4, 1)),
    "g": ((4, 3, 3), (1, 3, 1)),
}


def valuation(n, prime):
    assert n != 0
    depth = 0
    while n % prime == 0:
        n //= prime
        depth += 1
    return depth


def local_image(degrees, source, target, prime, owner):
    """Return the minimum coordinate valuations at the least integral scale, or None."""
    s = [valuation(c, prime) for c in source]
    t = [valuation(c, prime) for c in target]
    nonowners = [i for i in range(3) if i != owner]
    assert s[owner] and all(s[i] == 0 for i in nonowners) and max(t) < 5
    # Replace the full owner depth by its weakest congruent value >= 5.
    # Its target valuation is positive at every integral scale for the other two.
    depths = s.copy()
    while depths[owner] < 5:
        depths[owner] += degrees[owner]
    lower = max(t[i] for i in nonowners)
    for h in range(lower, lower + lcm(*degrees)):
        numerators = [h + depth - ti for depth, ti in zip(depths, t)]
        if all(v % d == 0 for v, d in zip(numerators, degrees)):
            return tuple(v // d for v, d in zip(numerators, degrees))
    return None


def images(row):
    a, b, g, i, j, height, _ = row
    degrees = (a, b, g)
    source = tuple(-c if role == height else c for role, c in zip("EMO", (2**i, 3**j, 1)))
    for name, (target_degrees, coefficients) in FORMS.items():
        for order in permutations(range(3)):
            if degrees != tuple(target_degrees[k] for k in order):
                continue
            target = tuple(coefficients[k] for k in order)
            # Each odd root can absorb its own sign. All quartics share one overall sign.
            if len({source[k] * target[k] > 0 for k in range(3) if degrees[k] == 4}) > 1:
                continue
            bad = []
            for owner, prime in enumerate((2, 3)):
                image = local_image(degrees, source, target, prime, owner)
                if image is None:
                    break
                if min(image) > 0:
                    bad.append(prime)
            else:
                yield name, tuple(bad)


def check_rows():
    _, _, rows = coefficient_inventory()
    counts = Counter()
    assert len(rows) == 54 and set(rows.values()) == {2}
    for row in rows:
        a, b, g, i, j = row[:5]
        matches = list(images(row))
        if (a, b, g) == (3, 3, 4) and i == j:
            assert matches == [("e", () if i == 1 else (2, 3))]
        elif (a, b, g) == (4, 3, 3):
            assert matches == [("g", (2,) if j == 1 else (2, 3))]
        else:
            assert not matches
        category = "no match"
        if matches:
            category = "common factor" if matches[0][1] else "primitive"
        counts[category] += 1
    assert counts == {"primitive": 3, "common factor": 21, "no match": 30}
    print("All 54 signed rows:", dict(sorted(counts.items())))


def multiply_mod_two(a, b):
    """Polynomial multiplication in F_2[t]/(t^3), encoded by the three coefficients."""
    result = 0
    for degree in range(3):
        if b & (1 << degree):
            result ^= a << degree
    return result & 7


def check_direct_match():
    eta = 7  # 1 + t + t^2
    powers = [1]
    for _ in range(4):
        powers.append(multiply_mod_two(powers[-1], eta))
    assert powers == [1, 7, 5, 3, 1]
    assert set(powers[:4]) == {1, 3, 5, 7}  # all units, with fourth power 1
    for u in (0, 1):
        quotient = 1 ^ (((u + 1) % 2) * 6)  # v odd, coefficient of phi + psi
        assert powers[(2 - u) - 1] == quotient

    # The homogeneous formulas of §7.2, j = 2, evaluated at all rational
    # coordinates in Proposition 8.1 for C3. The omitted factor is a nonzero square.
    for n, expected in ((2, (-2, 0)), (3, (0, -12))):
        twice_u = -1476 + 2544*n - 1656*n**2 + 480*n**3 - 52*n**4
        v = 240 - 264*n + 72*n**2 + 8*n**3 - 4*n**4
        assert (twice_u, v) == (2 * expected[0], expected[1])
    # The sole nonzero primitive list entry of (e) gives O+E=M.
    assert 1**4 + 3*(-1)**3 + 2*1**3 == 0
    print("Part (e): even u forces unit exponent 2; both C3 coordinates give a zero term.")


if __name__ == "__main__":
    check_rows()
    check_direct_match()
