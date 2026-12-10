# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Verify the reduced Prym quartic, its dyadic model and its bounded line sections."""

import argparse
import json
from functools import cache
from itertools import product
from math import comb, gcd, prod

from flint import fmpz, fmpz_mod_poly_ctx, fmpz_mpoly_ctx, fmpz_poly, fq_default_ctx, fq_default_poly_ctx, nmod_poly

from verify_bitangent19_field import multiply
from verify_canonical19 import HERE, add, check, forms_at
DATA = HERE.parent / "data"
from verify_prym19 import coefficients, determinant, mons, proportional, total
from verify_cover19 import product as multiply_sqrt5
from verify_tritangent19 import subtract


def twice_in_sqrt5(pair):
    a, b = pair
    return 2*a+b, b


def check_frame(data):
    small = data["small_model"]
    check(small["basis"] == ["1", "phi"], "Unexpected small-model basis")
    frame = [[twice_in_sqrt5(v) for v in row] for row in small["original_coordinates_from_small"]]
    check(any(determinant(frame)), "The plane coordinate change must be invertible")
    y = fmpz_mpoly_ctx.get(("y0", "y1", "y2"), "lex").gens()
    linear = [tuple(sum(y[i]*v[j] for i, v in enumerate(row)) for j in (0, 1)) for row in frame]
    actual = forms_at(linear)(data["prym_quartic"], mons(3, 4))
    check(proportional(coefficients(actual, 3, 4), list(map(twice_in_sqrt5, small["quartic"]))),
          "The small quartic does not pull back the stored curve")
    tangent = list(map(twice_in_sqrt5, [(-2, 0), (0, 1), (1, 0)]))
    image = [total(multiply_sqrt5(c, t) for c, t in zip(row, tangent, strict=True)) for row in frame]
    check(proportional(image, [(1, 0), (0, 0), (0, 0)]) and
          proportional(frame[0], list(map(twice_in_sqrt5, [(5, 0), (-6, 7), (1, -2)]))),
          "Wrong cusp tangent or reference bitangent")
    return small


def check_cusp_secants(model, data):
    # At this place both conic factors and both rulings are distinct.
    p, w = 29, 18
    def at(c):
        return (c[0] + w*c[1]) % p

    quad = list(map(at, model["quadric"]))
    conics = [list(map(at, row)) for row in data["symmetroid"]]
    s = -quad[3] * pow(quad[6], -1, p) % p
    ruling = nmod_poly([quad[0] + s*quad[1] + s*s*quad[4], quad[2] + s*quad[5], quad[7]], p)
    v = nmod_poly([0, 1], p)
    for root in (8, 28):
        point = (v, root, 1)
        def value(form, degree):
            return sum(c*prod(point[i] for i in m) for m, c in zip(mons(3, degree), form, strict=True))

        q0, q1, q2, q3 = [value(c, 2) for c in conics]
        check(q3 == 0, "Wrong factor of the conic at O")
        pairs = [q0+s*q1+r*q2 for r in (3, 14)]
        section = value(list(map(at, data["prym_quartic"])), 4)
        pair_product = prod(pairs)
        check(all(ruling(r) == 0 for r in (3, 14)) and ruling.degree() == 2
              and all(f.degree() == 2 for f in pairs) and section.degree() == 4
              and pair_product*section.leading_coefficient() == section*pair_product.leading_coefficient()
              and section.gcd(section.derivative()).degree() == 0, "Non-transverse Recillas cusp section")


def weighted_remainder(quartic, q, h):
    quadratics = mons(3, 2)
    quartics = mons(3, 4)
    g = [list(c) for c in quartic]
    for i, m in enumerate(quadratics):
        for j, n in enumerate(quadratics):
            term = g[quartics.index(tuple(sorted(m + n)))]
            sq, cross = multiply(q[i], q[j]), multiply(q[i], h[j])
            for k in (0, 1):
                term[k] -= sq[k] + 2*cross[k]
    check(all(c % 4 == 0 for pair in g for c in pair), "Nonintegral weighted equation")
    return [(u//4, v//4) for u, v in g]


def dyadic_hyperelliptic(quartic, q, h):
    """Check the conic parametrization, smooth binary model and three point counts at 2."""
    quadratics, quartics = mons(3, 2), mons(3, 4)
    g = weighted_remainder(quartic, q, h)
    counts = []
    for n in (1, 2, 3):
        field = fq_default_ctx(2, 2*n, 's')
        t = fq_default_poly_ctx(field).gen()
        a = (t*t+t+1).roots()[0][0]
        b = a+1

        def value(indices, form, point):
            return sum(((u % 2) + (v % 2)*a)*prod(point[j] for j in m)
                       for m, (u, v) in zip(indices, form, strict=True))

        d, num = a*t+b, b*t**2+t+1
        pt, infinity = (t*d, num, num+d), (a, b, b)
        # In the chart (x,y,r=y+z) the conic is (ax+br)y = bx²+xr+r².
        # Its only candidate singular point has original coordinates (b,1,b).
        check(value(quadratics, q, pt) == 0 and value(quadratics, q, infinity) == 0
              and value(quadratics, q, (b, field.one(), b)) == b
              and d(a) == 0 and num(a) == 1, "Conic parametrization failed")
        H = value(quadratics, h, pt)
        shift = a*t**4
        G = value(quartics, g, pt) + H*shift + shift**2
        check(H == t+a*t**3 and G == a*t**7+t**2+b, "Unexpected binary equation")
        check(value(quadratics, h, infinity) == 0 and value(quartics, g, infinity) == b,
              "Wrong value at infinity before translation")
        for r in (field.zero(), a):
            check(H(r) == 0 and G(r) == a**2 and H.derivative()(r)*a + G.derivative()(r) == a,
                  "Singular finite ramification point")
        # In s=1/t, Y'=Y/t⁴, H_rev(0)=G_rev(0)=0 and G_rev'(0)=G[7]=a.
        check(H[4] == 0 and G[8] == 0 and G[7] == a, "Singular point at infinity")
        if n == 1:
            # Norms of A+B*Y have divisors 6D + W_r -(6*deg(D)+1)*infinity.
            ring = fq_default_poly_ctx(field)
            generators = [(t+1, ring.zero(), field.zero(), a+b*t+t**2, ring.one()),
                          (t*t+t+a, t+1, a, b+b*t+a*t**2+b*t**3+t**5+t**6, b+a*t+t**3)]
            for support, ordinate, r, A, B in generators:
                norm = A**2 + H*A*B + G*B**2
                check(support.is_irreducible() and (ordinate**2+H*ordinate+G) % support == 0
                      and (A+B*ordinate) % support == 0 and B.gcd(support) == 1
                      and H.gcd(support) == 1 and (A(r)+a*B(r)).is_zero()
                      and norm.monic() == support**6*(t-r), "Wrong reduction generator")
        count = 1
        for j in range(4**n):
            r = field([(j >> i) & 1 for i in range(2*n)])
            hr = H(r)
            count += 1 if hr.is_zero() else 2*int((G(r)/hr**2).trace() == 0)
        counts.append(count)
    check(counts == [7, 23, 103], "Wrong dyadic genus-three counts")
    return counts


def check_prym_columns(small):
    # Weighted chart x1=1, Z=z0+s. The two coefficient lists give x0,x2 modulo (4,s^8).
    # An integer u+4*v encodes u+v*phi with 0<=u,v<4. The last three lists give the
    # principal parts for x0, x0-phi*(1+x2), 1+x2 in ascending order s^(-m),...,s^(-1).
    # Their coefficients use u+2*v for u+v*a in F4, 0<=u,v<2.
    charts = [
        (4, [2,10,14,11,6,2,15,0], [14,10,15,6,11,10,5,7], ([3,0], [], [])),
        (1, [8,8,4,2,3,4,7,15], [9,10,9,8,3,11,15,4], ([1,1], [1,1,2,0], [3,3])),
        (1, [7,10,8,2,7,8,8,13], [11,10,11,4,15,1,0,3], ([], [], [2,0])),
    ]
    q, h = small['conic'], small['quadratic']
    quartics, quadratics = mons(3, 4), mons(3, 2)
    g = weighted_remainder(small["quartic"], q, h)
    ring = fmpz_mod_poly_ctx(4)
    s = ring.gen()
    k = fq_default_ctx(2, 2, 'a')
    a, b = k.gen(), k.gen()+1
    check(a*a == a+1, "Wrong residue-field generator")
    residual = fq_default_poly_ctx(k)
    t = residual.gen()
    one = (ring.one(), ring.zero())

    def lift(rows):
        return ring([v%4 for v in rows]), ring([v//4 for v in rows])

    def reduce(pair):
        return residual([k([int(f[i]) % 2 for f in pair]) for i in range(8)])

    def value(form, monomials, p, derivative=None):
        total = (ring.zero(),ring.zero())
        for mon, coeff in zip(monomials,form,strict=True):
            m = list(mon)
            if derivative is not None:
                if derivative not in m:
                    continue
                coeff = multiply(coeff, (m.count(derivative),0))
                m.remove(derivative)
            for j in m:
                coeff = multiply(coeff,p[j])
            total = add(total,coeff)
        return total

    columns = [[[k.zero() for _ in range(3)] for f in range(2)] for r in range(2)]
    disks = [(0, a, a), (0, 1, 1), (b, 1, 1)]
    for (z0, X, Y, table), disk in zip(charts, disks, strict=True):
        X, Y, Z = lift(X), lift(Y), lift([z0,1])
        check([reduce(v)[0] for v in (X, Y, Z)] == list(disk), "Wrong Weierstrass disk")
        p = X, one, Y
        first = subtract(value(q,quadratics,p),multiply((2,0),Z))
        second = add(multiply(Z,Z),add(multiply(value(h,quadratics,p),Z),value(g,quartics,p)))
        check(all(f % s**8 == 0 for f in first+second), 'Wrong integral Weierstrass chart')
        dq = [value(q,quadratics,p,j) for j in (0,2)]
        dw = [add(multiply(value(h,quadratics,p,j),Z),value(g,quartics,p,j)) for j in (0,2)]
        det = reduce(subtract(multiply(dq[0],dw[1]),multiply(dq[1],dw[0])))
        gcd, inverse, _ = det.xgcd(t**8)
        check(gcd.is_one(), 'Nonunit Jacobian determinant')
        omega = [reduce(v)*inverse % t**8 for v in p]  # coefficients of x_i ds/det
        den = add(one,Y)
        sections = X, subtract(X,multiply((0,1),den)), den
        for index, (section, stored) in enumerate(zip(sections,table,strict=True)):
            m = len(stored)
            unit, remainder = divmod(reduce(section), t**m)
            check(remainder.is_zero() and not unit[0].is_zero(), 'Wrong section multiplicity')
            if not m:
                continue
            low = [[int(v[j]) for v in section] for j in range(m)]
            check(all(c%2 == 0 for pair in low for c in pair), 'Nonintegral principal part')
            _, invunit, _ = unit.xgcd(t**m)
            polar = residual([k([c//2 for c in pair]) for pair in low])*invunit % t**m
            check(polar == residual([k([v%2,v//2]) for v in stored]), 'Wrong principal part')
            for r in ([index] if index < 2 else [0,1]):
                for f, power in enumerate((1,2)):
                    for j, w in enumerate(omega):
                        columns[r][f][j] += sum((polar[i]**power * w[(m-i)*power-1] for i in range(m)), k.zero())
    expected = [([1,a,1],[1,b,0],[0,1,1]), ([0,a,1],[0,1,a],[0,b,b])]
    for (v,f), (ve,fe,doubled) in zip(columns, expected, strict=True):
        check(v == ve and f == fe and [x+y for x,y in zip(v,f)] == doubled, 'Wrong formal doubling')
    return [row[2] for row in expected]


def check_quartic_index3(quartic):
    # Expand F(X,(phi-1)*X+U,V) = sum c_ij X^(4-i-j) U^i V^j.
    coeffs = {}
    for mon, (a, b) in zip(mons(3, 4), quartic, strict=True):
        n, j = mon.count(1), mon.count(2)
        for i in range(n, -1, -1):
            x, y = coeffs.get((i, j), (0, 0))
            coeffs[i, j] = x + comb(n, i)*a, y + comb(n, i)*b
            a, b = b-a, a  # multiply by phi-1

    # At pi^2=3 the special fibre of F(1,(phi-1)+pi*u,pi*v)/pi^4.
    special = {}
    for (i, j), (a, b) in coeffs.items():
        power = 3**((5-i-j)//2)
        if a % power or b % power:
            raise ArithmeticError('Wrong 3-adic coefficient valuation')
        if (i+j) % 2 == 0:
            val = ((a//power) % 3, (b//power) % 3)
            if val != (0, 0):
                special[i, j] = val
    expected = {(i, j): (0, c) for i, j, c in (
        (0, 0, 1), (2, 0, 1), (1, 1, 1), (4, 0, 1),
        (3, 1, 1), (2, 2, 1), (1, 3, 2), (0, 4, 2))}
    f = nmod_poly([2, 2, 1, 1, 1], 3)
    if special != expected or f.factor()[1] != [(f, 1)]:
        raise ArithmeticError('Wrong exceptional quartic or Frobenius orbit')
    # At u=0,v=1, the equation vanishes and its v derivative is 2*phi.
    value, slope = [sum((j if derivative else 1)*c[1] for (i, j), c in special.items() if i==0) % 3
                    for derivative in (False, True)]
    if (value, slope) != (0, 2):
        raise ArithmeticError('The ramified local point must lift smoothly')


def line_test(quartic, p, phi):
    """Cached mask for the two twists at this place, in the (1,phi) basis."""
    def residue(c):
        return (c[0]+phi*c[1]) % p

    terms = [(m.count(0), m.count(1), residue(c))
             for m, c in zip(mons(3, 4), quartic, strict=True)]
    d = residue((2937, 777))
    characters = [pow(z % p, (p-1)//2, p) for z in (d, -19*d)]

    @cache
    def mask(s, t):
        # Restrict to (sX+t,X,1), keeping a possible simple root at infinity.
        coeff = [0]*5
        for i, j, c in terms:
            for k in range(i+1):
                coeff[j+k] += c*comb(i, k)*s**k*t**(i-k)
        f = nmod_poly(coeff, p)
        if f.degree() not in (3, 4) or f.gcd(f.derivative()).degree() != 0:
            return 3
        degrees = [g.degree() for g, _ in f.factor()[1]] + [1]*(4-f.degree())
        preserves = 2 in degrees or degrees.count(1) >= 2
        exchanges = all(v % 2 == 0 for v in degrees)
        return sum(1 << j for j, chi in enumerate(characters)
                   if chi == 0 or (preserves if chi == 1 else exchanges))

    return mask


def bounded_sections(quartic, reference):
    height, max_denominator = 14, 8
    pairs = list(product(range(-height, height+1), repeat=2))
    places = [(p, phi, line_test(quartic, p, phi)) for p in range(11, 150)
              if p != 19 and fmpz(p).is_prime()
              for phi in range(p) if (phi**2-phi-1) % p == 0]
    survivors = []
    checked = 0
    for n in range(1, max_denominator+1):
        tests = []
        for p, phi, mask in places:
            inv = pow(n, -1, p)
            residues = [((a+b*phi)*inv) % p for a, b in pairs]
            tests.append((residues, mask))
        for i, (a, b) in enumerate(pairs):
            left = gcd(n, a, b)
            for j, (c, e) in enumerate(pairs):
                if gcd(left, c, e) != 1:
                    continue
                checked += 1
                allowed = 3
                for residues, mask in tests:
                    allowed &= mask(residues[i], residues[j])
                    if not allowed:
                        break
                if allowed:
                    survivors.append((n, a, b, c, e, allowed))
    check(checked == 5442001 and survivors == [(*reference, 3)], "Unexpected line or box count")
    return checked


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bounded", action="store_true", help="also check both 5,442,001-line boxes")
    args = parser.parse_args()
    data = json.loads((DATA / "Prym19.json").read_text())
    small = check_frame(data)
    check_cusp_secants(json.loads((DATA / "Canonical19.json").read_text()), data)
    counts = dyadic_hyperelliptic(small["quartic"], small["conic"], small["quadratic"])
    t = fmpz_poly([0, 1])
    power = [4**j + 1 - n for j, n in enumerate(counts, 1)]
    a, b, c = power
    e2, e3 = (a*a-b)//2, (a**3-3*a*b+2*c)//6
    polynomial = fmpz_poly([64, -16*a, 4*e2, -e3, e2, -a, 1])
    annihilator = (t+2)*(t*t-t+4)
    check(polynomial == annihilator**2 and polynomial(1) == 144 and annihilator(1) == 12,
          "Unexpected Frobenius or group exponent")
    print("Verified the small quartic, smooth dyadic model, counts 7, 23, 103 and reduction order 144.")
    check_prym_columns(small)
    check_quartic_index3(small["quartic"])
    print("Verified both mod-8 Prym columns, their separation from the cusp tangent and the quartic index at 3.")
    if args.bounded:
        original = [(a-b, 2*b) for a, b in data["prym_quartic"]]
        for quartic, bitangent in ((original, (1, 0, 0, 0, 0)), (small["quartic"], (5, 6, -7, -1, 2))):
            bounded_sections(quartic, bitangent)
        print("Only the reference bitangent survives 5,442,001 lines in each coordinate system, for both twists.")
