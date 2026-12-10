"""Replay: uv run --python 3.13 --with cypari==2.5.7 python -B verify_even_cubic_pairing.py"""

from math import gcd, prod

from cypari import pari


def unit_root(value, degree, prime, depth):
    modulus = prime**depth
    phi = modulus // prime * (prime - 1)
    root = pow(value, pow(degree, -1, phi), modulus)
    assert pow(root, degree, modulus) == value % modulus
    return root


def crt(rows):
    modulus = prod(m for m, _ in rows)
    value = 0
    for m, residue in rows:
        other = modulus // m
        value += residue * other * pow(other, -1, m)
    return value % modulus


def prime_multiplier(residue, modulus, sign, lower=2, avoid=0):
    residue = (sign * residue) % modulus
    start = max(0, (lower - residue + modulus - 1) // modulus)
    for offset in range(10000):
        candidate = residue + (start + offset) * modulus
        if candidate != avoid and pari(candidate).isprime():
            return sign * candidate
    raise AssertionError("No certified prime in the specified progression window")


def replay(beta, sign_a, sign_b):
    a, b, r, s, p, w = 5, 37, 5, 7, 173, 17
    i = -pow(3, -1, r) % r
    j = -pow(3, -1, s) % s
    ax, by = a**(1 + 3 * i), b**(1 + 3 * j)
    z_depth = p * beta
    d2, dp = 2 ** (z_depth + 1), p**3
    t = 2 ** (-5 * pow(6, -1, p) % p)

    # Each row fixes residues of the two multipliers, in that order.
    rows = [
        (d2, unit_root(-pow(a**i, -1, d2), r, 2, z_depth + 1),
         unit_root((2**z_depth + a) * pow(by, -1, d2), 3 * s, 2, z_depth + 1)),
        (9, unit_root(-pow(a**i, -1, 9), r, 3, 2),
         unit_root(pow(b**j, -1, 9), s, 3, 2)),
        (a, 1, b**j),
        (b, -a**i, 1),
        (dp, unit_root(-t**2 * pow(a**i, -1, dp), r, p, 3),
         unit_root(t**2 * pow(b**j, -1, dp), s, p, 3)),
        (w**2, unit_root((w - by) * pow(ax, -1, w**2), 3 * r, w, 2), 1),
    ]
    modulus = prod(m for m, _, _ in rows)
    u_res = crt([(m, u) for m, u, _ in rows])
    v_res = crt([(m, v) for m, _, v in rows])
    if sign_b < 0:
        V = prime_multiplier(v_res, modulus, sign_b)
        lower_u = int(pari(by * abs(V)**(3 * s) // ax).sqrtnint(3 * r)) + 1
        U = prime_multiplier(u_res, modulus, sign_a, lower_u, abs(V))
    else:
        U = prime_multiplier(u_res, modulus, sign_a)
        lower_v = int(pari(max(0, -ax * U**(3 * r)) // by).sqrtnint(3 * s)) + 1
        V = prime_multiplier(v_res, modulus, sign_b, lower_v, abs(U))

    assert abs(U) != abs(V) and gcd(a * b, U * V) == 1
    x, y = a**i * U**r, b**j * V**s
    A, B = a * x**3, b * y**3
    W = A + B
    assert A == (a**((1 + 3 * i) // r) * U**3)**r
    assert B == (b**((1 + 3 * j) // s) * V**3)**s
    assert gcd(a * x, b * y) == 1 and W > 1 and min(abs(A), abs(B)) > 1
    assert gcd(1 + 3 * i, 3 * r) == r and gcd(1 + 3 * j, 3 * s) == s
    assert W % d2 == 2**z_depth and W % w**2 == w
    assert gcd(W, 3 * a * b * p) == 1 and pow(W, p - 1, p**2) == 1
    assert (x + t**2) % dp == (y - t**2) % dp == (W - 32 * t**6) % dp == 0
    assert (3 * b * x) % 8 == (-3 * b) % 8 == 1
    assert x % 9 == 8 and y % 9 == 1
    assert pow(y, (a - 1) // 2, a) == pow(-x, (b - 1) // 2, b) == 1

    m, m_ref = 2 * z_depth - 8, 2
    ratio = m_ref * pow(m, -1, p) % p
    assert (4 * ratio + 1) % p == 0
    scale = next(k for k in range(1, p) if k**2 * ratio % p == 1)
    diag = (scale * ratio % p, scale)
    assert prod(diag) % p == 1 and (diag[0] * m - diag[1] * m_ref) % p == 0

    ref = pari([-3 * a * b, -a * b * (a + b)]).ellinit()
    actual = pari([3 * a * b * x * y, a * b * (A - B)]).ellinit()
    assert ref[12] == pari(-27 * a * b) / 4
    assert ref.ellglobalred()[0] == 2 * 27 * (a * b)**2 == 1848150
    for curve, pole in [(ref, m_ref), (actual, m)]:
        assert curve[12].valuation(2) == -pole and curve.ellap(2) == 1
        for ell, conductor, kodaira in [(2, 1, pole + 4), (3, 3, 2), (a, 2, 2), (b, 2, 2)]:
            local = curve.elllocalred(ell)
            assert (local[0], local[1]) == (conductor, kodaira)
    assert ref.elllocalred(w)[0] == 0
    assert actual.elllocalred(w)[0] == 1 and actual[12].valuation(w) == -2
    print(f"signs {sign_a:+},{sign_b:+}, v2(W)={z_depth}, determinant=1, "
          f"N_S=1848150, v17(W)=1, p-adic power unit: passed")


if __name__ == "__main__":
    for data in [(1, 1, 1), (2, -1, 1), (1, 1, -1)]:
        replay(*data)
