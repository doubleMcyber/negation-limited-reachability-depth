# SPDX-License-Identifier: Apache-2.0
"""Concrete two-stage elimination on four independent H3 copies."""
from itertools import product
from sys import argv


def data(wires):
    return [wires['in', i] & wires['in', i+1] for i in range(0, 8, 2)]


def evaluate(net, root, assignment):
    wires = {('in', i): b for i, b in enumerate(assignment)}
    wires.update({0: 0, 1: 1})
    for name, (op, *arguments) in net.items():
        bits = [wires[i] for i in arguments]
        if op == 'NOT':
            wires[name] = 1-bits[0]
        elif op == 'AND':
            wires[name] = bits[0] & bits[1]
        else:
            assert op == 'OR'
            wires[name] = bits[0] | bits[1]
    return wires[root], data(wires)


def measure(net, root):
    used = set()
    tree = [0, 0]

    def visit(node):
        if node not in net:
            return 0
        used.add(node)
        gate, *children = net[node]
        tree[int(gate == 'NOT')] += 1
        return 1+max(visit(c) for c in children)
    depth = visit(root)
    q = sum(net[v][0] == 'NOT' for v in used)
    return depth, (len(used)-q, q), tuple(tree)


def run(shared=False, bad=False):
    net = {i//2+2: ('AND', ('in', i), ('in', i+1)) for i in range(0, 8, 2)}
    net.update({'L': ('OR', 2, 3), 'R': ('OR', 4, 5),
                'u': ('NOT', 'L'), 'v': ('NOT', 'u')})
    root = 'all'
    if shared:
        net.update({'again': ('OR', 'v', 'v'), 'all': ('OR', 'again', 'R')})
    else:
        net['all'] = ('OR', 'v', 'R')
    first = measure(net, root)
    assert first[1][1] == 2 and first[2][1] == (4 if shared else 2)
    for bits in product((0, 1), repeat=8):
        ans, paths = evaluate(net, root, bits)
        assert ans == any(paths)
    # g = L. There is no rejecting assignment on the left with g = 1.
    # R = 0, u = 1, restore L with a single OR on the old wires.
    del net['u']
    net['v'] = ('NOT', 1)
    if not bad:
        net['fixed'] = ('OR', 'L', root)
        root = 'fixed'
    second = measure(net, root)
    for prefix in product((0, 1), repeat=4):
        ans, paths = evaluate(net, root, prefix+(0,)*4)
        assert ans == any(paths[:2]), (prefix, ans, paths)
    assert second[1][1] == 1
    # g = 1. Pin the first H3 to zero, v to 0, keep the second H3.
    del net['v']
    for name, (op, *args) in net.items():
        net[name] = (op, *(0 if a == 'v' else a for a in args))
    final = measure(net, root)
    for pair in product((0, 1), repeat=2):
        ans, paths = evaluate(net, root, (0, 0)+pair+(0,)*4)
        assert ans == paths[1]
    assert final[0] <= first[0]+1
    assert final[1][1] == final[2][1] == 0
    assert final[1][0] <= first[1][0]+1
    assert final[2][0] <= 2**final[0]-1
    if not shared:
        assert all(row[1] == row[2] for row in (first, second, final))
    print('DAG' if shared else 'tree', 'depth, (binary, NOT), unfolded counts',
          first, second, final)


if __name__ == '__main__':
    assert argv[1:] in ([], ['bad-repair'])
    run(False, bool(argv[1:]))
    run(True)
