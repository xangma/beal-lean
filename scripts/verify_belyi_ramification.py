"""Certify the ramification of s=(D*z-B)/(8100*x) on z²=f(x).

Run `sage -python verify_belyi_ramification.py HyperellipticModel.json`.
All polynomial operations are exact in Q(sqrt(5))[x].
"""
if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import argparse
import json
from pathlib import Path

from sage.all import PolynomialRing, QuadraticField


def check(model):
    field = QuadraticField(5, "w")
    ring = PolynomialRing(field, "x")
    w, x = field.gen(), ring.gen()

    def polynomial(name):
        entry = model[name]
        return ring([(a+b*w)/entry["denominator"] for a, b in entry["coefficients"]])

    f, b, c, d = map(polynomial, ("f", "B", "C", "D"))
    assert f.degree() == 6 and f.gcd(f.derivative()) == 1
    assert b*b - 16200*x*c == f*d*d
    assert (b(0), d(0), f(0)) == (-1, 1, 1) and c(0) != 0
    assert (b.degree(), c.degree(), d.degree()) == (12, 12, 9)
    # Over x=0 the numerator has nonzero constant at z=1. At infinity
    # z/x³ has limits ±lc(B)/lc(D), one giving a nonzero leading term in
    # D*z-B. The norm s*s^iota=C/(4050*x) then makes the other branch a
    # unit at both exceptional x values. These are all the poles of s.
    assert b.leading_coefficient()**2 == f.leading_coefficient()*d.leading_coefficient()**2
    pole_orders = [1, 11]
    degree = sum(pole_orders)

    passport = []
    for value, expected in ((0, [1, 1, 5, 5]), (1, [3, 3, 3, 3])):
        p = 4050*x*value**2 + b*value + c
        assert p.degree() == degree and p.gcd(x*f*d) == 1
        # The two points over a root of p have distinct s, since 2*D*z
        # is nonzero there. Norm(s-value)=p/(4050*x), so precisely one
        # point lies over value with ramification index its multiplicity.
        factors = p.factor()
        assert factors.prod() == p
        indices = sorted(int(e) for h, e in factors for _ in range(h.degree()))
        assert indices == expected and sum(indices) == degree
        passport.append(indices)
    passport.append(pole_orders)
    # Riemann--Hurwitz in characteristic zero for a degree-12 map from
    # this squarefree genus-two sextic exhausts all ramification.
    assert sum(e-1 for fibre in passport for e in fibre) == 2*degree + 2
    print(f"Indices over 0, 1, infinity: {passport}. Total ramification 26.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, nargs="?", default=(Path(__file__).resolve().parent.parent / "data" / "HyperellipticModel.json"))
    check(json.loads(parser.parse_args().model.read_text()))
