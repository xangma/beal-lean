#!/usr/bin/env python3
"""Exact arithmetic checks for multiplicative-at-p (p | c) exclusions on a^3+b^3=c^p and a^2+b^3=c^p."""

import math
from fractions import Fraction

CURVES_23P = {
    "54a1": (1, -1, 0, 12, 8),
    "864a1": (0, 0, 0, -3, 6),
    "864b1": (0, 0, 0, -24, 48),
    "864c1": (0, 0, 0, 24, -16),
}

ALLOWED_23P = {
    1: ("54a1", "864a1", "864b1", "864c1"),
    5: ("54a1", "864a1", "864b1", "864c1"),
    7: ("54a1", "864a1", "864b1", "864c1"),
    11: ("54a1", "864a1", "864b1", "864c1"),
    13: ("864a1", "864b1", "864c1"),
    17: ("54a1", "864a1", "864b1", "864c1"),
    19: ("54a1", "864a1", "864b1", "864c1"),
    23: ("864a1", "864b1", "864c1"),
}


def verify_rational_torsion() -> None:
    # Check 2-torsion point (0, 0) on 24a4, 288a1, 96a1 (all of form y^2 = x^3 + a2*x^2 + a4*x)
    for name, a2, a4 in [("24a4", -1, 1), ("288a1", 0, 3), ("96a1", 1, -2)]:
        x, y = 0, 0
        assert y * y == x ** 3 + a2 * x * x + a4 * x
        # tangent is vertical (2y = 0) so 2*(0,0) = infinity
    # Check 3-torsion point P = (1, 4) on 54a1: y^2 + xy = x^3 - x^2 + 12x + 8
    a1, a2, a3, a4, a6 = (1, -1, 0, 12, 8)
    x1, y1 = 1, 4
    assert y1 * y1 + a1 * x1 * y1 + a3 * y1 == x1 ** 3 + a2 * x1 ** 2 + a4 * x1 + a6
    # Doubling formula in general Weierstrass form
    lam = Fraction(3 * x1 * x1 + 2 * a2 * x1 + a4 - a1 * y1, 2 * y1 + a1 * x1 + a3)
    x2 = lam * lam + a1 * lam - a2 - 2 * x1
    y2 = -y1 - a1 * x2 - a3 + lam * (x1 - x2)
    assert (lam, x2, y2) == (1, 1, -5)
    # Negation of (x1, y1) is (x1, -y1 - a1*x1 - a3) = (1, -5)
    assert (x2, y2) == (x1, -y1 - a1 * x1 - a3)
    print("Rational torsion checks PASSED: (0,0)[2] on 24a4,288a1,96a1; (1,4)[3] on 54a1")


def verify_gl2_trace_pm_one() -> None:
    for l in (3, 5, 7):
        tot = tr_pm1 = 0
        for a in range(l):
            for b in range(l):
                for c in range(l):
                    for d in range(l):
                        if (a * d - b * c) % l != 0:
                            tot += 1
                            tr = (a + d) % l
                            if tr in (1, l - 1):
                                tr_pm1 += 1
        expected = 2 * l * (l * l - l - 1)
        assert tr_pm1 == expected
        assert tot == l * ((l - 1) ** 2) * (l + 1)
        print(
            f"GL_2(F_{l}): |T_{l}|={tr_pm1}/{tot} = "
            f"{Fraction(tr_pm1, tot)} <= 19/48? {Fraction(tr_pm1, tot) <= Fraction(19, 48)}"
        )


def primes_up_to(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * len(sieve[i * i : n + 1 : i])
    return [i for i in range(17, n + 1) if sieve[i]]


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
        for x in range(p):
            s += leg[(x * x * x + a4 * x + a6) % p]
    else:
        for x in range(p):
            rhs = (4 * (((x + a2) * x + a4) * x + a6) + (a1 * x + a3) ** 2) % p
            s += leg[rhs]
    return -s


def scan_primes_10000() -> None:
    primes = primes_up_to(10000)
    assert len(primes) == 1223
    hits: list[int] = []
    for idx, p in enumerate(primes):
        leg = [-1] * p
        leg[0] = 0
        for z in range(1, (p + 1) // 2):
            leg[(z * z) % p] = 1
        ap54 = ap_fast(CURVES_23P["54a1"], p, leg)
        assert (p + 1 - ap54) % 3 == 0
        if idx < 15:
            for cname in ALLOWED_23P[p % 24]:
                assert ap_fast(CURVES_23P[cname], p, leg) == ap_euler(CURVES_23P[cname], p)
        hit = False
        for cname in ALLOWED_23P[p % 24]:
            ap = ap54 if cname == "54a1" else ap_fast(CURVES_23P[cname], p, leg)
            assert ap * ap <= 4 * p
            if ap in (-1, 1):
                hit = True
        if hit:
            hits.append(p)

    expected_hits = [
        61, 97, 211, 313, 349, 457, 631, 673, 727, 1321, 1447, 1663, 1861,
        2833, 3169, 3967, 5209, 5261, 5281, 6277, 6397, 6991, 7039, 8233, 8821, 9643,
    ]
    assert hits == expected_hits, f"Unexpected hits: {hits}"
    assert 1093 not in hits and 3511 not in hits
    excluded = len(primes) - len(hits)
    assert excluded == 1197
    print(f"Scan 17 <= p <= 10000 for p|c in a^2+b^3=c^p: {excluded}/{len(primes)} (97.87%) excluded")
    print(f"  Exact 26 collision primes: {hits}")
    print("  Both 1093 and 3511 excluded for p|c PASSED")


def main() -> None:
    verify_rational_torsion()
    verify_gl2_trace_pm_one()
    scan_primes_10000()


if __name__ == "__main__":
    main()
