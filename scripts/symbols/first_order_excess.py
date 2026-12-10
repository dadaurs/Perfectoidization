"""First-order part of im sigma_{n,i} for mu^g versus the naive Bockstein-lift formula.

RESULT: the formula below is correct for j = p (it is Proposition 1.6 of symbol-image.md) and is REFUTED for
j >= 2p (log of refuted guesses in notes/symbols/Q5-symbol-image-conjectures.md, entry R3).  Kept as a record.

A first-order class is  ybar = sum_nu a_nu wbar^nu  (a_nu in A, nu in N_m = {nu != 0, nu_k < p, |nu| = m mod p,
|nu| <= m}).  Its Bockstein lift is  Psi~ = sum_nu a~_nu f~^nu in A^flat  (f~_k a lift of rbar_k; for mu,
F f~_k = -l(T_k), l(x) = x eps(x) the truncated logarithm).  Naive guess:

    ybar in M(m, j)   iff   v(F Psi~) >= j for suitable lifts a~_nu of a_nu.

In one slot family: a_nu = sum_{nu'} c y^{nu'},  F a~_nu = H_nu(x) = sum c x^{nu'} + (multiples of x_k^p), and the
condition is  v( sum_nu H_nu(x) prod_k (-l(x_k))^{nu_k} ) >= j.

    python scripts/symbols/first_order_excess.py p g m i
"""
import sys, itertools
import numpy as np
from mu_engine import Mu, filt, monomials, rank_mod, mm, rref_left, bsum
from symbol_image import compute, as_dict_rows
from analyze_sigma import span_dim


def eps_inverse_powers(p):
    """coefficients (mod x^p) of eps(x)^(-e), e = 0..p-1, eps = sum_{i=1}^{p-1} (-1)^(i-1) x^(i-1)/i."""
    eps = [0] * p
    for i in range(1, p):
        eps[i - 1] = ((-1) ** (i - 1) * pow(i, -1, p)) % p
    inv = [1] + [0] * (p - 1)                # inverse of eps mod x^p
    for d in range(1, p):
        inv[d] = (-sum(eps[k] * inv[d - k] for k in range(1, d + 1))) % p
    pows = [[1] + [0] * (p - 1)]
    for e in range(1, p):
        prev = pows[-1]
        cur = [sum(prev[k] * inv[d - k] for k in range(d + 1)) % p for d in range(p)]
        pows.append(cur)
    return pows


def predicted(p, g, m, j):
    Nm = [nu for nu in itertools.product(range(p), repeat=g) if sum(nu) % p == m % p and 0 < sum(nu) <= m]
    rows = []
    for nu in Nm:
        mus = [mu for mu in itertools.product(range(j + 1), repeat=g)
               if bsum(tuple(a + b for a, b in zip(mu, nu)), p) < j]
        rows += [(nu, mu) for mu in mus]
    big = [tuple(a + b for a, b in zip(mu, nu)) for nu, mu in rows]
    D = max(max(M) for M in big)
    E = Mu(p, g, D, j)
    X = E.table(big)
    _, K = filt(np.eye(len(rows), dtype=np.int64), X, p, kmax=j, weights=E.colweight)
    ipow = eps_inverse_powers(p)
    out = []
    # monomials x^mu of H_nu with v(x^{mu+nu}) >= j are unconstrained
    free = [(nu, mu) for nu in Nm for mu in itertools.product(range(p), repeat=g)
            if bsum(tuple(a + b for a, b in zip(mu, nu)), p) >= j]
    kernel = [list(zip(kv, rows)) for kv in K] + [[(1, fr)] for fr in free]
    for kv in kernel:
        d = {}
        for c, (nu, mu) in kv:
            if c == 0 or any(x >= p for x in mu):
                continue
            # H_nu = (-1)^|nu| G_nu eps^{-nu} mod (x^p):  multiply x^mu by prod_k eps(x_k)^{-nu_k}
            sign = (-1) ** sum(nu)
            for shift in itertools.product(range(p), repeat=g):
                tgt = tuple(a + b for a, b in zip(mu, shift))
                if any(x >= p for x in tgt):
                    continue
                coef = int(c) * sign
                for k in range(g):
                    coef = coef * ipow[nu[k]][shift[k]]
                coef %= p
                if coef:
                    d[(tgt, nu)] = (d.get((tgt, nu), 0) + coef) % p
        d = {k: v for k, v in d.items() if v}
        if d:
            out.append(d)
    return out


def main():
    p, g, m, i = map(int, sys.argv[1:5])
    j = p * i
    res = compute(p, g, m, i)
    R = res['R']
    nc = len(res['cols'])
    fo_mask = np.tile(res['first'], len(res['nus']))
    if R.shape[0]:
        _, Nl, _ = rref_left(R[:, ~fo_mask], p)
        Rfo = mm(Nl, R, p)
    else:
        Rfo = R
    res2 = dict(res); res2['R'] = Rfo
    actual = [d for d in as_dict_rows(res2) if d]
    pred = predicted(p, g, m, j)
    da, dp, ds = span_dim([actual], p), span_dim([pred], p), span_dim([actual, pred], p)
    print(f'p={p} g={g} m={m} j={j}: first-order part of M\'(m,j): {da};  Bockstein-lift prediction: {dp};  '
          f'sum: {ds}  ->  {"EQUAL" if da == dp == ds else "DIFFERENT"}')


if __name__ == '__main__':
    main()
