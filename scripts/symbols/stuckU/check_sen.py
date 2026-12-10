"""Checks for Proposition 5.1 of notes/symbols/Q5-stuck-U.md on the computed Sigma_m (mu^2 over F_p, m < T):

    python3 check_sen.py p T

  D : D_j(Sigma_m) = 0 for D_j = sum_k t_k d_k^{p^j}, j = 1, 2, 3 (Sen derivations);
  V : no gamma_{pn'} occurs in Sigma_m (Frobenius);
  M2: Sigma_m is stable under M_2(F_p) (generators of GL_2, two singular matrices);
  gl: t_l d_k^p maps Sigma_m into Sigma_{m+1} for all k, l.
"""
import sys, itertools
import numpy as np
from dual import Engine, rank_mod
from gam import *

p, T = int(sys.argv[1]), int(sys.argv[2])
E = Engine(p, T)
S = E.sigma()
bad = []
ngl = 0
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
    # gl_2: t_l d_k^p : Sigma_m -> Sigma_{m+1}
    if m + 1 < T and m + 1 in S:
        idx1 = E.lead[m + 1]
        els1 = rows_to_elems(S[m + 1], idx1)
        base1 = vecs(els1, idx1)
        r1 = rank_mod(base1, p) if base1.shape[0] else 0
        for k in (0, 1):
            for l in (0, 1):
                for e in els:
                    r = {}
                    for n, c in e.items():
                        if n[k] >= p:
                            nn = list(n); nn[k] -= p; nn[l] += 1
                            r[tuple(nn)] = (r.get(tuple(nn), 0) + c * nn[l]) % p
                    r = {a: b for a, b in r.items() if b}
                    if not r:
                        continue
                    ngl += 1
                    try:
                        M = vecs([r], idx1)
                    except KeyError:
                        bad.append(('gl-index', m, k, l)); continue
                    if rank_mod(np.vstack([base1, M]), p) != r1:
                        bad.append(('gl', m, k, l))
print('p', p, 'T', T, 'violations:', bad if bad else 'none', ' (nonzero images t_l d_k^p y tested: %d)' % ngl)
