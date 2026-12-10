"""Symbol spaces Sigma_m = lt_m(Fil^m P), 0 <= m < T, for mu^g at twisted level 0, saved to a pickle.

    python scripts/symbols/sigma_table.py p g T out.pkl

The pickle holds {m: list of dicts {digit multi-index: coefficient}} (reduced echelon basis of Sigma_m).
"""
import sys, pickle
import numpy as np
from mu_engine import Mu, filt, monomials, rref_left

def sigma_table(p, g, T):
    mons = monomials(p, g, T)
    D = max(max(M) for M in mons)
    E = Mu(p, g, D, T)
    X = E.table(mons)
    levels, rest = filt(np.eye(len(mons), dtype=np.int64), X, p, weights=E.colweight)
    out = {}
    for k in range(T):
        rows = []
        if k in levels:
            R = rref_left(levels[k][1], p)[2]
            for row in R:
                rows.append({E.cols[c]: int(row[c]) for c in np.nonzero(row)[0]})
        out[k] = rows
    return out

if __name__ == '__main__':
    p, g, T = map(int, sys.argv[1:4])
    tab = sigma_table(p, g, T)
    with open(sys.argv[4], 'wb') as f:
        pickle.dump(dict(p=p, g=g, T=T, sigma=tab), f)
    print('dims', [len(tab[k]) for k in range(T)])
