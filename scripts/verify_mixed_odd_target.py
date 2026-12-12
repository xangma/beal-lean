"""Exact finite checks for the growth tests in MixedOddTarget.md (Python 3.10+)."""

from itertools import product


def status(depths):
    """All large-prime depths are unrestricted, positive and read modulo 12."""
    square, cube, fourth = (all(v % d == 0 for v in depths) for d in (2, 3, 4))
    no_two = all(v % 4 != 2 for v in depths)
    assert fourth == (square and no_two)
    return square, cube, fourth, no_two


def compare(t, u, v):
    # t = 0, 1, 2 means no small odd prime, 3 only, or a small prime >= 5.
    quartic = bool(t) and u[0] and v[0] and (u[3] or v[3])
    mixed = t == 2 and ((u[1] and v[0]) or (v[1] and u[0]))
    covered = any(y[0] and ((bool(t) and x[2]) or (t == 2 and x[1]))
                  for x, y in ((u, v), (v, u)))
    assert covered == (quartic or mixed)
    if u[0] and v[0]:
        assert (not covered) == ((not t or (not u[2] and not v[2])) and
                                 (t < 2 or (not u[1] and not v[1])))
    return covered


def check_both():
    # A set of residue classes suffices regardless of repetitions or support size.
    states = {status([i+1 for i in range(12) if mask >> i & 1])
              for mask in range(1 << 12)}
    checked = 0
    for even, one, two in product(states, repeat=3):
        for t, s in product(range(3), repeat=2):
            if t == s == 1:  # 3 cannot occur on both odd terms
                continue
            left = compare(t, even, two)
            right = compare(s, even, one)
            checked += 1
            if all(w[0] for w in (even, one, two)) and t == s == 2:
                def neither(w):
                    return not w[1] and not w[2]
                assert (not left and not right) == all(neither(w) for w in (even, one, two))
    print(f"4096 depth masks, {len(states)} statuses, {checked} two-target tests")


def check_controls():
    # The Hensel inputs for the two genuine companions. Both signs, every
    # nonzero square U, and every unit exponent j modulo the residue order.
    for q in (5, 13):
        units = range(1, q)
        squares = {u*u % q for u in units}
        for sign in (-1, 1):
            assert {sign*u % q for u in squares} == squares
        for j in units:
            if j % 2 and (q == 5 or j % 3):
                assert {pow(v, 2*j, q) for v in units} == squares
    # No odd-class pair among 1 and 3 apart from (1,1) satisfies the
    # required real placement modulo 8 and disjoint support at 3.
    compatible = {(u, v) for u, v in product((1, 3), repeat=2)
                  if (u, v) != (3, 3) and (u == v or (u+v) % 8 == 0)}
    assert compatible == {(1, 1)}
    print("Both signs on nonzero squares at 5,13 and the disjoint odd classes modulo 8 checked")


if __name__ == "__main__":
    check_both()
    check_controls()
