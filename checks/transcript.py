# SPDX-License-Identifier: Apache-2.0
"""Finite guards for monotone comparisons, sign, and parameter arithmetic."""
from fractions import Fraction
from itertools import product
from sys import argv


def test_tables(bits):
    n = 1 << bits
    covers = [(x, x | (1 << j)) for x in range(n)
              for j in range(bits) if (x & (1 << j)) == 0]
    return [g for g in product((0, 1), repeat=n)
            if all(g[x] <= g[y] for x, y in covers)]


def actual(tables, x):
    z, w = x, 0
    for g in tables:
        bit = g[z]
        w = 2*w + bit
        z = 2*z + (1-bit)
    return w


def comparison(tables, x, threshold, wrong=False):
    z, signals = x, []
    for i, g in enumerate(tables):
        digit = (threshold >> (len(tables)-i-1)) & 1
        signals.append((g[z], digit))
        z = 2*z + (digit if wrong else 1-digit)
    ok = 1
    for bit, digit in signals[::-1]:
        ok = bit & ok if digit else bit | ok
    return ok


def exhaust(raw, q, wrong=False):
    inputs = range(1 << raw)
    pairs = [(x, y) for x in inputs for y in inputs if x & y == x]
    families = [test_tables(raw+i) for i in range(q+1)]
    cases, values = 0, 0
    for tables in product(*families):
        cases += 1
        ranks = [actual(tables, x) for x in inputs]
        assert all(ranks[x] <= ranks[y] for x, y in pairs)
        for t in range(1 << (q+1)):
            answers = [comparison(tables, x, t, wrong) for x in inputs]
            assert all(answers[x] <= answers[y] for x, y in pairs)
            assert answers == [int(w >= t) for w in ranks], (tables, ranks, t, answers)
            values += len(answers)
    print('raw', raw, 'NOTs', q, 'table counts', list(map(len, families)),
          'circuits', cases, 'comparisons', values)


def protocol(bad=False):
    # X = path 12,24. Y = complete allowed cut with source side {1,2}.
    # Wires in order 12,13,23,24,32,34.
    X, Y = (1, 0, 0, 1, 0, 0), (1, 0, 0, 0, 1, 1)

    def example(bits):
        a, b, c, d, e, f = bits
        h = (a & d) | (b & f) | (a & c & f) | (b & e & d)
        g = int(sum(bits) >= 3)
        u = 1-g
        second = u & a
        v = 1-second
        ans = (h & u) | (h & v)
        assert ans == h
        return (u, v), 4*g + 2*second + ans

    rows = [example(bits) for bits in product((0, 1), repeat=6)]
    assert len(rows) == 64
    print('NOT outputs, W for path and cut', example(X), example(Y))
    assert example(X) == ((1, 0), 3) and example(Y) == ((0, 1), 4)
    assert X[3] == 1 and Y[3] == 0
    if bad:
        assert X[4] == 1 and Y[4] == 0, '32 is in cut graph only'
    # Balanced test across three parallel gadgets, with arbitrary later reuse.
    # u is consumed in two gates inside v as well as in the output.
    for x in product((0, 1), repeat=6):
        a, b, c, d, e, f = x
        h = (a & b) | (c & d) | (e & f)
        u = int(sum(x) < 3)
        v = 1 - ((u & a) | (u & e))
        assert ((h & u) | (h & v)) == h
    # No setting on one sacrificed pair can force threshold 3 of 6.
    for j in range(3):
        for pair in product((0, 1), repeat=2):
            vals = {int(sum(x) >= 3) for x in product((0, 1), repeat=6)
                    if x[2*j:2*j+2] == pair}
            assert vals == {0, 1}
    print('balanced test on three copies survives every one-pair setting')


def arithmetic():
    # (3/4)^4 < 1/2 supplies the final union bound.
    assert Fraction(3, 4)**4 < Fraction(1, 2)
    # Check a lower bound on bias growth, including the 1/4 endpoint.
    for i in range(1001):
        z = Fraction(i, 4000)
        p = Fraction(1, 2) + z
        assert 3*p*p - 2*p**3 - Fraction(1, 2) >= Fraction(11, 8)*z
    for k in range(3, 101):
        alpha, beta = k*k+k+2, 2*k*k-3*k-1
        assert 2*alpha-beta == 5*k+5
        assert beta == (k-1)+k*(2*k-4)
        for m in (3, 4, 7, 100):
            B = m**k
            vertices_upper = 2+(m+1)*m*(2*m*B)**k+2*m*B**k
            assert vertices_upper <= (2**(k+1)+4)*m**alpha
            assert m**beta == m**(k-1)*B**(2*k-4)
    assert Fraction(53, 44) > Fraction(11, 10)
    for denom in range(2, 1001):
        k = 6*denom
        assert Fraction(2*k*k-3*k-1, k*k+k+2) > 2-Fraction(1, denom)
    print('bias and exponent checks passed')


if __name__ == '__main__':
    if argv[1:] == ['bad-sign']:
        exhaust(1, 1, True)
    elif argv[1:] == ['bad-edge']:
        protocol(True)
    else:
        assert not argv[1:]
        exhaust(2, 2)
        exhaust(1, 3)
        protocol()
        arithmetic()
