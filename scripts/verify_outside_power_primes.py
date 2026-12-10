"""Test all possible good parameters at p in the outside-coordinate theorem."""

from argparse import ArgumentParser
from math import gcd, lcm

from verify_euler_periods import prime


def residue_degree(d, e, p):
    value, degree = 1, 0
    while True:
        value = value * p % (d * e)
        degree += 1
        if value % d in (1, d - 1) and value % e in (1, e - 1):
            return degree, value


def binomial_tables(p):
    fact = [1] * p
    for i in range(1, p):
        fact[i] = fact[i - 1] * i % p
    inv = [1] * p
    inv[-1] = pow(fact[-1], -1, p)
    for i in range(p - 1, 0, -1):
        inv[i - 1] = inv[i] * i % p
    return fact, inv


def digit_coefficient(b, c, target, t, p, tables):
    """Coefficient of X^target in (1-X)^b (1-tX)^c with b+c=p-1."""
    fact, inv = tables
    lower, upper = max(0, target - b), min(c, target)
    power = pow(t, lower, p)
    result = 0
    for i in range(lower, upper + 1):
        j = target - i
        result += inv[j] * inv[b - j] * inv[i] * inv[c - i] * power
        power = power * t % p
    sign = -1 if target % 2 else 1
    return result * fact[b] * fact[c] * sign % p


def primitive_traces(d, e, p, t, degree, tables):
    """Yield every primitive deck trace mod p over the field of p^degree elements."""
    n = d * e
    stride = (p**degree - 1) // n
    weights = (d - e, -d - e, d + e)
    for j in range(1, n):
        if gcd(j, n) != 1:
            continue
        a, b, c = (stride * (j * w % n) for w in weights)
        value = pow(t, -e * j * stride, p)
        for _ in range(degree):
            a, a_digit = divmod(a, p)
            b, b_digit = divmod(b, p)
            c, c_digit = divmod(c, p)
            assert b_digit + c_digit == p - 1
            value *= digit_coefficient(b_digit, c_digit, p - 1 - a_digit, t, p, tables)
            value %= p
        yield j, value


def surviving_parameters(d, e, p):
    if len({d, e, p}) != 3 or min(d, e) < 7 or p < 5 or not all(prime(v) for v in (d, e, p)):
        raise ValueError("Use distinct primes d,e >= 7 and p >= 5")
    f, sign = residue_degree(d, e, p)
    if sign != d * e - 1:
        raise ValueError("The two outside inertia tori must both be nonsplit")
    order = gcd(p - 1, 2 * lcm((d - 1) // 2, (e - 1) // 2))
    tables = binomial_tables(p)
    survivors = []
    for t in range(2, p):
        if pow(t, order, p) == 1:
            traces = primitive_traces(d, e, p, t, 2 * f, tables)
            if all(value == 1 for _, value in traces):
                survivors.append(t)
    return survivors


def direct_traces(d, e, p, t, relation):
    """Independent character sum. The field generator satisfies x^h = sum r_i x^i."""
    h, n = len(relation), d * e
    size = p**h - 1
    one = (1,) + (0,) * (h - 1)
    zero = (0,) * h
    value = one
    logs = {}
    roots = []
    for i in range(size):
        assert value not in logs
        logs[value] = i
        if i % (size // n) == 0:
            roots.append(value)
        shifted = (0,) + value[:-1]
        value = tuple((a + value[-1] * r) % p for a, r in zip(shifted, relation))
    assert value == one and len(roots) == n
    buckets = [0] * n
    constant = -e * logs[(t,) + (0,) * (h - 1)]
    for x, log_x in logs.items():
        y = tuple((a - b) % p for a, b in zip(one, x))
        z = tuple((a - t * b) % p for a, b in zip(one, x))
        if y != zero and z != zero:
            exponent = constant + (d - e) * log_x - (d + e) * logs[y] + (d + e) * logs[z]
            buckets[exponent % n] += 1
    result = {}
    for j in range(1, n):
        if gcd(j, n) == 1:
            trace = tuple(
                -sum(count * roots[k * j % n][i] for k, count in enumerate(buckets)) % p
                for i in range(h)
            )
            assert trace[1:] == zero[1:]
            result[j] = trace[0]
    return result


def self_test():
    # Degree four uses a smaller deck order to allow complete enumeration.
    for d, e, p, relation in [(7, 11, 307, (7, 1)), (5, 17, 13, (2, 0, 1, 1))]:
        for t in (2, p - 1):
            expected = direct_traces(d, e, p, t, relation)
            actual = dict(primitive_traces(d, e, p, t, len(relation), binomial_tables(p)))
            assert actual == expected, (d, e, p, t)
            print(f"F_{p}^{len(relation)}, t={t}: all {len(actual)} deck traces agree")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("primes", nargs="*", type=int, help="d e p, or omit for the direct checks")
    args = parser.parse_args()
    if args.primes:
        if len(args.primes) != 3:
            parser.error("supply three primes d e p")
        try:
            d, e, p = args.primes
            for first, second in [(d, e), (e, d)]:
                print(f"({first}, {second}): {surviving_parameters(first, second, p)}")
        except ValueError as exc:
            parser.error(str(exc))
    else:
        self_test()
