"""Exact checks for ComplementaryLehmerPowers.md. Run with python3 -I -B."""

from itertools import count, islice
from math import comb, gcd, isqrt


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def valuation(n, ell):
    assert n != 0
    v = 0
    while n % ell == 0:
        n //= ell
        v += 1
    return v


def coefficients(p):
    k = (p-1) // 2
    plus = [(-1)**j * comb(p, 2*j) for j in range(k+1)]
    minus = [(-1)**j * comb(p, 2*j+1) for j in range(k+1)]
    return plus, minus


def check_polynomials(p):
    plus, minus = coefficients(p)
    # Homogeneous coefficients in ascending powers of M in L V² + M U².
    norm = [0] * (p+1)
    for j in range(len(plus)):
        for k in range(len(plus)):
            norm[j+k] += plus[j]*plus[k]
            norm[j+k+1] += minus[j]*minus[k]
    assert norm == [comb(p, j) for j in range(p+1)]
    assert plus[0] == abs(minus[-1]) == 1
    assert abs(plus[-1]) == minus[0] == p
    assert all(c % p == 0 for c in plus[1:] + minus[:-1])


def norm_coordinates(F, G, f, g, p):
    L, M = F*f*f, G*g*g
    C = L+M
    assert gcd(L, M) == 1 and C % 2 == 1
    x, y = f, g
    for _ in range((p-1)//2):
        # Multiply x sqrt(F) + y sqrt(-G) by alpha².
        x, y = (L-M)*x - 2*G*f*g*y, 2*F*f*g*x + (L-M)*y
    k = (p-1)//2
    plus, minus = coefficients(p)
    monomials = [L**(k-j)*M**j for j in range(k+1)]
    V = sum(c*m for c, m in zip(plus, monomials))
    U = sum(c*m for c, m in zip(minus, monomials))
    assert (x, y) == (f*V, g*U)
    assert F*x*x + G*y*y == C**p and gcd(F*x, G*y) == 1
    assert valuation(V, p) == int(L % p == 0)
    assert valuation(U, p) == int(M % p == 0)
    adjusted = (V // p**valuation(V, p)) * (U // p**valuation(U, p))
    assert gcd(adjusted, 2*p*F*G*f*g*C) == 1
    return x, y, V, U


def gaussian_power(real, imag, n, modulus):
    a, b = 1, 0
    while n:
        if n % 2:
            a, b = (a*real - b*imag) % modulus, (a*imag + b*real) % modulus
        real, imag = (real*real-imag*imag) % modulus, (2*real*imag) % modulus
        n //= 2
    return a, b


def check_gaussian_seed():
    x, y, V, U = norm_coordinates(1, 1, 2, 1, 31)
    assert (x, y, V, U) == (-15949374758, 66349305331, -7974687379, 66349305331)
    assert abs(V) == 7974687379 and U == 151279*438589
    for ell, sign in ((7974687379, -1), (151279, 1), (438589, 1)):
        assert prime(ell) and valuation(x*y, ell) == 1
        chi = 1 if ell % 4 == 1 else -1
        assert (ell-chi) % 62 == 0
        # t=(3+4i)/5. Unit imaginary coordinate rules out t=±1.
        for modulus in (ell, ell*ell):
            inv = pow(5, -1, modulus)
            value = gaussian_power(3*inv, 4*inv, 31, modulus)
            assert (value == (sign % modulus, 0)) == (modulus == ell)
    print("(2+i)^31: primitive norm 5^31; all three first primes certified at depth one")


def check_sparse_prefactor_correction():
    # (2+i)(4+i)^2 = 22+31i has norm 5*17^2 and a smooth real coordinate.
    f, g, p = 22, 31, 31
    C = f*f + g*g
    x, y, _, U = norm_coordinates(1, 1, f, g, p)
    assert C == 5*17**2 and gcd(f, 17) == 1
    assert p*p*(5*17**2 - f*f) == p**4
    assert valuation(5*17**2 - f*f, p) - valuation(f*f, p) == 2
    assert valuation(x*x, 11) == 2 and valuation(y*y, p) == 4
    assert abs(U)//p % 16 == 3  # The adjusted factor is not a square.
    print("(22+31i)^31: 31² M is a fourth power, the normalized value has depth 2, both summands have maximal exponent 2")


def crt(residues):
    x, m = 0, 1
    for y, n in residues:
        x += m*((y-x)*pow(m, -1, n) % n)
        m *= n
    return x


def check_simultaneous_depths():
    p = 31
    primes = list(islice((4*p*j+1 for j in count(1) if prime(4*p*j+1)), 4))
    requests = list(zip(primes, (2*p, p, 2*p, p), (3, 5, 1, 1)))
    f_residues, g_residues = [(0, 2), (1, p)], []
    for ell, order, depth in requests:
        # Find a residue of order 4p and take its Teichmüller lift modulo ell^(depth+1).
        for a in range(2, ell):
            gen = pow(a, (ell-1)//(4*p), ell)
            if pow(gen, 2*p, ell) == ell-1 and pow(gen, 4, ell) != 1:
                break
        else:
            raise AssertionError("missing element of order 4p")
        modulus = ell**(depth+1)
        gen = pow(gen, ell**depth, modulus)
        i_local = pow(gen, p, modulus)
        xi = pow(gen, 4*p//order, modulus)
        assert i_local*i_local % modulus == modulus-1
        t = xi*(1+ell**depth) % modulus
        h = i_local*(t+1)*pow(t-1, -1, modulus) % modulus
        # f=f0³, g=g0⁵ and 2*3-5=1, so f0=h² and g0=h realize f/g=h.
        f_residues.append((h*h % modulus, modulus))
        g_residues.append((h, modulus))
    f0 = crt(f_residues)
    g0 = crt(g_residues + [(1, 2*p*f0)])
    assert min(f0, g0) > 1 and gcd(f0, g0) == gcd(p, f0*g0) == 1
    f, g = f0**3, g0**5
    assert f*f == (f0*f0)**3 and g*g == (g0*g0)**5
    x, y, V, U = norm_coordinates(1, 1, f, g, p)
    for ell, order, depth in requests:
        if order == 2*p:
            assert valuation(V, ell) == valuation(x, ell) == depth and y % ell
        else:
            assert valuation(U, ell) == valuation(y, ell) == depth and x % ell
    print(f"Primitive CRT norm with cubed and fifth-powered prefactors: {requests} (prime, order, depth)")


if __name__ == "__main__":
    check_polynomials(31)
    # p on either radicand or root, p=C, ramification at 2, and both odd discriminant types.
    for data in ((31, 1, 1, 2), (1, 31, 2, -1), (1, 1, 31, 2),
                 (1, 1, 2, 31), (1, 3, 2, 3), (2, 3, 1, 1), (1, 7, 2, 1)):
        norm_coordinates(*data, 31)
    print("Exact homogeneous norm polynomial at p=31 and seven prefactor controls")
    check_gaussian_seed()
    check_sparse_prefactor_correction()
    check_simultaneous_depths()
