import sys
import numpy as np
from dual import Engine, rank_mod, rref, mm
from gam import *
from cand2 import cost, kernel
p, T = int(sys.argv[1]), int(sys.argv[2]); ms = [int(a) for a in sys.argv[3:]]
E = Engine(p, T); S = E.sigma()
for m in ms:
    idx = [n for n in E.lead[m] if cost(n, p) <= m and (cost(n, p) - m) % p == 0 and not (n[0] % p == 0 and n[1] % p == 0)]
    rows = []
    for n in idx:
        r = {}
        for j in (1, 2, 3):
            for k, v in Dj({n: 1}, p, j).items():
                r[(j, k)] = v
        rows.append(r)
    Kb = kernel(rows, p)
    Kb = rref(Kb, p)[0]
    print('m', m, 'cost+Sen candidates:', Kb.shape[0], ' Sigma:', S[m].shape[0])
    sig = vecs(rows_to_elems(S[m], E.lead[m]), idx)
    for e, row in zip(rows_to_elems(Kb, idx), Kb):
        inS = rank_mod(np.vstack([sig, row[None, :]]), p) == rank_mod(sig, p)
        print('  ', 'IN ' if inS else 'out', ' + '.join(f'{c}*g{n}' for n, c in sorted(e.items())))
