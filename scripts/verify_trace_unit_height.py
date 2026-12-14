"""Exact finite controls for TraceUnitHeight.md. No height search."""

from itertools import product
from math import isqrt, prod


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def check_quotient(m, p):
    # Here the roots are split. Equalities modulo p can occur even when
    # the number-field quotient is not torsion.
    roots = [a for a in range(1, p) if pow(a, m, p) == 1]
    assert len(roots) == m
    count = collisions = 0
    for x in range(1, p):
        a = pow(x, m, p)
        if a == 1:
            continue
        c = pow(1 - a, -1, p)
        values = {}
        for z in roots:
            t = pow(1 - x*z, -1, p)
            u = (pow(t, m, p) - pow(t - 1, m, p)) % p
            assert u and (c*u - pow(t, m, p)) % p == 0
            values[z] = u
        assert prod(values.values()) % p == 1
        for z in roots[1:]:
            gamma = values[z] * pow(values[pow(z, -1, p)], -1, p) % p
            b = (x - z) * pow(1 - z*x, -1, p) % p
            assert (gamma + pow(b, m, p)) % p == 0
            assert ((1-b)*(1-z*x) - (1+z)*(1-x)) % p == 0
            assert (1+gamma - (1-b)*sum(pow(b, i, p) for i in range(m))) % p == 0
            collisions += gamma == p - 1
            count += 1
    return count, collisions


def check_lifts(m, p):
    # Simulate x close to 1 at a split good prime. For the simple
    # roots used here, 1+gamma has exactly the same depth as 1-x.
    count = 0
    for depth in range(1, 5):
        modulus = p**(depth+1)
        for root in range(2, p):
            if pow(root, m, p) != 1:
                continue
            z = pow(root, p**depth, modulus)
            assert pow(z, m, modulus) == 1
            x = 1 + p**depth
            b = (x-z)*pow(1-z*x, -1, modulus) % modulus
            val = (1-pow(b, m, modulus)) % modulus
            assert val and val % p**depth == 0
            count += 1
    return count


def check_affine_orders(m):
    # Check the power of each affine map on all root indices.
    for c, t in product(range(1, m), range(m)):
        order_bound = m if c == 1 else m-1
        for start in range(m):
            j = start
            for _ in range(order_bound):
                j = (c*j+t) % m
            assert j == start
    return m*(m-1)


def check_constants():
    assert 6+9+4 == 19
    assert 3*19+6+6*9+8 == 125
    assert 4+2*19+6*9+20*9 <= 300
    assert 300+125+1+1 <= 450
    assert 2*(460+1) == 922
    assert 922+1 < 2**10
    assert 256*4 == 2**10
    assert 2**10 * 681 < 2**20
    assert 2**20 * 3**4 * 2 < 2**28


if __name__ == "__main__":
    orders = fields = quotients = collisions = lifts = 0
    for m in (3, 5, 7, 11, 13, 17, 19):
        orders += check_affine_orders(m)
        for p in range(2, 258):
            if (p-1) % m or not prime(p):
                continue
            fields += 1
            num, zeros = check_quotient(m, p)
            quotients += num
            collisions += zeros
            lifts += check_lifts(m, p)
    assert collisions > 0
    check_constants()
    print(f"{fields} pairs (m,p), {quotients} quotients, {collisions} modular zeros of 1+gamma")
    print(f"{lifts} lifts, {orders} affine maps and arithmetic constants passed")
