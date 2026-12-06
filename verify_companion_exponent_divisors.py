"""Exact coefficient and single-triple CRT checks for CompanionExponentDivisors.md."""

from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def quadratic_power(real, imag, exponent, radicand, modulus):
    def multiply(left, right):
        a, b = left
        c, d = right
        return ((a*c + radicand*b*d) % modulus, (a*d + b*c) % modulus)

    result, factor = (1, 0), (real, imag)
    while exponent:
        if exponent % 2:
            result = multiply(result, factor)
        factor = multiply(factor, factor)
        exponent //= 2
    return result


def check_coefficients():
    modulus = 31**2
    quarter = pow(4, -1, modulus)
    assert pow(-7, 15, 31) == 30
    assert quadratic_power(-3*quarter, quarter, 32, -7, modulus) == (1, 217)
    assert pow(2, 1092, 1093**3) == 1 + 487*1093**2
    print("Quadratic depth at 31 is 1; base-two depth at 1093 is 2.")


def unit_sqrt(value, p, digits):
    """Hensel lift a specified unit square at an odd prime."""
    root = next(r for r in range(1, p) if (r*r - value) % p == 0)
    known = 1
    while known < digits:
        known = min(2*known, digits)
        modulus = p**known
        root = (root - (root*root - value)*pow(2*root, -1, modulus)) % modulus
    assert (root*root - value) % (p**digits) == 0
    return root


def valuation(value, p):
    assert value
    depth = 0
    while value % p == 0:
        value //= p
        depth += 1
    return depth


def crt(residues):
    value, product = 0, 1
    for residue, modulus in residues:
        if modulus > 1:
            step = (residue - value)*pow(product, -1, modulus) % modulus
            value += product*step
            product *= modulus
    return value, product


EX, EY, R = 281, 353, 409


def split_parameters(p, owner, depth, digits):
    modulus = p**digits
    i = unit_sqrt(-1, p, digits)
    plus = pow(1 + 4*i, -1, modulus)
    minus = pow(1 - 4*i, -1, modulus)
    if owner == "H":
        # The first component of gamma is p^2 and its conjugate is 2^b.
        b = pow(R, -1, EX*EY)
        first = p*unit_sqrt(plus, p, digits)
        second = unit_sqrt(pow(2, b, modulus)*minus, p, digits)
    else:
        offset = int(R == p)
        k = depth - offset
        inverse = pow(R // p**offset, -1, p)
        if owner == "X":
            component = 1 + (2*i*inverse % p)*p**k
        else:
            component = -(1 + (-2*inverse % p)*p**k)
        first = unit_sqrt(component*plus, p, digits)
        second = unit_sqrt(minus, p, digits)
    return ((first + second)*pow(2, -1, modulus) % modulus,
            (first - second)*pow(2*i, -1, modulus) % modulus)


def dyadic_parameters(digits):
    g, known = 0, 1
    while known < digits:
        known = min(2*known, digits)
        modulus = 2**known
        error = 2*(1 - g*g) + g - 2**(EX-1)
        g = (g - error*pow(1-4*g, -1, modulus)) % modulus
    return 1, g


def local_power(value, p, exponent, digits):
    depth = valuation(value, p)
    if depth % exponent:
        return False
    unit = value // p**depth
    if p == 2:
        return exponent % 2 == 1
    if p == exponent:
        assert digits >= depth + 2
        return pow(unit, p-1, p*p) == 1
    return pow(unit, (p-1)//gcd(p-1, exponent), p) == 1


def check_cycle():
    # Label on X -> Y, label on Y -> H, label on H -> X. Last two primes
    # certify exact exponent two on each summand of this same integer sum.
    places = [(2, "X", 2*EX), (17, "H", R), (EX, "Y", 2*EY),
              (EY, "H", 2*R), (R, "X", 2*EX), (569, "X", 2), (593, "Y", 2)]
    fs, gs = [], []
    for p, owner, depth in places:
        assert prime(p)
        digits = depth + 3
        if p == 2:
            f, g = dyadic_parameters(digits)
        elif p == 17:
            f, g = 1, 0
        else:
            f, g = split_parameters(p, owner, depth//2, digits)
        fs.append((f, p**digits))
        gs.append((g, p**digits))
    f, modulus = crt(fs)
    outside = f
    while (common := gcd(outside, modulus)) != 1:
        outside //= common
    g, _ = crt(gs + [(1, outside)])
    assert gcd(f, g) == 1 and (f+g) % 2 and f*g != 0
    for p, owner, depth in places:
        digits = depth + 3
        modulus = p**digits
        a, b = f % modulus, g % modulus
        real, imag = quadratic_power(a*a-b*b-8*a*b, 4*(a*a-b*b)+2*a*b,
                                     R, -1, modulus)
        x, y = imag**2 % modulus, real**2 % modulus
        height = pow(17*(a*a+b*b)**2, R, modulus)
        terms = {"X": x, "Y": y, "H": height}
        assert (x+y-height) % modulus == 0
        for name, value in terms.items():
            assert valuation(value, p) == (depth if name == owner else 0)
        if p in (2, 17, EX, EY, R):
            assert all(local_power(value, p, e, digits)
                       for value, e in zip((x, y, height), (EX, EY, R)))
        print(f"v_{p}({owner}) = {depth}")
    quotient = (pow(2, EY-1, EY*EY) - 1) // EY
    assert (R-1)*quotient % EY == 163
    print("The uncorrected incoming test fails with residue 163 modulo 353.")


def check_fresh_prime():
    p = 33889
    assert prime(p) and (p-1) % (4*EY) == 0
    e = 2*EY
    b = next(b for b in range(1, p) if pow(b, e, p) == p-1)
    error = pow(b, e, p*p) - (p-1)
    b = (b - error*pow(e*pow(b, e-1, p*p), -1, p*p)) % (p*p)
    assert (1 + pow(b, e, p*p)) % (p*p) == p
    print("Second globalization: the fresh height prime 33889 has depth 1.")


if __name__ == "__main__":
    check_coefficients()
    check_cycle()
    check_fresh_prime()
