"""Check paired local classes and two relaxed crossing certificates."""
from itertools import product
from math import gcd, lcm, prod

from verify_incoming_carries import depth
from verify_neighbor_carries import direct, factors, prime


def labels(n):
    m = gcd(*factors(n).values())
    return {e for e in range(3, m+1) if m % e == 0 and (e == 4 or e % 2 and prime(e))}


def local(z, e, p, a):
    modulus = p**a
    assert z % p
    if p == 2:
        return e % 2 == 1 or z % min(modulus, 16) == 1
    order = modulus//p*(p-1)
    return pow(z, order//gcd(order,e), modulus) == 1


def joint(z, e, f, sign, p, a):
    if sign < 0 and e == f == 4 and not local(-1, 4, p, a):
        return False
    if sign < 0 and f == 4:
        z = -z
    return local(z, lcm(e,f), p, a)


def exhaust():
    tests = 0
    choices = (3,4,5,7,11,13)
    for p in range(2,513):
        if not prime(p):
            continue
        a = 1
        while p**a <= 512:
            m = p**a
            units = [z for z in range(m) if z % p]
            powers = {e: {pow(z,e,m) for z in units} for e in choices}
            for z,e,f,sign in product(units,choices,choices,(1,-1)):
                expected = z in powers[e] and sign*z % m in powers[f]
                assert joint(z,e,f,sign,p,a) == expected
                tests += 1
            a += 1
    print(tests, "paired local tests")


def crossing(X,Y,start,steps,sign):
    O = X,Y,X+Y
    S = tuple(x*y for x,y in zip(start,steps))
    assert gcd(X,Y) == 1 and all(z % (s*s) == 0 for z,s in zip(O,S))
    d = prod(steps)
    old = direct(X,Y,*start,sign)
    new = direct(X,Y,*S,sign)
    q = d*old[2]//O[2]
    assert 0 < q < min(steps) and min(old+new) > 0
    for i,step in enumerate(steps):
        prev = direct(X,Y,*(s//step if i == j else s for j,s in enumerate(S)),sign)
        assert prev == tuple(d//step*x for x in old)
        assert step*prev[2]//O[2] == q
    assert new == tuple(d*x-q*z for x,z in zip(old,O))
    g = gcd(*old)
    delta = gcd(d*g,q)
    M,Q = d*g//delta,q//delta
    E = gcd(prod(start)//g,*(M*(x//g)-Q*z for x,z in zip(old,O)))
    assert gcd(*new) == delta*E and gcd(M*Q,E) == 1
    U = tuple(x//(delta*E) for x in new)
    R = tuple(gcd(x,z) for x,z in zip(U,O))
    parts = tuple(gcd(M,s) for s in S)
    assert prod(parts) == M and all(m > 1 and r % m == 0 for m,r in zip(parts,R))
    choices = list(product(*map(labels,R)))
    assert choices
    for es in choices:
        cost = prod(p**min(depth(d*g,p),h%e)
                    for s,e in zip(S,es) for p,h in factors(s).items())
        assert q % cost == 0
        for i,(j,k) in enumerate(((1,2),(0,2),(0,1))):
            m = parts[i]
            z = -Q*O[j]*pow(E,-1,m) % m
            sigma = -1 if i == 2 else 1
            assert U[j] % m == z and U[k] % m == sigma*z % m
            assert all(joint(z,es[j],es[k],sigma,p,a) for p,a in factors(m).items())
    print("q,delta,M,Q,E", (q,delta,M,Q,E), "R", R, "passing", sorted(choices))
    return U[0]//R[0], parts, E


if __name__ == '__main__':
    exhaust()
    r,s,u,w = 37,130447,7,3406513879
    assert all(prime(t) for t in (r,s,u))
    X,Y = 3**r,5**s
    assert (X+Y-2**u) % 30 == 0 and depth(X+Y,23) == 1
    f,parts,E = crossing(X,Y,(3**14,5**3,4),(3,5,2),1)
    assert parts == (3,5,2) and E == 1
    assert f == 10*w-3**22 and depth(f,7) == 1
    X,Y = 800243712,172342490663
    f,parts,E = crossing(X,Y,(144,49,25),(12,7,5),1)
    assert parts == (3,7,5) and E == 2
    assert not local(-X,3,7,1) and 60**3 < f == 222349 < 61**3
