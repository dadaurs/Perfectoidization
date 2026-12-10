"""Compare Sigma_m with the candidate space Z_m = {y in Gamma^{<=m}, deg = m mod p : D_j y = 0, no gamma_{pn'}}."""
import sys, itertools
import numpy as np
from dual import Engine, rank_mod, rref
from gam import *

p, T = int(sys.argv[1]), int(sys.argv[2])
E = Engine(p, T)
S = E.sigma()
for m in range(1, T):
    idx = E.lead[m]
    idx2 = [n for n in idx if not (n[0] % p == 0 and n[1] % p == 0)]
    # kernel of D_1, D_2 on span(gamma_n, n in idx2)
    tgt = {}
    rows = []
    for n in idx2:
        r = {}
        for j in (1, 2, 3):
            for k, v in Dj({n: 1}, p, j).items():
                r[(j, k)] = v
        rows.append(r)
    keys = sorted({k for r in rows for k in r})
    pos = {k: i for i, k in enumerate(keys)}
    M = np.zeros((len(idx2), max(1, len(keys))), dtype=np.int64)
    for i, r in enumerate(rows):
        for k, v in r.items():
            M[i, pos[k]] = v
    R, piv, Tm, rank = rref(M, p)
    dimZ = len(idx2) - rank
    print(m, 'dim Sigma', S[m].shape[0], 'dim Z', dimZ, '#gamma', len(idx))
