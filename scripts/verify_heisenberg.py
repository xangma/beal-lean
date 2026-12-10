"""Reproduce the local Heisenberg radical certificate in OutsideHeisenberg.md."""

from verify_euler_periods import prime


P = 13
N = P - 1  # O_Qp(zeta)/(p) = F_p[X]/(X^(p-1)), with X = zeta - 1.
ONE = [1] + [0] * (N - 1)
ZETA = [1, 1] + [0] * (N - 2)


def multiply(left, right):
    product = [0] * N
    for i, x in enumerate(left):
        for j in range(N - i):
            product[i + j] += x * right[j]
    return [x % P for x in product]


def power(base, exponent):
    result = ONE
    while exponent:
        if exponent % 2:
            result = multiply(result, base)
        base = multiply(base, base)
        exponent //= 2
    return result


def reference_radical(zeta, alpha):
    result = ONE
    for i in range(1, P):
        factor = [-alpha * x for x in power(zeta, i)]
        factor[0] += 1
        result = multiply(result, power(factor, i))
    return result


def cyclotomic_unit(zeta):
    result = ONE
    for u in range(1, P):
        plus, minus = power(zeta, u), power(zeta, P - u)
        factor = [x + y for x, y in zip(plus, minus)]
        factor[0] += 2
        weight = pow((P - 1) * u**2, -1, P)
        result = multiply(result, power(factor, weight))
    # The constant removed in the note is 4^(sum of the weights).
    inverse = pow(result[0], -1, P)
    return [x * inverse % P for x in result]


def main():
    m, n = 3361, 4831
    assert prime(m) and prime(n) and m + n == 2**P
    assert m % P != 1 and n % P != 1
    modulus = P**2
    inverse = pow(2**P, -1, modulus)
    x, y = m * inverse % modulus, n * inverse % modulus
    assert (x, y) == (23, 147)
    assert pow(x, P - 1, modulus) == pow(y, P - 1, modulus) == 1
    alpha = x % P  # Frobenius is the identity on F_p.
    assert alpha == 10

    epsilon = reference_radical(ZETA, alpha)
    eta = cyclotomic_unit(ZETA)
    assert epsilon == [1] + [0] * (N - 2) + [10]
    assert eta[:3] == [1, 0, pow(4, -1, P)]
    for j in range(1, P):
        conjugate = power(ZETA, j)
        assert reference_radical(conjugate, alpha) == power(epsilon, pow(j, -1, P))
        assert cyclotomic_unit(conjugate) == power(eta, j**2 % P)

    print(f"p={P}, m={m}, n={n}, fractions mod {modulus} = ({x}, {y})")
    print(f"epsilon = 1 + {epsilon[-1]} X^{N - 1} mod (p, X^{N})")
    print(f"normalized eta = 1 + {eta[2]} X^2 mod (p, X^3)")
    print(f"Both Galois weights verified for all {P - 1} automorphisms.")


if __name__ == "__main__":
    main()
