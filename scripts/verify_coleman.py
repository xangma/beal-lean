"""Independently check the cusp logarithms using SageMath Coleman integration."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import json
from pathlib import Path

from sage.all import HyperellipticCurve, PolynomialRing, Qp


def verify():
    p = 19
    field = Qp(p, prec=5)
    # Sage's Frobenius lift constructs its auxiliary polynomial ring in x.
    ring = PolynomialRing(field, "x")
    quintic = json.loads((Path(__file__).resolve().parent.parent / "data" / "HyperellipticModel.json").read_text())["quintic"]
    expected = {9: [(7, 1), (16, 17)], 10: [(4, 13), (15, 9)]}
    for w in field(5).sqrt(all=True):
        residue = int(w.residue())
        coeffs = [(a+b*w)/quintic["denominator"] for a, b in quintic["coefficients"]]
        c = coeffs[-1]
        curve = HyperellipticCurve(ring([a*c**(4-i) for i, a in enumerate(coeffs)]))
        infinity = curve(1, 0, 0)
        cusps = [((-31-17*w)/110, (15440-8832*w)/15125), ((w-1)/2, -16)]
        digits = []
        for u, v in cusps:
            values = curve.coleman_integrals_on_basis(infinity, curve(c*u, c*c*v))[:2]
            assert all(z.precision_absolute() >= 2 and z.valuation() >= 1 for z in values)
            digits.append(tuple(int((z/p).residue()) for z in values))
        assert digits == expected[residue]
        print(f"w = {residue} modulo {p}, Coleman logarithms divided by {p}: {digits}")


if __name__ == "__main__":
    verify()
