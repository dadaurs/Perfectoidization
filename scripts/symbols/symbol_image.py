"""im sigma_{n,i} for mu^g as a subspace of B/u, one slot family at a time.

For a in A^flat write a = sum_rho T^rho h_rho(x).  For fixed tau the slots rho = (tau+nu)/p, nu in [0,p)^g,
are coupled by F:  the tau-slot of F(a) is  H = sum_nu x^nu h_nu(x^p).  Hence, independently of tau,

    M'(m, j) = { (lt_m h_nu)_nu : v(h_nu) >= m for all nu,  v(H) >= pm + j }  inside  (+)_nu Sigma_m,

and M(m, j) = (+)_tau M'(m, j);  im sigma_{n,i} = F^{n-1}_* M(p^{n-1}-i, pi).
With --level0 only nu = 0 is used (twisted level 0: rho = 0).
With --nyg the space  Sigma'_m cap Nbar_{2p}  (lifts y + u b, b arbitrary) is computed instead of M'(m,2p):
by Conjecture 5.1 it is cut out by  H in u^{pm+p}(P + u^p C).

    python scripts/symbols/symbol_image.py p g m i [--level0] [--nyg]
"""
import sys
import itertools
import numpy as np
from mu_engine import Mu, filt, monomials, rank_mod, mm, rref_left


def compute(p, g, m, i, level0=False, nyg=False, verbose=True):
    bound = m + i
    mons = monomials(p, g, bound)
    Ds = max(max(M) for M in mons)
    Es = Mu(p, g, Ds, m + 1)
    Xs = Es.table(mons)
    lev, Vm = filt(np.eye(len(mons), dtype=np.int64), Xs, p, kmax=m, weights=Es.colweight)
    L = mm(Vm, Xs[m], p)                       # leading terms lt_m of the basis of Fil^m cap P_bound
    nus = [tuple([0] * g)] if level0 else list(itertools.product(range(p), repeat=g))
    T = p * (m + i)
    Db = p * Ds + (0 if level0 else p - 1)
    Eb = Mu(p, g, Db, T)
    rs = Vm.shape[0]
    # table of the elements x^nu h_r(x^p), h_r the rows of Vm
    Xb = np.zeros((T, len(nus) * rs, len(Eb.cols)), dtype=np.int8)
    for a, nu in enumerate(nus):
        big = [tuple(p * Mi + ni for Mi, ni in zip(M, nu)) for M in mons]
        tab = Eb.table(big)                    # (T, mons, cols)
        for k in range(T):
            Xb[k, a * rs:(a + 1) * rs, :] = mm(Vm, tab[k], p)
        del tab
    ignore = None
    if nyg:
        assert i == 2
        deg = Eb.coldeg
        def ignore(k):
            s = k - (p * m + p)
            if s < 0:
                return None
            return Eb.first & (deg == s)
    _, K = filt(np.eye(len(nus) * rs, dtype=np.int64), Xb, p, kmax=T, ignore=ignore, weights=Eb.colweight)
    # symbols: for each nu block, K[:, block] @ L
    nc = L.shape[1]
    S = np.zeros((K.shape[0], len(nus) * nc), dtype=np.int64)
    for a in range(len(nus)):
        S[:, a * nc:(a + 1) * nc] = mm(K[:, a * rs:(a + 1) * rs], L, p)
    P_, _, R = rref_left(S, p)
    dimSigma = rank_mod(L, p)
    res = dict(p=p, g=g, m=m, i=i, nus=nus, cols=Es.cols, R=R, dimSigma=dimSigma, first=Es.first, deg=Es.coldeg)
    if verbose:
        fo_mask = np.tile(Es.first, len(nus))
        fo = R.shape[0] - rank_mod(R[:, ~fo_mask], p)
        print(f'p={p} g={g} m={m} i={i} {"level0 " if level0 else ""}{"Nbar_2p " if nyg else ""}: '
              f'dim Sigma_m = {dimSigma} (x{len(nus)} slots), dim = {R.shape[0]}, first-order part {fo}', flush=True)
    return res


def as_dict_rows(res):
    """rows of R as dicts keyed by (nu, digit index)."""
    nc = len(res['cols'])
    out = []
    for row in res['R']:
        d = {}
        for c in np.nonzero(row)[0]:
            d[(res['nus'][c // nc], res['cols'][c % nc])] = int(row[c])
        out.append(d)
    return out


def show(res, limit=40):
    for d in as_dict_rows(res)[:limit]:
        print('   ', ' + '.join(f'{v}*y^{nu}b{n}' for (nu, n), v in sorted(d.items())))


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    p, g, m, i = map(int, args[:4])
    res = compute(p, g, m, i, level0='--level0' in sys.argv, nyg='--nyg' in sys.argv)
    if '--show' in sys.argv:
        show(res)
