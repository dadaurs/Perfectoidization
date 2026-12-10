"""Dimensions of the symbol spaces Sigma_m = lt_m(Fil^m P) for mu^g (twisted level 0), with
their first-order part (Sigma_m cap k[wbar]) and the maximal conjugate degree that occurs.

    python scripts/symbols/sigma_dims.py p g T
"""
import sys
import numpy as np
from mu_engine import Mu, filt, monomials, rank_mod, bsum

def main():
    p, g, T = map(int, sys.argv[1:4])
    mons = monomials(p, g, T)
    D = max(max(M) for M in mons)
    E = Mu(p, g, D, T)
    X = E.table(mons)
    V = np.eye(len(mons), dtype=np.int64)
    levels, rest = filt(V, X, p, weights=E.colweight)
    print(f'p={p} g={g} T={T}: {len(mons)} monomials, D={D}; rest (order >= T): {rest.shape[0]}')
    nfo = sum(1 for n in E.cols if all(ni < p for ni in n))
    for k in range(T):
        if k not in levels:
            print(f'm={k}: dim 0'); continue
        H, S = levels[k]
        d = S.shape[0]
        fo = d - rank_mod(S[:, ~E.first], p)
        maxdeg = int(E.coldeg[np.nonzero(S.any(axis=0))[0]].max())
        # number of first-order monomials wbar^nu of weight -k, nu != 0, |nu| <= k
        cand = sum(1 for n in E.cols if all(ni < p for ni in n) and sum(n) % p == k % p and 0 < sum(n) <= k)
        print(f'm={k}: dim {d}, first-order part {fo} (wbar^nu candidates {cand}), max conj degree {maxdeg}')

if __name__ == '__main__':
    main()
