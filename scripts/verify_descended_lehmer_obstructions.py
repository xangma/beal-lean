"""Exact checks for DescendedLehmerObstructions.md. Run with python3 -B."""

from math import gcd, isqrt

from verify_complementary_lehmer import norm_coordinates, prime, valuation


def factor(n):
    """Trial division on the small inputs used in the finite checks."""
    n = abs(n)
    assert n >= 1
    factors = {}
    d = 2
    while d*d <= n:
        if n % d == 0:
            v = valuation(n, d)
            factors[d] = v
            n //= d**v
        d = 3 if d == 2 else d+2
    if n > 1:
        factors[n] = 1
    return factors


def squarefree(n):
    result = 1
    for q, depth in factor(n).items():
        if depth % 2:
            result *= q
    return result


def fermat_quotient(n, p):
    return (pow(n, p-1, p*p)-1)//p


def factor_sum(Z, p, F, G):
    residue = 0
    for q, depth in factor(Z).items():
        character = pow(-F*G, (q-1)//2, q)
        assert character in (1, q-1) and q > 2 and q != p
        sign = 1 if character == 1 else -1
        assert (q-sign) % (2*p) == 0
        residue += depth*((q*q-1)//p)
    assert (Z*Z-1-p*residue) % (p*p) == 0
    return residue % p


def check_norms():
    count = 0
    for p in (5, 7, 11):
        for L in range(1, 13):
            for M in range(1, 13):
                C = L+M
                if C % 2 == 0 or gcd(L, M) != 1:
                    continue
                F, G = squarefree(L), squarefree(M)
                if (F*G*squarefree(C)) % p == 0:
                    continue
                _, _, V, U = norm_coordinates(F, G, isqrt(L//F), isqrt(M//G), p)
                k = (p-1)//2
                prev, curr = 0, 1
                for _ in range(1, k):
                    prev, curr = curr, 2*(L-M)*curr-C*C*prev
                assert V-U == -2*C*curr and gcd(curr, C) == 1
                assert curr % C == pow(4*L, k-1, C)
                b_x = factor_sum(V//p if L % p == 0 else V, p, F, G)
                b_y = factor_sum(U//p if M % p == 0 else U, p, F, G)
                if C % p:
                    assert (C*fermat_quotient(C, p)-L*b_x-M*b_y) % p == 0
                if (L*M) % p == 0:
                    assert b_x == b_y == fermat_quotient(C, p)
                if C % p == 0:
                    assert b_x == b_y == fermat_quotient(4*L, p)
                count += 1
    print(f'{count} coprime norm triples of parameters: signed difference, local orders and weighted residues')


def check_characteristic_owner():
    p = 7
    for sign in (1, -1):
        for depth, expected in ((14, (False, True)), (12, (True, False)), (2, (True, True))):
            N = p**depth
            L, M = (N, 8) if sign == 1 else (8, N)
            F, G = (1, 2) if sign == 1 else (2, 1)
            _, _, V, U = norm_coordinates(F, G, isqrt(L//F), isqrt(M//G), p)
            adjusted_v = V//p if sign == 1 else V
            adjusted_u = U if sign == 1 else U//p
            Z = V if sign == 1 else U
            assert valuation(Z, p) == 1
            assert (valuation(N, p) % p != 0, valuation(N*Z*Z, p) % p != 0) == expected
            common = pow(-M if sign == 1 else L, (p-1)//2, p*p)
            assert adjusted_v % (p*p) == adjusted_u % (p*p) == common
            assert ((common*common-1)//p) % p == fermat_quotient(L+M, p)
    # Positive square norm with p^2 | C and a nonzero common contribution.
    L, M = 8, 41
    _, _, V, U = norm_coordinates(2, 41, 2, 1, p)
    assert (L+M) == p*p and V % (p*p) == U % (p*p) == pow(4*L, 3, p*p)
    assert factor_sum(V, p, 2, 41) == factor_sum(U, p, 2, 41) == fermat_quotient(4*L, p) != 0
    print('seven characteristic placements: raw/adjusted depths and the common residue modulo 49')


def check_order_product():
    # Integer roots for the LTE divisor formula alone, independent of any norm claim.
    for h, j, expected in ((3, 2, 211), (7, 2, 671), (-7, 3, 341)):
        p = 5
        C = abs(h**p-j**p)
        C //= 2**valuation(C, 2)
        detected = 1
        for q, depth in factor(C).items():
            ratio = h*pow(j, -1, q) % q
            assert pow(ratio, p, q) == 1
            if ratio != 1:
                assert (q-1) % (2*p) == 0
                detected *= q**depth
            else:
                assert depth == valuation(h-j, q)+int(q == p)
        assert detected == C//(p**int(C % p == 0)*gcd(C, h-j)) == expected
    print('signed integer-root controls: exact full order-prime products 211, 671, 341')


def step(L, M, v, u, q):
    return ((L-M)*v-2*M*u) % q, (2*L*v+(L-M)*u) % q


def check_fixed_curve():
    L, M = 8, 19**5
    C = L+M
    J = 29*53*179
    assert all(prime(q) for q in (3, 19, 29, 53, 179, 487))
    assert C == 2476107 == 9*J and squarefree(L*M*C) == 2*19*J
    a2, a4 = 3*J, 2*J
    disc = 16*a4*a4*(a2*a2-4*a4)
    c4 = 16*(a2*a2-3*a4)
    assert disc == 64*J**3*M and valuation(disc, 2) == 6
    assert (a2-1) % 2 == 0 and valuation(-a4*a4, 2) == 2  # Type III after translating y by x.
    assert valuation(disc, 19) == 5 and c4 % 19 and disc % 3
    assert all(valuation(disc, q) == 3 and valuation(c4, q) == 1 for q in (29, 53, 179))
    points = 1+sum((y*y-x**3-a2*x*x-a4*x) % 3 == 0 for x in range(3) for y in range(3))
    assert points == 4
    for q, period, after_three in ((11, 120, (9, 9)), (13, 12, (6, 2))):
        for basis in ((1, 0), (0, 1)):
            v, u = basis
            for _ in range(period):
                v, u = step(L, M, v, u, q)
            assert (v, u) == basis and 120 % period == 0
        v, u = 1, 1
        for _ in range(3):
            v, u = step(L, M, v, u, q)
        assert (v, u) == after_three
    p = 487
    _, _, V, U = norm_coordinates(2, 19, 2, 19**2, p)
    X, Y = L*V*V, M*U*U
    assert p % 240 == 7 and gcd(X, Y) == 1 and X+Y == C**p
    assert valuation(X, 2) == 3 and valuation(Y, 19) == 5
    assert X % 13 == 2 and 2 not in {x**3 % 13 for x in range(13)}
    assert Y % 11 == 7 and 7 not in {y**5 % 11 for y in range(11)}
    print('fixed smaller curve: a_3=0, depths at 2, 19 and J checked; both original powers fail throughout p=7 mod 240')


if __name__ == '__main__':
    check_norms()
    check_characteristic_owner()
    check_order_product()
    check_fixed_curve()
