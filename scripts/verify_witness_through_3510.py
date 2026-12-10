#!/usr/bin/env python3
"""Exact arithmetic checks for good-reduction FNS trace exclusions at 1093 and 3511."""

FNS_CURVES = {
    "27a1": (0, 0, 1, 0, -7),
    "54a1": (1, -1, 0, 12, 8),
    "96a1": (0, 1, 0, -2, 0),
    "288a1": (0, 0, 0, 3, 0),
    "864a1": (0, 0, 0, -3, 6),
    "864b1": (0, 0, 0, -24, 48),
    "864c1": (0, 0, 0, 24, -16),
}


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


def discriminant(a1: int, a2: int, a3: int, a4: int, a6: int) -> int:
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    return -b2 * b2 * b8 - 8 * (b4 ** 3) - 27 * b6 * b6 + 9 * b2 * b4 * b6


def ap_euler(coeffs: tuple[int, int, int, int, int], p: int) -> int:
    a1, a2, a3, a4, a6 = coeffs
    half = (p - 1) // 2
    s = 0
    for x in range(p):
        rhs = (4 * (((x * x + a2 * x + a4) * x + a6) % p) + (a1 * x + a3) ** 2) % p
        if rhs != 0:
            s += 1 if pow(rhs, half, p) == 1 else -1
    return -s


def ap_point_count(coeffs: tuple[int, int, int, int, int], p: int) -> int:
    """Independent point count on y^2 + a1*x*y + a3*y = x^3 + a2*x^2 + a4*x + a6 over F_p."""
    a1, a2, a3, a4, a6 = coeffs
    sol_count = [0] * p
    for z in range(p):
        sol_count[(z * z) % p] += 1
    pts = 1  # point at infinity
    for x in range(p):
        rhs = (4 * (((x * x + a2 * x + a4) * x + a6) % p) + (a1 * x + a3) ** 2) % p
        pts += sol_count[rhs]
    return p + 1 - pts


def prim_root(p: int, factors: list[int]) -> int:
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in factors):
            return g
    raise RuntimeError("No primitive root found")


def main() -> None:
    wief_3510 = [
        p for p in range(5, 3511, 2) if is_prime(p) and pow(2, p - 1, p * p) == 1
    ]
    assert wief_3510 == [1093], f"Unexpected W_2 cap [5, 3510]: {wief_3510}"
    print(f"W_2 cap [5, 3510] = {wief_3510}")

    for name, coeffs in FNS_CURVES.items():
        disc = abs(discriminant(*coeffs))
        rem = disc
        while rem % 2 == 0:
            rem //= 2
        while rem % 3 == 0:
            rem //= 3
        assert rem == 1, f"{name} discriminant has prime factor outside {{2,3}}: {rem}"
    print("All 7 FNS curves have discriminant supported solely on {2, 3}")

    expected_1093 = {
        "27a1": -22,
        "54a1": 14,
        "96a1": 22,
        "288a1": 66,
        "864a1": -54,
        "864b1": 6,
        "864c1": 22,
    }
    expected_3511 = {
        "27a1": -79,
        "54a1": 20,
        "96a1": 100,
        "288a1": 0,
        "864a1": 84,
        "864b1": 3,
        "864c1": -49,
    }

    for p, exp_map, factors in [
        (1093, expected_1093, [2, 3, 7, 13]),
        (3511, expected_3511, [2, 3, 5, 13]),
    ]:
        assert is_prime(p)
        traces = {}
        for name, coeffs in FNS_CURVES.items():
            a_e = ap_euler(coeffs, p)
            a_c = ap_point_count(coeffs, p)
            assert a_e == a_c == exp_map[name]
            assert a_e * a_e <= 4 * p
            traces[name] = a_e
        g = prim_root(p, factors)
        j0_set = sorted({ap_point_count((0, 0, 0, 0, pow(g, k, p)), p) for k in range(6)})
        j1728_set = sorted({ap_point_count((0, 0, 0, pow(g, k, p), 0), p) for k in range(4)})
        print(f"p={p}: traces={traces}")
        print(f"  j=0 set    = {j0_set}")
        print(f"  j=1728 set = {j1728_set}")

        if p == 1093:
            assert j0_set == [-65, -43, -22, 22, 43, 65]
            assert j1728_set == [-66, -4, 4, 66]
            for cname in ("96a1", "864a1", "864b1", "864c1"):
                assert traces[cname] not in j1728_set
            for cname in ("864a1", "864b1"):
                assert traces[cname] not in j0_set
            print("  p=1093 exclusions PASSED (1093|a impossible; 4|a and 1093|b impossible)")
        else:
            assert j0_set == [-116, -79, -37, 37, 79, 116]
            assert j1728_set == [0]
            for cname in ("54a1", "96a1", "288a1", "864a1", "864b1", "864c1"):
                assert traces[cname] not in j0_set
            survivors = [
                cname for cname in ("54a1", "96a1", "288a1", "864a1", "864b1", "864c1")
                if traces[cname] in j1728_set
            ]
            assert survivors == ["288a1"]
            print("  p=3511 exclusions PASSED (3511|b impossible; 3511|a leaves 288a1 only)")

    # Mod-4, mod-9, and mod-8 arithmetic checks for the surviving 288a1 row
    assert {n * n % 4 for n in range(4)} == {0, 1}
    assert {n * n % 9 for n in range(9)} == {0, 1, 4, 7}
    assert all(
        ((pow(A, 4, 8) + pow(B, 3, 8)) % 8 == 1)
        for A in range(1, 8, 2)
        for B in (6,)
    )
    assert [r for r in range(8) if pow(r, 3511, 8) == 1] == [1]
    print("Arithmetic residue checks mod 4, 8, 9 PASSED")


if __name__ == "__main__":
    main()
