"""Exact checks for SquareTargetLevels.md; run with Python 3.10 or later."""

from math import gcd, isqrt


def valuation(n, prime):
    assert n
    depth = 0
    while n % prime == 0:
        depth += 1
        n //= prime
    return depth


def prime_root_residue(a, exponent, prime, sign, depth):
    """Return a unit c with 2^a c^exponent = sign + prime^depth mod prime^(depth+1)."""
    target = sign + prime**depth
    end = prime ** (depth + 1)
    modulus = prime
    root = next(c for c in range(1, prime)
                if pow(2, a, prime) * pow(c, exponent, prime) % prime == sign % prime)
    while modulus < end:
        modulus = min(modulus**2, end)
        coefficient = pow(2, a, modulus)
        error = coefficient * pow(root, exponent, modulus) - target
        derivative = coefficient * exponent * pow(root, exponent - 1, modulus)
        root = (root - error * pow(derivative, -1, modulus)) % modulus
    assert pow(2, a, end) * pow(root, exponent, end) % end == target % end
    return root, end


def crt(congruences):
    value, product = 0, 1
    for residue, modulus in congruences:
        step = (residue - value) * pow(product, -1, modulus) % modulus
        value += product * step
        product *= modulus
    assert all(value % modulus == residue % modulus for residue, modulus in congruences)
    return value


def check_control(p, q, r):
    assert p != q and r not in (p, q) and min(p, q) > 163 and (r == 3 or r > 163)
    assert all(all(t % d for d in range(2, isqrt(t)+1)) for t in (p, q, r))
    j, = (i for i in (3, 5, 7, 9, 11) if r*i % 5 == 2)
    a = r*j - 2
    congruences = [prime_root_residue(a, 10*r, 17, 1, p),
                   prime_root_residue(a, 10*r, 41, -1, q), (1, 2)]
    congruences.extend((t, t*t) for t in sorted({3, 5, p, q, r}))
    c = crt(congruences)
    k = (2 ** (a//5) * c ** (2*r))**5
    even = 4*k
    assert even == (2**j * c**10)**r
    assert (k-1)**2 + even == (k+1)**2
    assert gcd(k-1, 2*k) == gcd(k+1, 2*k) == gcd(k-1, k+1) == 1
    # k is even and the even term is twice a square; both odd terms are squares.
    assert a % 2 == 1 and a % 5 == 0
    assert even == 2 * (2 ** ((r*j-1)//2) * c ** (5*r))**2
    for prime, sign, depth in ((17, 1, p), (41, -1, q)):
        modulus = prime ** (depth+1)
        assert valuation((k-sign) % modulus, prime) == depth
        assert (k+sign) % prime != 0
    assert gcd(valuation(even % 2**(r*j+1), 2), 10*r*valuation(c, 5)) == r
    assert all(pow(k-1, 2, t*t) == pow(k+1, 2, t*t) == 1 for t in {3, p, q, r})
    assert all(gcd(label, t*(t-1)) == 1 for label in (p, q) for t in (2, 3, 5, 17, 41))
    depths = (2*p, 10*r, 2*q)
    labels = (p, r, q)
    assert all(d % label != 0 for i, label in enumerate(labels)
               for j0, d in enumerate(depths) if j0 != i)
    print(f"p={p} q={q} r={r}: D=2, depths on X,E,H at 17,5,41 are {depths}")


def check_models():
    # These are invariant checks on signed inputs; no Beal exponent is imposed.
    for depth in (3, 4, 5, 6, 7, 167, 173):
        j = 2**depth
        c, z, i = 1, -3, 9-j
        first_delta = 64*c**3*i*j*j
        first_c4 = 16*c*(4*i+j)
        assert first_delta == 16*(c*j)**2*((2*c*z)**2-4*c*j)
        assert first_c4 == (8*c*z)**2-48*c*j
        if depth < 6:
            assert 3*valuation(first_c4, 2)-valuation(first_delta, 2) == 12-2*depth
        else:
            assert first_delta % 2**18 == first_c4 % 2**6 == 0
            assert valuation(first_delta // 2**18, 2) == 2*(depth-6)
            assert first_c4 // 2**6 % 2 == 1
    assert 2*(167-6) % 167 != 0 and 2*(173-6) % 167 == 0
    for c, z in ((1, 4), (2, 2)):
        j = -1
        i = c*z*z-j
        delta = 64*c**3*i*j*j
        c4 = 16*c*(4*i+j)
        assert valuation(delta, 2) == 6+3*valuation(c, 2)
        assert 3*valuation(c4, 2)-valuation(delta, 2) == 6
    print("dyadic input depths 3,4,5,6,7,167,173 and both even-square-side parities checked")


def check_characteristic():
    # Local inputs for the invariant calculation at p; keep the two roles distinct.
    p = 167
    square = (1+p*p)**2
    for depth in (6, 2*p):
        term = p**depth
        for i, j, multiplier in ((term, square-term, 1), (square-term, term, 2)):
            assert gcd(16*(4*i+j), p) == 1
            v_delta = valuation(64*i*j*j, p)
            assert v_delta == multiplier*depth
            assert (v_delta % p == 0) == (depth == 2*p)
    i, j = 2**p, p*p-2**p
    assert i+j == p*p and (64*i*j*j) % p != 0
    print("characteristic 167: input depths 6,334 in both roles, and a square-side root checked")


if __name__ == "__main__":
    check_models()
    check_characteristic()
    check_control(167, 173, 3)
    check_control(167, 173, 179)
