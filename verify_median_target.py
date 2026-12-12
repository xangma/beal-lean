"""Finite checks for MedianTarget.md. No search over three-power signatures."""

from itertools import product


def depth(n):
    assert n
    return (n & -n).bit_length()-1


def unit(n):
    return n >> depth(n)


def dyadic():
    # Quartic: prescribe the deep factor and recover the other from their sum.
    # Cover every odd residue of u and the deep unit modulo 8.
    cases = 0
    for k, u, w in product(range(17, 25), range(1, 8, 2), range(1, 8, 2)):
        deep = w << (k-1)
        shallow = 2*u*u-deep
        for plus, minus in ((deep, shallow), (shallow, deep)):
            a, c = 4*u, 2*plus
            c4 = 16*(a*a - 3*c)
            c6 = -(4*a)**3 + 36*(4*a)*(2*c)
            delta = 16*c*c*(a*a-4*c)
            assert delta == 512*plus*plus*minus
            vals = depth(c4), depth(c6), depth(delta), 3*depth(c4)-depth(delta)
            if plus == deep:
                assert vals == (8, 12, 2*k+8, 16-2*k)
                assert (-unit(c4)*pow(unit(c6), -1, 8)) % 8 == u
            else:
                assert vals == (6, 9, k+10, 8-k)
            cases += 1
    # Mixed: the discriminant depth is realized by x=-1, a=b=1.
    for k in range(17, 25):
        classes = set()
        for sign in (-1, 1):
            y = sign * (1+(1 << (k-1)))
            c4, c6, delta = 144, -1728*y, -1728*(y*y-1)
            assert 3*depth(c4)-depth(delta) == 6-k
            classes.add((-unit(c4)*pow(unit(c6), -1, 4)) % 4)
        assert classes == {1, 3}
    print(f"{cases} quartic factor choices and both mixed signs at depths 17 through 24")


def placements():
    # Index 0 is even. These are abstract flags, not candidate equalities.
    flags = list(product((False, True), repeat=3))
    total = permitted = 0
    for large, trace, three, p3, p4 in product(flags, flags, range(4), flags, flags):
        if sum(large) < 2:
            continue
        total += 1
        both = [a and b for a, b in zip(p3, p4)]
        # Impose both orientations on every large term and the label test
        # on a large odd term missing all bounded odd primes.
        legal = True
        for i in range(3):
            if large[i]:
                if i and not trace[i] and i != three:
                    legal &= both[i]
                for j in range(3):
                    if i != j:
                        if trace[i]:
                            legal &= p3[j]
                        if trace[i] or i == three:
                            legal &= p4[j]
        if not legal:
            continue
        permitted += 1
        assert sum(trace) < 2 or sum(both) >= 2
        assert sum(trace) < 3 or all(both)
        if sum(both) <= 1:
            assert not any(a and b for a, b in zip(large, trace))
            if large[1] and large[2]:
                assert three in (1, 2) and both[3-three]
                assert p4[0] and not p3[0]
    print(f"{total} flag combinations with a large pair, {permitted} pass the imposed rules")


if __name__ == "__main__":
    dyadic()
    placements()
