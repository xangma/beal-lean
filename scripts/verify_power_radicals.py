"""Exact checks for the specified radicals, their inertia and all three choices."""

from math import comb, gcd, isqrt, prod


def power_roots(poly, exponent):
    """Monic polynomial of the powered roots, in descending coefficient order."""
    degree = len(poly) - 1
    if degree < 1 or poly[0] != 1 or exponent < 1:
        raise ValueError("Expected a nonconstant monic polynomial and positive exponent")
    # Newton's identities first give the power sums of the input roots.
    sums = [degree]
    for order in range(1, exponent * degree + 1):
        total = sum(poly[j] * sums[order - j] for j in range(1, min(order, degree + 1)))
        if order <= degree:
            total += order * poly[order]
        sums.append(-total)
    # The powered roots have every exponent-th power sum from the input.
    result = [1]
    for order in range(1, degree + 1):
        total = sum(result[order - j] * sums[exponent * j] for j in range(1, order + 1))
        coefficient, remainder = divmod(-total, order)
        if remainder:
            raise ArithmeticError("Nonintegral Newton coefficient")
        result.append(coefficient)
    return result


def shifted_binomial(base, degree, radicand):
    poly = [comb(degree, j) * base**j for j in range(degree + 1)]
    poly[-1] -= radicand
    return poly


def frobenius_check(poly, prime):
    return all((x - y) % prime**2 == 0 for x, y in zip(power_roots(poly, prime), poly))


def unit_residues(degree, prime):
    """Nonzero residues passing every required coefficient of the finite logarithm."""
    residues = set()
    for w in range(1, prime):
        coefficients = [0] * degree
        for j in range(1, prime):
            quotient, index = divmod(j, degree)
            coefficients[index] += pow(j, -1, prime) * pow(w, quotient, prime)
        if all(coefficients[k] % prime == 0 for k in range(1, degree) if k != prime % degree):
            residues.add(w)
    return residues


def weighted_unit_mod_p(ratio, prime):
    """Expand T/(A+b)^sum(j) for b/A=ratio in F_p[lambda]/lambda^(p-1)."""
    width = prime - 1
    fraction = ratio * pow(1 + ratio, -1, prime) % prime
    result = [1] + [0] * (width - 1)
    for j in range(1, prime):
        # 1 + fraction * ((1+lambda)^j - 1)
        factor = [1] + [fraction * comb(j, i) % prime for i in range(1, width)]
        for _ in range(j):
            result = [
                sum(factor[i] * result[d - i] for i in range(d + 1)) % prime
                for d in range(width)
            ]
    return result


def verify_inertia():
    # Compare the actual product coefficients with the finite dilogarithm,
    # including the entire lower-degree vanishing, for every allowed ratio.
    for p in (5, 7, 11, 17):
        for w in range(p - 1):
            dilog = sum(pow(-w, i, p) * pow(i, -2, p) for i in range(1, p)) % p
            coefficient = dilog * pow(1 + w, -1, p) % p
            assert weighted_unit_mod_p(w, p) == [1] + [0] * (p - 3) + [coefficient]
            if w == 1:
                assert dilog == 0

    # A primitive two-power control. D is the exact norm radicand, and the
    # factors multiply to b^p. The independent Frobenius witness is at 1451,
    # where even mu_p consists of p-th powers.
    p, A, b = 5, 2, 7
    D = A**p + b**p
    assert D == 16839 and divmod(D, A + b) == (1871, 0)
    assert gcd(A, b) == 1 and (b - A) % p == 0 and 1871 % p**2 == 21
    ell, zeta, alpha = 1451, 545, 250
    assert all(ell % i for i in range(2, isqrt(ell) + 1)) and (ell - 1) % p**2 == 0
    assert zeta != 1 and pow(zeta, p, ell) == 1 and pow(alpha, p, ell) == D % ell
    gamma = [(pow(zeta, i, ell) * alpha - A) % ell for i in range(p)]
    assert prod(gamma) % ell == pow(b, p, ell)
    radical = prod(pow(gamma[i], i, ell) for i in range(1, p)) % ell
    cyclotomic = prod(pow(A + pow(zeta, i, ell) * b, i, ell) for i in range(1, p)) % ell
    assert (radical, cyclotomic) == (127, 928)
    assert pow(radical, (ell - 1) // p, ell) == 1021
    assert pow(radical * cyclotomic, (ell - 1) // p, ell) == 1


def trace_obstruction(p, degree, base, radicand):
    """First Frobenius coefficient difference divided by the radical degree."""
    modulus = p**2
    total = base
    for k in range(0, p + 1, degree):
        total += comb(p, k) * pow(-base, p - k, modulus) * pow(radicand, k // degree, modulus)
    return total % modulus


def verify_designations():
    # The same signed equality for all six orientations. The shared prime 47
    # witnesses the failure of global primitivity. The three private primes
    # have valuation one in their own bases.
    d, e, f = labels = (7, 3, 5)
    V = 14_871_699_251
    assert 41**d + 6551**e == 2**f * V
    assert gcd(V, 2 * 3 * 5 * 7 * 41 * 6551) == 1 and V % 47 == 0 and V % 47**2 != 0
    assert all(all(q % i for i in range(2, isqrt(q) + 1)) for q in (41, 47, 6551))
    signed = (41 * V**12, 6551 * V**28, -2 * V**17)
    terms = [x**r for x, r in zip(signed, labels)]
    assert sum(terms) == 0 and max(terms[:2]) <= 2 * min(terms[:2])
    for index, p in enumerate(labels):
        j, k = [i for i in range(3) if i != index]
        for left, right in ((j, k), (k, j)):
            r = labels[left]
            assert -terms[right] - signed[left]**r == terms[index]
            a, D = signed[left] % p**2, -terms[right] % p**2
            trace = trace_obstruction(p, r, a, D)
            poly = shifted_binomial(a, r, D)
            assert trace and (poly[1] - power_roots(poly, p)[1]) % p**2 == r * trace % p**2

        # Exhaust all companion unit residues and both free digits on this
        # line. This also exercises zero as the designated base residue.
        r, s = labels[j], labels[k]
        for a0 in range(1, p):
            for c0 in range(1, p):
                b = -(a0**r + c0**s) % p
                line_size = survivors = 0
                for a in range(a0, p**2, p):
                    for c in range(c0, p**2, p):
                        if (a**r + b**p + c**s) % p**2:
                            continue
                        line_size += 1
                        if trace_obstruction(p, r, a, -c**s) and trace_obstruction(p, s, c, -a**r):
                            survivors += 1
                assert line_size == p and survivors >= p - 2


def verify():
    # Known roots -2, 3, 3 check signs and repeated roots independently of Newton.
    assert power_roots([1, -4, -3, 18], 5) == [1, -454, 43497, 1889568]
    for prime in (5, 7, 13):
        for poly in ([1, -4, -3, 18], [1, 0, 0, 0, 3], [1, 1, -1, 0, 0, 2]):
            assert frobenius_check(power_roots(poly, prime), prime)
        # The norm is an actual p-th power, including when the repeated degree is p.
        for sign in (-1, 1):
            radicand = 2**prime + sign * prime**prime
            assert not frobenius_check(shifted_binomial(2, prime, radicand), prime)
            radicand = prime**4 + sign * 2**prime
            assert not frobenius_check(shifted_binomial(prime, 4, radicand), prime)

    first, second = unit_residues(3, 13), unit_residues(4, 13)
    assert first == {1, 2, 7} and second == {12}
    assert first.isdisjoint(pow(w, -1, 13) for w in second)
    power_units = {pow(x, 13, 169) for x in range(1, 13)}
    for sign, A, C, first_passes in (
        (-1, 33, 62, True), (-1, 14, 53, False),
        (1, 11, 20, True), (1, 30, 53, False),
    ):
        assert gcd(A, C) == 1 and (sign * C**4 - A**3) % 169 in power_units
        assert frobenius_check(shifted_binomial(A, 3, sign * C**4), 13) == first_passes
        assert frobenius_check(shifted_binomial(C, 4, sign * A**3), 13) != first_passes

    # Two outside powers hold globally. The signed gap passes the test at 13
    # in both root fields and the archimedean inequality, but fails at 17.
    p, r, s, k, prime = 13, 3, 4, 3, 17
    A = 1 + p**3 * prime**2
    for sign in (-1, 1):
        residue = next(x for x in range(prime**2) if (sign * x**s - 1 - prime) % prime**2 == 0)
        # Lift C = 1 mod A, C = p^k mod p^(k+1), and the prescribed residue at 17.
        C = 1 + A * (((p**k - 1) * pow(A, -1, p**(k + 1))) % p**(k + 1))
        step = A * p**(k + 1)
        C += step * (((residue - C) * pow(step, -1, prime**2)) % prime**2)
        C += (step * prime**2) ** p
        gap = sign * C**s - A**r
        assert gcd(A, C) == 1 and C % p**(k + 1) == p**k
        assert gap % prime**2 == prime and gap % p**3 == p**3 - 1
        assert p**(p * (s * k - r)) <= 2**(r * (p + 1)) * max(A**r, C**s)
        assert frobenius_check(shifted_binomial(A, r, sign * C**s), p)
        assert frobenius_check(shifted_binomial(C, s, sign * A**r), p)
    verify_inertia()
    verify_designations()
    print("Powered roots, inertia, six signed norm and trace tests, and lift counts passed.")


if __name__ == "__main__":
    verify()
