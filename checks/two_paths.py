# SPDX-License-Identifier: Apache-2.0
"""First finite control. Four free arcs of a 4-by-4 matrix."""
from itertools import combinations, product
from collections import Counter
import sys

X = list(product((0, 1), repeat=4))
R = list(product((0, 1, None), repeat=4))
arcs = ((1, 2), (2, 4), (1, 3), (3, 4))


def reaches(x):
    adj = [[0]*4 for _ in range(4)]
    for b, (i, j) in zip(x, arcs):
        adj[i-1][j-1] = b
    seen = {0}
    for _ in range(3):
        seen |= {j for i in seen for j in range(4) if adj[i][j]}
    return int(3 in seen)


def extends(x, rho):
    return all(b is None or a == b for a, b in zip(x, rho))


def verify_copy(rho, i):
    assert rho[i:i+2] == (None, None)
    for x in X:
        if extends(x, rho):
            actual, claim = reaches(x), x[i] & x[i+1]
            assert actual == claim, (rho, x, actual, claim)


def verify_negations(outputs, claimed):
    # Nodes are keyed by ID. Repeated references to an ID share one gate.
    seen = set()

    def visit(g):
        name, kind, *args = g
        if name in seen:
            return
        if kind == 'NOT':
            seen.add(name)
        for child in args:
            visit(child)
    for root in outputs:
        visit(root)
    assert len(seen) == claimed, (sorted(seen), claimed)


def main():
    a, b = ('a', 'raw'), ('b', 'raw')
    shared = ('neg', 'NOT', ('ab', 'OR', a, b))
    verify_negations((shared, shared), 1)
    distributed = ('and', 'AND', ('na', 'NOT', a), ('nb', 'NOT', b))
    verify_negations((distributed,), 2)
    for u, v in product((0, 1), repeat=2):
        assert 1-(u | v) == ((1-u) & (1-v))
    if sys.argv[1:] == ['bad-bypass']:
        return verify_copy((1, 1, None, None), 2)
    if sys.argv[1:] == ['bad-count']:
        return verify_negations((distributed,), 1)
    assert not sys.argv[1:]

    reach = list(map(reaches, X))
    assert reach == [(u & v) | (w & z) for u, v, w, z in X]
    covers = [(j, k) for j, x in enumerate(X) for k, y in enumerate(X)
              if sum(y)-sum(x) == 1 and all(u <= v for u, v in zip(x, y))]
    predicates = [p for p in product((0, 1), repeat=16)
                  if all(p[j] <= p[k] for j, k in covers)]
    assert len(predicates) == 168
    # Each predicate has a binary monotone DNF, allowing constants.
    cubes = {r: [j for j, x in enumerate(X) if extends(x, r)] for r in R}
    projections = {}
    for r, ids in cubes.items():
        projections[r] = [i for i in (0, 2) if r[i:i+2] == (None, None)
                          and all(reach[j] == X[j][i] & X[j][i+1] for j in ids)]
        for i in projections[r]:
            verify_copy(r, i)
    print('inputs', len(X), 'restrictions', len(R), 'monotone predicates',
          len(predicates), 'projecting restrictions', sum(map(len, projections.values())))
    print('all gate/restriction pairs', len(predicates)*len(R))
    hist = Counter()
    for p in predicates:
        valid = [r for r, ids in cubes.items() if len({1-p[j] for j in ids}) == 1
                 and projections[r]]
        hist[len(valid)] += 1
    print('projecting restrictions fixing the NOT -> number of predicates',
          sorted(hist.items()))
    # Two binary ORs feed one OR. Threshold 2 is OR of six binary ANDs.
    tests = {
        'OR': tuple((x[0] | x[1]) | (x[2] | x[3]) for x in X),
        'at_least_2': tuple(int(any(a & b for a, b in combinations(x, 2))) for x in X),
        'reach': tuple(reach),
    }
    for name, p in tests.items():
        assert p in predicates
        rows = []
        for r, ids in cubes.items():
            if projections[r]:
                val = {1-p[j] for j in ids}
                rows.append((''.join('*' if b is None else str(b) for b in r),
                             str(min(val)) if len(val) == 1 else 'varies'))
        print(name, 'NOT values on all projecting restrictions', sorted(rows))
    assert tests['at_least_2'] == tuple(int(sum(x) >= 2) for x in X)
    print('shared and distributed counts 1 and 2')


if __name__ == '__main__':
    main()
