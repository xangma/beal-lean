"""Exact checks of the algebra and parity in SquareProductDescent.md."""

from itertools import product


def quadratic_square(scalar, coefficient, radicand):
    return scalar**2 + radicand * coefficient**2, 2 * scalar * coefficient


def check_two_norms():
    # Degree at most four in each of m,n. The 5 x 5 grid certifies the
    # identities by interpolation for each ordered squarefree allocation.
    allocations = [(f, d // f) for d in (1, 2, 3, 6)
                   for f in range(1, d + 1) if d % f == 0]
    assert len(allocations) == 9
    for f, j in allocations:
        d = f * j
        for m, n in product(range(5), repeat=2):
            c, a = f * m**2 + j * n**2, f * m**2 - j * n**2
            b = 2 * m * n
            assert c**2 - a**2 == d * b**2
            assert quadratic_square(f * m, n, d) == (f * c, f * b)
            assert quadratic_square(f * m, n, -d) == (f * a, f * b)
            assert 2 * (c + a) == 4 * f * m**2
            assert 2 * (c - a) == 4 * j * n**2
    print("Both norm factors and signed traces verified for all 9 allocations.")


def check_split_descent():
    for u, v in product(range(5), repeat=2):
        twice_c, twice_b, a = u**2 + v**2, u**2 - v**2, u * v
        assert (u + v) * (u - v) == twice_b
        assert (u + v)**2 == twice_c + 2 * a
        assert (u - v)**2 == twice_c - 2 * a
        assert (u + v)**4 - (u - v)**4 == 8 * u * v * (u**2 + v**2)
    for u, v in product((1, 3), repeat=2):
        assert sorted(((u + v) % 4, (u - v) % 4)) == [0, 2]
    print("Split identities verified by interpolation and both dyadic allocations checked.")


def check_eisenstein_units():
    # In the basis 1, omega with omega² = -1-omega, reduce the six units.
    units = {(1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, 1)}
    assert {(x % 2, y % 2) for x, y in units} == {(1, 0), (0, 1), (1, 1)}
    assert {(x, y) for x, y in units if (x % 2, y % 2) == (1, 0)} == {(1, 0), (-1, 0)}
    for x, y in units:
        cube = x**3 - 3 * x * y**2 + y**3, 3 * x * y * (x - y)
        assert tuple(z % 2 for z in cube) == (1, 0)
    print("At d=s=3 the Eisenstein unit kernel modulo two is exactly {1,-1}.")


def check_nonsplit_control():
    assert 7**2 + 2**5 == 3**4
    for sign in (-1, 1):
        assert quadratic_square(1, sign * 2, 2) == (9, sign * 4)
        first_square = quadratic_square(1, sign, -2)
        assert quadratic_square(*first_square, -2) == (-7, -sign * 4)
    # The quotient (9+4 sqrt(2))/(9-4 sqrt(2)) has nonzero irrational part.
    assert 9**2 - 2 * 4**2 == 49
    assert quadratic_square(9, 4, 2) == (113, 72)
    print("The two-power control 49 + 32 = 81 has the stated generators and irrational ratio.")


if __name__ == "__main__":
    check_two_norms()
    check_split_descent()
    check_eisenstein_units()
    check_nonsplit_control()
