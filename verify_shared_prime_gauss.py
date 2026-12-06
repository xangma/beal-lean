"""Exact controls for the quadratic factors in SharedPrimeGauss.md."""

from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def corrected_cofactor():
    p, s, b = 7, 5, 3
    a = b + 2**s * p ** (2*s - 1)
    diff = a**p - b**p
    cofactor, rem = divmod(diff, a - b)
    assert rem == 0 and gcd(a, b) == 1 and p*(a - b) == (2*p*p)**s
    corrected, rem = divmod(cofactor, p)
    assert rem == 0 and corrected % p and corrected % 8 == 1
    assert isqrt(corrected)**2 != corrected

    # Witnesses on both complete moduli of the corrected fifth-power tests.
    assert pow(1998593548, s, a*b) == p
    odd_sum = (a + b)//2
    assert odd_sum % 2 and pow(209779862, s, odd_sum) == 2**(p-1)*p**p % odd_sum
    assert a % 17 == 0 and pow(p, 8, 17) == 16

    # Write g=G/rho in the integral basis 1, (1+sqrt(-7))/2.
    # 2g = A + B sqrt(-7), with rho = -sqrt(-7).
    trace = a*b*(a + b)
    coefficient = (a - b)//p * (2*a*a + 3*a*b + 2*b*b)
    constant, rem = divmod(trace - coefficient, 2)
    assert rem == 0 and (constant % 8, coefficient % 8) == (3, 0)
    assert trace**2 + 7*coefficient**2 == 4*corrected
    assert diff % 64 == 32
    assert diff % 25 == 16 and 16 not in {pow(i, s, 25) for i in range(25)}
    print('7,5 control: linear fifth power and both whole-modulus fifth powers pass; '
          'square test fails at 17, Gauss factor is 3 mod 8, third term fails mod 25')


def ideal_root():
    q = 283
    assert prime(q) and (q - 1) % 47 == 0
    # A primitive generator of a fifth ideal power in Z[(1+sqrt(-47))/2].
    x, y = 1267315, 89382
    assert gcd(x, y) == 1 and x*x + x*y + 12*y*y == q**5
    # Every positive norm in the principal form has 4*N=(2*x+y)²+47*y².
    for y in range(isqrt(4*q//47) + 1):
        possible_square = 4*q - 47*y*y
        assert isqrt(possible_square)**2 != possible_square
    print('Discriminant -47: both prime ideals over 283 have exact order five')


if __name__ == '__main__':
    corrected_cofactor()
    ideal_root()
