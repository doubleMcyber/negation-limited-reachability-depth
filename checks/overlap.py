# SPDX-License-Identifier: Apache-2.0
"""Post-verdict controls for the three deductions in PRIORART.md."""
from collections import Counter, defaultdict
from itertools import product
from game import bits, circuit, cube, gap, P
from geometry import dot, point


def popcount(x):
    # Release change: int.bit_count() needs Python 3.10. This form also runs on 3.9.
    return bin(x).count('1')


def boundary_cover():
    # Bit prefixes are values ENTERING the NOTs. Suffix clamps are irrelevant.
    cover, answer = {}, {}
    for num in range(4096):
        raw = bits(num, 12)
        answer[num] = circuit(raw)[-1]
        cover[num] = tuple(circuit(raw, prefix+(0,)*(2-i))[i]
                           for i in range(3) for prefix in product((0, 1), repeat=i))
    crossing = 0
    for x in cover:
        assert len(cover[x]) == 7
        for i in range(12):
            y = x | (1 << i)
            assert all(a <= b for a, b in zip(cover[x], cover[y]))
            if answer[x] != answer[y]:
                crossing += 1
                assert sum(cover[y]) > sum(cover[x])
    for y in P:
        diff = gap([sum(cover[64*x+y]) for x in range(len(cube))])
        assert diff*6 == 1
    print(f'7 frozen signals on the 2-NOT DAG cover {crossing} switching cube edges, '
          f'conditional X drop {diff} for each Y path')


def grouped_by_origin(m, k, B):
    # The extrapolated point x is not itself a layer vertex.
    X = list(product(range(1, B+1), repeat=k))
    shells = defaultdict(list)
    for v in X:
        shells[dot(v, v)].append(v)
    V = max(shells.values(), key=len)
    layers = [set() for _ in range(m)]
    for x in X:
        for v in V:
            for i in range(1, m+1):
                edge = (point(x, v, i), point(x, v, i+1))
                assert edge not in layers[i-1] and max(edge[1]) <= (m+2)*B
                layers[i-1].add(edge)
    for x in X:
        counts = Counter(point(x, v, 1) for v in V)
        for layer in layers:
            nxt = Counter()
            for a, b in layer:
                nxt[b] += counts[a]
            counts = nxt
        # Every intended path already exists. A second path, including any
        # cross-connection among the starts, would increase an endpoint count.
        assert all(counts[point(x, v, m+1)] == 1 for v in V)
    assert len(X)*len(V)*k >= B**(2*k-2)
    print(f'origin groups {len(X)}, directions {len(V)}, length {m}, '
          f'{len(X)*len(V)} endpoints checked with unique paths')


def bands():
    # For every monotone table on four bits, take the full DNF of all
    # satisfying assignments (using both polarities), then replace negatives.
    X = range(16)
    monotone, cases = 0, 0
    for t in range(1 << 16):
        f = [t >> x & 1 for x in X]
        if any(f[x] > f[x | (1 << i)] for i in range(4) for x in X):
            continue
        monotone += 1
        for a in range(5):
            for b in range(a, 5):
                target = [popcount(x) > b or (popcount(x) >= a and f[x]) for x in X]
                for x in X:
                    z = 0
                    for i in range(4):
                        lo, hi = x & ~(1 << i), x | (1 << i)
                        new = target[lo] or popcount(lo) >= b
                        assert target[lo] <= new <= target[hi]
                        z |= int(new) << i
                    dnf = any(f[y] and (x & y) == y and (z | y) == 15 for y in X)
                    compiled = popcount(x) > b or (popcount(x) >= a and dnf)
                    assert compiled == target[x]
                    cases += 1
    assert monotone == 168 and cases == 40320
    print(f'window substitutions {cases} across {monotone} monotone tables, 15 bands each')


if __name__ == '__main__':
    assert __debug__
    boundary_cover()
    grouped_by_origin(5, 3, 3)
    bands()
