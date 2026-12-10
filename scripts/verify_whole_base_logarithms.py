"""Exact controls for the whole-base order and size conditions. Python 3.10+."""

from math import gcd, isqrt


def depth(value, prime):
    assert value
    n = 0
    while value % prime == 0:
        value //= prime
        n += 1
    return n


def crt(classes):
    value, modulus = 0, 1
    for residue, other in classes:
        step = (residue - value) * pow(modulus, -1, other) % other
        value += step * modulus
        modulus *= other
    return value, modulus


def coprime_lift(classes, avoid=1, lower=1):
    value, modulus = crt(classes)
    new = avoid
    while (common := gcd(new, modulus)) > 1:
        new //= common
    if new > 1:
        value, modulus = crt([(value, modulus), (1, new)])
    if value < lower:
        value += ((lower - value + modulus - 1) // modulus) * modulus
    assert gcd(value, avoid) == 1
    return value


def ratio_at_depth(target, exponent, prime, wanted):
    """Choose a unit x with v_prime(x^exponent-target) exactly wanted."""
    x = next(x for x in range(1, prime) if pow(x, exponent, prime) == target % prime)
    inverse = pow(exponent * pow(x, exponent - 1, prime), -1, prime)
    modulus = prime
    for _ in range(wanted):
        next_modulus = modulus * prime
        digit = ((target - pow(x, exponent, next_modulus)) // modulus) * inverse % prime
        x += digit * modulus
        modulus = next_modulus
    return (x + prime**wanted) % modulus, modulus


def has_order_factor(value, factor, prime):
    """Test the full factor-primary component of a residue unit."""
    assert (prime - 1) % factor == 0 and gcd(value, prime) == 1
    prime_to_factor = (prime - 1) // factor**depth(prime - 1, factor)
    return pow(value, prime_to_factor, prime) != 1


def local_root(value, label, prime, precision):
    v = depth(value, prime)
    assert v % label == 0
    modulus = prime**precision
    unit = value // (prime**v)
    inverse = pow(label, -1, (modulus // prime) * (prime - 1))
    root = prime ** (v // label) * pow(unit, inverse, modulus) % modulus
    assert pow(root, label, modulus) == value % modulus
    return root, modulus


def check_cross_orders(bases):
    # The companion is B at A and C, and C at B.
    for owner, companion, factor, prime in [(0, 1, 7, 113), (1, 2, 5, 41), (2, 1, 3, 73)]:
        assert bases[owner] % (factor * prime) == 0
        assert has_order_factor(bases[companion] ** 2 % prime, factor, prime)


def check_fixed_part_controls():
    r, p, s = 127, 131, 137
    places = (2, 3, 5, 7, 41, 73, 113)
    for prime in (*places, r, p, s, 17, 89):
        assert all(prime % i for i in range(2, isqrt(prime) + 1))

    t = 2 ** (p - 2)
    m_classes, n_classes = [(1, 2)], [(1, 2)]
    # At 17 and 89 a depth of one certifies the loss of the global root.
    for prime, sign, wanted, factor in [
        (7, 1, r, None), (113, 1, r, 7), (17, 1, 1, None),
        (3, -1, s, None), (73, -1, s, 3), (89, -1, 1, None),
    ]:
        ratio, modulus = ratio_at_depth(sign * t, 2 * p, prime, wanted)
        n_local = 1
        if factor is not None:
            n_local = next(v for v in range(1, prime)
                           if has_order_factor(2 * ratio**2 * v**4, factor, prime))
        n_classes.append((n_local, modulus))
        m_classes.append((ratio * n_local, modulus))
    for prime in (5, 41):
        n_local = 1 if prime == 5 else next(
            v for v in range(1, prime) if has_order_factor(t * v**(2 * p), 5, prime))
        n_classes.append((n_local, prime**2))
        m_classes.append((prime, prime**2))

    n = coprime_lift(n_classes)
    m = coprime_lift(m_classes, n, lower=2 * n)
    left, right = m**(2 * p), t * n**(2 * p)
    a, b, c = left - right, 2 * (m * n)**2, left + right
    x, y, height = a * a, b**p, c * c
    assert min(a, b, c) > 1 and gcd(x, y) == 1 and x + y == height
    assert y == 2 * (2 ** ((p - 1) // 2) * (m * n)**p)**2
    assert depth(y, 2) == p and depth(a, 17) == depth(c, 89) == 1
    assert [depth(a, q) for q in (7, 113)] == [r, r]
    assert [depth(c, q) for q in (3, 73)] == [s, s]
    check_cross_orders((a, b, c))
    # At all seven places retain more than the entire local term depth.
    a_classes, c_classes, moduli = [], [], []
    for q in places:
        precision = max(depth(term, q) for term in (x, y, height)) + 2
        a_classes.append(local_root(a, r, q, precision))
        c_classes.append(local_root(c, s, q, precision))
        moduli.append(q**precision)
    a_new = coprime_lift(a_classes, b)
    c_new = coprime_lift(c_classes, a_new * b, lower=2 * max(a_new, b))
    assert depth(a_new, 7) == depth(c_new, 3) == 1
    assert s > max(r, p) and c_new >= 2 * max(a_new, b)
    for modulus in moduli:
        assert (pow(a_new, 2 * r, modulus) + y - pow(c_new, 2 * s, modulus)) % modulus == 0
    check_cross_orders((a_new**2, b, c_new**2))
    print("D=2: exact sum (2,131,2), local labels (127,131,137) at seven places.")
    print("Three global least labels (127,131,137): same local depths, positive height defect.")
    print("At the three base radicals the obstructing orders contain 7 at 113, 5 at 41, 3 at 73.")


def check_divisor_control():
    p = 19
    h = p - 2
    a, b, c = 2**h - 1, 2, 2**h + 1
    assert a**2 + b**p == c**2 and gcd(a * c, b) == gcd(a, c) == 1
    for owner, companions, labels in [(a, (b, c), (p, 2)),
                                      (b, (a, c), (2, 2)),
                                      (c, (a, b), (2, p))]:
        difference = companions[0] ** (2 * labels[0]) - companions[1] ** (2 * labels[1])
        if owner == 2:
            assert depth(difference, 2) == p + 1
            assert all(v**2 % 4 == 1 for v in companions)
        else:
            assert difference % owner**2 == 0 and gcd(difference // owner**2, owner) == 1
            assert all(pow(v**2, h, owner) == 1 for v in companions)
            assert all(pow(4, j, owner) != 1 for j in range(1, h))
    print("For h=17 the squared companion orders at both odd bases are 17; dyadic depth is 20.")


if __name__ == "__main__":
    check_fixed_part_controls()
    check_divisor_control()
