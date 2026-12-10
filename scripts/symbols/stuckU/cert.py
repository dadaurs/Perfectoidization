"""Find a certificate phi_{n,o} = sum of phi_{n',o'} of weight <= wmax (try to find one with the smallest max weight)."""
import sys, itertools
import numpy as np
from dual import Engine, rref, mm, rank_mod

p = int(sys.argv[1]); n = (int(sys.argv[2]), int(sys.argv[3])); o = int(sys.argv[4])
T = int(sys.argv[5])
E = Engine(p, T)
keys = E.weight_keys()
target = E.col(n, o)
wt = p * o - sum(n)
print('target weight', wt / (p - 1))
vals = sorted(v for v in keys if v < wt)
# incremental: find the smallest W such that target in span of cols of weight <= W
cols, labels = [], []
found = None
for val in vals:
    for (nn, oo) in keys[val]:
        c = E.col(nn, oo)
        if c.any():
            cols.append(c); labels.append((nn, oo))
    if val % (p - 1) == 0 and val >= (p - 1) * (wt // (p - 1) - 2 * p - 2):
        A = np.array(cols).T
        r1 = rank_mod(A.T, p)
        r2 = rank_mod(np.vstack([A.T, target[None, :]]), p)
        if r1 == r2:
            found = val; break
print('in F_{<=', found / (p - 1) if found else None, '}')
if found:
    # solve with preference: use greedy elimination by decreasing weight to see which top-weight columns needed
    A = np.array(cols).T % p
    # solve A x = target
    M = np.hstack([A, target[:, None]])
    R, piv, Tm, rank = rref(M, p)
    x = np.zeros(A.shape[1], dtype=np.int64)
    for i, pc in enumerate(piv):
        x[pc] = R[i, -1]
    used = [(labels[i], int(x[i]), (p * labels[i][1] - sum(labels[i][0])) / (p - 1)) for i in np.nonzero(x)[0]]
    used.sort(key=lambda t: -t[2])
    print(len(used), 'terms; top-weight ones:')
    for u in used[:25]:
        print('  ', u)
