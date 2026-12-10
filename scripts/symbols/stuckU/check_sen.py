"""Check on the computed Sigma_m:  D_j(Sigma_m) = 0 (Sen), no gamma_{pn'} (Frobenius), M_2(F_p)-stability."""
import sys, itertools
import numpy as np
from dual import Engine, rank_mod
from gam import *

p, T = int(sys.argv[1]), int(sys.argv[2])
E = Engine(p, T)
S = E.sigma()
bad = []
for m in range(1, T):
    if m not in S or S[m].shape[0] == 0:
        continue
    els = rows_to_elems(S[m], E.lead[m])
    for e in els:
        for j in (1, 2, 3):
            if Dj(e, p, j):
                bad.append(('D', j, m))
        if any(n[0] % p == 0 and n[1] % p == 0 for n in e):
            bad.append(('V', m))
    # M_2 stability
    idx = E.lead[m]
    base = vecs(els, idx)
    r0 = rank_mod(base, p)
    for g in [((1, 1), (0, 1)), ((1, 0), (1, 1)), ((2, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 0), (0, 0)), ((1, 1), (0, 0))]:
        im = [lin(e, g, p) for e in els]
        try:
            M = vecs(im, idx)
        except KeyError:
            bad.append(('M2-index', m, g)); continue
        if rank_mod(np.vstack([base, M]), p) != r0:
            bad.append(('M2', m, g))
print('p', p, 'T', T, 'violations:', bad if bad else 'none')
