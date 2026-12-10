"""Excess profile of the symbol module of mu^g (one slot family, all p^g slots), all j <= J at once.

For a level m and J >= 0 this computes, for every 0 <= j <= J, the space

    M'(m, j) = { (lt_m h_nu)_nu : h_nu in Fil^m P,  v( sum_nu x^nu h_nu(x^p) ) >= pm + j }  in  Sigma'_m

(notation of notes/symbols/Q5-symbol-image-conjectures.md, 0.7), for arbitrary j (not only multiples of p).
Only h_nu modulo Fil^{m + ceil(J/p)} matters.  The excess filtration of Sigma'_m is returned as a list of
reduced row bases (dicts keyed by (nu, digit multi-index)).

    python scripts/symbols/p53/excess_profile.py p g m J
prints dim M'(m, j) for j = 0..J.
"""
import os
import sys
import itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from mu_engine import Mu, filt, monomials, mm, rref_left, bsum  # noqa: E402


def level_basis(p, g, m, c):
    """Basis rows Vm (over the monomials mons) of (Fil^m P) / (span of x^M, beta(M) >= m + c), and their
    leading terms L = lt_m (rows of zeros for elements of Fil^{m+1})."""
    bound = m + c
    mons = monomials(p, g, bound)
    Ds = max(max(M) for M in mons)
    Es = Mu(p, g, Ds, m + 1)
    Xs = Es.table(mons)
    _, Vm = filt(np.eye(len(mons), dtype=np.int64), Xs, p, kmax=m, weights=Es.colweight)
    L = mm(Vm, Xs[m], p)
    return mons, Ds, Es, Vm, L


def profile(p, g, m, J, nus=None, target=None):
    c = max(1, -(-J // p))
    mons, Ds, Es, Vm, L = level_basis(p, g, m, c)
    if nus is None:
        nus = list(itertools.product(range(p), repeat=g))
    T = p * m + J
    Db = p * Ds + (p - 1)
    Eb = Mu(p, g, Db, T)
    rs = Vm.shape[0]
    # only the steps k = pm .. T-1 matter (v(H) >= pm automatically), and at step k only the columns of
    # Sen weight k mod p can carry a nonzero coefficient; store Xb[k - pm] restricted to those columns.
    selcols = {w: np.nonzero(Eb.colweight == w)[0] for w in range(p)}
    Xb = [np.zeros((len(nus) * rs, len(selcols[k % p])), dtype=np.int8) for k in range(p * m, T)]
    for a, nu in enumerate(nus):
        big = [tuple(p * Mi + ni for Mi, ni in zip(M, nu)) for M in mons]
        tabs = [np.zeros((len(big), len(selcols[k % p])), dtype=np.int64) for k in range(p * m, T)]
        for r, M in enumerate(big):
            if bsum(M, p) >= T:
                continue
            vec = Eb.vec(M)                       # (ncols, T)
            for k in range(p * m, T):
                tabs[k - p * m][r, :] = vec[selcols[k % p], k]
        for k in range(p * m, T):
            Xb[k - p * m][a * rs:(a + 1) * rs, :] = mm(Vm, tabs[k - p * m], p)
        del tabs
    nc = L.shape[1]
    cols = Es.cols

    def symbols(K):
        if K.shape[0] == 0:
            return []
        S = np.zeros((K.shape[0], len(nus) * nc), dtype=np.int64)
        for a in range(len(nus)):
            S[:, a * nc:(a + 1) * nc] = mm(K[:, a * rs:(a + 1) * rs], L, p)
        if S.shape[0] == 0:
            return []
        R = rref_left(S, p)[2]
        out = []
        for row in R:
            d = {}
            for cc in np.nonzero(row)[0]:
                d[(nus[cc // nc], cols[cc % nc])] = int(row[cc])
            out.append(d)
        return out

    V = np.eye(len(nus) * rs, dtype=np.int64)
    if target is not None:
        for k in range(p * m, T):
            V = step(V, Xb[k - p * m], p)
        return explicit_element(p, V, Vm, L, nus, mons, cols, rs, nc, target)
    prof = [symbols(V)]
    for j in range(1, J + 1):
        k = p * m + j - 1
        V = step(V, Xb[k - p * m], p)
        prof.append(symbols(V))
    return dict(p=p, g=g, m=m, J=J, nus=nus, prof=prof)


def step(V, Xk, p):
    """keep the combinations of the rows V whose coefficients in Xk vanish."""
    if V.shape[0] == 0:
        return V
    Bk = mm(V, Xk, p)
    nz = np.nonzero(Bk.any(axis=0))[0]
    if nz.size == 0:
        return V
    _, Nm, _ = rref_left(Bk[:, nz], p)
    return mm(Nm, V, p)


def explicit_element(p, V, Vm, L, nus, mons, cols, rs, nc, target):
    """find a row combination of V (elements with v(H) >= pm+J) whose symbol is target (dict (nu, N) -> coef);
    return {nu: {M: coef}} or None."""
    S = np.zeros((V.shape[0], len(nus) * nc), dtype=np.int64)
    for a in range(len(nus)):
        S[:, a * nc:(a + 1) * nc] = mm(V[:, a * rs:(a + 1) * rs], L, p)
    t = np.zeros(len(nus) * nc, dtype=np.int64)
    colidx = {N: i for i, N in enumerate(cols)}
    for (nu, N), cf in target.items():
        t[nus.index(nu) * nc + colidx[N]] = cf % p
    # solve x S = t: left kernel of [S; -t]
    _, Nk, _ = rref_left(np.vstack([S, (-t) % p]), p)
    sel = [row for row in Nk if row[-1] % p]
    if not sel:
        return None
    row = sel[0]
    x = (row[:-1] * pow(int(row[-1]), -1, p)) % p
    comb = mm(x[None, :], V, p)[0]
    out = {}
    for a, nu in enumerate(nus):
        coeffs = mm(comb[None, a * rs:(a + 1) * rs], Vm, p)[0]
        poly = {mons[i]: int(coeffs[i]) for i in np.nonzero(coeffs)[0]}
        if poly:
            out[nu] = poly
    return out


if __name__ == '__main__':
    p, g, m, J = map(int, sys.argv[1:5])
    r = profile(p, g, m, J)
    print(f'p={p} g={g} m={m}: dim M\'(m,j), j=0..{J}:', [len(x) for x in r['prof']])
