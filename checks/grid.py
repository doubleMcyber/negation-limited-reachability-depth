# SPDX-License-Identifier: Apache-2.0
"""Exact geometry and selector controls. The grid uses sparse storage."""
from collections import defaultdict, deque
from itertools import product
from sys import argv


def popcount(x):
    # Release change: int.bit_count() needs Python 3.10. This form also runs on 3.9.
    return bin(x).count('1')


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def point(a, v, step):
    return tuple(x+step*y for x, y in zip(a, v))


def h_arcs(m):
    return [(i, j) for i in range(1, m) for j in range(2, m+1)
            if i != j and (i, j) != (1, m)]


u, v = (2, 1), (1, 2)
s, t = 'source', 'target'


def build(m, c, bad_slice=False):
    # Every key in E is a single directed graph edge. None labels constant 1.
    E, blocks = {}, []
    arcs = h_arcs(m)
    A = {d: [a for a in product(range(1, 2*m+1), repeat=2) if dot(a, d) == c]
         for d in (u, v)}
    if bad_slice:
        A[v].append((2, 3))

    def edge(a, b, label=None):
        assert (a, b) not in E
        E[a, b] = label

    for d in (u, v):
        left, right = ('in', d), ('out', d)
        edge(s, (left, 1))
        edge((right, m), t)
        for mark in (left, right):
            blocks.append(mark)
            for i, j in arcs:
                edge((mark, i), (mark, j), (mark, i, j))
        for a in A[d]:
            key = (d, a)
            blocks.append(key)
            edge((left, m), (0, a, 1))
            edge((m, point(a, d, m), m), (right, 1))
            for layer in range(m):
                p, q = point(a, d, layer), point(a, d, layer+1)
                assert min(p) >= 1 and max(q) <= 4*m
                for i in range(1, m+1):
                    edge((layer, p, i), (layer+1, q, i))
                for i, j in arcs:
                    edge((layer, p, i), (layer+1, q, j), (key, i, j))
    counts = defaultdict(int)
    for name in E.values():
        if name is not None:
            counts[name] += 1
    assert len(counts) == len(blocks)*len(arcs)
    for (key, i, j), number in counts.items():
        assert number == (1 if key[0] in ('in', 'out') else m)
    return A, blocks, E


def all_three():
    # Each bit position of a Python integer represents one global assignment.
    A, blocks, edges = build(3, 7)
    assert sorted(map(len, A.values())) == [3, 3]
    names = [(k, i, j) for k in blocks for i, j in h_arcs(3)]
    assert len(names) == 20
    count = 1 << len(names)
    full = (1 << count) - 1
    variables = {}
    for i, name in enumerate(names):
        width = 1 << i
        # Geometric progression of runs 0...01...1 in increasing bit order.
        variables[name] = (full // ((1 << width) + 1)) << width
        assert popcount(variables[name]) == count//2
    degree, forward = defaultdict(int), defaultdict(list)
    for (a, b), name in edges.items():
        forward[a].append((b, name))
        degree[b] += 1
    frontier = deque(a for a in forward if degree[a] == 0)
    values = defaultdict(int)
    values[s] = full
    while frontier:
        a = frontier.popleft()
        # The only initially reachable vertex is the global source.
        # Other degree-zero vertices start with the empty set of assignments.
        value = values.pop(a, 0)
        if a == t:
            answer = value
        for b, name in forward[a]:
            values[b] |= value & variables.get(name, full)
            degree[b] -= 1
            if degree[b] == 0:
                frontier.append(b)
    assert all(k == 0 for k in degree.values())
    h = {k: variables[k, 1, 2] & variables[k, 2, 3] for k in blocks}
    for d, other in ((v, u), (u, v)):
        guard = (h['in', d] & h['out', d] & ~h['in', other] & ~h['out', other])
        desired = 0
        for a in A[d]:
            desired |= h[d, a]
        assert (answer ^ desired) & guard == 0
        print('sole direction', d, 'assignments', popcount(guard),
              'accepting', popcount(answer & guard))
    absent = full & (~(h['in', u] | h['in', v]) | ~(h['out', u] | h['out', v]))
    assert answer & absent == 0
    print('3-state exhaustive', count, 'assignments;', popcount(absent),
          'missing an active entrance or exit, all rejected;', len(edges), 'arcs')
    # Check the whole schedule, including all three negative choices per H3.
    truth = answer.to_bytes(count//8, 'little')
    moves = []
    for d in (u, v):
        for role in ('in', 'out'):
            moves.append((blocks.index((role, d)), True, 0))
        for a in A[d]:
            index = blocks.index((d, a))
            moves.extend(((index, True, 1), (index, False, 0)))
        for role in ('in', 'out'):
            moves.append((blocks.index((role, d)), False, 0))
    assert len(moves) == 2*len(blocks)
    assert truth[0] & 1 == 0
    runs = 0
    for negatives in product((0, 1, 2), repeat=len(blocks)):
        state = 0
        for i, activate, expected in moves:
            shift = 2*i
            assert (state >> shift) & 3 == (0 if activate else 3)
            bits = 3 if activate else negatives[i]
            state = (state & ~(3 << shift)) | (bits << shift)
            assert (truth[state//8] >> (state % 8)) & 1 == expected
        runs += 1
    print('schedules', runs, 'moves each', len(moves),
          'forced activations per schedule', sum(x[2] for x in moves))


def route(edges, ones):
    forward = defaultdict(list)
    for (a, b), name in edges.items():
        if name is None or name in ones:
            forward[a].append(b)
    predecessor = {s: None}
    queue = deque([s])
    while queue:
        a = queue.popleft()
        for b in forward[a]:
            if b not in predecessor:
                queue.append(b)
                predecessor[b] = a
    if t not in predecessor:
        return []
    path = [t]
    while path[-1] != s:
        path.append(predecessor[path[-1]])
    return path[::-1]


def four():
    A, blocks, edges = build(4, 10)
    arcs = h_arcs(4)
    assert len(arcs) == 6 and len(blocks) == 12
    cases = 0
    for d in (u, v):
        for a in A[d]:
            for bits in product((0, 1), repeat=6):
                x, y, z, w, p, q = bits   # 12,13,23,24,32,34
                expected = (x & w) | (y & q) | (x & z & q) | (y & p & w)
                for dense in (False, True):
                    ones = set()
                    for key in blocks:
                        if key == (d, a):
                            data = bits
                        elif key in [('in', d), ('out', d)]:
                            data = (1, 1, 1, 1, 1, 1)
                        elif key[0] not in ('in', 'out', d):
                            data = (int(dense),)*6
                        else:
                            data = (1, 0, 0, 0, 1, 1) if dense else (0,)*6
                        ones.update((key, i, j) for (i, j), b in zip(arcs, data) if b)
                    assert bool(route(edges, ones)) == expected, (d, a, bits, dense)
                    cases += 1
    print('4-state cases', cases, 'arcs', len(edges), 'other direction empty/full')


def mutant(mode):
    A, blocks, edges = build(3, 7, bad_slice=(mode == 'bad-slice'))
    entry = v if mode == 'bad-slice' else u
    ones = {((u, (2, 3)), 1, 2), ((v, (3, 2)), 2, 3)}
    for k in (('in', entry), ('out', v)):
        ones.update((k, i, j) for i, j in h_arcs(3))
    for k in blocks:
        if k[0] in (u, v):
            assert not all((k, i, j) in ones for i, j in h_arcs(3))
    path = route(edges, ones)
    print('mutant', mode, 'path with every data block negative', path)
    assert not path, 'mixed path bypassed the claimed guard'


if __name__ == '__main__':
    if argv[1:] in (['bad-slice'], ['bad-switch']):
        mutant(argv[1])
    else:
        assert not argv[1:]
        all_three()
        four()
