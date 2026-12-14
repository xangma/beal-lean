"""Exact checks for the quotient trace obstruction, with local controls only."""
from fractions import Fraction as Q
from itertools import product
from math import prod

# The homogeneous identity has individual degrees at most six.
for x, y, z in product(range(7), repeat=3):
    S, E, N = x+y+z, x*y+y*z+z*x, x*y*z
    assert prod([x*x-y*z, y*y-z*x, z*z-x*y]) == S**3*N-E**3
print("Trace identity verified by a 7 x 7 x 7 interpolation grid")

P = 8388607
assert P % 9 == 4 and all((x**3-sign*4) % 9 for x in range(9) for sign in (-1, 1))
t = Q(1, 100)
assert 3/(1+t)-3*t*t/(1-t**3) > 0 and 3/(1-t)+3*t*t/(1-t**3) < 4
delta = Q(4, 23)*2*t
assert delta < Q(4, 1000)
# exp(x) <= 1/(1-x) for 0 <= x < 1.
assert 4/(1-delta) < 5 and 1+1/(1-delta/2) < Q(201, 100)
assert Q(5, 23)*Q(201, 100)**2*(1+t**3) < 1
assert 23*(1-Q(1, 5))/6-1 == Q(31, 15)
assert 23*(1-Q(19, 46))/6-1 == Q(5, 4)
assert 23*(1-Q(11, 23)) == 12 and Q(23, 6)-1 == Q(17, 6)
assert Q(46, 19) > Q(23, 11)
print("Real bounds and gap constants verified")

# At 19 all three linear places occur. Construct local V with Z=19
# for h=P. This checks matching of ideals, without global points.
q, h = 19, P
roots = [i for i in range(q) if (i**3-P) % q == 0]
assert roots == [10, 13, 15]


def lift(x, target):
    for k in range(1, 24):
        x, = [y for j in range(q) if ((y := x+j*q**k)**3-target) % q**(k+1) == 0]
    return x


theta = [lift(i, P) for i in roots]
values = [lift(-i*h**23 % q, q**23-P*h**69) for i in roots]
for i, V in enumerate(values):
    assert (V**3+P*h**69-q**23) % q**24 == 0
    for j, a in enumerate(theta):
        f = V+h**23*a
        assert f % q**24 != 0
        assert (f % q**23 == 0) == (i == j)
        assert (f % q == 0) == (i == j)
        assert (h**23*(values[j]-V) % q == 0) == (i == j)
print("Nine matched and unmatched local choices checked modulo 19^24")
