"""Exact checks of the label counts, signed reductions and split controls."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, factorial, lcm, prod

from verify_cubic_collisions import group, mu


def check_labels(e):
    L = lcm(*e)
    R = prod(e)
    step = [L//d for d in e]
    beta = max(Fraction((d+1)//2, d) for d in e)
    lower = (R//L)*(int(beta*L)+1)
    inside = escapes = 0
    for v in product(*(range(d) for d in e)):
        f = [j*k for j, k in zip(v, step, strict=True)]
        total = sum(f)
        inside += total <= L
        # All heights in [0,1] with these residues, in units of 1/L.
        for j in range(3):
            z = total-j*L
            if not 0 <= z <= L or not total:
                continue
            # Is there a way to subtract j unit vectors on distinct axes
            # landing inside the closed difference body?
            if j == 0 or (j == 1 and total-max(f) <= L):
                continue
            if j == 2:
                assert f[2] < L and 2*L-f[0]-f[1] < L
                continue
            assert j == 1 and all(L-z < a < z for a in f)
            assert R*z//L >= lower
            escapes += 1
    n = inside+1
    mink = (5*R+11)//12
    assert lower >= max(n, mink)
    return (n > mink)-(n < mink), escapes


def split(a, b, c, u, factors):
    x, y = a**4, b**4
    h = x+y
    g = h*h-x*y
    assert g == prod(factors) and pow(c, u, g) == h < c**u
    roots = mu(x, y, g)
    axes = [(4, 0, 0), (0, 4, 0), (0, 0, u)]
    expected = {tuple(v-w for v, w in zip(p, q, strict=True))
                for p in axes for q in axes}
    seen = set()
    for i, j, k in product(range(-4, 5), range(-4, 5), range(-u, u+1)):
        t = (i*u, j*u, 4*k)
        if max(sum(max(0, sign*z) for z in t) for sign in (-1, 1)) > 4*u:
            continue
        if pow(a, i, g)*pow(b, j, g)*pow(c, k, g) % g in roots:
            seen.add((i, j, k))
    assert seen == expected
    m, exponent, _ = group(x, y, (a, b, c), g)
    local = [group(x, y, (a, b, c), q)[0] for q in factors]
    assert m % 4 == 0 and exponent % (m//4) == 0
    lower = 4*(4*((u+1)//2)+1)
    assert max(local) < lower <= m
    print("plane bound", lower)
    print(g, 'closed relations', len(seen)-1, 'M, E, local', m, exponent, local)


if __name__ == '__main__':
    volume = sum(Fraction(comb(3, j), factorial(j)*factorial(3-j)) for j in range(4))
    assert volume/8 == Fraction(5, 12)
    labels = (3, 4, 5, 7, 11, 13, 17, 19)
    tests = [check_labels(e) for e in combinations_with_replacement(labels, 3)]
    print('N vs Minkowski (<,=,>):', [sum(c == i for c, _ in tests) for i in (-1, 0, 1)])
    print('candidate residues:', sum(n for _, n in tests))
    split(4, 5, 237026, 7, [3, 7, 13, 37, 61])
    split(3, 5, 333213, 5, [49, 13, 19, 37])
