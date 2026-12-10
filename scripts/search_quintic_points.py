"""Enumerate K-points with bounded coefficients in u=(a+bφ)/d and compute their s-images."""
if not __debug__:
    raise RuntimeError("These checks require Python assertions. Run without optimization.")

import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

from verify_cusp_classes import ONE, ZERO, add, div, mul, read_polynomial, scale

SPLIT_PRIMES = (19,29,31,41,59,61,71,79,89,101,109,131,139,149)


def integral_product(c, d):
    """Product in the integral basis 1, φ."""
    a,b = c
    h,k = d
    return a*h+b*k, a*k+b*h+b*k


def square_root(a,b):
    """Return one integral square root of a+bφ when one exists."""
    norm = a*a+a*b-b*b
    if norm < 0 or isqrt(norm)**2 != norm:
        return None
    trace = 2*a+b
    for n in {isqrt(norm),-isqrt(norm)}:
        left,right = trace-2*n,trace+2*n
        if left < 0 or right < 0 or left % 5:
            continue
        t,h = isqrt(left//5),isqrt(right)
        if left != 5*t*t or right != h*h:
            continue
        for j in (h,-h):
            if (j-t) % 2 == 0:
                s=(j-t)//2
                if integral_product((s,t),(s,t)) == (a,b):
                    return s,t
    return None


def residue_filter(p, height, coeffs):
    phi = next(t for t in range(p) if (t*t-t-1) % p == 0)
    squares = {v*v%p for v in range(p)}
    sets = []
    for r in (phi, (1-phi)%p):
        ys = [v for v in range(p)
              if sum((a+b*r)*pow(v,i,p) for i,(a,b) in enumerate(coeffs)) % p in squares]
        sets.append((r,ys))
    width = 2*height+1
    residues = [sum(1<<j for j in range((i+height)%p,width,p)) for i in range(p)]
    allbits = (1<<width)-1

    @lru_cache(maxsize=None)
    def allowed(b,d):
        if d == 0:
            return allbits
        bits=allbits
        for r,ys in sets:
            current=0
            for v in ys:
                current |= residues[(d*v-b*r)%p]
            bits &= current
        return bits
    return allowed


def bounded_coordinates(height, data):
    q = read_polynomial(data,"quintic")
    # Convert from the model's basis 1,√5 to 1,φ.
    coeffs = [(a-b,2*b) for a,b in q]
    assert all(v.denominator==1 for c in coeffs for v in c)
    coeffs = [tuple(map(int,c)) for c in coeffs]
    filters = [(p,residue_filter(p,height,coeffs)) for p in SPLIT_PRIMES]
    allbits = (1<<(2*height+1))-1
    exact = 0
    found = []
    for d in range(1,height+1):
        reduced_d = [(p,f,d%p) for p,f in filters]
        for b in range(-height,height+1):
            bits=allbits
            for p,f,k in reduced_d:
                bits &= f(b%p,k)
                if not bits:
                    break
            while bits:
                bit=bits&-bits
                bits ^= bit
                a = bit.bit_length()-1-height
                if gcd(gcd(a,b),d) != 1:
                    continue
                exact += 1
                v=(0,0)
                # d^6 times the quintic at u is integral, and is a square
                # in K iff it is the square of an algebraic integer.
                for i in reversed(range(len(coeffs))):
                    x,y=integral_product(v,(a,b))
                    c,e=coeffs[i]
                    v=x+c*d**(6-i), y+e*d**(6-i)
                root=square_root(*v)
                if root is not None:
                    found.append(((a,b,d),root))
    return exact,found


def evaluate(coeffs, x):
    out=ZERO
    for a in reversed(coeffs):
        out=add(mul(out,x),a)
    return out


def s_image(data,u,v):
    bpoly,cpoly,dpoly = (read_polynomial(data,k) for k in ("B","C","D"))
    def const(k):
        a,b,m = data["quintic_change"][k]
        return F(a,m), F(b,m)
    a,b,lam,mu = (const(k) for k in ("a","b","lambda","mu"))
    delta = add(b,scale(a,-1))
    if u is None:
        x,z=b,ZERO
    else:
        assert mul(v,v) == evaluate(read_polynomial(data,"quintic"),u)
        g=mul(lam,u)
        g1=add(g,scale(ONE,-1))
        if g1==ZERO:
            finite=div(mul(div(bpoly[-1],dpoly[-1]),mul(delta,delta)),mu)
            assert v==finite or v==scale(finite,-1)
            return scale(div(cpoly[-1],bpoly[-1]),-1) if v==finite else None
        x=div(add(mul(b,g),scale(a,-1)),g1)
        z=div(mul(mul(v,delta),mu),mul(mul(g1,g1),g1))
    if x==ZERO:
        assert z==ONE or z==scale(ONE,-1)
        return None if z==ONE else cpoly[0]
    return div(add(mul(evaluate(dpoly,x),z),scale(evaluate(bpoly,x),-1)),scale(x,8100))


def count_reduced(h):
    mobius=[0]*(h+1)
    mobius[1]=1
    for k in range(1,h+1):
        for j in range(2*k,h+1,k):
            mobius[j]-=mobius[k]
    return sum(mobius[k]*(2*(h//k)+1)**2*(h//k) for k in range(1,h+1))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--height",type=int,required=True)
    parser.add_argument("--model",type=Path,default=(Path(__file__).resolve().parent.parent / "data" / "HyperellipticModel.json"))
    args=parser.parse_args()
    if args.height<1:
        parser.error("height must be positive")
    data=json.loads(args.model.read_text())
    exact,found=bounded_coordinates(args.height,data)
    def basis(a,b,d):
        return F(2*a+b,2*d),F(b,2*d)
    images=[s_image(data,None,None)]
    print("u=∞, s =",images[0])
    for (a,b,d),(c,e) in found:
        u=basis(a,b,d)
        v=basis(c,e,d**3)
        for point in sorted({v,scale(v,-1)}):
            result=s_image(data,u,point)
            print("u =", (a,b,d),"v =",point,"s =",result)
            images.append(result)
    print(f"{count_reduced(args.height)} reduced affine coordinates; {exact} exact square tests; "
          f"{len(images)} points including infinity; "
          f"{sum(s is not None and s[1]==0 and 0<s[0]<1 for s in images)} map to negative rational t.")


if __name__=="__main__":
    main()
