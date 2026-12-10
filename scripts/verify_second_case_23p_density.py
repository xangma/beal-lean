#!/usr/bin/env python3
"""Exact arithmetic checks for prime-density exclusions of the second case of a^2 + b^3 = c^p."""

import math
from fractions import Fraction

FNS_CURVES = {
    "27a1": (0, 0, 1, 0, -7),
    "54a1": (1, -1, 0, 12, 8),
    "96a1": (0, 1, 0, -2, 0),
    "288a1": (0, 0, 0, 3, 0),
    "864a1": (0, 0, 0, -3, 6),
    "864b1": (0, 0, 0, -24, 48),
    "864c1": (0, 0, 0, 24, -16),
}

FNS_NONCM = {k: v for k, v in FNS_CURVES.items() if k not in ("27a1", "288a1")}

RATIONAL_CM_J = {
    0,
    1728,
    -3375,
    8000,
    -32768,
    54000,
    287496,
    16581375,
    -12288000,
    -884736,
    -147197952000,
    -884736000,
    -262537412640768000,
}

# Allowed non-CM curves per residue class p mod 24 (from FNS Table 4)
ALLOWED_NONCM = {
    1: ("54a1", "96a1", "864a1", "864b1", "864c1"),
    5: ("54a1", "96a1", "864a1", "864b1", "864c1"),
    7: ("54a1", "96a1", "864a1", "864b1", "864c1"),
    11: ("54a1", "96a1", "864a1", "864b1", "864c1"),
    13: ("96a1", "864a1", "864b1", "864c1"),
    17: ("54a1", "864a1", "864b1", "864c1"),
    19: ("54a1", "96a1", "864a1", "864b1", "864c1"),
    23: ("864a1", "864b1", "864c1"),
}


def j_invariant(coeffs: tuple[int, int, int, int, int]) -> Fraction:
    a1, a2, a3, a4, a6 = coeffs
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    disc = -b2 * b2 * b8 - 8 * (b4 ** 3) - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return Fraction(c4 ** 3, disc)


def verify_j_invariants() -> None:
    expected = {
        "27a1": Fraction(0),
        "54a1": Fraction(9261, 8),
        "96a1": Fraction(21952, 9),
        "288a1": Fraction(1728),
        "864a1": Fraction(-216),
        "864b1": Fraction(-13824),
        "864c1": Fraction(1536),
    }
    for name, coeffs in FNS_CURVES.items():
        j = j_invariant(coeffs)
        assert j == expected[name], f"j({name}) mismatch: {j}"
        is_cm = j.denominator == 1 and j.numerator in RATIONAL_CM_J
        if name in ("27a1", "288a1"):
            assert is_cm
        else:
            assert not is_cm
    print("All 7 FNS j-invariants verified (2 CM, 5 non-CM)")


def verify_gl2_fractions() -> None:
    for l in (3, 5, 7):
        total = 0
        split_zero = 0
        nonsplit_zero = 0
        trace_zero = 0
        squares = {(x * x) % l for x in range(1, l)}
        for a in range(l):
            for b in range(l):
                for c in range(l):
                    for d in range(l):
                        det = (a * d - b * c) % l
                        if det == 0:
                            continue
                        total += 1
                        tr = (a + d) % l
                        if tr == 0:
                            trace_zero += 1
                        disc = (tr * tr - 4 * det) % l
                        if disc == 0:
                            split_zero += 1
                            nonsplit_zero += 1
                        elif disc in squares:
                            split_zero += 1
                        else:
                            nonsplit_zero += 1
        assert total == l * ((l - 1) ** 2) * (l + 1)
        assert split_zero * 2 * (l + 1) == total * (l + 2)
        assert nonsplit_zero * 2 * (l - 1) == total * l
        assert trace_zero * (l * l - 1) == total * l
        print(
            f"GL_2(F_{l}): |G|={total}, split+0={l+2}/{2*(l+1)}, "
            f"nonsplit+0={l}/{2*(l-1)}, trace0={l}/{l*l-1}"
        )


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


def in_j1728(ap: int, p: int) -> bool:
    if p % 4 == 3:
        return ap == 0
    return (ap % 2 == 0) and is_square(4 * p - ap * ap)


def in_j0(ap: int, p: int) -> bool:
    if p % 3 == 2:
        return ap == 0
    rem = 4 * p - ap * ap
    return rem % 3 == 0 and is_square(rem // 3)


def ap_euler(coeffs: tuple[int, int, int, int, int], p: int) -> int:
    a1, a2, a3, a4, a6 = coeffs
    half = (p - 1) // 2
    s = 0
    for x in range(p):
        rhs = (4 * (((x * x + a2 * x + a4) * x + a6) % p) + (a1 * x + a3) ** 2) % p
        if rhs != 0:
            s += 1 if pow(rhs, half, p) == 1 else -1
    return -s


def ap_fast(coeffs: tuple[int, int, int, int, int], p: int, leg: list[int]) -> int:
    a1, a2, a3, a4, a6 = coeffs
    s = 0
    if a1 == 0 and a3 == 0:
        if a2 == 0:
            for x in range(p):
                s += leg[(x * x * x + a4 * x + a6) % p]
        else:
            for x in range(p):
                s += leg[((x + a2) * x * x + a4 * x + a6) % p]
    else:
        for x in range(p):
            rhs = (4 * (((x + a2) * x + a4) * x + a6) + (a1 * x + a3) ** 2) % p
            s += leg[rhs]
    return -s


def scan_primes_5000() -> None:
    primes = primes_up_to(5000)
    tot_1mod4 = excl_pa_1mod4 = 0
    tot_1mod3 = excl_pb_1mod3 = 0
    tot_1mod12 = excl_both_1mod12 = 0
    tot_not11mod12 = excl_4a_pb = 0
    tot_11mod12 = excl_noncm_11mod12 = 0
    exc_4a_pb: list[int] = []

    for idx, p in enumerate(primes):
        leg = [-1] * p
        leg[0] = 0
        for z in range(1, (p + 1) // 2):
            leg[(z * z) % p] = 1
        allowed = ALLOWED_NONCM[p % 24]
        aps = {name: ap_fast(FNS_NONCM[name], p, leg) for name in allowed}

        # Cross-check ap_fast against ap_euler on the first 15 primes (17..79)
        if idx < 15:
            for name in allowed:
                assert aps[name] == ap_euler(FNS_NONCM[name], p)

        hit_a = any(in_j1728(aps[n], p) for n in allowed)
        hit_b = any(in_j0(aps[n], p) for n in allowed)
        hit_4a_b = any(in_j0(aps[n], p) for n in ("864a1", "864b1"))

        if p % 4 == 1:
            tot_1mod4 += 1
            if not hit_a:
                excl_pa_1mod4 += 1
        if p % 3 == 1:
            tot_1mod3 += 1
            if not hit_b:
                excl_pb_1mod3 += 1
        if p % 12 == 1:
            tot_1mod12 += 1
            if (not hit_a) and (not hit_b):
                excl_both_1mod12 += 1
        if p % 12 != 11:
            tot_not11mod12 += 1
            if not hit_4a_b:
                excl_4a_pb += 1
            else:
                exc_4a_pb.append(p)
        else:
            tot_11mod12 += 1
            if (not hit_a) and (not hit_b):
                excl_noncm_11mod12 += 1

    assert (excl_pa_1mod4, tot_1mod4) == (279, 327)
    assert (excl_pb_1mod3, tot_1mod3) == (271, 328)
    assert (excl_both_1mod12, tot_1mod12) == (112, 158)
    assert (excl_4a_pb, tot_not11mod12) == (488, 497)
    assert (excl_noncm_11mod12, tot_11mod12) == (155, 166)
    assert exc_4a_pb == [61, 157, 433, 577, 601, 769, 1741, 3529, 3889]
    print(f"Scan 17 <= p <= 5000 PASSED:")
    print(f"  p=1 mod 4  (p|a excluded):            {excl_pa_1mod4}/{tot_1mod4}")
    print(f"  p=1 mod 3  (p|b excluded):            {excl_pb_1mod3}/{tot_1mod3}")
    print(f"  p=1 mod 12 (both p|a, p|b excluded):  {excl_both_1mod12}/{tot_1mod12}")
    print(f"  p!=11 mod 12 (4|a & p|b excluded):    {excl_4a_pb}/{tot_not11mod12}")
    print(f"  p=11 mod 12 (all 5 non-CM excluded):  {excl_noncm_11mod12}/{tot_11mod12}")


def main() -> None:
    verify_j_invariants()
    verify_gl2_fractions()
    scan_primes_5000()


if __name__ == "__main__":
    main()
