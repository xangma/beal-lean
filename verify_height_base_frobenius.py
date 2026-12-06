"""Oriented degree-one residues, both dyadic choices and the complementary symbol."""
from math import gcd

from verify_complementary_lehmer import norm_coordinates, prime, valuation
from verify_descended_lehmer_obstructions import factor


def digit(unit, q, p, zeta):
    assert prime(q) and prime(p) and (q-1) % p == 0 and gcd(unit, q) == 1
    assert zeta % q != 1 and pow(zeta, p, q) == 1
    residue = pow(unit, (q-1)//p, q)
    return next(i for i in range(p) if pow(zeta, i, q) == residue)


def multiply(left, right, d):
    """Coefficients on 1 and sqrt(-d)."""
    a, b = left
    c, e = right
    return a*c-d*b*e, a*e+b*c


def power(pair, index, d):
    result = (1, 0)
    for _ in range(index):
        result = multiply(result, pair, d)
    return result


def tate_digit(X, Y, C, q, p, zeta):
    assert X+Y == C**p and gcd(X, Y) == 1
    # Strip q^(2p v_q(C)) from j^{-1} before taking its unit residue.
    height_unit = pow(C//q**valuation(C, q), p, q)
    denominator = 2**8 * pow(X*X+X*Y+Y*Y, 3, q)
    unit = (X*Y*height_unit)**2 * pow(denominator, -1, q) % q
    b = digit(unit, q, p, zeta)
    assert b == -2*digit(16*X, q, p, zeta) % p
    return b


def check_height_primes():
    p, q = 5, 101
    zeta = pow(2, (q-1)//p, q)
    assert zeta == 95
    ell = 11
    x, y, V, _ = norm_coordinates(1, 1, 99, 20, p)
    C = 99**2+20**2
    assert C == q**2 and x*x+y*y == C**p and gcd(x, y) == 1
    assert V % C == pow(4*99**2, (p-1)//2, C)
    assert 4*x*x % C == pow(4*99**2, p, C)
    b = tate_digit(x*x, y*y, C, q, p, zeta)
    assert b == -4*digit(2, q, p, zeta) % p == 1
    assert valuation(x*x, ell) == 2 and valuation(y*y, 19) == 2
    m = valuation(x*x, ell)
    assert b*pow(2*m, -1, p) % p == 2**2 % p and q % 4 == 1
    print("Odd C=101^2: digit 1 and tame depth 2 at 11 give square ratio 4 mod 5.")

    # For discriminant -23 these are all the reduced primitive positive forms:
    # a <= sqrt(23/3), |b| <= a <= c, b >= 0 on a boundary.
    forms = [(a, b, (b*b+23)//(4*a)) for a in (1, 2) for b in range(-a, a+1)
             if (b*b+23) % (4*a) == 0 and a <= (b*b+23)//(4*a)
             and not (b < 0 and (abs(b) == a or 4*a*a == b*b+23))]
    assert forms == [(1, 1, 6), (2, -1, 3), (2, 1, 3)]
    hK = len(forms)
    assert 3**2+23 == 4*2**hK  # pi=(3+sqrt(-23))/2, with odd trace
    C = 2*q**2
    for sign, expected, depth_prime in ((1, 3, 7), (-1, 4, 3)):
        # 2z=(3+w)(3+sign*2w)^10. The two choices switch the prime of 101 only.
        x, y = multiply((3, 1), power((3, sign*2), 2*p, 23), 23)
        assert x*x+23*y*y == C**p and gcd(x, 23*y) == 1
        root = -3*pow(sign*2, -1, q) % q
        assert (root**2+23) % q == (x+y*root) % q == 0
        assert (x-y*root) % q != 0 and (x+y) % 4 == 0  # selected w=1 mod 4 at 2
        pi = (3+root)*pow(2, -1, q) % q
        actual = tate_digit(x*x, 23*y*y, C, q, p, zeta)
        assert actual == -8*pow(hK, -1, p)*digit(pi, q, p, zeta) % p == expected
        assert valuation(x*x, depth_prime) == 2 and valuation(23*y*y, 23) == 1
    print("Even C=2*101^2, class number 3: the same dyadic ideal gives digits 3 and 4 at 101.")


def check_oriented_product():
    # Test both possible residues h/j = +/-1 at the wild prime, with signed odd inputs.
    for h, j, expected in ((-7, 3, [(11, 1, 3), (31, 1, 2)]),
                           (11, 19, [(289381, 1, 0)])):
        p = 5
        phi = (h**p-j**p)//(h-j)
        factors = factor(phi)
        assert factors.pop(p, 0) == int((h-j) % p == 0)
        entries = [(q, v, digit(2, q, p, h*pow(j, -1, q) % q)) for q, v in factors.items()]
        assert entries == expected and sum(v*b for q, v, b in entries) % p == 0
    print("Oriented cyclotomic products: digits 3+2 and 0; both wild-place alternatives.")

    p, q, zeta = 5, 11, 3
    L, M = 8**3, 7**7
    C = L+M
    x, y, V, U = norm_coordinates(2, 7, 16, 343, p)
    X, Y = L*V**2, M*U**2
    assert X+Y == C**p and (X, Y) == (2*x*x, 7*y*y) and gcd(X, Y) == 1
    S = 2*(L-M)
    assert V-U == -2*C*S and valuation(S, q) == 1 and C % q == 1
    assert gcd(q, X*Y*C) == 1 and (V % q, U % q) == (q-1, q-1)
    # Simple roots of the actual cofactors lift by Hensel, with ratio zeta modulo q.
    j = -pow(zeta, -1, q)
    assert pow(-1, p, q) == V % q and pow(j, p, q) == U % q
    assert -pow(j, -1, q) % q == zeta and digit(2, q, p, zeta) == 4
    assert gcd(3*7, q*(q-1)) == 1
    assert valuation(X, 109) == 2 and prime(U) and valuation(Y, U) == 2
    print("L=8^3, M=7^7: complementary prime 11 has depth 1, digit 4 and both local powers.")


if __name__ == "__main__":
    check_height_primes()
    check_oriented_product()
