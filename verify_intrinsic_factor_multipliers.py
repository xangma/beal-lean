"""Maximal-order factor valuations and one exact congruence replay of the Pell family."""

from fractions import Fraction
from math import gcd, isqrt, lcm

from cypari import pari


def valuation(n, prime):
    assert n != 0
    depth = 0
    while n % prime == 0:
        depth += 1
        n //= prime
    return depth


def check_three_ratios(terms):
    assert terms[0] + terms[1] == terms[2] and gcd(*terms) == 1
    parts = [int(pari.core(n)) for n in terms]
    roots = [isqrt(n // d) for d, n in zip(parts, terms)]
    signed = [parts[0], parts[1], -parts[2]]
    primes = [int(prime) for prime in pari.factor(2 * terms[0]*terms[1]*terms[2])[0]]
    x = pari("x")
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        radicand = -signed[j] * signed[k]
        split = radicand == 1
        if split:
            root = 1
        else:
            polynomial = x**2 - radicand
            field = pari.nfinit(polynomial)
            root = pari.Mod(x, polynomial)
        plus = signed[j]*roots[j] + root*roots[k]
        minus = signed[j]*roots[j] - root*roots[k]
        ratio = Fraction(plus, minus) if split else plus / minus
        assert plus*minus == -signed[j] * signed[i] * roots[i]**2
        for prime in primes:
            n = valuation(terms[i], prime)
            if n:
                least = int(prime == 2)
                expected = [least, n-least]
            elif parts[j] % prime == 0:
                expected = [1, 1]
            else:
                expected = [0, 0]
            if split:
                assert sorted([valuation(plus, prime), valuation(minus, prime)]) == expected
                assert abs(valuation(ratio.numerator, prime)
                           - valuation(ratio.denominator, prime)) == expected[1]-expected[0]
                continue
            local_primes = field.idealprimedec(prime)
            depths = []
            for place in local_primes:
                vp = int(field.idealval(plus, place))
                vm = int(field.idealval(minus, place))
                assert sorted([vp, vm]) == expected
                depths.append(int(field.idealval(ratio, place)))
                if n:
                    assert (int(place[2]), int(place[3])) == (1, 1)
                else:
                    for sign, companion in ((1, j), (-1, k)):
                        full = 2*(prime == 2) + valuation(terms[companion], prime)
                        assert 2*field.idealval(ratio + sign, place) == place[2]*full
            if n:
                diff = expected[1]-expected[0]
                assert sorted(depths) == [-diff, diff]
            else:
                assert set(depths) == {0}


def multiply(left, right, modulus):
    a, b = left
    c, d = right
    return (a*c + 17*b*d) % modulus, (a*d+b*c) % modulus


def power(pair, index, modulus):
    result = (1, 0)
    while index:
        if index % 2:
            result = multiply(result, pair, modulus)
        pair = multiply(pair, pair, modulus)
        index //= 2
    return result


def coordinates(k, p, modulus):
    return multiply(power((33, 8), k, modulus), power((8, 3), p, modulus), modulus)


def lift_coordinate(p, prime, index, depth, k, step, start):
    """Set consecutive valuation digits until the first required nonzero digit."""
    for n in range(start, depth+1):
        modulus = prime**(n+1)
        zero_digits = [j for j in range(prime)
                       if coordinates(k+j*step, p, modulus)[index] == 0]
        assert len(zero_digits) == 1
        digit = zero_digits[0] if n < depth else (zero_digits[0]+1) % prime
        k += digit * step
        step *= prime
    return k, step


def combine(congruences):
    """CRT for pairwise coprime moduli."""
    value, period = 0, 1
    for residue, modulus in congruences:
        digit = (residue-value) * pow(period, -1, modulus) % modulus
        value += period * digit
        period *= modulus
    return value


def check_height_correction():
    # 9+23=2^5. The chosen dyadic prime in Q(√−23) has order three.
    x = pari("x")
    class_numbers = []
    for d in (46, 2, -23):
        field = pari.bnfinit(x**2-d, 1)
        assert field.bnfcertify() == 1
        class_numbers.append(int(field.bnf_get_no()))
    h = lcm(*class_numbers)
    assert class_numbers[-1] == 3
    t = pari.Mod(x, x**2+23)
    pi = (3+t)/2
    places = field.idealprimedec(2)
    depths = sorted(int(field.idealval(pi, place)) for place in places)
    assert depths == [0, 3]
    selected = next(place for place in places if field.idealval(pi, place) == 3)
    assert any(field.bnfisprincipal(selected, 0))
    ratio = (3+t)/(3-t)
    oriented = (pi / ((3-t)/2))**(h//3)
    assert ratio**(2*h) == oriented**(-4) * (oriented**2)**5
    print("9+23=2^5: both dyadic places and the class-number correction agree.")


def check_pell_control():
    class_numbers = []
    for d in (17, 1513, -89):
        field = pari.bnfinit(pari("x")**2-d, 1)
        assert field.bnfcertify() == 1
        class_numbers.append(int(field.bnf_get_no()))
    assert class_numbers == [1, 2, 12]
    m = 2*lcm(*class_numbers)
    p, r, s = 223, 227, 229
    assert all(pari.isprime(n) for n in (p, r, s, 89, 163))
    assert p % 68 == 19 and 4*m % p != 0
    # Evaluate the normalized generator once in the actual maximal order.
    x = pari("x")
    t17 = pari.Mod(x, x**2-17)
    field = pari.bnfinit(x**2-17, 1)
    unit, delta = 4+t17, 8+3*t17
    assert abs(int(field.bnfisunit(unit)[0])) == 1
    assert sorted(int(field.idealval(delta, place))
                  for place in field.idealprimedec(89)) == [0, 1]
    ratio_at_one = (unit**2 * delta**p) / ((4-t17)**2 * (8-3*t17)**p)
    beta = (delta / (8-3*t17))**m
    assert ratio_at_one**m == unit**(4*m) * beta**p
    j, t = r, (s-1)//2
    residue2, modulus2 = lift_coordinate(p, 2, 0, j, 1, 2, 4)
    residue17, modulus17 = lift_coordinate(p, 17, 1, t, 0, 1, 0)
    period = lcm(p-1, 3, 82*163)
    assert period % 4 == 2 and gcd(period, p*17) == 1
    assert residue2 % 2 == p % 2
    target = (p-1)//2
    k = combine([(residue2, modulus2), (residue17, modulus17),
                 (p, period//2), (target*pow(4*m, -1, p), p)])
    assert k % period == p % period and 4*m*k % p == target
    # The indices and full coordinates may be huge. These residues certify exact depths.
    coordinate_depths = {}
    for prime, index, depth in ((2, 0, j), (17, 1, t), (3, 0, 1), (163, 1, 1)):
        modulus = prime**(depth+1)
        y, z = coordinates(k, p, modulus)
        coordinate_depths[prime] = valuation((y, z)[index], prime)
        assert coordinate_depths[prime] == depth
        assert (y*y-17*z*z+pow(89, p, modulus)) % modulus == 0
    assert 2 * coordinate_depths[3] == 2
    assert gcd(1 + 2 * coordinate_depths[17], 2 * coordinate_depths[163]) == 1
    assert coordinates(k, p, p) == (672 % p, 163 % p)
    assert gcd(*coordinates(k, p, 89), 89) == 1
    print(f"PARI {pari('version()')}: certified class numbers {class_numbers}, m={m}.")
    print(f"p={p}, unit residue {target}: v2(y)={j}, v17(z)={t}, v3(y)=v163(z)=1.")
    print(f"Proposed labels {r},{s} pass at 2,17,89,{p}.")
    print("The maximal exponents of y² and 17z² are 2 and 1, respectively.")


if __name__ == "__main__":
    for triple in ((8, 17, 25), (17, 8, 25), (9, 7, 16), (25, 7, 32), (16, 9, 25)):
        check_three_ratios(triple)
    print("Checked all three ideals, including split rational signs and both places above 2, on five primitive sums.")
    check_height_correction()
    check_pell_control()
