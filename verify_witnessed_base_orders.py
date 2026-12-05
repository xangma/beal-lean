"""Exact norm, local roots and radical certificate for WitnessedBaseOrders.md."""

from math import gcd, isqrt, prod


def quadratic_power(pair, index, radicand, modulus=None):
    def multiply(left, right):
        x, y = left
        z, w = right
        values = (x * z + radicand * y * w, x * w + y * z)
        return values if modulus is None else tuple(v % modulus for v in values)

    value = (1, 0)
    while index:
        if index % 2:
            value = multiply(value, pair)
        pair = multiply(pair, pair)
        index //= 2
    return value


def valuation(value, prime):
    assert value != 0
    depth = 0
    while value % prime == 0:
        depth += 1
        value //= prime
    return depth


def prime(value):
    return value >= 2 and all(value % j for j in range(2, isqrt(value) + 1))


def local_root(value, index, q, depth):
    modulus = q**depth
    phi = (q - 1) * q ** (depth - 1)
    v = valuation(value, q)
    assert v % index == 0 and gcd(index, phi) == 1
    unit_root = pow(value // q**v, pow(index, -1, phi), modulus)
    root = q ** (v // index) * unit_root
    assert pow(root, index, modulus) == value % modulus
    return root


def main():
    t, p, r = 31259, 7, 11
    assert prime(t)
    seed = (3, 125)
    gamma = quadratic_power(seed, 2, -2)
    assert gamma == (-31241, 750) and 3**2 + 2 * 125**2 == t
    assert gcd(2 * gamma[0], t) == 1 and valuation(t**2 - 1, 3) == 1
    assert [valuation(gamma[1], q) for q in (2, 3, 5)] == [1, 1, 3]
    assert valuation(quadratic_power(gamma, 2, -2)[1], 7) == 1

    a, b = map(abs, quadratic_power(gamma, p, -2))
    real_root = tuple(map(abs, quadratic_power(seed, p, -2)))
    c = t**p
    assert quadratic_power(real_root, 2, 2) == (c, b)
    even, height = 2 * b**2, c**2
    assert a > 1 and a**2 + even == height and gcd(a, c) == 1
    assert (valuation(even, 5), valuation(height, t)) == (6, 14)
    assert gcd(6, 14) == 2 and 6 % p and 14 % 3 and t % p == 4
    assert [valuation(even, q) for q in (2, 3, 13)] == [3, 2, 2]
    assert valuation(a, 281) == 1
    f, g = map(abs, gamma)
    assert f % p == 0 and g % p and a % (p * f) == b % g == 0
    corrected_v, u = a // (p * f), b // g
    assert valuation(corrected_v, 281) == valuation(u, 13) == 1
    factors = [2, 3, 5, 13, 281, 337, 2029, 4463, t]
    assert len(set(factors)) == len(factors) and all(prime(q) for q in factors)
    assert (a**2 * even * height) % prod(factors) == 0
    assert prod(factors)**5 > height

    # At the reverse prime use the entire designated term, not just its radical.
    for q, depth in ((5, 12), (t, 14)):
        modulus = q**depth
        cube_root = local_root(b // 2, 3, q, depth)
        assert pow(2 * cube_root**2, 3, modulus) == even % modulus
        local_root(a, r, q, depth)
        for value, index in ((p**2 * f**2, r), (corrected_v, r), (2 * g**2, 3), (u, 3)):
            local_root(value, index, q, depth)

        # The residue algebra is étale at q. An exponent of its unit group
        # modulo q^depth is (q²−1) q^(depth−1), split and inert alike.
        exponent = (q**2 - 1) * q ** (depth - 1)
        root = quadratic_power(real_root, pow(r, -1, exponent), 2, modulus)
        assert quadratic_power(root, 2 * r, 2, modulus) == (c % modulus, b % modulus)
    assert gcd(p, (t - 1) * t) == 1
    print(f"Primitive norm at H={t}^14. Witness depths 6 and 14; G=2.")
    print(f"Certified rad(XYH) >= {prod(factors)} and H < rad(XYH)^5.")
    print("Both roots, real norm root and four adjusted factors checked modulo 5^12 and 31259^14.")
    print("v_13(E)=2 and v_281(a)=1 rule out the intended global companion powers.")


if __name__ == "__main__":
    main()
