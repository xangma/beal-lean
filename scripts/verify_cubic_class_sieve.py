"""Necessary split residue and 23-adic tests for P = 2^23 - 1."""
from itertools import product
from math import isqrt

P = 2**23 - 1
M = 23**2


def at_split_prime(q, r, pairs):
    assert (q-1) % 69 == 0 and all(q % j for j in range(2, isqrt(q)+1))
    roots = [x for x in range(q) if pow(x, 3, q) == P % q]
    assert len(roots) == 3
    chi = [pow(x, (q-1)//23, q) for x in range(q)]
    g = [chi[(1+x) % q] for x in roots]
    assert 0 not in g and len(set(g)) > 1
    # If q divides t, V is a unit. Equal characters force i = 0.
    assert [i for i in range(23) if len({pow(c, i, q) for c in g}) == 1] == [0]
    # Otherwise divide by -epsilon * t^23 * P^s. A zero imposes no condition.
    rows = [[chi[(v+x**r) % q] for x in roots] for v in range(q)]
    kept = set()
    for i, s in pairs:
        target = [pow(c, i, q)*pow(chi[P % q], -s, q) % q for c in g]
        if any(all(c == 0 or c == z for c, z in zip(row, target)) for row in rows):
            kept.add((i, s))
    return kept


def mul(u, v):
    a, b, c = u
    x, y, z = v
    return ((a*x+P*(b*z+c*y)) % M, (a*y+b*x+P*c*z) % M, (a*z+b*y+c*x) % M)


def lift_test():
    # In (Z/529)[T]/(T^3-P), c^23 is determined by c modulo 23.
    rows = set()
    for c in product(range(23), repeat=3):
        t = (1, 1, 0)
        for _ in range(23):
            t = mul(t, c)
        rows.add(t)
    assert not [x for x, y, z in rows if x % 23 and y == z == 0]
    assert [x for x, y, z in rows if (y, z) == (1, 0)] == [1]
    print("23-adic test:", 23**3, "inputs, only constant term 1 with tail (1,0)")


for r, expected in [(1, [32, 4, 2]), (2, [32, 6, 2])]:
    pairs = set(product(range(23), repeat=2))
    counts = []
    for prime in (277, 967, 1657):
        pairs = at_split_prime(prime, r, pairs)
        counts.append(len(pairs))
    assert counts == expected
    assert pairs == ({(0, 15), (1, 0)} if r == 1 else {(0, 7), (1, 7)})
    print("r =", r, "counts", counts, "surviving (i,s)", sorted(pairs))
lift_test()
