"""Candidate space from: cost bound d(n) <= m, Sen weight, D_j = 0, M_2(F_p)-stability, restriction to lines.
Compare with Sigma_m."""
import sys, itertools
import numpy as np
from dual import Engine, rank_mod, rref
from gam import *

def dcost(n, p):
    s = 0
    for nk in n:
        while nk:
            s += nk; nk //= p
            s += (p - 1) * nk  # sum_l p^l floor(n/p^l): n + p*floor(n/p) + ...
            # careful: implemented below properly
    return s

def d1(n, p):
    s, pw = 0, 1
    while n >= pw:
        s += pw * (n // pw); pw *= p
    return s

def cost(n, p):
    return d1(n[0], p) + d1(n[1], p)

def kernel(rows, p):
    """rows: list of dicts (image of each basis vector); returns basis (matrix) of the kernel."""
    keys = sorted({k for r in rows for k in r}, key=repr)
    if not keys:
        return np.eye(len(rows), dtype=np.int64)
    pos = {k: i for i, k in enumerate(keys)}
    M = np.zeros((len(rows), len(keys)), dtype=np.int64)
    for i, r in enumerate(rows):
        for k, v in r.items():
            M[i, pos[k]] = v
    R, piv, Tm, rank = rref(M, p)
    return Tm[rank:]

if __name__ == '__main__':
    p, T = int(sys.argv[1]), int(sys.argv[2])
    E = Engine(p, T)
    S = E.sigma()
    gens = [((1, 1), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 0)), ((1, 0), (0, 0))]
    g0 = 2
    while pow(g0, (p - 1) // 2, p) == 1 and p > 3: g0 += 1
    gens.append(((g0, 0), (0, 1)))
    for m in range(1, T):
        idx = [n for n in E.lead[m] if cost(n, p) <= m and (cost(n, p) - m) % p == 0 and not (n[0] % p == 0 and n[1] % p == 0)]
        if not idx:
            print(m, 'dim Sigma', S[m].shape[0], 'cand 0'); continue
        pos = {n: i for i, n in enumerate(idx)}
        # D_j kernel
        rows = []
        for n in idx:
            r = {}
            for j in (1, 2, 3):
                for k, v in Dj({n: 1}, p, j).items():
                    r[(j, k)] = v
            # line restriction: t1 -> lam t, t2 -> mu t must land in gamma_r, r = m mod p
            for lam, mu in [(1, c) for c in range(p)] + [(0, 1)]:
                N = n[0] + n[1]
                if N % p == m % p and N < p and N > 0:
                    continue
                if N == 0: continue
                c = pow(lam, n[0], p) * pow(mu, n[1], p) * comb(N, n[0]) % p
                if c:
                    r[('line', lam, mu, N)] = c
            rows.append(r)
        Kb = kernel(rows, p)          # rows: basis of candidate space (over idx)
        # M2-stability: iterate
        changed = True
        while changed and Kb.shape[0]:
            changed = False
            els = rows_to_elems(Kb, idx)
            for g in gens:
                # image of each basis element; require image in span(Kb)
                imgs = []
                ok_idx = True
                for e in els:
                    im = lin(e, g, p)
                    imgs.append(im)
                # build matrix over extended index
                ext = sorted({n for im in imgs for n in im} | set(idx))
                epos = {n: i for i, n in enumerate(ext)}
                B = np.zeros((len(els), len(ext)), dtype=np.int64)
                for i, e in enumerate(els):
                    for n, c in e.items(): B[i, epos[n]] = c
                I = np.zeros((len(els), len(ext)), dtype=np.int64)
                for i, im in enumerate(imgs):
                    for n, c in im.items(): I[i, epos[n]] = c
                # find combos x with x@I in rowspace(B): kernel of [I ; B] combos...
                r0 = B.shape[0]
                M = np.vstack([I, B])
                R, piv, Tm, rank = rref(M, p)
                Nl = Tm[rank:]            # left kernel: x@I + z@B = 0
                Xs = Nl[:, :r0] % p
                rk = rank_mod(Xs, p) if Xs.size else 0
                if rk < r0:
                    Rx = rref(Xs, p)[0] if Xs.size else np.zeros((0, r0), dtype=np.int64)
                    Kb = mm(Rx, Kb, p)
                    changed = True
                    break
        print(m, 'dim Sigma', S[m].shape[0], 'cand', Kb.shape[0], '#idx', len(idx))
