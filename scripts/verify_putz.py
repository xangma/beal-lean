"""Exact finite checks for the unit-coefficient degree-11 Belyi algebra."""
if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from math import gcd


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


def valuation(n, p):
    if n == 0:
        raise ValueError("valuation of zero")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def verify():
    quadratic = [1, 1, 3]
    square = multiply(quadratic, quadratic)
    fourth = multiply(square, square)
    phi = multiply(multiply(fourth, quadratic), [1, -5])
    leading = phi[-1]
    assert leading == -1215
    assert [i*phi[i] for i in range(1, 12)] == [0, 0] + [-165*c for c in fourth]

    # For F(X)=C^11 phi(X/C)-B^5, the constant is a p-adic unit at p|C.
    # v_p(C)>=1. These strict inequalities put every intermediate coefficient
    # above the single Newton segment from (0,0) to (11,v_p(leading)).
    for p, exponent in ((3, 5), (5, 1)):
        assert valuation(leading, p) == exponent
        assert all(11 * (valuation(c, p) + 11-i) > exponent*i
                   for i, c in enumerate(phi[1:-1], 1) if c)

    assert all(c*11**(11-i) % 121 == 0 for i, c in enumerate(phi[:-1]))
    eleventh_powers = {pow(x, 11, 121) for x in range(121) if x % 11}
    tame_residues = []
    for b in range(121):
        if b % 11 == 0:
            continue
        ratio = pow(b, 5, 121) * pow(leading, -1, 121) % 121
        tame = ratio in eleventh_powers
        assert tame == (pow(b, 10, 121) == 89)
        if tame:
            tame_residues.append(b)
    assert len(tame_residues) == 10
    print("Tame at 11 precisely for B modulo 121 in", tame_residues)

    for p in (2, 7, 13, 19, 29, 31, 41, 59, 61):
        assert gcd(11, p-1) == 1
        order = next(d for d in range(1, 11) if pow(p, d, 11) == 1)
        print(f"{p}: residue degrees", (1,) + (order,) * (10 // order))
    assert pow(3, 10, 121) == 1 and pow(5, 10, 121) == 78
    assert all(pow(3**a * 5, 10, 121) == 78 for a in range(1, 11))
    split_b = [b for b in range(1, 23) if (pow(b, 5, 23)*pow(leading, -1, 23)) % 23 in (1, 22)]
    assert split_b == [10, 13]
    assert [i for i in range(1, 11) if 3**i*5 % 23 in (1, 22)] == [2]
    print("23 splits completely exactly for B=±10 modulo 23, and only in affine candidate i=2.")
    print("All ten affine candidate radicands are wild units at 11.")
    print("Possible field discriminants:", *(-15**10*11**e for e in (9, 11)))


if __name__ == "__main__":
    verify()
