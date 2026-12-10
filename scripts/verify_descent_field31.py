# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Prove the degree-31 field polynomial by an integral resultant bound and its torsion fibre."""

import argparse
import json
import lzma
import subprocess
from pathlib import Path

from flint import fmpz, fmpz_poly, fmpz_mod_poly_ctx, nmod_poly

from recover_cover19 import recover
from verify_cover19 import primitive_norm
from verify_cover19_reduction import check
from verify_pole_chart31 import HERE, pole_chart
DATA = HERE.parent / "data"

PRIME = 19
ROOTS = ((9, 8), (9, 11), (10, 8), (10, 11))


def times(v, w):
    """Multiplication in the integral basis of the order Z[sqrt(5),sqrt(-31)]."""
    a, b, c, d = v
    e, f, g, h = w
    return (
        a * e + 5 * b * f - 31 * (c * g + 5 * d * h),
        a * f + b * e - 31 * (c * h + d * g),
        a * g + 5 * b * h + c * e + 5 * d * f,
        a * h + b * g + c * f + d * e,
    )


def reciprocal(v):
    a, b, c, d = v
    numerator = times(times((a, -b, c, -d), (a, b, -c, -d)), (a, -b, -c, d))
    norm, *rest = times(v, numerator)
    check(norm and not any(rest), "Nonzero norm in the biquadratic field")
    return numerator, norm


def arch_bound(v):
    return sum(a * abs(b) for a, b in zip((1, 3, 6, 14), v, strict=True))


def integral_polynomials(field, groups):
    """Put each interpolated value over the same denominator D P'(z)."""
    leading, tail = field
    check(len(tail) == 31, "Degree of the proposed field")
    polynomial = [leading, *tail][::-1]
    forms, denominators = [], []
    for den, coefficients in groups:
        check(len(coefficients) == 31, "Interpolation degree")
        inverse, norm = reciprocal(den)
        scale = times(inverse, leading)
        rows = [times(scale, row) for row in coefficients[::-1]]
        content = abs(norm)
        for row in rows:
            for entry in row:
                content = content.gcd(entry)
        if norm < 0:
            content = -content
        forms.append([[v // content for v in row] for row in rows])
        denominators.append(norm // content)
    common = fmpz(1)
    for d in denominators:
        common = common.lcm(d)
    integral = [
        [[v * (common // d) for v in row] for row in form]
        for form, d in zip(forms, denominators, strict=True)
    ]
    return polynomial, common, integral


def integral_tables(tables):
    common = fmpz(1)
    for matrix in tables:
        for row in matrix:
            for _, _, den in row:
                common = common.lcm(den)
    integral = [
        [[((common // d) * a, (common // d) * b) for a, b, d in row] for row in matrix]
        for matrix in tables
    ]
    bound = max(abs(a) + 3 * abs(b) for m in integral for row in m for a, b in row)
    return integral, common, bound


def lift_root(root, square, precision):
    r, n = fmpz(root), 1
    while n < precision:
        n = min(2 * n, precision)
        modulus = fmpz(PRIME) ** n
        r = (r - (r * r - square) * pow(2 * r, -1, modulus)) % modulus
    return r


def residue_coefficients(group):
    """Specialize an integral fraction at (19, sqrt(5)-9, sqrt(-31)-8)."""
    den, coefficients = group
    precision = 1
    while True:
        m = fmpz(PRIME) ** precision
        w, d = lift_root(9, 5, precision), lift_root(8, -31, precision)

        def evaluate(v):
            return (v[0] + w * v[1] + d * (v[2] + w * v[3])) % m

        value = evaluate(den)
        if value:
            divisor = value.gcd(m)
            unit = pow(int(value // divisor) % PRIME, -1, PRIME)
            nums = list(map(evaluate, coefficients))
            check(all(v % divisor == 0 for v in nums), "Integral residue coefficients")
            return [int(v // divisor * unit % PRIME) for v in nums]
        precision *= 2


def check_fibre(field, groups, modulus, seed):
    f = nmod_poly(modulus, PRIME)
    c, d = [[nmod_poly(row, PRIME) for row in point] for point in seed]
    z = c[5] + d[5]
    polynomial = nmod_poly([*residue_coefficients(field)[::-1], 1], PRIME)
    check(
        polynomial.factor()[1] == [(polynomial, 1)]
        and not polynomial.compose_mod(z, f),
        "Irreducible field polynomial at the specified prime",
    )
    check(c[5] != d[5], "Distinct lifts over this prime")
    expected = [a + b for a, b in zip(c[:5], d[:5], strict=True)]
    expected += [(c[i] * d[5] + d[i] * c[5]) % f for i in range(5)] + [c[5] * d[5] % f]
    derivative = polynomial.derivative().compose_mod(z, f)
    for group, value in zip(groups[:11], expected, strict=True):
        form = nmod_poly(residue_coefficients(group)[::-1], PRIME)
        check(
            form.compose_mod(z, f) == derivative * value % f,
            "Torsion pair specialization",
        )


def resultant_bound(p, common, forms, table_bound, signed_den, signed_bound):
    # All norms bound the sum of absolute coefficients at every complex embedding.
    B = common * sum(i * arch_bound(row) for i, row in enumerate(p))
    sizes = [sum(map(arch_bound, form)) for form in forms]
    w = sizes[10]
    S = 6 * sum(sizes[:5]) + 3 * B
    U = 6 * sum(sizes[5:10]) + 2 * w + B
    G = 25 * (sum(sizes[11:]) + B)
    H = (
        49
        * table_bound
        * (
            signed_den * (B + 4 * w) * G**2
            + 7 * signed_bound * (B * S * U + B * U**2 + w * S**2)
        )
    )
    return sum(map(arch_bound, p)) ** 3 * H


def check_identity(p, common, forms, tables, signed, signed_den, precision, roots):
    modulus = fmpz(PRIME) ** precision
    w, d = lift_root(roots[0], 5, precision), lift_root(roots[1], -31, precision)
    ring = fmpz_mod_poly_ctx(modulus)

    def specialize(v):
        value = v[0] + w * v[1]
        if len(v) == 4:
            value += d * (v[2] + w * v[3])
        return value % modulus

    def poly(v):
        return ring(list(map(specialize, v)))

    P = poly(p)
    check(int(P.leading_coefficient()) % PRIME, "Unit leading coefficient")
    monic = P.monic()

    def product(a, b):
        return a.mul_mod(b, monic)

    z = ring.gen()
    B = P.derivative() * common
    forms = list(map(poly, forms))
    wprod = forms[10]
    zB = product(z, B)
    delta = product(z, zB) - 4 * wprod
    zero = ring.zero()
    for j in range(6):
        tab = [
            [[specialize(v) for v in row] for row in m]
            for m in tables[7 * j : 7 * j + 7]
        ]
        mat_t = [[specialize(v) for v in row] for row in signed[j]]
        S = [forms[0] + j * forms[1], *forms[2:5], zB, 2 * B, zero]
        U = [forms[5] + j * forms[6], *forms[7:10], 2 * wprod, zB, zero]
        G = [zero for _ in range(7)]
        for value, order in zip([*forms[11:], B], [0, *range(7, 19)], strict=True):
            rem = order % 7
            G[rem] += value * j ** (order // 7 - (rem != 0))

        def fibre_product(a, b):
            result = [zero for _ in range(7)]
            for i in range(7):
                for k in range(i, 7):
                    term = product(a[i], b[k])
                    if k != i:
                        term = 2 * term if a is b else term + product(a[k], b[i])
                    if term:
                        for h in range(7):
                            if tab[i][h][k]:
                                result[h] += term * tab[i][h][k]
            return result

        gg, su = fibre_product(G, G), fibre_product(S, U)
        uu, ss = fibre_product(U, U), fibre_product(S, S)
        rhs = [
            product(zB, a) - product(B, b) - product(wprod, c)
            for a, b, c in zip(su, uu, ss, strict=True)
        ]
        for i, row in enumerate(mat_t):
            target = sum((q * e for q, e in zip(rhs, row, strict=True) if e), zero)
            check(
                signed_den * product(delta, gg[i]) == target,
                "Integral translation identity",
            )


def absolute_polynomial(field):
    leading, tail = field
    coefficients = [leading, *tail][::-1]
    a, b, c, d = (fmpz_poly([v[i] for v in coefficients]) for i in range(4))
    # Take the two quadratic norms before removing the integer content.
    u = a * a + 5 * b * b + 31 * (c * c + 5 * d * d)
    v = 2 * (a * b + 31 * c * d)
    absolute = u * u - 5 * v * v
    return absolute // absolute.content()


def check_boundary_prime(field, product):
    def reduce(v):
        return int((v[0] + 10 * v[1] + 8 * (v[2] + 10 * v[3])) % 19)

    leading, tail = field
    p = nmod_poly(list(map(reduce, [leading, *tail][::-1])), 19)
    den, coefficients = product
    a = nmod_poly(list(map(reduce, coefficients[::-1])), 19) * reduce(leading)
    b = reduce(den) * int(p.derivative()(10)) % 19
    check(p(10) == 0 and b != 0 and int(a(10)) == 10 * b % 19, "Boundary at z=w=10")
    delta = (10**2 - 4 * 10) % 19
    check(delta == 3 and pow(delta, 9, 19) == 18, "Nontrivial boundary character")


def verify_orders(cert):
    """Check the minimal equation of w and the common index of the two binary orders."""
    leading, tail = cert["polynomial"]
    p = [leading, *tail][::-1]
    den, numerators = cert["product"]
    a = [times(leading, row) for row in numerators[::-1]]
    b = [[j * t for t in times(den, row)] for j, row in enumerate(p) if j]
    lead_w, tail_w = cert["product_polynomial"]
    q = [lead_w, *tail_w][::-1]
    check(len(p) == len(q) == 32 and len(a) == len(b) == 31, "Substitution degrees")

    def size(form):
        return sum(map(arch_bound, form))

    bound = size(p) ** 30 * size(q) * max(size(a), size(b)) ** 31
    precision = bound.bit_length() // 4 + 1
    modulus = fmpz(PRIME) ** precision
    check(modulus > bound, "Homogeneous resultant bound")
    ring = fmpz_mod_poly_ctx(modulus)
    for root5, root31 in ROOTS:
        s, d = lift_root(root5, 5, precision), lift_root(root31, -31, precision)

        def evaluate(v):
            return (v[0] + s * v[1] + d * (v[2] + s * v[3])) % modulus

        P = ring(list(map(evaluate, p))).monic()
        A, B = (ring(list(map(evaluate, form))) % P for form in (a, b))

        def mul(u, v):
            return u.mul_mod(v, P)

        aa, bb = mul(A, A), mul(B, B)
        monomials = [mul(bb, B), mul(A, bb), mul(aa, B), mul(aa, A)]
        coeff = list(map(evaluate, q))
        blocks = [
            sum(
                (u * v for u, v in zip(monomials, coeff[i : i + 4], strict=True)),
                ring.zero(),
            )
            for i in range(0, 32, 4)
        ]
        apow, bpow = mul(aa, aa), mul(bb, bb)
        while len(blocks) > 1:
            blocks = [
                mul(blocks[j], bpow) + mul(blocks[j + 1], apow)
                for j in range(0, len(blocks), 2)
            ]
            if len(blocks) > 1:
                apow, bpow = mul(apow, apow), mul(bpow, bpow)
        check(not blocks[0], "Product-coordinate equation")

    f, g = map(absolute_polynomial, [cert["polynomial"], cert["product_polynomial"]])
    factors = nmod_poly([int(v % 59) for v in g], 59).factor()[1]
    check(
        g.degree() == 124 and [(h.degree(), e) for h, e in factors] == [(31, 1)] * 4,
        "Four distinct irreducible conjugate factors at 59",
    )
    field_disc = 2**112 * 3**32 * 5**62 * 31**102
    indices = []
    for form in (f, g):
        disc = form.resultant(form.derivative()) // form.leading_coefficient()
        square, remainder = divmod(disc, field_disc)
        check(remainder == 0 and square.is_square(), "Integral binary-order index")
        indices.append(square.isqrt())
    check(
        indices[0].gcd(indices[1]) == 2**6600 * 3**22656 * 5**19038 * 31**91,
        "Common index of the two orders",
    )
    print("The two binary orders span the full ring of integers away from 2, 3, 5, 31.")


def local_fields(field, groups, fibre_matrices, gp):
    absolute = absolute_polynomial(field)
    source = (HERE / "descent_field_local31.gp").read_text()
    literal = ",".join(map(str, absolute))
    arguments = ",".join(
        json.dumps(v, default=int, separators=(",", ":"))
        for v in (field, groups[:11], fibre_matrices)
    )
    source += f"\nA=[{arguments}];\n"
    source += (
        f"iferr(print(verifylocalfield(Polrev([{literal}],x))"
        " && verifymarked(A[1],A[2],A[3]) && verifyoddboundary(A[1],A[2][11])"
        " && verifyboundaryconductor(A[1],A[2][11])),err,print(err);quit(1));\n"
    )
    result = subprocess.run(
        [gp, "-fq", "-s", "1600000000"], input=source, text=True, capture_output=True
    )
    check(
        result.returncode == 0 and result.stdout.strip() == "1" and not result.stderr,
        f"Local field checks failed. {result.stdout[:500]} {result.stderr[:1000]}",
    )
    print("Degree 124 over Q, with absolute discriminant 2^112 * 3^32 * 5^62 * 31^102.")
    print("At sqrt(-31) = 1 mod 16 the unique marked prime has z = 4 phi mod 8.")
    print("The known quadratic character splits at all 50 primes of E above 3, 5, 31.")
    print(
        "Its conductor is the square of the product of the six ramified dyadic primes."
    )


def verify(data, gp, *, check_local=False, check_orders=False):
    with lzma.open(DATA / "DescentField31.json.xz", "rt") as handle:
        cert = json.load(handle, parse_int=fmpz)
    check(
        cert["basis"] == ["1", "sqrt(5)", "sqrt(-31)", "sqrt(-155)"],
        "Coefficient order",
    )
    groups = [*cert["sums"], *cert["mixed"], cert["product"], *cert["square_root"]]
    check(
        list(map(len, (cert["sums"], cert["mixed"], cert["square_root"])))
        == [5, 5, 12],
        "Coordinate dimensions",
    )
    tables, signed, modulus, seed = pole_chart(data, gp, export_tables=True)
    fibre_matrices = [block[1] for block in tables[:4]]
    check_fibre(cert["polynomial"], groups, modulus, seed)
    check_boundary_prime(cert["polynomial"], cert["product"])
    p, common, forms = integral_polynomials(cert["polynomial"], groups)
    tables, _, table_bound = integral_tables([t for block in tables for t in block])
    signed, signed_den, signed_bound = integral_tables(signed)
    bound = resultant_bound(p, common, forms, table_bound, signed_den, signed_bound)
    precision = bound.bit_length() // 4 + 1
    check(fmpz(PRIME) ** precision > bound, "Deterministic resultant bound")
    for roots in ROOTS:
        check_identity(p, common, forms, tables, signed, signed_den, precision, roots)
    print(
        f"Certified the degree-31 field over L. All four embeddings passed modulo 19^{precision} "
        f"against a {bound.bit_length()}-bit bound."
    )

    if check_local:
        local_fields(cert["polynomial"], groups, fibre_matrices, gp)
    if check_orders:
        verify_orders(cert)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--gp", default="gp")
    parser.add_argument(
        "--orders", action="store_true", help="Certify both integral orders"
    )
    parser.add_argument(
        "--local-fields",
        action="store_true",
        help="Also certify the four local decompositions",
    )
    args = parser.parse_args()
    verify(
        recover(primitive_norm(args.archive, level=31)),
        args.gp,
        check_local=args.local_fields,
        check_orders=args.orders,
    )
