"""Check the squareclass and cusp restrictions over K=Q(√5) using exact arithmetic."""
if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import json


ZERO, ONE = (F(0), F(0)), (F(1), F(0))
W, PHI = (F(0), F(1)), (F(1, 2), F(1, 2))
PRIMES = (19, 29, 31, 41, 59, 61)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def scale(x, n):
    return x[0]*n, x[1]*n


def mul(x, y):
    return x[0]*y[0]+5*x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def div(x, y):
    norm = y[0]**2-5*y[1]**2
    return scale(mul(x, (y[0], -y[1])), 1/norm)


def poly_mul(f, g):
    out = [ZERO]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] = add(out[i+j], mul(a,b))
    return out


def homogeneous_subst(f, top, bottom):
    """Compute bottom^12 f(top/bottom)."""
    power, result = [ONE], [f[0]]
    for a in f[1:]:
        power = poly_mul(power, top)
        result = [add(x, mul(a,y)) for x,y in zip(poly_mul(result, bottom), power, strict=True)]
    return result


def read_polynomial(data, key):
    entry = data[key]
    return [tuple(F(k,entry["denominator"]) for k in value) for value in entry["coefficients"]]


def cusp_model(data):
    def constant(key):
        a,b,m = data["quintic_change"][key]
        return F(a,m), F(b,m)
    a,b,lam = (constant(k) for k in ("a", "b", "lambda"))
    u_o, u_p = div(a,mul(b,lam)), div(ONE,lam)
    top, bottom = [scale(a,-1),mul(b,lam)], [scale(ONE,-1),lam]
    leading = scale(b,4050)
    for _ in range(12):
        leading = mul(leading,lam)
    coefficients = []
    for k in ("B", "C"):
        f = read_polynomial(data,k)
        coefficients.append([div(x,leading) for x in homogeneous_subst(f,top,bottom)])
    return u_o, u_p, *coefficients


def valuation(x, p):
    if not x:
        return float("inf")
    def count(n):
        v=0
        while n % p == 0:
            v += 1
            n //= p
        return v
    return count(x.numerator)-count(x.denominator)


def residue(x,p):
    return (x.numerator * pow(x.denominator,-1,p)) % p


def character(x,w,p):
    unit = residue(x[0]+w*x[1],p)
    value = pow(unit,(p-1)//2,p)
    assert value in (1,p-1)
    return 1 if value == 1 else -1


def nonsquare_unit_at_three(x):
    # 3 is inert. An odd valuation or a square unit cannot give this local class.
    v = min(valuation(c,3) for c in x)
    if v % 2:
        return False
    unit_norm = (x[0]**2 - 5*x[1]**2) / F(3)**(2*v)
    return residue(unit_norm,3) == 2


def run(data):
    o, p_cusp, b, c = cusp_model(data)
    assert o == (F(-31,110),F(-17,110)) and p_cusp == (F(-1,2),F(1,2))
    assert min(valuation(k,3) for x in b for k in x) == -3
    assert min(valuation(k,3) for x in c for k in x) == -6
    assert all(valuation(x,3) >= 1 for x in add(o,scale(p_cusp,-1)))
    assert nonsquare_unit_at_three(p_cusp)
    roots = {p:[w for w in range(p) if w*w % p == 5] for p in PRIMES}
    assert all(len(v)==2 for v in roots.values())
    def coordinate_constant(key):
        a,b,m = data["quintic_change"][key]
        return F(a,m),F(b,m)
    B,C,D,f = [read_polynomial(data,k) for k in ("B","C","D","f")]
    a,b0,lam,mu = [coordinate_constant(k) for k in ("a","b","lambda","mu")]
    # Identify the signs of the two poles on the smooth sextic, including
    # the reciprocal chart where z' = v*mu/(b-a)^2 at g=1.
    delta = add(b0,scale(a,-1))
    g_o = mul(lam,o)
    g1 = add(g_o,scale(ONE,-1))
    v_o, v_p = (F(15440,15125),F(-8832,15125)), scale(ONE,-16)
    assert mul(b0,g_o) == a and mul(lam,p_cusp) == ONE
    assert mul(mul(v_o,delta),mu) == mul(mul(g1,g1),g1)
    assert add(mul(D[-1],mul(v_p,mu)),mul(B[-1],mul(delta,delta))) == ZERO
    assert f[0] == D[0] == ONE and B[0] == scale(ONE,-1)
    assert mul(B[-1],B[-1]) == mul(f[-1],mul(D[-1],D[-1]))
    for p in PRIMES:
        assert all(k.denominator%p for x in b+c+B+C+D+f+[o,p_cusp] for k in x)
        for w in roots[p]:
            for unit in (B[-1],D[-1],a,b0,add(a,scale(b0,-1)),lam,mu):
                assert residue(unit[0]+w*unit[1],p) != 0
    generators = [scale(ONE,-1), PHI, scale(ONE,3), W,
                  add(scale(ONE,4),scale(PHI,-1)), add(scale(ONE,3),PHI)]
    survivors=[]
    counts=[0,0,0]
    for exponents in product(range(2),repeat=len(generators)):
        d=ONE
        for bit, g in zip(exponents,generators):
            if bit:
                d=mul(d,g)
        if not nonsquare_unit_at_three(d):
            continue
        counts[0] += 1
        for i,p in enumerate((31,59),1):
            if any(character(d,w,p) not in (character(o,w,p),character(p_cusp,w,p)) for w in roots[p]):
                break
            counts[i] += 1
        else:
            survivors.append(d)
    assert counts == [16,4,2]
    assert set(survivors) == {PHI, scale(PHI,-11)}
    for p in (19,29,41,61):
        for d, cusp in ((PHI,p_cusp),(scale(PHI,-11),o)):
            for w in roots[p]:
                assert character(o,w,p) != character(p_cusp,w,p)
                assert character(d,w,p) == character(cusp,w,p)
    print("At 3 the required unit is nonsquare. Filtering 64 classes at 3, 31, 59 leaves φ and −11φ.")
    print("Above 19, 29, 41 and 61 the two embeddings must both reduce to P, or both to O, respectively.")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model",type=Path,default=(Path(__file__).resolve().parent.parent / "data" / "HyperellipticModel.json"))
    run(json.loads(parser.parse_args().model.read_text()))
