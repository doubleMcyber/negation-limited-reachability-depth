# SPDX-License-Identifier: Apache-2.0
"""Independent finite minimax certificate and a shared-NOT circuit on two H4s."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from sys import argv


def bits(n, width=6):
    return tuple(map(int, format(n, f"0{width}b")))


def reach(x):
    arcs = ((1, 2), (1, 3), (2, 3), (2, 4), (3, 2), (3, 4))
    seen = {1}
    for _ in range(3):
        seen.update(j for (i, j), e in zip(arcs, x) if e and i in seen)
    return int(4 in seen)


cube = list(map(bits, range(64)))
truth = list(map(reach, cube))
P = {int(x, 2): F(w, 6) for x, w in
     [('100100', 1), ('010001', 1), ('101001', 2), ('010110', 2)]}
Q = {int(y, 2): F(w, 6) for y, w in
     [('001111', 1), ('111010', 1), ('100011', 2), ('011100', 2)]}


def mean(f, law):
    return sum(w*f[i] for i, w in law.items())


def gap(f):
    return mean(f, P)-mean(f, Q)


def certify_game():
    assert sum(P.values()) == sum(Q.values()) == 1
    assert set(P) == {x for x in range(64) if truth[x] and
                      all(not truth[y] for y in range(64) if y != x and x & y == y)}
    assert set(Q) == {x for x in range(64) if not truth[x] and
                      all(truth[y] for y in range(64) if y != x and x | y == y)}
    # Enumerate the entire binary depth-one class, including constants.
    leaves = [*zip(*cube), (0,)*64, (1,)*64]
    tests = {tuple(op(a, b) for a, b in zip(i, j))
             for i, j in combinations_with_replacement(leaves, 2) for op in (min, max)}
    low, high = min(map(gap, tests)), max(map(gap, tests))
    # A mixture of rows, verified on every input, certifies the opposite inequality.
    mix = []
    for a, b, c, d, e, f in cube:
        mix.append(F(2*a*d+2*b*f+a*c+c*f+b*e+e*d+2*(a | b)+2*(d | f), 12))
    floor = min(x for x, y in zip(mix, truth) if y)
    ceiling = max(x for x, y in zip(mix, truth) if not y)
    assert floor-ceiling == high == F(1, 6)
    print(f'H4 depth<=1: {len(tests)} tests, gaps [{low},{high}], '
          f'dual minimum positive {floor}, maximum negative {ceiling}')
    return tests, low


# Gates 0..11 are raw bits of X,Y. Build a DAG in topological order.
net, depths = [], [0]*12


def gate(op, *children):
    assert op in ('&', '|', '~') and len(children) == (1 if op == '~' else 2)
    net.append((op, children))
    depths.append(1+max(depths[i] for i in children))
    return len(depths)-1


def combine(op, inputs):
    if len(inputs) == 1:
        return inputs[0]
    half = len(inputs)//2
    return gate(op, combine(op, inputs[:half]), combine(op, inputs[half:]))


paths = [(0, 3), (1, 5), (0, 2, 5), (1, 4, 3)]
xp, yp = [[combine('&', [base+i for i in path]) for path in paths] for base in (0, 6)]
Fxy = combine('|', xp+yp)
choices = xp[:2]+[gate('&', 0, 2), gate('&', 1, 4)]
g = combine('|', [gate('&', a, b) for a, b in zip(yp, choices)])
u = gate('~', g)
v = gate('~', gate('|', gate('&', u, 8), gate('&', u, 10)))
out = gate('|', gate('&', Fxy, u), gate('&', Fxy, v))


def circuit(raw, fix=None):
    values, digits = list(raw), []
    for op, indices in net:
        if op == '~':
            b = values[indices[0]]
            z = 1-(b if fix is None else fix[len(digits)])
            digits.append(b)
        else:
            a, b = (values[i] for i in indices)
            z = (a & b) if op == '&' else (a | b)
        values.append(z)
    return (*digits, values[out])


def fixed_test(raw, t):
    target = bits(t, 3)
    frozen = circuit(raw, target)
    answer = 1
    for digit, bit in zip(frozen[::-1], target[::-1]):
        answer = min(digit, answer) if bit else max(digit, answer)
    return answer


def charge(tests):
    ranks = {}
    for x, y in product(range(64), repeat=2):
        raw = cube[x]+cube[y]
        a, b, c = circuit(raw)
        assert c == (truth[x] | truth[y])
        w = 4*a+2*b+c
        ranks[x, y] = w
        assert all(fixed_test(raw, t) == (w >= t) for t in range(8))
    for (x, y), w in ranks.items():
        for m in (1, 2, 4, 8, 16, 32):
            assert w <= min(ranks[x | m, y], ranks[x, y | m])
    print(f'DAG: depth {depths[out]}, {len(net)-2} binary gates, 2 NOTs, '
          f'{len(ranks)} inputs, {8*len(ranks)} frozen comparisons')

    # X is reset while Y is positive. Each frozen threshold restricted to X
    # has depth <=1 semantically in these contexts. No claim about other resets.
    good = bad = F(0)
    for y, prob in P.items():
        w = [ranks[x, y] for x in range(64)]
        rows = [tuple(int(a >= t) for a in w) for t in range(1, 8)]
        assert all(row in tests for row in rows)
        assert max(map(gap, rows)) == F(1, 6)
        assert gap(w) == sum(map(gap, rows)) <= F(7, 6)
        good += prob*gap(w)
        # Mutate the joint law only. Before resetting, X+ = Y+ with law P.
        bad += prob*(w[y]-mean(w, Q))
        print(f'Y={y:06b}, independent conditional drop {gap(w)}, '
              f'same-positive drop {w[y]-mean(w, Q)}')
    print(f'X reset, independent {good}, correlated {bad}, M*eta={F(7, 6)}')
    assert good == F(4, 9) and bad == F(22, 9)
    return bad


if __name__ == '__main__':
    assert __debug__ and argv[1:] in ([], ['bad-context'], ['two-sided'])
    family, low = certify_game()
    bad = charge(family)
    if argv[1:] == ['bad-context']:
        assert bad <= F(7, 6), ('unjustified conditional drop', bad, F(7, 6))
    if argv[1:] == ['two-sided']:
        assert -low <= F(1, 6), ('two-sided estimate on these laws', low)
    assert bad > F(7, 6) and -low > F(1, 6)
