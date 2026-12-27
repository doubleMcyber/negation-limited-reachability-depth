# SPDX-License-Identifier: Apache-2.0
"""Independent cut, state, and position tests. Avoid enumerating global assignments."""
from collections import defaultdict
from itertools import product
from math import comb
from sys import argv


def popcount(x):
    # Release change: int.bit_count() needs Python 3.10. This form also runs on 3.9.
    return bin(x).count('1')


def reaches(n, edges):
    # Warshall transitive closure. Vertices numbered 0,...,n-1.
    rows = [0]*n
    for i, j in edges:
        rows[i] |= 1 << j
    for k in range(n):
        for i in range(n):
            if rows[i] >> k & 1:
                rows[i] |= rows[k]
    return bool(rows[0] >> (n-1) & 1)


def h_edges(n):
    return [(i, j) for i in range(n-1) for j in range(1, n)
            if i != j and (i, j) != (0, n-1)]


def graph_checks():
    n = 4
    arcs = list(product(range(n), repeat=2))
    free = set(h_edges(n))
    for bits in range(1 << len(arcs)):
        edges = {a for i, a in enumerate(arcs) if bits >> i & 1}
        assert reaches(n, edges) == ((0, n-1) in edges or reaches(n, edges & free))
    print('R4 = direct OR H4 on all 65536 graphs, including loops')
    n = 5
    arcs = h_edges(n)
    maximal = set()
    for bits in range(1 << len(arcs)):
        edges = {a for i, a in enumerate(arcs) if bits >> i & 1}
        # State product along one geometric line, exactly n transitions.
        states = {0}
        for _ in range(n):
            states = states | {j for i, j in edges if i in states}
        yes = reaches(n, edges)
        assert yes == (n-1 in states)
        if not yes and all(reaches(n, edges | {a}) for a in set(arcs)-edges):
            maximal.add(frozenset(edges))
    cuts = set()
    for mask in range(1 << (n-2)):
        side = {0} | {i+1 for i in range(n-2) if mask >> i & 1}
        cuts.add(frozenset((i, j) for i, j in arcs if i not in side or j in side))
    assert cuts == maximal and len(cuts) == 1 << (n-2)
    assert all(reaches(n, x | y) for x in maximal for y in maximal if x != y)
    print(f'H5: {1 << len(arcs)} state products, {len(cuts)} maximal cuts, '
          'all distinct pair unions accept')


def shattering(p):
    sides = range(1 << p)
    traces = {u: [sum(1 << a for a in sides if a & u == c) for c in sides if c & u == c]
              for u in sides}
    best = [0]*(p+2)
    for family in range(1 << (1 << p)):
        rank = max((popcount(u) for u, classes in traces.items()
                    if all(family & cl for cl in classes)), default=-1)
        for h in range(rank+1, p+2):
            best[h] = max(best[h], popcount(family))
    assert best == [sum(comb(p, j) for j in range(h)) for h in range(p+2)]
    print(f'p={p}, no shattered h-set, max sizes for h=0..{p+1}: {best}')


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def point(a, v, i):
    return tuple(b+i*c for b, c in zip(a, v))


def guard_test(m, d, B):
    classes = defaultdict(list)
    for v in product(range(1, B+1), repeat=d):
        classes[dot(v, v)].append(v)
    V = max(classes.values(), key=len)
    A = {}
    for v in V:
        slices = defaultdict(list)
        for a in product(range(1, m*B+1), repeat=d):
            slices[dot(a, v)].append(a)
        A[v] = max(slices.values(), key=len)
    K = sum(map(len, A.values()))
    assert len(V)*d >= B**(d-2) and K*d*d >= m**(d-1)*B**(2*d-4)
    layers = [{} for _ in range(m)]
    incidence = defaultdict(set)
    for v in V:
        for a in A[v]:
            points = [point(a, v, i) for i in range(m+1)]
            for i, p in enumerate(points):
                assert min(p) >= 1 and max(p) <= 2*m*B
                incidence[i, p].add(v)
            for layer, edge in zip(layers, zip(points, points[1:])):
                assert edge not in layer
                layer[edge] = (v, a)
    shared = sum(len(vs) > 1 for vs in incidence.values())
    multiplicity = max(map(len, incidence.values()))
    assert shared and multiplicity >= 3
    off_direction = checked = 0
    for v in V:
        # Permit every transition, ignoring its state and its bit. Compute
        # all arcs on some route with a permitted start AND permitted end.
        left = [set(A[v])]
        for layer in layers:
            left.append({q for p, q in layer if p in left[-1]})
        right = {point(a, v, m) for a in A[v]}
        for i in range(m-1, -1, -1):
            layer = layers[i]
            allowed = {label for (p, q), label in layer.items() if p in left[i] and q in right}
            assert allowed == {(v, a) for a in A[v]}
            off_direction += sum(p in left[i] and w != v for (p, q), (w, a) in layer.items())
            checked += len(allowed)
            right = {p for p, q in layer if q in right}
    assert checked == m*K and off_direction > 0
    print(f'm={m}, dimension {d}, B={B}, directions {len(V)}, K={K}, '
          f'shared layer positions {shared}, max directions at a position {multiplicity}')
    print(f'off-direction arcs reachable with only entry fixed {off_direction}, '
          f'with both ends fixed 0, surviving line steps {checked}')


def unequal_norm():
    # All slices are maximum-sized. Direction v lies halfway between u and w.
    m, B = 3, 3
    u, v, w = (1, 3), (2, 2), (3, 1)
    starts = {}
    for direction, height in ((u, 20), (v, 20), (w, 16)):
        slices = defaultdict(list)
        for a in product(range(1, m*B+1), repeat=2):
            slices[dot(direction, a)].append(a)
        starts[direction] = slices[height]
        assert len(starts[direction]) == max(map(len, slices.values()))
    # States here are numbered 1,2,3. Every individual block is negative.
    arcs = {(u, (5, 5)): (1, 2), (w, (3, 7)): (2, 3)}
    assert all(key[1] in starts[key[0]] for key in arcs)
    states = {(a, 1) for a in starts[v]}
    for i in range(m):
        nxt = set()
        for d, points in starts.items():
            for a in points:
                for j, k in [(1, 1), (2, 2), (3, 3)] + ([arcs[d, a]] if (d, a) in arcs else []):
                    if (point(a, d, i), j) in states:
                        nxt.add((point(a, d, i+1), k))
        states = nxt
    winners = sorted(a for a in starts[v] if (point(a, v, m), 3) in states)
    assert not winners, ('unequal norms, same selected direction, negative data', winners)


if __name__ == '__main__':
    assert __debug__ and argv[1:] in ([], ['unequal-norm'])
    if argv[1:]:
        unequal_norm()
    else:
        graph_checks()
        shattering(4)
        guard_test(5, 3, 3)
