# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Certify both monodromy generators by rigorous root continuation."""
import argparse
import json
from collections import deque
from functools import lru_cache
from pathlib import Path

from flint import acb, acb_poly, arb, ctx


DEGREE = 12
IDENTITY = tuple(range(DEGREE))
BASE = 0.5 + 0j
LOOPS = ((BASE, 0.5j, -0.5, -0.5j, BASE), (BASE, 1-0.5j, 1.5, 1+0.5j, BASE))


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def compose(left, right):
    return tuple(left[v] for v in right)


def inverse(permutation):
    return tuple(permutation.index(i) for i in range(len(permutation)))


def relabelings(source, target):
    """Equivariant bijections, propagated from each possible image of sheet 0."""
    matches = []
    sheets = range(len(source[0]))
    for y in sheets:
        mapping = {0:y}
        queue = deque([0])
        valid = True
        while queue and valid:
            x = queue.popleft()
            for a,b in zip(source,target,strict=True):
                z, t = a[x], b[mapping[x]]
                if z in mapping:
                    if mapping[z] != t:
                        valid = False
                        break
                else:
                    mapping[z] = t
                    queue.append(z)
        if valid and len(set(mapping.values())) == len(sheets):
            matches.append(tuple(mapping[x] for x in sheets))
    return matches


def frey_pair(u, prime=11):
    # Finite slopes are 0,...,prime-1 and index prime denotes infinity.
    zero = tuple(prime if (x+u)%prime == 0 else -pow(x+u,-1,prime)%prime
                 for x in range(prime)) + (0,)
    unipotent = tuple((x-1-u)%prime for x in range(prime)) + (prime,)
    return zero, inverse(compose(zero,unipotent))


def point(z):
    return acb(z.real,z.imag)


def certify_embedding(model, sign):
    w = sign*arb(5).sqrt()
    def read(key):
        data = model[key]
        return acb_poly([(a+b*w)/data["denominator"] for a,b in data["coefficients"]])
    bpoly, cpoly = read("B"),read("C")
    xpoly = acb_poly([0,1])

    @lru_cache(maxsize=None)
    def roots(z):
        s=point(z)
        f=4050*s*s*xpoly + s*bpoly + cpoly
        isolated = f.roots(tol=1e-23,maxprec=384)
        check(f.degree()==DEGREE and len(isolated)==DEGREE,"incomplete fibre")
        return isolated

    @lru_cache(maxsize=None)
    def disks(z):
        s=point(z)
        rr=roots(z)
        leading=(s*bpoly[12]+cpoly[12]).abs_lower()
        slope=bpoly+8100*s*xpoly
        result=[]
        for j, root in enumerate(rr):
            center=root.mid()
            distances=[(center-v).abs_lower() for k,v in enumerate(rr) if k!=j]
            # A float proposes a radius. The following ball inequalities certify it.
            radius=arb(min(float(d) for d in distances)/4)
            own_error=(root-center).abs_upper()
            check(own_error < radius and all(d>2*radius for d in distances),"unseparated roots")
            lower=leading*(radius-own_error)
            for d in distances:
                lower*=d-radius
            # Bound B(c+U)+8100*s*(c+U) on |U|=radius, using its translated coefficients.
            bound=arb(0)
            for coeff in reversed(list(slope(acb_poly([center,1])))):
                bound=bound*radius+coeff.abs_upper()
            result.append((center,radius,lower,bound,4050*(center.abs_upper()+radius)))
        for j,(center,radius,*_) in enumerate(result):
            check(all((center-c).abs_lower()>radius+r for c,r,*_ in result[:j]),"overlapping disks")
        return result

    segments=0
    def follow(a,b,depth=0):
        nonlocal segments
        m=(a+b)/2
        check(2*point(m)==point(a)+point(b),"inexact dyadic midpoint")
        h=(point(b)-point(m)).abs_upper()
        data=disks(m)
        if all(lower>h*(bound+h*quadratic) for _,_,lower,bound,quadratic in data):
            ends=[]
            for v in (a,b):
                labels=[]
                for root in roots(v):
                    inside=[j for j,(c,r,*_) in enumerate(data) if (root-c).abs_upper()<r]
                    if len(inside)!=1:
                        break
                    labels.append(inside[0])
                if len(set(labels))!=DEGREE:
                    break
                ends.append(labels)
            if len(ends)==2:
                segments+=1
                left,right=ends
                return tuple(right.index(i) for i in left)
        check(depth<22,"continuation failed to certify a segment")
        left=follow(a,m,depth+1)
        right=follow(m,b,depth+1)
        return compose(right,left)

    # The base-fibre labels use a strictly ordered real linear projection.
    rr=roots(BASE)
    keys=[r.real+r.imag/8 for r in rr]
    order=sorted(IDENTITY,key=lambda i:float(keys[i]))
    check(all(keys[i]<keys[j] for i,j in zip(order,order[1:])),"ambiguous base labels")
    pair=[]
    for path in LOOPS:
        perm=IDENTITY
        for a,b in zip(path,path[1:]):
            perm=compose(follow(a,b),perm)
        pair.append(tuple(order.index(perm[j]) for j in order))
    return tuple(pair),segments


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model",type=Path,default=(Path(__file__).resolve().parent.parent / "data" / "HyperellipticModel.json"))
    model=json.loads(parser.parse_args().model.read_text())
    check(model["field"]=="w^2 = 5","unexpected coefficient field")
    ctx.prec=160
    for sign,expected in ((1,3),(-1,7)):
        pair,segments=certify_embedding(model,sign)
        answer={u:relabelings(pair,frey_pair(u)) for u in (3,7)}
        check(len(answer[expected])==1 and not answer[10-expected],"unexpected Frey triple")
        check(relabelings(pair,pair)==[IDENTITY],"nontrivial deck transformation")
        print(f"w sign {sign:+}, certified segments {segments}, s=0 and s=1 permutations {pair}")
        print(f"Unique relabeling to D_{expected},W: {answer[expected][0]}. Trivial centralizer.")


if __name__=="__main__":
    main()
