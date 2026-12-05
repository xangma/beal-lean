"""Exact controls for SharedWholeTerms.md. Run with Python 3.10 or later."""

from math import gcd, lcm


def unit_root(value, exponent, prime, depth):
    """Lift the unique unit root when the power map is an automorphism."""
    assert gcd(value, prime) == gcd(exponent, prime * (prime - 1)) == 1
    root = 1 if prime == 2 else pow(value, pow(exponent, -1, prime - 1), prime)
    digits = 1
    while digits < depth:
        digits = min(2 * digits, depth)
        modulus = prime**digits
        error = (pow(root, exponent, modulus) - value) % modulus
        derivative = exponent * pow(root, exponent - 1, modulus)
        root = (root - error * pow(derivative, -1, modulus)) % modulus
    assert pow(root, exponent, prime**depth) == value % prime**depth
    return root


def seed_depth(required, modulus, multiple):
    """Find a positive multiple with the required residue, allowing common factors."""
    common = gcd(modulus, multiple)
    assert required % common == 0
    period = modulus // common
    index = required // common * pow(multiple // common, -1, period) % period
    return multiple * (index + period)


def crt_pair(value, modulus, residue, other):
    step = (residue - value) * pow(modulus, -1, other) % other
    return value + modulus * step, modulus * other


def local_checks(exponents, coefficients, seed, markers, alpha, beta, labels):
    for largest in range(3):
        signs = [(-1 if i == largest else 1) for i in range(3)]
        for prime in (2, 3, *markers, *labels):
            depth = {2: alpha + 3, 3: beta + 3}.get(prime, 5)
            modulus = prime**depth
            if prime in labels:
                # The same imprimitive 8L+L=9L point is a unit in every coordinate.
                roots = [
                    signs[i] * (1, -1, 1)[i] * pow(2, two, modulus)
                    * pow(3, three, modulus) % modulus
                    for i, (two, three) in enumerate(seed)
                ]
            else:
                roots = [1, 1, 1]
                unknown = 2
                if prime in markers:
                    owner = markers.index(prime)
                    roots[owner] = prime
                    unknown = (owner + 1) % 3
                known = sum(signs[i] * coefficients[i] * pow(roots[i], exponents[i], modulus)
                            for i in range(3) if i != unknown)
                value = -known * pow(signs[unknown] * coefficients[unknown], -1, modulus)
                roots[unknown] = unit_root(value % modulus, exponents[unknown], prime, depth)
            defect = sum(signs[i] * coefficients[i] * pow(roots[i], exponents[i], modulus)
                         for i in range(3))
            assert defect % modulus == 0
            for i, root in enumerate(roots):
                if prime == markers[i]:
                    assert root % prime == 0 and root % prime**2 != 0
                else:
                    assert root % prime != 0


def full_summand_check(largest, exponents, coefficients, markers, alpha, beta, b, c):
    # Check M(XY)^k with an extra good prime, M=97^3, and k=2.
    factors = [[(2, alpha), (5, exponents[0])],
               [(3, beta), (7, exponents[1])], [(11, exponents[2])]]
    summands = [i for i in range(3) if i != largest]
    values = [coefficients[i] * markers[i]**exponents[i] for i in summands]
    total = sum(values)
    root, modulus = 0, 1
    depths = [(prime, 2 * depth) for i in summands for prime, depth in factors[i]]
    for prime, depth in [(97, 3), *depths]:
        local_modulus = prime**depth
        value = total * pow(coefficients[largest], -1, local_modulus) % local_modulus
        residue = unit_root(value, exponents[largest], prime, depth)
        root, modulus = crt_pair(root, modulus, residue, local_modulus)
    product = values[0] * values[1]
    precision = 97**3 * product**2
    assert modulus == precision
    marker = markers[largest]
    root, modulus = crt_pair(root, modulus, marker, marker**2)
    for prime in (2, 3):
        if modulus % prime:
            root, modulus = crt_pair(root, modulus, 1, prime)
    root += (total // modulus + 1) * modulus
    assert root > total and root % marker == 0 and root % marker**2 != 0
    assert gcd(root, 6 * product) == gcd(coefficients[largest], product) == 1
    assert coefficients[largest] * pow(root, exponents[largest], precision) % precision == total
    if largest == 2:
        # Use the two compatible roots of this same W on the full V and U.
        for index, label in enumerate((b, c)):
            other = values[1 - index]
            numerator = pow(root, exponents[2] // label, other)
            denominator = pow(markers[index], exponents[index] // label, other)
            ratio = numerator * pow(denominator, -1, other) % other
            assert pow(ratio, label, other) == coefficients[index] % other
    return precision.bit_length()


def main():
    labels = (13, 17, 19, 23, 29, 31)
    a, b, c, r, s, t = labels
    exponents = (a*b*r, a*c*s, b*c*t)
    nu, nv, nw = exponents
    alpha = r * (3 * pow(r, -1, a*b) % (a*b))
    beta = s * (2 * pow(s, -1, a*c) % (a*c))
    coefficients = (2**alpha, 3**beta, 1)
    markers = (5, 7, 11)
    assert (gcd(nu, nv), gcd(nu, nw), gcd(nv, nw)) == (a, b, c)
    assert (gcd(nu, alpha), gcd(nv, beta)) == (r, s)
    assert gcd(r, s) == gcd(r, nw) == gcd(s, nw) == 1

    i = seed_depth(alpha - 3, nu, lcm(nv, nw))
    j = seed_depth(beta - 2, nv, lcm(nu, nw))
    powers = ((i + 3 - alpha, j), (i, j + 2 - beta), (i, j))
    seed = []
    for (two, three), exponent in zip(powers, exponents):
        assert min(two, three) >= 0 and two % exponent == three % exponent == 0
        seed.append((two // exponent, three // exponent))
    local_checks(exponents, coefficients, seed, markers, alpha, beta, labels)
    print(f"Outside gcds {exponents}, whole gcds {(r, s, nw)}, depths {(alpha, beta)}.")
    print("All three sign placements pass at 2, 3, the three markers and all six exponent primes.")
    bits = [full_summand_check(i, exponents, coefficients, markers, alpha, beta, b, c)
            for i in range(3)]
    print(f"Exact 97^3(XY)^2 moduli for largest U,V,W have bit lengths {bits}.")
    print("Each global control is primitive and strictly exceeds the sum on its intended right side.")


if __name__ == "__main__":
    main()
