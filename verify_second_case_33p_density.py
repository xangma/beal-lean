#!/usr/bin/env python3
"""Exact arithmetic checks for density-one exclusion of the second case of a^3 + b^3 = c^p."""

import math
from fractions import Fraction


def weierstrass_invariants(a1: int, a2: int, a3: int, a4: int, a6: int):
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    disc = -b2 * b2 * b8 - 8 * (b4 ** 3) - 27 * b6 * b6 + 9 * b2 * b4 * b6
    j = Fraction(c4 ** 3, disc)
    return b2, b4, b6, b8, c4, disc, j


def primes_up_to(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * len(sieve[i * i : n + 1 : i])
    return [i for i in range(17, n + 1) if sieve[i]]


def is_square(n: int) -> bool:
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n


def ap_24a4_euler(p: int) -> int:
    half = (p - 1) // 2
    s = 0
    for x in range(p):
        rhs = ((x * x - x + 1) * x) % p
        if rhs != 0:
            s += 1 if pow(rhs, half, p) == 1 else -1
    return -s


def ap_24a4_fast(p: int) -> int:
    leg = [-1] * p
    leg[0] = 0
    for z in range(1, (p + 1) // 2):
        leg[(z * z) % p] = 1
    s = 0
    for x in range(p):
        s += leg[((x * x - x + 1) * x) % p]
    return -s


def main() -> None:
    b2, b4, b6, b8, c4, disc, j = weierstrass_invariants(0, -1, 0, 1, 0)
    assert (b2, b4, b6, b8, c4, disc, j) == (-4, 2, 0, -1, -32, -48, Fraction(2048, 3))
    assert j.denominator != 1
    print(f"24a4 verified: c4={c4}, Delta={disc}, j={j} (non-CM)")

    primes = primes_up_to(10000)
    assert len(primes) == 1223
    primes_2mod3 = [p for p in primes if p % 3 == 2]
    primes_1mod3 = [p for p in primes if p % 3 == 1]
    assert len(primes_2mod3) == 614
    assert len(primes_1mod3) == 609

    # Cross-check ap_24a4_fast vs ap_24a4_euler on the first 15 primes (17..79)
    for p in primes[:15]:
        assert ap_24a4_fast(p) == ap_24a4_euler(p)

    collisions: list[int] = []
    for p in primes_1mod3:
        ap = ap_24a4_fast(p)
        assert ap * ap <= 4 * p
        # 4 | #24a4(F_p) because X^2 - X + 1 has discriminant -3, a square mod p when p ≡ 1 mod 3
        assert (p + 1 - ap) % 4 == 0
        assert ap % 2 == 0
        rem4 = 4 * p - ap * ap
        cond_full = (rem4 % 3 == 0) and is_square(rem4 // 3)
        rem1 = p - (ap // 2) ** 2
        cond_quad = (rem1 > 0) and (rem1 % 3 == 0) and is_square(rem1 // 3)
        assert cond_full == cond_quad
        if cond_full:
            collisions.append(p)

    expected_collisions = [
        73, 109, 193, 229, 277, 769, 1153, 1321, 1777, 2689, 3121,
        4093, 5737, 6481, 7537, 7573, 7621, 7717, 8089, 9649, 9697,
    ]
    assert collisions == expected_collisions, f"Unexpected collisions: {collisions}"
    excluded_1mod3 = len(primes_1mod3) - len(collisions)
    total_excluded = len(primes_2mod3) + excluded_1mod3
    assert excluded_1mod3 == 588
    assert total_excluded == 1202
    print(f"Primes 17 <= p <= 10000: {len(primes)} total")
    print(f"  p ≡ 2 (mod 3) excluded by Freitas (2016): {len(primes_2mod3)}/{len(primes_2mod3)}")
    print(f"  p ≡ 1 (mod 3) excluded by 24a4 trace:    {excluded_1mod3}/{len(primes_1mod3)} (96.55%)")
    print(f"  Total excluded via 24a4 + Freitas:       {total_excluded}/{len(primes)} (98.28%)")
    print(f"  21 collision primes in 1 mod 3 (all <= 10^9): {collisions}")


if __name__ == "__main__":
    main()
