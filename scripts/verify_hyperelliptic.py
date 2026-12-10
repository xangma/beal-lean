# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Check the genus-two sextic and its birational map to the degree-12 isogeny cover."""
if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import argparse
import json
from math import lcm
from pathlib import Path

from flint import fmpq_poly, fmpz_mpoly_ctx, nmod_poly


def times(x, y):
    """Multiply polynomial pairs representing a+b√5."""
    a, b = x
    c, d = y
    ac = a*c
    bd = b*d
    return ac + 5*bd, (a+b)*(c+d) - ac - bd


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def scaled(x, n):
    return x[0]*n, x[1]*n


def rational_poly(entry):
    den = entry["denominator"]
    return tuple(fmpq_poly(list(values)) / den for values in zip(*entry["coefficients"]))


def check_sextic(model):
    f, b, c, d = (rational_poly(model[k]) for k in ("f", "B", "C", "D"))
    x = fmpq_poly([0, 1])
    assert times(f, times(d, d)) == plus(times(b, b), scaled(c, -16200*x))
    assert max(poly.degree() for poly in b) == 12
    assert b[0][0] == -1 and b[1][0] == 0
    assert d[0][0] == 1 and d[1][0] == 0
    # Nonzero discriminant in this residue field proves separability in K.
    p, w = 1009, 244
    assert w*w % p == 5 and model["f"]["denominator"] % p
    sextic = nmod_poly([a+w*b for a, b in model["f"]["coefficients"]], p)
    assert sextic.degree() == 6 and sextic.gcd(sextic.derivative()).is_one()
    print("Squarefree sextic. The degree-12 relation has discriminant f(x)D(x)².")


def check_quintic(model):
    f = rational_poly(model["f"])
    quintic = rational_poly(model["quintic"])
    change = model["quintic_change"]
    zero, one = fmpq_poly(), fmpq_poly([1])
    def constant(key):
        a, b, m = change[key]
        return one*a/m, one*b/m
    a, b, mu = (constant(k) for k in ("a", "b", "mu"))
    g = scaled(constant("lambda"), fmpq_poly([0, 1]))
    assert a != b and any(constant("lambda")) and any(mu)
    xnum = plus(times(b,g), scaled(a,-1))
    xden = plus(g, (-one,zero))
    degree = 6
    value = (one*f[0][0], one*f[1][0])
    power = (one, zero)
    for i in range(1, degree+1):
        power = times(xnum, power)
        value = plus(times(xden, value), times(power, (one*f[0][i], one*f[1][i])))
    scale = times(mu, plus(b, scaled(a,-1)))
    assert value == times(times(scale, scale), quintic)
    # The quartic remaining after removing u is irreducible at w=9 mod 19.
    p, w = 19, 9
    quartic = nmod_poly([a+w*b for a,b in model["quintic"]["coefficients"][1:]], p)
    assert quartic.degree() == 4 and quartic.factor()[1][0][0].degree() == 4
    print("The quintic change of variables holds over Q(√5). Its quartic factor is irreducible.")



def check_map(model, mapping, original):
    ring = fmpz_mpoly_ctx.get(("s", "Y"))

    def pair(entries):
        return tuple(ring.from_dict({key: value[i] for key, value in entries.items()
                                     if value[i]}) for i in range(2))

    n, e = (pair({(i,j): (a,b) for i,j,a,b in mapping[k]}) for k in ("N", "E"))
    assert not all(v.is_zero() for v in e) and max(v.degrees()[1] for v in e) < 12
    source = pair({(i,j): value for j,row in enumerate(original["coefficients"])
                   for i,value in enumerate(row)})
    # A complete separable specialization certifies a squarefree source over K(s).
    p, w = 1009, 244
    def separable_at(s):
        spec = nmod_poly([sum((a+w*b)*pow(s, i, p) for i,(a,b) in enumerate(row))
                          for row in original["coefficients"]], p)
        return spec.degree() == 12 and spec.gcd(spec.derivative()).is_one()
    assert len(original["coefficients"]) == 13 and any(separable_at(s) for s in range(2, 10))
    # P = 4050*x*s² + B(x)*s + C(x). Clear its constant denominators.
    be, ce = model["B"], model["C"]
    m = lcm(be["denominator"], ce["denominator"])
    coeffs = []
    for i, (b,c) in enumerate(zip(be["coefficients"], ce["coefficients"], strict=True)):
        terms = {(1,0): tuple(t*(m//be["denominator"]) for t in b),
                 (0,0): tuple(t*(m//ce["denominator"]) for t in c)}
        if i == 1:
            terms[2,0] = (4050*m, 0)
        coeffs.append(pair(terms))
    assert len(coeffs) == 13
    # Homogenized Horner evaluation gives m*E^12*P(N/E,s) without field division.
    numerator_power = ring.constant(1), ring.constant(0)
    value = coeffs[0]
    for coeff in coeffs[1:]:
        numerator_power = times(numerator_power, n)
        value = plus(times(e, value), times(coeff, numerator_power))
    # G | value in K[s,Y] iff its norm divides value*conjugate(G) in both
    # rational components. Gauss's lemma permits primitive integer division.
    conjugate = source[0], -source[1]
    norm = times(source, conjugate)[0]
    primitive = norm // norm.content()
    for component in times(conjugate, value):
        assert (component % primitive).is_zero()
    print("The original polynomial divides E^12*P(N/E,s) exactly over Q(√5).")


def main():
    here = Path(__file__).resolve().parent
    DATA = here.parent / "data"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DATA / "IsogenyCover.json")
    args = parser.parse_args()
    model = json.loads((DATA / "HyperellipticModel.json").read_text())
    mapping = json.loads((DATA / "HyperellipticMap.json").read_text())
    original = json.loads(args.source.read_text())
    assert model["field"] == mapping["field"] == original["field"] == "w^2 = 5"
    assert mapping["variables"] == original["variables"] == ["s", "Y"]
    check_sextic(model)
    check_quintic(model)
    check_map(model, mapping, original)


if __name__ == "__main__":
    main()
