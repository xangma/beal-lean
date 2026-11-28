# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the local squareclasses and determine the middle module from the actual Frey fibres above 19."""

from collections import defaultdict
from math import isqrt
import subprocess

from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_poly

from verify_cover19_reduction import check


def dyadic_squareclasses():
    # Pairs are coefficients of 1, phi, with phi^2=1+phi.
    def product(u, v):
        a, b = u
        c, d = v
        return (a * c + b * d) % 4, (a * d + b * c + b * d) % 4

    squares = {product((a, b), (a, b)) for a in range(4) for b in range(4) if a % 2 or b % 2}
    units = [(-1, 0), (0, 1), (2, 0), (3, 0), (-1, 2), (5, 2), (7, -2)]
    allowed = set()
    for mask in range(128):
        if mask & 4:  # Odd valuation at 2.
            continue
        u = (1, 0)
        for i, value in enumerate(units):
            if mask >> i & 1:
                u = product(u, value)
        if u in squares:
            allowed.add(mask)
    span = {0}
    for generator in (9, 19, 97, 34):
        span |= {x ^ generator for x in span}
    check(allowed == span and len(span) == 16, "Dyadically unramified squareclasses")


# A fixed generator of F_(19^3) lets the group test recover each exceptional parameter.
FREY_TRACES = r"""
traces(n) = {
  my(m=if(n==3,Mod(1,19)*(u^3+u^2+17*u+18),ffinit(19,n,'u)),q=19^n);
  my(z=ffgen(m,'z), g=if(n==3,3*z^2+11*z+18,ffprimroot(z)), t=1+0*z, seen=vector(q-1));
  my(e,orbit,pol);
  if(fforder(g)!=q-1,error("Wrong multiplicative generator"));
  for(i=1,q-2,t*=g; if(seen[i+1],next); e=i; orbit=0;
    while(!seen[e+1],seen[e+1]=1; e=(19*e)%(q-1); orbit++);
    if(n==3 && orbit==1,next);
    pol=hyperellcharpoly(5*x^6-12*x^5+10*t*x^3+t^2);
    print(n," ",i," ",orbit," ",-polcoef(pol,3)," ",polcoef(pol,2)-2*q));
  for(i=0,1,pol=hyperellcharpoly(if(i==0,1-12*x^5,5*x^6+10*x^3+1)*(1+0*z));
    print(n," ",-1-i," 1 ",-polcoef(pol,3)," ",polcoef(pol,2)-2*q));
}
iferr(for(n=1,3,traces(n)),e,print(e);quit(1))
"""


def marked_lines(m, trace, q):
    if q % m != 1:
        check(q % m == m - 1 and pow(q, 15, 31) == 1, "Swapped branch eigenlines")
        return 0
    roots = [v for v in range(1, 31) if (v * v - trace * v + q) % 31 == 0]
    check(bool(roots), "Frobenius commutes with split inertia")
    ratio = roots[0] * pow(roots[-1], -1, 31)
    return 2 + (30 // m if pow(ratio, m, 31) == 1 else 0)


def line_counts():
    records = subprocess.run(
        ["gp", "-fq"], input=FREY_TRACES, check=True, text=True, capture_output=True
    ).stdout.splitlines()
    totals = {n: 4 for n in (1, 2, 3)}  # The two cusps of each cover over t=1.
    ordinary = defaultdict(int)
    marked = []
    exceptional = []
    for row in records:
        n, index, size, s, h = map(int, row.split())
        q = 19**n
        b = isqrt((s * s - 4 * h) // 5)
        check(s * s - 4 * h == 5 * b * b and (s - b) % 2 == 0, "Trace in the real multiplication field")
        if index < 0:
            marked.append((n, index))
        else:
            ordinary[n] += size
        for root in (397, 564):
            check(root * root % 961 == 5, "Lift of the coefficient embedding")
            trace = (s + b * root) * pow(2, -1, 961) % 961
            if index < 0:
                totals[n] += marked_lines(5 if index == -1 else 3, trace, q)
                continue
            disc = (trace * trace - 4 * q) % 961
            leg = pow(disc, 15, 31)
            if leg == 1:
                count = 2
            elif leg == 30:
                count = 0
            elif b == 0 and s * s == 16 * q:
                count = 32  # Scalar already in characteristic zero, by semisimplicity.
            else:
                count = 1
                if disc == 0:
                    check(n == 3 and size == 3, "Possible scalar fibre")
                    exceptional.append((index, s, b, root))
            totals[n] += size * count
            if n == 1:
                # Distinct nonsplit eigenvalues have ratio of order dividing 32.
                # The cube of a nontrivial Jordan block still has a single line.
                cube = count
                if count == 2:
                    roots = [v for v in range(1, 31) if (v * v - trace * v + q) % 31 == 0]
                    if pow(roots[0], 3, 31) == pow(roots[1], 3, 31):
                        cube = 32
                totals[3] += cube
    check(
        ordinary == {1: 17, 2: 359, 3: 6840}
        and sorted(marked) == [(n, i) for n in (1, 2, 3) for i in (-2, -1)],
        "All parameters",
    )
    check(totals == {1: 44, 2: 776, 3: 13727} and len(exceptional) == 12, "Aggregate counts")
    certify_nonscalar(exceptional)
    return list(totals.values())


def certify_nonscalar(fibres):
    # A common extension contains the repeated eigenvalues' torsion in the scalar
    # case and a Weierstrass point for each odd-degree model.
    base = fmpz_mod_poly_ctx(19)
    u = base.gen()
    modulus = u**90 + u**12 + 4
    check(modulus.is_irreducible(), "Extension field")
    field = fq_default_ctx(modulus=modulus, var="e", fq_type="FQ_NMOD")
    ring = fq_default_poly_ctx(field)
    x = ring.gen()
    one, zero = ring.one(), ring.zero()
    z = min((a for a, _ in (x**3 + x**2 + 17 * x + 18).roots()), key=lambda a: tuple(map(int, a.to_list())))
    generator = 3 * z**2 + 11 * z + 18
    q = 19**3

    def quotient(dividend, divisor):
        result, remainder = divmod(dividend, divisor)
        check(not remainder, "Exact division in Cantor addition")
        return result

    def add(left, right):
        u1, v1 = left
        u2, v2 = right
        if u1 == one or u2 == one:
            return right if u1 == one else left
        divisor, a, b = u1.xgcd(u2)
        if divisor == one:
            u = u1 * u2
            v = (v1 + u1 * (a * (v2 - v1) % u2)) % u
        else:
            d, c, e = divisor.xgcd(v1 + v2)
            u = quotient(u1 * u2, d * d)
            if u == one:
                return one, zero
            numerator = c * (a * u1 * v2 + b * u2 * v1) + e * (v1 * v2 + f)
            v = quotient(numerator, d) % u
        while u.degree() > 2:
            u = quotient(f - v * v, u).monic()
            v = (-v) % u
        return u, v

    def multiply(n, point):
        result = (one, zero)
        for bit in bin(n)[2:]:
            result = add(result, result)
            if bit == "1":
                result = add(result, point)
        return result

    for index, s, b, root in fibres:
        t = generator**index
        sextic = 5 * x**6 - 12 * x**5 + 10 * t * x**3 + t * t
        xi = min((a for a, _ in sextic.roots()), key=lambda a: tuple(map(int, a.to_list())))
        shifted = sextic(x + xi)
        g = ring([shifted[6 - i] for i in range(7)])
        lead = g[5]
        f = ring([g[i] * lead ** (4 - i) for i in range(6)])
        check(f.degree() == 5 and f.is_monic() and f.gcd(f.derivative()) == one, "Smooth odd-degree model")

        # Compute q^30+1-(alpha^30+beta^30) in Z[phi].
        a0 = (s - b) // 2
        old, trace = (2, 0), (a0, b)
        for _ in range(2, 31):
            u, v = trace
            old, trace = trace, (a0 * u + b * v - q * old[0], b * u + (a0 + b) * v - q * old[1])
        c, d = q**30 + 1 - trace[0], -trace[1]
        prime_free = c * c + c * d - d * d
        exponent = 0
        while prime_free % 31 == 0:
            prime_free //= 31
            exponent += 1
        precision = 31 ** (exponent + 1)
        for j in range(2, exponent + 1):
            root = next(r for r in range(root, 31 ** (j + 1), 31**j) if (r * r - 5) % 31 ** (j + 1) == 0)
        value = (c + d * (1 + root) * pow(2, -1, precision)) % precision
        check(value != 0, "Precision of the component order")
        primary = 0
        while value % 31 == 0:
            primary += 1
            value //= 31
        check(2 <= primary <= exponent, "Order of the repeated-eigenvalue component")
        other = (s - b * root) * pow(2, -1, precision) % 31**exponent

        def divisor(a, y):
            if a == xi:
                return one, zero
            inv = 1 / (a - xi)
            return x - lead * inv, ring([lead**2 * y * inv**3])

        def negative(pt):
            return pt[0], -pt[1]

        for i in range(1, 19):
            a = field.gen() + i
            rhs = sextic(a)
            if not rhs.is_square():
                continue
            y = rhs.sqrt()
            point = divisor(a, y)
            if exponent > primary:
                # Apply the characteristic polynomial of the other coefficient
                # factor to Frobenius. Each class is based at the Weierstrass point xi.
                def conjugate(j):
                    return add(
                        divisor(a.frobenius(j), y.frobenius(j)),
                        negative(divisor(xi.frobenius(j), field.zero())),
                    )

                point = add(add(conjugate(6), negative(multiply(other, conjugate(3)))), multiply(q, point))
            witness = multiply(prime_free * 31 ** (primary - 1), point)
            if witness[0] != one:
                check(multiply(31, witness) == (one, zero), "Nonzero point of order 31")
                break
        else:
            raise ArithmeticError(f"No witness for fibre {index}")


def middle_action(counts):
    # Each Frobenius over the two places above 19 has polynomial (X+1)^2 f f*.
    traces = [0] + [2 * (19**n + 1) - c for n, c in enumerate(counts, 1)]
    coeffs = [1]
    for n in range(1, 4):
        numerator = -sum(coeffs[n - i] * traces[i] for i in range(1, n + 1))
        check(numerator % n == 0, "Newton coefficient")
        coeffs.append(numerator // n)
    check(coeffs == [1, 4, 34, 117], "Frobenius coefficient prefix")
    x = nmod_poly([0, 1], 2)
    candidates = []
    for mask in range(33, 64, 2):
        f = nmod_poly([(mask >> i) & 1 for i in range(6)], 2)
        dims = {0}
        for fac, e in f.factor()[1]:
            for _ in range(e):
                dims |= {d + fac.degree() for d in dims}
        candidates.append(((x + 1) ** 2 * f * f.reverse(), dims))
    pairs = 0
    for first, dims in candidates:
        for second, others in candidates:
            product = first * second
            if all(int(product[24 - i]) == c % 2 for i, c in enumerate(coeffs)):
                pairs += 1
                check(dims & others == {0, 5}, "No common proper invariant dimension")
    check(pairs == 24, "All compatible pairs of Frobenius polynomials")


if __name__ == "__main__":
    dyadic_squareclasses()
    counts = line_counts()
    middle_action(counts)
    print(f"Scalar Selmer squareclasses: 16. Aggregate Frey line counts at 19: {counts}.")
    print("The five-dimensional middle module has no invariant subspace of dimension 1, 2, 3 or 4.")
