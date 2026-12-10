"""Recompute the trace tables in Signature3511.lean with integer arithmetic.

Uses the genus-two curve (32) and the Jacobi sums (38) and (39) of
Pacetti–Villagra Torcomian. Run with Python 3 and no additional packages.
Pass --lmfdb to also check every Hecke input against the public SQL mirror
using psql. The default point-count and Jacobi-sum checks run offline.
"""

import argparse
import json
import re
import subprocess
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path


class FiniteField:
    """Polynomial-basis elements encoded by their little-endian base-p digits."""

    def __init__(self, p, modulus):
        self.p = p
        self.size = p ** len(modulus)
        self.places = [p**j for j in range(len(modulus))]
        self.digits = [tuple(n // place % p for place in self.places) for n in range(self.size)]
        self.powers = []
        self.log = [-1] * self.size
        value = 1
        while self.log[value] == -1 and value != 0:
            self.log[value] = len(self.powers)
            self.powers.append(value)
            digits = self.digits[value]
            shifted = (0,) + digits[:-1]
            value = self.encode(a - digits[-1] * b for a, b in zip(shifted, modulus))
        if value != 1 or len(self.powers) != self.size - 1:
            raise ValueError("X must generate every nonzero residue of the chosen modulus")

    def encode(self, digits):
        return sum(place * (a % self.p) for place, a in zip(self.places, digits))

    def add(self, a, b):
        return self.encode(x + y for x, y in zip(self.digits[a], self.digits[b]))

    def scale(self, k, a):
        return self.encode(k * x for x in self.digits[a])

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.powers[(self.log[a] + self.log[b]) % (self.size - 1)]


def curve_counts(field, elements):
    """#C_t for t=2,...,p-1, including the points above infinity."""
    squares = Counter(field.mul(y, y) for y in elements)
    counts = [squares[5]] * (field.p - 2)
    for x in elements:
        x2 = field.mul(x, x)
        x3 = field.mul(x2, x)
        x5 = field.mul(x3, x2)
        x6 = field.mul(x3, x3)
        constant = field.add(field.scale(5, x6), field.scale(-12, x5))
        for t in range(2, field.p):
            rhs = field.add(field.add(constant, field.scale(10 * t, x3)), t*t % field.p)
            counts[t - 2] += squares[rhs]
    return counts


def companion_curve_counts(field, elements):
    """Counts on Z²=t(5+2w)+(t²/27)(w²−5)³ for all ordinary t."""
    q = field.p
    inverse27 = pow(27, -1, q)
    squares = Counter(field.mul(y, y) for y in elements)
    terms = []
    for w in elements:
        quadratic = field.add(field.mul(w, w), q-5)
        cube = field.mul(field.mul(quadratic, quadratic), quadratic)
        terms.append((field.scale(inverse27, cube), field.add(5, field.scale(2, w))))
    return [
        squares[t*t*inverse27 % q] + sum(
            squares[field.add(field.scale(t*t, a), field.scale(t, b))] for a, b in terms
        )
        for t in range(2, q)
    ]


def parity_points_at_two(field, *, even_b):
    """Count the smooth characteristic-two fibre, including infinity."""
    points = 2  # w² + w = 0 on the reciprocal chart at infinity.
    for x in range(field.size):
        cube = field.mul(x, field.mul(x, x))
        h, rhs = (cube, x) if even_b else (field.add(cube, 1), 1)
        points += sum(field.add(field.mul(y, y), field.mul(h, y)) == rhs
                      for y in range(field.size))
    return points


def verify_local_sextics():
    """Count smooth fibres at 3 and 5 over both residue-field degrees."""
    for p, expected in [(3, (4, 10)), (5, (6, 46))]:
        field = FiniteField(p, (2, 1))  # X² + X + 2 is primitive at both primes.
        for unit in range(1, p):
            counts = []
            for order in [p, p*p]:
                squares = Counter(field.mul(y, y) for y in range(order))
                total = 2  # The two points at infinity on the monic sextic.
                for x in range(order):
                    x3 = field.mul(x, field.mul(x, x))
                    low = field.scale(unit, x) if p == 3 else unit*unit % p
                    total += squares[field.add(field.mul(x3, x3), low)]
                counts.append(total)
            if tuple(counts) != expected:
                raise ArithmeticError(f"Unexpected point counts at {p} for unit {unit}: {counts}")
        print(f"{p}: all unit residues give {expected[0]} points over F{p} "
              f"and {expected[1]} over F{p*p}")


def monic_sextic_points(field, a, b, order, square_counts, cubes, sixths):
    count = 2  # Both points at infinity on the monic sextic.
    for x in range(order):
        rhs = field.add(sixths[x], field.scale(10*b, cubes[x]))
        rhs = field.add(rhs, field.add(field.scale(12*a, x), 5*b*b % field.p))
        count += square_counts[rhs]
    return count


def verify_uniform_eleven():
    """Exact trace/norm obstructions for the two rational candidate traces."""
    field = FiniteField(11, (2, 4))
    orders = (11, 121)
    squares = {q: Counter(field.mul(y, y) for y in range(q)) for q in orders}
    cubes = [field.mul(x, field.mul(x, x)) for x in range(121)]
    sixths = [field.mul(c, c) for c in cubes]
    expected = {-2: {1: 48, 3: 20, 4: 12, 5: 20, 8: 10},
                -12: {1: 58, 4: 2, 5: 20, 7: 10, 24: 10, 28: 10}}
    counts = {r: Counter() for r in expected}
    for a in range(11):
        for b in range(11):
            if (a**3 + b**5) % 11 == 0:
                continue
            n1, n2 = (monic_sextic_points(field, a, b, q, squares[q], cubes, sixths)
                      for q in orders)
            trace = 12 - n1
            twice_middle = trace**2 - (122 - n2)
            if twice_middle % 2:
                raise ArithmeticError(f"Nonintegral Frobenius coefficient at {(a, b)}")
            product = twice_middle // 2 - 22
            for r in counts:
                counts[r][gcd(trace - 2*r, product - r*r)] += 1
    if counts != expected:
        raise ArithmeticError(f"Unexpected exact gcds at 11: {counts}")
    print("11: all 110 good pairs exclude repeated traces -2 and -12 for primes >= 13")


def verify_split_prime(field, signs):
    """Enumerate all good orbits and check any supplied exponent-eleven traces."""
    p = field.p
    admissible = {(a, b) for a in range(p) for b in range(p) if (a**3 + b**5) % p}
    traces = [sign*(p+1) % 11 for sign in signs]
    allowed = {((r+s) % 11, r*s % 11)
               for r in traces for s in traces}
    squares = {q: Counter(field.mul(y, y) for y in range(q)) for q in [p, p*p]}
    cubes = [field.mul(x, field.mul(x, x)) for x in range(p*p)]
    sixths = [field.mul(cube, cube) for cube in cubes]
    covered = set()
    common_line_rows = []
    orbits = 0
    for a, b in sorted(admissible):
        if (a, b) in covered:
            continue
        # Scaling u by h and v by h³ multiplies A by h⁵ and B by h³.
        covered.update((a*h**5 % p, b*h**3 % p) for h in range(1, p))
        orbits += 1
        counts = [monic_sextic_points(field, a, b, order, squares[order], cubes, sixths)
                  for order in (p, p*p)]
        total = p+1-counts[0]
        twice_middle = total**2 - (p*p+1-counts[1])
        if twice_middle % 2 or (total % 11, (twice_middle//2 - 2*p) % 11) in allowed:
            raise ArithmeticError(f"Unexpected Frobenius polynomial at {p} for {(a, b)}")
        if p != 11:
            common_line_rows.append((a, b, *counts))
    if covered != admissible:
        raise ArithmeticError(f"Incomplete parameter coverage at {p}")
    detail = f" exclude the proposed traces {sorted(traces)} modulo 11" if traces else ""
    print(f"{p}: all {len(covered)} good residue pairs in {orbits} scaling orbits{detail}")
    if p in (31, 61):
        verify_common_lines(field, common_line_rows)
    elif common_line_rows:
        verify_additional_common_lines(field, common_line_rows)


def verify_inert_prime(field):
    """Test all good pairs directly over the single residue field of Q(√5)."""
    p, q = field.p, field.size
    if q != p*p or q % 3 != 1 or q % 5 != 4:
        raise ValueError("Expected norm p² and quadratic character −1")
    squares = Counter(field.mul(y, y) for y in range(q))
    cubes = [field.mul(field.mul(x, x), x) for x in range(q)]
    sixths = [field.mul(cube, cube) for cube in cubes]
    required = -2*(1+q) % 11
    pairs = 0
    for a in range(p):
        for b in range(p):
            if (a**3 + b**5) % p == 0:
                continue
            points = monic_sextic_points(field, a, b, q, squares, cubes, sixths)
            if (q+1-points) % 11 == required:
                raise ArithmeticError(f"Matching inert-prime trace at {p} for {(a,b)}")
            pairs += 1
    print(f"{p}: all {pairs} good residue pairs exclude trace {required} modulo 11 over F{q}")


def generic_polynomials(field, count_points=curve_counts):
    """X²−(r+s)X+rs for the two real-multiplication traces."""
    p = field.p
    counts1 = count_points(field, range(p))
    counts2 = count_points(field, range(field.size))
    result = []
    for n1, n2 in zip(counts1, counts2):
        trace = p + 1 - n1
        twice_middle = trace**2 - (p**2 + 1 - n2)
        if twice_middle % 2:
            raise ArithmeticError("Nonintegral Euler factor")
        product = twice_middle // 2 - 2*p
        if p == 17:  # Inert in K, so Frobenius is squared.
            trace, product = (trace**2 - 2*product - 4*p,
                              product**2 - 2*p*(trace**2 - 2*product) + 4*p**2)
        result.append((-trace, product))
    return result


def cyclotomic_reduce(coeffs):
    """Canonical coordinates in Z[zeta_15], reduced by Phi_15."""
    coeffs = list(coeffs)
    phi = [1, -1, 0, 1, -1, 1, 0, -1, 1]
    for k in reversed(range(8, len(coeffs))):
        leading = coeffs[k]
        for j, a in enumerate(phi):
            coeffs[k - 8 + j] -= leading * a
    return coeffs[:8]


def minus_euler_traces(field, t):
    """Field traces of the signed Euler sum τ and of τ times its conjugate."""
    q = field.p
    generator = field.powers[q + 1]  # Norm of the generator of F_(q²)^×.
    logs = {pow(generator, i, q): i for i in range(q - 1)}
    if len(logs) != q - 1 or (q - 1) % 30:
        raise ValueError("Expected a prime field containing the thirtieth roots of unity")
    u = pow(t, -1, q)
    exponents = Counter((5*logs[t] - logs[x] + 11*(logs[(x-u) % q] - logs[x-1])) % 30
                        for x in range(2, q) if x != u)
    signed_trace = -sum(n * prod(d*(e % d == 0)-1 for d in (2, 3, 5))
                        for e, n in exponents.items())
    # ζ_30 = -ζ_15^8. Multiply the sum by its complex conjugate.
    square = [0] * 15
    for i, a in exponents.items():
        for j, b in exponents.items():
            e = (i - j) % 30
            square[8*e % 15] += (-1 if e % 2 else 1) * a*b
    trace = [0] * 15
    for k in range(1, 15):
        if gcd(k, 15) == 1:
            for i, value in enumerate(square):
                trace[k*i % 15] += value
    constant, *other = cyclotomic_reduce(trace)
    if any(other):
        raise ArithmeticError("The cyclotomic field trace must be rational")
    return signed_trace, constant


def minus_absolute_square_trace(field, t):
    return minus_euler_traces(field, t)[1]


def verify_companion_model(field):
    q = field.p
    first = companion_curve_counts(field, range(q))
    second = companion_curve_counts(field, range(field.size))
    for t, (n1, n2) in enumerate(zip(first, second), 2):
        if minus_euler_traces(field, t) != (4*(q+1-n1), 4*(q*q+1-n2+4*q)):
            raise ArithmeticError(f"Companion and Euler traces differ at {(q, t)}")
    print(f"{q}: both companion traces agree at all {q-2} smooth parameters")


def verify_common_lines(field, rows):
    """Eliminate every prime-square divisor ≥13² allowed by the plus surface."""
    q = field.p
    expected = {31: {(15, 41): (1681, 72)},
                61: {(27, 37): (5476, 128), (33, 17): (4624, 32), (28, 59): (3481, 168)}}
    actual = {}
    for a, b, n1, n2 in rows:
        twice_order = n1*n1 + n2 - 2*q
        if twice_order % 2:
            raise ArithmeticError(f"Nonintegral Jacobian order at {(q, a, b)}")
        order = twice_order // 2
        for p in range(13, isqrt(order) + 1):
            if gcd(p, 2*3*5*7*11) != 1 or order % (p*p):
                continue
            if not a*b:
                raise ArithmeticError(f"Unexpected surviving axis at {(q, a, b)}")
            t = -pow(b, 5, q) * pow(a, -3, q) % q
            trace = minus_absolute_square_trace(field, t)
            actual[t, p] = (order, trace)
            if p == q or (8*(q+1)**2 - trace) % p == 0:
                raise ArithmeticError(f"Common-line test left {(q, t, p)}")
    if actual != expected[q]:
        raise ArithmeticError(f"Unexpected plus survivors or minus traces at {q}: {actual}")
    print(f"{q}: the minus trace excludes every surviving pair ({len(actual)} checked)")
    verify_companion_model(field)


def verify_additional_common_lines(field, rows):
    """Test the two possible twists of the second Jacobian at each surviving parameter."""
    q = field.p
    expected = {19: {}, 41: {},
                29: {(19, 31): (961, 801, 981), (9, 31): (961, 821, 941)},
                59: {(19, 61): (3721, 3595, 3595), (17, 29): (3364, 3580, 3580),
                     (16, 17): (2601, 3131, 4091)},
                79: {(75, 23): (4761, 6039, 6679), (41, 17): (7225, 4895, 8095),
                     (34, 19): (5776, 4624, 8464), (32, 73): (5329, 4351, 8831),
                     (31, 17): (4624, 5696, 6976), (30, 71): (5041, 6079, 6719),
                     (26, 89): (7921, 5839, 6479)}}
    minus1 = companion_curve_counts(field, range(q))
    minus2 = companion_curve_counts(field, range(q*q))
    actual = {}
    for a, b, n1, n2 in rows:
        if q in (19, 41, 79):
            n1 = 2*(q+1)-n1
        order = (n1*n1+n2)//2-q
        for p in range(13, isqrt(order)+1):
            if gcd(p, 2310) != 1 or order % (p*p):
                continue
            if not a*b:
                raise ArithmeticError(f"Unexpected surviving axis at {(q, a, b, p)}")
            t = -b**5*pow(a, -3, q) % q
            n, n_squared = minus1[t-2], minus2[t-2]
            pair = sorted((m*m+n_squared)//2-q for m in (n, 2*(q+1)-n))
            if any(value % (p*p) == 0 for value in pair):
                raise ArithmeticError(f"Companion order permits the prime square at {(q, t, p)}")
            actual[t, p] = (order, *pair)
    if actual != expected[q]:
        raise ArithmeticError(f"Unexpected plus survivors or companion orders at {q}: {actual}")
    print(f"{q}: both lines force t=1 in the residue field ({len(actual)} plus candidates)")


def trace_polynomial(value):
    # zeta -> zeta² acts nontrivially on Q(sqrt(5)).
    image = [0] * 15
    for i, a in enumerate(value):
        image[2*i] = a
    conjugate = cyclotomic_reduce(image)
    trace = [a + b for a, b in zip(value, conjugate)]
    product = [0] * 15
    for i, a in enumerate(value):
        for j, b in enumerate(conjugate):
            product[i+j] += a*b
    norm = cyclotomic_reduce(product)
    if any(trace[1:]) or any(norm[1:]):
        raise ArithmeticError("The trace polynomial must be rational")
    return -trace[0], norm[0]


def boundary_polynomials(field):
    """Return the distinct trace polynomials at zero and infinity."""
    logs = [(field.log[x], field.log[field.add(1, field.scale(-1, x))])
            for x in range(2, field.size)]

    def jacobi(a, b):
        return Counter((a*i + b*j) % 15 for i, j in logs)

    results = []
    for left, right, k in [((2, -8), (-6, 8), 3), ((2, 8), (10, -8), 5)]:
        first, second = jacobi(*left), jacobi(*right)
        polys = set()
        for u in range(1, field.p):
            exponent = k * field.log[u]
            coeffs = [-first[(i + exponent) % 15] - second[(i - exponent) % 15]
                      for i in range(15)]
            polys.add(trace_polynomial(cyclotomic_reduce(coeffs)))
        results.append(polys)
    return results


def lean_table(source, name):
    # Expand each rational trace into its repeated-root polynomial.
    body = re.search(rf'private def {name} : List TracePoly :=\s*\[([^\]]*)\]', source)[1]
    result = []
    for item in body.split(','):
        tag, *coeffs = item.split()
        coeffs = [int(x.strip('()')) for x in coeffs]
        if tag == 'lin' and len(coeffs) == 1:
            b, = coeffs
            result.append((2*b, b*b))
        elif tag == 'quad' and len(coeffs) == 2:
            result.append(tuple(coeffs))
        else:
            raise ValueError(f"Unrecognized polynomial {item}")
    return result


def coefficients(expression, variable):
    """Read a polynomial of degree at most two in the LMFDB text format."""
    result = [Fraction(0) for _ in range(3)]
    for term in str(expression).replace(" ", "").replace("-", "+-").split("+"):
        if not term:
            continue
        factor, symbol, exponent = term.partition(variable)
        degree = {"": 1, "^2": 2}[exponent] if symbol else 0
        factor = factor.removesuffix("*")
        result[degree] += Fraction({"": "1", "-": "-1"}.get(factor, factor))
    return result


def rational_square(eigenvalue, generator_polynomial):
    u, v, w = coefficients(eigenvalue, "e")
    if w:
        raise ValueError("Expected a linear expression in the Hecke generator")
    if not v:
        return u*u
    c, b, leading = generator_polynomial
    if leading != 1:
        raise ValueError("Expected a monic quadratic Hecke field polynomial")
    return u*u - c*v*v if 2*u*v == b*v*v else None


def verify_catalogue(source):
    # The public connection parameters are supplied at https://www.lmfdb.org/api/options.
    dsn = "postgresql://lmfdb:lmfdb@devmirror.lmfdb.xyz/lmfdb?sslmode=require&connect_timeout=8"
    plus_levels = {1, 5, 9, 25, 45, 81, 225, 405, 2025}
    minus_levels = {1, 4, 5, 9, 20, 36, 45, 180}
    level_filter = ", ".join(map(str, sorted(plus_levels | minus_levels)))
    query = f"""
        SELECT json_build_object('primes',
            (SELECT primes FROM hmf_fields WHERE label = '2.2.5.1'),
            'forms', (SELECT json_agg(t ORDER BY level_norm, label) FROM (
                SELECT label, level_norm, dimension, hecke_polynomial, hecke_eigenvalues
                FROM hmf_forms LEFT JOIN hmf_hecke USING (label)
                WHERE field_label = '2.2.5.1' AND parallel_weight = 2
                AND level_norm IN ({level_filter})
            ) t))
    """
    result = subprocess.run(["psql", "-XqAtw", "-v", "ON_ERROR_STOP=1", "-d", dsn],
                            input=query, text=True, stdout=subprocess.PIPE, check=True, timeout=30)
    data = json.loads(result.stdout)
    primes = data["primes"]
    norms = [int(ideal[1:].split(",")[0]) for ideal in primes]
    at2, = [i for i, norm in enumerate(norms) if norm == 4]
    at17, = [i for i, norm in enumerate(norms) if norm == 289]
    at11 = primes.index("[11, 11, -3*w + 1]")
    primes_over_11 = [i for i, n in enumerate(norms) if n == 11]
    at29 = [i for i, n in enumerate(norms) if n == 29]
    at41 = [i for i, n in enumerate(norms) if n == 41]
    if any(len(indices) != 2 for indices in (primes_over_11, at29, at41)):
        raise ValueError("Expected two primes above each of 11, 29 and 41")

    body = source.split("private def divisorLevelCatalogue :", 1)[1].split("\n\n", 1)[0]
    catalogue = []
    for entry in re.findall(r"⟨([^⟩]+)⟩", body):
        level, orbit, a2, value = entry.split(", ")
        kind, *args = value.split()
        catalogue.append((int(level), orbit[1:], int(a2), kind,
                          tuple(int(a.strip("()")) for a in args)))
    body = source.split("private def sieveTraces :", 1)[1].split("\n\n", 1)[0]
    sieve = {orbit: (int(a), int(d) if d else None) for orbit, a, d in
             re.findall(r"\| \.(\w+) => \((-?\d+), (?:some (-?\d+)|none)\)", body)}
    body = source.split("def survivorsWithTrace41 :", 1)[1].split("\n\n", 1)[0]
    survivors = {orbit: int(a) for orbit, a in re.findall(r"\(\.(\w+), (-?\d+)\)", body)}

    body = source.split("def companionLevelsAtEleven :", 1)[1].split("\n\n", 1)[0]
    minus_catalogue = literal_eval(body.split(":=", 1)[1].strip())
    actual_minus = []
    actual = []
    checked_sieve = set()
    checked_41 = set()
    for row in data["forms"]:
        level, suffix = row["level_norm"], row["label"].split("-")[-1]
        eig = row["hecke_eigenvalues"]
        if level in minus_levels:
            if row["dimension"] != 1 or eig is None:
                raise ValueError(f"Missing rational companion Hecke data for {row['label']}")
            traces = [int(eig[i]) for i in primes_over_11]
            if traces[0] != traces[1]:
                raise ValueError(f"Distinct traces above 11 in {row['label']}: {traces}")
            actual_minus.append((level, traces[0]))
        if level not in plus_levels:
            continue
        poly = coefficients(row["hecke_polynomial"], "x")
        if row["dimension"] == 1:
            kind, args = ".integer", (int(eig[at11]),)
        elif row["dimension"] == 2 and eig[at11] == "e" and poly[2] == 1:
            kind, args = ".quadratic", (poly[1], poly[0])
        else:
            raise ValueError(f"Unexpected coefficient field or generator in {row['label']}")
        actual.append((level, suffix, int(eig[at2]), kind, args))
        if level == 2025:
            trace, square = sieve[suffix]
            if int(eig[at17]) != trace or any(rational_square(eig[i], poly) != square for i in at29):
                raise ValueError(f"Incorrect sieve inputs in {row['label']}")
            checked_sieve.add(suffix)
            if suffix in survivors:
                if any(int(eig[i]) != survivors[suffix] for i in at41):
                    raise ValueError(f"Incorrect trace at 41 in {row['label']}")
                checked_41.add(suffix)
    if actual != catalogue or checked_sieve != set(sieve) or checked_41 != set(survivors):
        raise ValueError("The catalogue or sieve in Lean differs from the LMFDB")
    if actual_minus != minus_catalogue:
        raise ValueError(f"Companion levels or traces differ from Lean: {actual_minus}")
    two_traces = [trace for level, _, trace, _, _ in actual if level == 2025]
    if len(two_traces) != 14 or {abs(trace + 1) for trace in two_traces} != {1, 2, 3, 4, 5}:
        raise ValueError("The exact-level trace differences do not give the uniform bound at 2")
    print(f"LMFDB: all {len(actual)} divisor-level orbits, {len(sieve)} sieve rows, "
          f"and both primes over 41 for all {len(survivors)} survivors agree")
    print("At (2), every exact-level Hecke coefficient differs from -1 by 1 to 5 in absolute value.")
    print(f"Companion levels: all eight divisors checked, "
          f"(level norm, trace at either prime over 11) = {actual_minus}")


def verify(lmfdb=False):
    source = (Path(__file__).resolve().parent.parent / "lean" / "Signature3511.lean").read_text()
    f4 = FiniteField(2, (1, 1))
    f16 = FiniteField(2, (1, 1, 0, 0))
    for even_b, base, expected in [(False, "A", (7, 31)), (True, "B", (5, 33))]:
        counts = tuple(parity_points_at_two(f, even_b=even_b) for f in (f4, f16))
        if counts != expected:
            raise ArithmeticError(f"Unexpected point counts at 2 for even {base}: {counts}")
        print(f"2: for even {base}, {counts[0]} points over F4 and {counts[1]} over F16")
    verify_uniform_eleven()
    if boundary_polynomials(f16) != [{(16, 64)}, {(14, 49)}]:
        raise ArithmeticError("Unexpected traces above 2")
    print("2: exact boundary traces -8 and -7")
    verify_local_sextics()
    for p, modulus in [(7, (3, 1)), (13, (2, 1)), (23, (5, 2))]:
        verify_inert_prime(FiniteField(p, modulus))
    # At the coefficient prime the degree argument forces a double root −1.
    verify_split_prime(FiniteField(11, (2, 4)), [-1])
    # The comparison at 29 precedes identification of the quadratic character.
    verify_split_prime(FiniteField(29, (2, 5)), [-1, 1])
    for p, modulus in [(19, (2, 1)), (31, (3, 2)), (41, (6, 3)),
                       (59, (2, 1)), (61, (2, 1))]:
        eta3 = 1 if p % 3 == 1 else -1
        eta5 = 1 if p % 5 == 1 else -1
        verify_split_prime(FiniteField(p, modulus), [eta3 * eta5])
    verify_split_prime(FiniteField(79, (3, 1)), ())
    for p, modulus in [(17, (3, 1)), (29, (2, 5)), (41, (6, 3))]:
        field = FiniteField(p, modulus)
        generic = generic_polynomials(field)
        if Counter(generic) != Counter(lean_table(source, f"generic{p}")):
            raise ArithmeticError(f"Point counts disagree with the generic table at {p}")
        boundary_field = FiniteField(17, (6, 2, 0, 0)) if p == 17 else field
        for name, polys in zip(("zero", "infinity"), boundary_polynomials(boundary_field)):
            if polys != set(lean_table(source, f"{name}{p}")):
                raise ArithmeticError(f"Jacobi sums disagree with the {name} table at {p}")
        print(f"{p}: all {len(generic)} generic parameters and both boundary tables agree")
    if lmfdb:
        verify_catalogue(source)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lmfdb", action="store_true", help="check Hecke data using the public SQL mirror")
    verify(lmfdb=parser.parse_args().lmfdb)
