"""Lubin-Tate dual of degree d (dimension g = d-1): the pure part of S_m
modulo j = (x_{g-1}^(1/p)), and property (V), for all m <= 2p^2.

Model (notes/lt-dual-diagonal-filtration.md, Section 2):
    T_j = u w_j,  w_0^p = -T_{g-1}^(1/p) + u^p v_0,
    w_j^p = -u w_{j-1} + u^p v_j  (j >= 1).
In s(A^flat) every v_j occurs with u^(2p), so v_j^p only occurs with u^(2p^2)
and only  cbar_{j,1} = v_j^p mod u  is needed at u^(2p^2).  By Proposition 3.2
of notes/symbols/Q5-stuck-P.md,  V^*(cbar_{j,1}) = rbar_j^p, which gives
    cbar_{0,1} = -x_{g-2}^(1/p)  mod j,     cbar_{j,1} = 0  mod j  (j >= 1).
So the expansion is exact below u^(2p^2), and exact modulo j at u^(2p^2).

usage: python ltdual_2p2.py p d K
"""
import sys, itertools
import numpy as np
from symbols_prod import rref_mod_p, rank_mod_p


def normal_form(p, g, Q, mu, cut):
    """T^(mu/Q) modulo u^cut, cut <= 2p^2+1; keys (a, rho, E, F)."""
    work = {(0, tuple(mu), (0,) * g, (0,) * g): 1}
    out = {}
    while work:
        (a, mu, E, F), c = work.popitem()
        c %= p
        if c == 0 or a >= cut:
            continue
        mu, E, F = list(mu), list(E), list(F)
        for j in range(g):
            if mu[j] >= Q:
                q, r = divmod(mu[j], Q)
                mu[j] = r; E[j] += q; a += q
        if a >= cut:
            continue
        j = next((j for j in range(g) if F[j] >= p), None)
        if j is not None:
            assert a == 2 * p * p, (a, mu, E, F)
            if j == 0 and g >= 2:
                F[0] -= p
                mu[g - 2] += Q // p
                key = (a, tuple(mu), tuple(E), tuple(F))
                work[key] = (work.get(key, 0) - c) % p
            elif j == 0 and g == 1:
                raise NotImplementedError
            continue
        j = next((j for j in range(g) if E[j] >= p), None)
        if j is None:
            key = (a, tuple(mu), tuple(E), tuple(F))
            v = (out.get(key, 0) + c) % p
            if v: out[key] = v
            else: out.pop(key, None)
            continue
        E[j] -= p
        F2 = list(F); F2[j] += 1
        key = (a + p, tuple(mu), tuple(E), tuple(F2))
        work[key] = (work.get(key, 0) + c) % p
        if j >= 1:
            E2 = list(E); E2[j - 1] += 1
            key = (a + 1, tuple(mu), tuple(E2), tuple(F))
        else:
            mu2 = list(mu); mu2[g - 1] += Q // p
            key = (a, tuple(mu2), tuple(E), tuple(F))
        work[key] = (work.get(key, 0) - c) % p
    return out


def main():
    p, d, K = map(int, sys.argv[1:4])
    g = d - 1
    Q = p ** K
    mmax = 2 * p * p
    cut = mmax + 1
    monos, exps = [], []
    for mu in itertools.product(range((mmax + 1) * Q), repeat=g):
        if sum(x // Q for x in mu) > mmax:
            continue
        e = normal_form(p, g, Q, mu, cut)
        if e:
            monos.append(mu); exps.append(e)
    keys = sorted({k for e in exps for k in e})
    kidx = {k: j for j, k in enumerate(keys)}
    nm, nk = len(monos), len(keys)
    print(f"LT dual p={p} d={d} K={K}: {nm} monomials with v <= {mmax}, {nk} basis elements")
    M = np.zeros((nm, nk), dtype=np.int16)
    for r, e in enumerate(exps):
        for k, c in e.items():
            M[r, kidx[k]] = c
    ustart = [sum(1 for k in keys if k[0] < m) for m in range(cut + 1)]
    zero = (0,) * g
    unit = Q // p
    in_j = lambda k: k[1][g - 1] >= unit
    r = 0
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    for m in range(0, mmax + 1):
        lo, hi = ustart[m], ustart[m + 1]
        sub = M[r:, lo:hi].copy()
        cols = keys[lo:hi]
        dimS = rank_mod_p(sub, p)
        # pure part modulo j: S_m cap (A + j B/u), projected to A/j.
        # columns outside A that are not in j(B/u): pivot on them first
        nonpure = [j for j, k in enumerate(cols) if not (k[2] == zero and k[3] == zero) and not in_j(k)]
        purej = [j for j, k in enumerate(cols) if k[2] == zero and k[3] == zero and not in_j(k)]
        S = sub[:, nonpure + purej].copy()
        S, rk = rref_mod_p(S, p, ncols_pivot=len(nonpure))
        rest = S[rk:, len(nonpure):]
        outj = rank_mod_p(rest, p) if len(rest) and purej else 0
        vcols = [j for j, k in enumerate(cols) if k[2] == zero and not in_j(k)]
        dimV = rank_mod_p(sub[:, vcols], p) if vcols and len(sub) else 0
        if m >= 1:
            tag = " (exact mod j only)" if m == mmax else ""
            print(f"m={m:3d} dim S_m={dimS:5d}{tag}  pure symbols mod j: {outj:3d}   dim V^*(S_m)={dimV:3d}", flush=True)
        for c in range(lo, hi):
            nz = np.nonzero(M[r:, c])[0]
            if len(nz) == 0:
                continue
            k = r + nz[0]
            if k != r:
                M[[r, k]] = M[[k, r]]
            M[r] = (M[r] * inv[int(M[r, c])]) % p
            idx = np.nonzero(M[r + 1:, c])[0] + r + 1
            if len(idx):
                M[idx] = (M[idx] - np.outer(M[idx, c], M[r])) % p
            r += 1


if __name__ == "__main__":
    main()
