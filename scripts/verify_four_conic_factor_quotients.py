# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Check the conic ratios and the complete fixed loci of the three visible involutions."""

from itertools import product

from sympy import I, expand, symbols


def same_point(left, right):
    return expand(left[0]*right[1] - left[1]*right[0]) == 0


def negate(point):
    return (-point[0], point[1])


def invert(point):
    return (point[1], point[0])


def on_curve(x, y, p, q):
    a, b = (c**p for c in x)
    c, d = (c**q for c in y)
    return expand((a+b)*c - (a-b)*d) == 0


def check():
    m, n = symbols("m n")
    U, V, W = 2*m*n, m**2-n**2, m**2+n**2
    assert same_point((W+V, U), (m, n))
    assert same_point((V, W+U), (m-n, m+n))

    zero, inf = (0, 1), (1, 0)
    one, minus = (1, 1), (-1, 1)
    plus_i, minus_i = (I, 1), (-I, 1)
    candidates = (zero, inf, one, minus, plus_i, minus_i)
    # These contain all fixed coordinates of z -> -z, 1/z or -1/z on P^1.
    actions = [
        lambda x, y: (negate(x), invert(y)),
        lambda x, y: (invert(x), negate(y)),
        lambda x, y: (negate(invert(x)), negate(invert(y))),
    ]
    for p, q in product((1, 3), repeat=2):
        # Only the residues mod 4 matter on these six projective points.
        expected = [
            {(zero, minus), (inf, one)},
            {(one, zero), (minus, inf)},
            ({(plus_i, plus_i), (minus_i, minus_i)} if p == q else
             {(plus_i, minus_i), (minus_i, plus_i)}),
        ]
        for action, locus in zip(actions, expected):
            fixed = set()
            for x, y in product(candidates, repeat=2):
                sx, sy = action(x, y)
                if same_point(x, sx) and same_point(y, sy) and on_curve(x, y, p, q):
                    fixed.add((x, y))
            assert fixed == locus
    print("Both homogeneous conic ratios agree identically.")
    print("All four odd residue pairs mod 4 give exactly 2 fixed points on each involution.")


if __name__ == "__main__":
    check()
