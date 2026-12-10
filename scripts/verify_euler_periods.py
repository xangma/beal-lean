"""Test the Euler period condition at a prime ell splitting modulo d*e*p."""

from argparse import ArgumentParser
from math import isqrt


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def root_of_order(order, factors, ell):
    for seed in range(2, ell):
        root = pow(seed, (ell - 1) // order, ell)
        if all(pow(root, order // q, ell) != 1 for q in factors):
            return root
    raise ArithmeticError("No root of the required order")


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def gcd_degree(left, right, p):
    left, right = trim(left.copy()), trim(right.copy())
    while right:
        inverse = pow(right[-1], -1, p)
        while len(left) >= len(right):
            shift = len(left) - len(right)
            quotient = left[-1] * inverse % p
            for i, coefficient in enumerate(right):
                left[shift + i] = (left[shift + i] - quotient * coefficient) % p
            trim(left)
        left, right = right, left
    return len(left) - 1


def split_root(d, e, p, ell):
    if len({d, e, p, ell}) != 4 or min(d, e) < 7 or p < 5:
        raise ValueError("Use distinct primes d,e >= 7, p >= 5, and ell")
    if not all(prime(q) for q in (d, e, p, ell)) or (ell - 1) % (d * e * p):
        raise ValueError("All four inputs must be prime and ell must be 1 modulo d*e*p")
    return root_of_order(d * e, (d, e), ell)


def dominant_witness(d, e, p, ell):
    """Return a rectangle corner and its nontrivial p-th power symbol, or None."""
    root = split_root(d, e, p, ell)

    def traces(step, order):
        return [(pow(root, step * i, ell) + pow(root, -step * i, ell)) % ell
                for i in range(order // 2 + 1)]

    xs, ys = traces(e, d), traces(d, e)
    symbols = [[pow(y - x, (ell - 1) // p, ell) for y in ys] for x in xs]
    # These fixed row and column avoid the exceptional (0, 0) corner.
    row, col = 2, (e - 1) // 2
    for i, entries in enumerate(symbols):
        for j, symbol in enumerate(entries):
            if i == 0 and j == 0:
                continue
            numerator = symbol * symbols[row][col] % ell
            denominator = entries[col] * symbols[row][j] % ell
            if numerator != denominator:
                return (i, j), numerator * pow(denominator, -1, ell) % ell
    return None


def period_test(d, e, p, ell, check_nodes=False):
    """Return the degree of the gcd. Zero excludes ell as a ramification place."""
    root = split_root(d, e, p, ell)
    n = d * e
    omega = root_of_order(p, (p,), ell)
    logs = {pow(omega, j, ell): j for j in range(p)}

    def log_residue(unit):
        return logs[pow(unit % ell, (ell - 1) // p, ell)]

    s, t = pow(d - e, -1, n), pow(d + e, -1, n)
    outer = [pow(root, s * k, ell) for k in range(n)]
    inner = [pow(root, t * k, ell) for k in range(n)]
    kernel = [-2 * log_residue(n) % p]
    kernel.extend(log_residue((1 - outer[k]) * (1 - inner[k])) for k in range(1, n))
    if check_nodes:
        for i in range(n):
            assert log_residue(-outer[i] * inner[i] * pow(n, -2, ell)) == kernel[0]
            for j in range(n):
                if j != i:
                    value = (outer[i] - outer[j]) * (inner[i] - inner[j])
                    assert log_residue(value) == kernel[(j - i) % n]

    difference = [0] * n
    for k, coefficient in enumerate(kernel):
        difference[p * k % n] += coefficient
        difference[k] -= coefficient

    # Phi_de = (1-X^de)(1-X)/((1-X^d)(1-X^e)).
    degree = (d - 1) * (e - 1)
    series = [0] * (degree + 1)
    for offset in range(0, degree + 1, d):
        for k in range(offset, degree + 1, e):
            series[k] += 1
    phi = [1] + [(series[k] - series[k - 1]) % p for k in range(1, degree + 1)]
    if check_nodes:
        symbol = dominant_witness(d, e, p, ell)
        constant_mode = any(
            gcd_degree(phi, [(kernel[0] - c) % p, *kernel[1:]], p) == degree
            for c in range(p)
        )
        assert (symbol is None) == constant_mode
    return gcd_degree(phi, [c % p for c in difference], p)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dominant", action="store_true",
                        help="test whether all primitive period values agree")
    parser.add_argument("primes", nargs="*", type=int, metavar="prime",
                        help="d e p ell; omit to run the certificate checks")
    args = parser.parse_args()
    if args.primes:
        if len(args.primes) != 4:
            parser.error("supply d e p ell")
        if args.dominant:
            witness = dominant_witness(*args.primes)
            print(f"nonconstant: corner {witness[0]}, symbol {witness[1]}"
                  if witness else "constant on the primitive roots")
        else:
            print(period_test(*args.primes))
    else:
        for data, expected in [((7, 11, 13, 2003), 0), ((7, 11, 43, 19867), 60)]:
            degree = period_test(*data, check_nodes=True)
            assert degree == expected, (data, degree)
            print(f"{data}: period gcd degree {degree}")
