#!/usr/bin/env python3
"""Exact arithmetic checks for C(1093), C(3511), Wieferich even labels, and Vandiver tests."""

from fractions import Fraction


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def wieferich_primes_up_to(limit: int) -> list[int]:
    return [
        p
        for p in range(5, limit + 1, 2)
        if is_prime(p) and pow(2, p - 1, p * p) == 1
    ]


def irregular_indices_mod_p(p: int) -> list[int]:
    """Return even indices 2 <= 2j <= p - 3 with p | num(B_{2j})."""
    # Invert A(x) = sum_{i=0}^{p-2} x^i / (i+1)! in F_p[[x]]/(x^{p-1}).
    inv_fact = [1] * p
    fact = 1
    for i in range(1, p):
        fact = (fact * i) % p
    inv_fact[p - 1] = pow(fact, p - 2, p)
    for i in range(p - 1, 0, -1):
        inv_fact[i - 1] = (inv_fact[i] * i) % p

    c = [inv_fact[i + 1] for i in range(p - 1)]  # c[i] = 1/(i+1)! mod p
    b = [0] * (p - 1)  # b[k] = B_k / k! mod p
    b[0] = 1
    if p - 1 > 1:
        b[1] = ((-c[1]) * b[0]) % p  # -1/2 mod p

    # Since B_{2m+1} = 0 for odd indices >= 3, only step k = 2, 4, ..., p - 3.
    even_ks: list[int] = []
    for k in range(2, p - 2, 2):
        # Sum c[i] * b[k - i] for i = 1..k:
        # i = 1 gives c[1] * b[k - 1] (zero unless k == 2, which is i == k - 1 below),
        # i = k - 1 gives c[k - 1] * b[1],
        # i = k gives c[k] * b[0],
        # and even i = 2..k-2 give c[i] * b[k - i] (since b[odd >= 3] == 0).
        s = c[k] * b[0] + c[k - 1] * b[1]
        for i in range(2, k, 2):
            s += c[i] * b[k - i]
        val = (-s) % p
        b[k] = val
        if val == 0:
            even_ks.append(k)
    return even_ks


def exact_bernoulli(max_m: int) -> list[Fraction]:
    B = [Fraction(0)] * (max_m + 1)
    B[0] = Fraction(1)
    comb = [[1]]
    for m in range(1, max_m + 2):
        row = [1] + [comb[-1][k - 1] + comb[-1][k] for k in range(1, m)] + [1]
        comb.append(row)
    for m in range(1, max_m + 1):
        if m > 1 and m % 2 == 1:
            B[m] = Fraction(0)
            continue
        s = sum(comb[m + 1][k] * B[k] for k in range(m))
        B[m] = -s / (m + 1)
    return B


def check_faulhaber_small() -> None:
    B = exact_bernoulli(160)
    checked = 0
    for p in (5, 7, 11, 13):
        mod = p ** 4
        for two_j in range(2, p - 2, 2):
            m = two_j * p
            if m > 160:
                continue
            if m % (p - 1) == 0 or (m - 2) % (p - 1) == 0:
                continue
            lhs = sum(pow(a, m, mod) for a in range(1, p)) % mod
            bm = B[m]
            assert bm.denominator % p != 0
            rhs = (p * bm.numerator * pow(bm.denominator, -1, mod)) % mod
            assert lhs == rhs, f"Faulhaber mismatch at p={p}, 2j={two_j}"
            checked += 1
    assert checked > 0
    print(f"Faulhaber mod p^4 matches exact rational B_{{2jp}} across {checked} small cases")


def padic_val(n: int, p: int) -> int:
    assert n != 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def check_power_sum_p_cubed(p: int, two_j: int, expected_div_p: int) -> None:
    m = two_j * p
    assert m >= 6
    assert m % (p - 1) != 0 and (m - 2) % (p - 1) != 0
    mod4 = p ** 4
    s = sum(pow(a, m, mod4) for a in range(1, p)) % mod4
    assert s != 0
    assert padic_val(s, p) == 3, f"Expected v_p(sum) = 3 at p={p}, 2j={two_j}, got {padic_val(s, p)}"
    b_mod_p3 = s // p
    assert b_mod_p3 == expected_div_p, f"Got {b_mod_p3}, expected {expected_div_p}"
    print(f"  p={p}, 2j={two_j}: v_p(B_{{2jp}}) = 2 < 3 (B_{{2jp}} mod {p}^3 = {b_mod_p3})")


def is_prim_root(g: int, mod: int, prime_factors: list[int]) -> bool:
    return all(pow(g, (mod - 1) // f, mod) != 1 for f in prime_factors)


def check_vandiver_real_units_3511() -> None:
    p = 3511
    q = 6 * p + 1  # 21067
    assert is_prime(p) and is_prime(q)
    # q - 1 = 21066 = 2 * 3 * 3511
    g = 2
    assert is_prim_root(g, q, [2, 3, p])
    zeta = pow(g, 6, q)
    assert pow(zeta, p, q) == 1 and zeta != 1
    # p - 1 = 3510 = 2 * 3^3 * 5 * 13
    r = 7
    assert is_prim_root(r, p, [2, 3, 5, 13])

    denom_xi = (zeta - pow(zeta, p - 1, q)) % q
    inv_denom_xi = pow(denom_xi, -1, q)
    xis = [
        ((pow(zeta, a, q) - pow(zeta, p - a, q)) * inv_denom_xi) % q
        for a in range(1, (p - 1) // 2 + 1)
    ]
    deltas = []
    for a in range(1, (p - 1) // 2 + 1):
        ra = (r * a) % p
        num = (pow(zeta, ra, q) - pow(zeta, p - ra, q)) % q
        den = (pow(zeta, a, q) - pow(zeta, p - a, q)) % q
        deltas.append((num * pow(den, -1, q)) % q)

    expected = {
        1416: (19339, 11175),
        1724: (17731, 12263),
    }
    for two_j, (exp_u6, exp_eta6) in expected.items():
        u = 1
        eta = 1
        for idx, a in enumerate(range(1, (p - 1) // 2 + 1)):
            e = pow(a, p - 1 - two_j, p)
            u = (u * pow(xis[idx], e, q)) % q
            eta = (eta * pow(deltas[idx], e, q)) % q
        u6 = pow(u, 6, q)
        eta6 = pow(eta, 6, q)
        assert u6 == exp_u6 and u6 != 1
        assert eta6 == exp_eta6 and eta6 != 1
        assert pow(u6, (pow(r, two_j, p) - 1) % p, q) == eta6
        print(
            f"  Vandiver check at p={p}, q={q}, 2j={two_j}: "
            f"U^6={u6} != 1, eta^6={eta6} != 1 (mod {q})"
        )


def main() -> None:
    assert is_prime(1093) and is_prime(3511) and is_prime(21067)
    wief = wieferich_primes_up_to(10000)
    assert wief == [1093, 3511], f"Unexpected Wieferich list: {wief}"
    print(f"Wieferich primes in [5, 10000]: {wief}")

    assert irregular_indices_mod_p(37) == [32]
    assert irregular_indices_mod_p(59) == [44]
    assert irregular_indices_mod_p(67) == [58]

    irr_1093 = irregular_indices_mod_p(1093)
    assert irr_1093 == [], f"Expected 1093 regular, got {irr_1093}"
    print("Irregular indices for p=1093: [] (regular prime; C(1093) holds via Kummer)")

    irr_3511 = irregular_indices_mod_p(3511)
    assert irr_3511 == [1416, 1724], f"Unexpected irregular indices for 3511: {irr_3511}"
    print(f"Irregular indices for p=3511: {irr_3511}")

    check_faulhaber_small()
    check_power_sum_p_cubed(3511, 1416, 11180698747)
    check_power_sum_p_cubed(3511, 1724, 15544499581)
    check_vandiver_real_units_3511()
    print("ALL CHECKS PASSED: C(1093) and C(3511) hold unconditionally.")


if __name__ == "__main__":
    main()
