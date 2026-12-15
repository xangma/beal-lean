"""Check the transition identities on relaxed simultaneous divisor grids."""
from collections import Counter
from math import gcd, prod

from verify_neighbor_carries import direct, factors


def depth(n, p):
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def check(O, start, steps, sign, stats):
    X,Y,H = O
    end = tuple(x*y for x,y in zip(start,steps))
    d = prod(steps)
    old = direct(X,Y,*start,sign)
    q = d*old[2]//H
    new = direct(X,Y,*end,sign)
    same = []
    for i,step in enumerate(steps):
        prev = direct(X,Y,*(x//step if i == j else x for j,x in enumerate(end)),sign)
        same.append(prev == tuple(d//step*x for x in old))
        assert step*prev[2]//H == q % step
    assert all(same) == (q < min(steps))
    if not all(same) or not q:
        return
    stats['transitions'] += 1
    assert min(old+new) > 0 and new == tuple(d*x-q*z for x,z in zip(old,O))
    g,G = gcd(*old),gcd(*new)
    delta = gcd(d*g,q)
    M,Q = d*g//delta,q//delta
    L = prod(start)//g
    U = [x//g for x in old]
    E = gcd(L,*(M*x-Q*z for x,z in zip(U,O)))
    assert G == delta*E and gcd(E,M*Q) == 1
    stats['extra'] += E > 1
    R = [a//gcd(a,G) for a in end]
    assert prod(R) == M*(L//E)
    cost = 1
    for i,(a,z,x,b) in enumerate(zip(end,O,new,R)):
        Mi = gcd(M,a)
        assert b % Mi == 0 and Mi*delta >= steps[i] and Mi > 1
        assert gcd(x//G,z) == b and b >= steps[i]//gcd(steps[i],q)
        for p,h in factors(a).items():
            t,v = depth(d*g,p),depth(q,p)
            loss = min(t,v)
            if t == v:
                j = (i+1)%3
                loss += min(h-t,depth(M*U[j]-Q*O[j],p))
            assert depth(b,p) == h-loss
            cost *= p**min(t,h%3)
        assert (E*(x//G)+Q*z) % (M//Mi) == 0
    if all(all(v % 3 == 0 for v in factors(b).values()) for b in R):
        stats['cube_diagonals'] += 1
        assert q % cost == 0
        for z,a in zip(O,end):
            modulus = M//gcd(M,a)
            if (-Q*z*pow(E,-1,modulus)) % modulus not in {
                    pow(t,3,modulus) for t in range(modulus)}:
                stats['cube_blocked'] += 1
                break


def main():
    stats = Counter()
    for start,steps in [((6,5,7),(6,5,7)), ((6,5,7),(6,25,7)),
                        ((12,7,5),(12,7,5)), ((36,25,49),(6,5,7))]:
        a,b,c = [x*y for x,y in zip(start,steps)]
        for t in range(1,101):
            X = a*a*t
            for z in range(100):
                Y = b*b*((-X*pow(b*b,-1,c*c))%(c*c)+z*c*c)
                if gcd(X,Y) != 1:
                    continue
                stats['seeds'] += 1
                for sign in [1,-1]:
                    check((X,Y,X+Y),start,steps,sign,stats)
    print(stats)


if __name__ == '__main__':
    main()
