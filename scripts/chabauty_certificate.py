# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify the two cusp residue disks by Jacobian arithmetic modulo 19²."""

if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from itertools import combinations
import json
from pathlib import Path

from flint import nmod_poly


class ChartUnavailable(Exception):
    """An intermediate divisor does not lie in the chosen affine chart."""


class LocalJacobian:
    def __init__(self, p, w, model):
        self.p = p
        self.modulus = p*p
        m = self.modulus
        # Hensel lift this embedding of sqrt(5) to Z/p².
        w += p*(((5-w*w)//p)*pow(2*w, -1, p) % p)
        assert w*w % m == 5
        phi = (1+w)*pow(2, -1, m) % m
        quintic = model["quintic"]
        h = [(a+b*w)*pow(quintic["denominator"], -1, m) % m
             for a, b in quintic["coefficients"]]
        # X = c*u and Y = c²*v make the quintic monic.
        c = h[-1]
        self.h = self.poly([a*pow(c, 4-i, m) % m for i, a in enumerate(h)])
        reduced = self.reduce(self.h)
        assert reduced.degree() == 5 and reduced.gcd(reduced.derivative()).is_one()
        self.X = self.poly([0, 1])
        cusps = [((-31-17*w)*pow(110, -1, m), (15440-8832*w)*pow(15125, -1, m)),
                 (phi-1, -16)]
        self.cusps = [self.point(c*u % m, c*c*v % m) for u, v in cusps]

        self.offsets = []
        lifts = []
        for x in range(p):
            value = int(self.h(x))
            for y in range(1, p):
                if (value-y*y) % p == 0:
                    y += p*(((value-y*y)//p)*pow(2*y, -1, p) % p)
                    lifts.append((x, y))
        for (a, b), (d, e) in combinations(lifts, 2):
            if a == d:
                continue
            u = (self.X-a)*(self.X-d)
            v = b + (self.X-a)*((e-b)*pow(d-a, -1, m) % m)
            self.offsets.append((u, v))

    def poly(self, cs):
        return nmod_poly(cs, self.modulus)

    def reduce(self, poly):
        return nmod_poly([int(c) % self.p for c in poly], self.p)

    def point(self, x, y):
        assert (int(self.h(x)) - y*y) % self.modulus == 0
        return self.X-x, self.poly([y])

    def counts(self):
        """Point counts of the odd quintic, with its unique point at infinity."""
        p = self.p
        chi = [0]+[1 if pow(x, (p-1)//2, p) == 1 else -1 for x in range(1, p)]
        d = chi.index(-1)
        cs = [int(c) for c in self.reduce(self.h)]
        n1, n2 = p+1, p*p+1
        for x in range(p):
            v = int(self.h(x)) % p
            n1 += chi[v]
            n2 += int(v != 0)
            for y in range(1, (p+1)//2):
                real, imag = 0, 0
                for c in reversed(cs):
                    real, imag = (real*x+d*imag*y+c) % p, (real*y+imag*x) % p
                n2 += 2*chi[(real*real-d*imag*imag) % p]
        assert (n1*n1+n2) % 2 == 0
        return n1, n2, (n1*n1+n2)//2-p

    def add_disjoint(self, left, right):
        """Cantor composition with disjoint reductions, followed by reduction."""
        u, v = left
        a, b = right
        gcd, inverse, _ = self.reduce(u).xgcd(self.reduce(a))
        if not gcd.is_one():
            raise ChartUnavailable
        lift = self.poly([int(c) for c in inverse])
        inverse = lift*(2-u*lift) % a
        assert (u*inverse-1) % a == 0
        U = u*a
        V = v + u*((b-v)*inverse % a)
        U, remainder = divmod(self.h-V*V, U)
        assert remainder.is_zero()
        if U.degree() != 2 or int(U.leading_coefficient()) % self.p == 0:
            raise ChartUnavailable
        U *= pow(int(U.leading_coefficient()), -1, self.modulus)
        V = (-V) % U
        assert (self.h-V*V) % U == 0
        return U, V

    def represent(self, point):
        # P is represented by (P+H)−H, with both terms on degree-two charts.
        for H in self.offsets:
            try:
                return self.add_disjoint(H, point), H
            except ChartUnavailable:
                continue
        raise ArithmeticError("No affine chart for the initial point")

    def add_pairs(self, left, right):
        # Adding H to both terms of a difference leaves its class unchanged.
        A, B = left
        C, D = right
        for H in self.offsets:
            try:
                U = self.add_disjoint(self.add_disjoint(A, H), C)
                V = self.add_disjoint(self.add_disjoint(B, H), D)
                return U, V
            except ChartUnavailable:
                continue
        raise ArithmeticError("No disjoint charts for divisor addition")

    def multiple(self, point, n):
        result = None
        term = self.represent(point)
        while n:
            if n % 2:
                result = term if result is None else self.add_pairs(result, term)
            n //= 2
            if n:
                term = self.add_pairs(term, term)
        return result

    def first_log(self, point, order):
        """The two coordinates of log([P−∞])/p modulo p."""
        p = self.p
        A, B = self.multiple(point, order)
        for H in self.offsets:
            try:
                ua, va = self.add_disjoint(A, H)
                ub, vb = self.add_disjoint(B, H)
            except ChartUnavailable:
                continue
            u, v = self.reduce(ub), self.reduce(vb)
            assert self.reduce(ua) == u and self.reduce(va) == v
            gcd, inverse, _ = (2*v*u.derivative()).xgcd(u)
            if not gcd.is_one():
                continue
            # At a root alpha of u, the root displacement divided by p
            # is −((ua−ub)/p)(alpha)/u'(alpha). Evaluate dX/(2Y) and X dX/(2Y).
            delta = nmod_poly([(int(ua[i])-int(ub[i]))//p % p for i in range(2)], p)
            tangent = (-delta*inverse) % u
            def trace(z):
                return (2*int(z[0])-int(u[1])*int(z[1])) % p
            factor = pow(order, -1, p)
            return [factor*trace(z) % p for z in (tangent, tangent*self.reduce(self.X) % u)]
        raise ArithmeticError("No squarefree unramified chart for the logarithm")


def verify():
    model = json.loads((Path(__file__).resolve().parent.parent / "data" / "HyperellipticModel.json").read_text())
    p = 19
    projections = [[], []]
    for w, expected, expected_logs in [
            (9, (24, 422, 480), [[7, 1], [16, 17]]),
            (10, (22, 366, 406), [[4, 13], [15, 9]])]:
        J = LocalJacobian(p, w, model)
        counts = J.counts()
        assert counts == expected
        logs = [J.first_log(D, counts[-1]) for D in J.cusps]
        assert logs == expected_logs
        xs = [(-int(u[0])) % p for u, _ in J.cusps]
        for i, x in enumerate(xs):
            projections[i].append([(b-x*a) % p for a, b in logs])
        print(f"w={w}: point counts {counts[:2]}, Jacobian order {counts[2]}, "
              f"cusp X residues {xs}, log/19 = {logs}")
    dets = [(a*d-b*c) % p for ((a, b), (c, d)) in projections]
    assert dets == [9, 3]
    print(f"Normal determinants at the two cusps modulo 19: {dets}")


if __name__ == "__main__":
    verify()
