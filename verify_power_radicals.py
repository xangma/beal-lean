"""Exact checks for PowerRadicals.md. Run with python3 -B verify_power_radicals.py."""

from math import comb, gcd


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
    print("Exact powered-root polynomials, reciprocal residues and both signed controls passed.")


if __name__ == "__main__":
    verify()
