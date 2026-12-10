# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact local check on 2 y^5 = (4 x^3 - 1)/(4 x^3 + 1) at 3."""

from sympy import GF, QQ, Poly, cancel, cyclotomic_poly, symbols


def main():
    rho, u, z, lam = symbols("rho u z lam")
    pi = rho**5
    # ζ₃ = 1+π. Its equation after substitution is Eisenstein at 3.
    ring = QQ[u, z]
    relation = Poly(cyclotomic_poly(3, 1 + pi), rho, domain=ring)
    assert relation.as_expr() == rho**10 + 3*rho**5 + 3
    assert 4 not in {pow(i, 3, 9) for i in range(9)}

    def reduce_at_rho(expr):
        return Poly(cancel(expr), rho, domain=ring).rem(relation, auto=False)

    powered_x = (1 + pi*u)**3
    scaled_y = (rho**3 * z)**5
    sections = u * (u - 1) * (u - 2 - pi)
    tail = (powered_x + 1) * z**5 - sections
    assert reduce_at_rho(powered_x - 1 - pi**3 * sections).is_zero

    def equation(x_cubed, y_fifth):
        return 2*y_fifth * (4*x_cubed + 1) - (4*x_cubed - 1)

    plus = equation(powered_x/4, scaled_y/2)
    minus = scaled_y * equation(-powered_x/4, 1/(2*scaled_y))
    for chart in (plus, minus):
        assert reduce_at_rho(chart - pi**3 * tail).is_zero
    reduced = Poly(tail.subs(rho, 0), u, z, modulus=3)
    assert reduced == Poly(2*z**5 - (u**3-u), u, z, modulus=3)

    # Check the action on the branch polynomial for all h,k and every λ^5=h.
    for h in (1, 2):
        constraint = Poly(lam**5 - h, lam, domain=GF(3)[u])
        for k in range(3):
            image = (u+k) * pow(h, -1, 3)
            cleared = lam**15 * (image**3 - image) - (u**3-u)
            assert Poly(cleared, lam, domain=GF(3)[u]).rem(constraint, auto=False).is_zero
    cyclotomic = Poly(cyclotomic_poly(5, lam), lam, modulus=3)
    assert cyclotomic.gcd(Poly(lam**3 - 1, lam, modulus=3)).degree() == 0
    print("Both charts reduce to 2z^5 = u^3-u at 3.")
    print("All six residue actions preserve the equation for every λ^5=h.")
    print("Every nonidentity fifth root acts nontrivially on both tail coordinates.")


if __name__ == "__main__":
    main()
