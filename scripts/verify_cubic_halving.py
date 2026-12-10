"""Exact finite checks for the rational halving formulas in PrimitiveCubicPoint.md."""

from fractions import Fraction
from math import gcd


def inverse_halves(x, y):
    """Recover the possible unordered positive primitive half triples."""
    terms = (x, y, x + y)
    even = next(term for term in terms if term % 2 == 0)
    odd = sorted(term for term in terms if term % 2)
    halves = []
    v = 1
    while 16 * v**3 <= even:
        u, remainder = divmod(even, 16 * v**3)
        if remainder == 0 and gcd(u, v) == 1 and (u + v) % 2:
            for delta in (1, 3):
                if (v if delta == 1 else u) % 3 == 0:
                    continue
                k = 3 // delta
                left = abs(u - delta * v)
                right = u + delta * v
                odd_outputs = (left * (k * u + v)**3, right * abs(k * u - v)**3)
                if sorted(odd_outputs) == odd:
                    halves.append(tuple(sorted((2 * u, left, right))))
        v += 1
    return halves


def cubic_point(a, b, t):
    return Fraction(-4 * a * b, t**2), Fraction(4 * a * b * (a - b), t**3)


def add_finite(p, q):
    """Add the finite points in this check, whose chords and tangents are nonvertical."""
    x, y = p
    other_x, other_y = q
    if p == q:
        slope = Fraction(3 * x**2, 2 * y)
    else:
        slope = Fraction(other_y - y, other_x - x)
    new_x = slope**2 - x - other_x
    return new_x, slope * (x - new_x) - y


def verify_double(a, b):
    c = a + b
    delta = gcd(3, b - a)
    f, g, h = (term // delta for term in (a + 2 * b, 2 * a + b, b - a))
    x, y, height = a * f**3, c * h**3, b * g**3
    assert x + y == height and gcd(x, y) == 1 and max(c, f) < height
    assert height >= 8 * b and x * y * height % 480 == 0
    assert inverse_halves(x, y) == [(a, b, c)]

    # Use the same twist on both sides, before removing the cube part of abc.
    n = a * b * c
    half = cubic_point(a, b, 1)
    output = cubic_point(x, y, f * g * h)
    for px, py in (half, output):
        assert py**2 == px**3 + 16 * n**2
    assert add_finite(add_finite(half, half), (0, 4 * n)) == output

    pairs = ((a, f), (b, g), (c, h))
    even_index = next(i for i, (term, _) in enumerate(pairs) if term % 2 == 0)
    assert a * f + c * h == b * g
    assert all((i * form)**2 < 3 * height for i, form in pairs)
    u, v = (value // 2 for value in pairs[even_index])
    assert gcd(u, v) == 1 and (u + v) % 2
    assert (4 * u * v) % 8 == 0
    center, step = (v, u) if delta == 1 else (u, v)
    progression = [abs(center + j * step) for j in (-3, -1, 1, 3)]
    labels = sorted(sorted(pair) for pair in pairs if pair[0] % 2)
    assert labels == sorted((sorted(progression[::2]), sorted(progression[1::2])))
    return tuple(sorted((x, y))), (delta, even_index, u % 2)


def main():
    max_height = 240
    small = {}
    regimes = set()
    doubles = 0
    for b in range(2, 61):
        for a in range(1, b):
            if gcd(a, b) == 1:
                output, regime = verify_double(a, b)
                regimes.add(regime)
                doubles += 1
                if sum(output) <= max_height:
                    assert output not in small
                    small[output] = [(a, b, a + b)]

    # Height is at least 8b, so the forward loop includes every half in this range.
    tested = 0
    for height in range(3, max_height + 1):
        for x in range(1, (height + 1) // 2):
            if gcd(x, height) == 1:
                y = height - x
                assert inverse_halves(x, y) == small.get((x, y), [])
                tested += 1
    assert (doubles, len(regimes), tested) == (1101, 12, 8771)
    print(f"{doubles} rational doubles recovered across {len(regimes)} normalization and parity cases.")
    print(f"{tested} primitive sums of heights 3 through {max_height} agree with the forward list.")


if __name__ == "__main__":
    main()
