"""Check the two primitive Euler traces needed at q=643."""

from itertools import islice

from verify_euler_periods import prime
from verify_outside_power_primes import binomial_tables, direct_traces, primitive_traces


def main():
    d, e, p, q = 7, 23, 107, 643
    assert all(prime(n) for n in (d, e, p, q))
    assert q % (d * e) == d * e - 1 and q - 1 == 6 * p
    assert 4 * q < (p - 2) ** 2
    tables = binomial_tables(q)
    first_survivors = []
    for t in range(2, q):
        character, trace = next(primitive_traces(d, e, q, t, 2, tables))
        assert character == 1
        if trace == 4:
            first_survivors.append(t)
    assert first_survivors == [267]
    t = first_survivors[0]
    traces = dict(islice(primitive_traces(d, e, q, t, 2, tables), 2))
    # The direct check enumerates every nonzero element, using X²=X+23.
    direct = direct_traces(d, e, q, t, (23, 1))
    assert traces == {1: 4, 2: 240}
    assert all(direct[j] == trace for j, trace in traces.items())
    print(f"q={q}: of {q-2} smooth parameters only {t} passes character 1.")
    print(f"Character 2 at {t}: {traces[2]} modulo {q}, required 4.")
    print(f"Both values agree with direct character sums over F_{q}².")


if __name__ == "__main__":
    main()
