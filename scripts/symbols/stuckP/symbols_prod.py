"""Symbol modules S_m, m <= 2p^2, for a product G1 x G2 of one-dimensional
groups (kinds 'LT2', 'mu'), exactly (prod_engine.py).

usage: python symbols_prod.py p kind1 kind2 [mmax] [degree]

For each m: dim S_m (in the slot family of exponents T1^(n/Q1) T2^(n/Q2));
the pure part S_m cap A; whether S_m cap A lies in j; and property (V):
S_m subset (wbar_1, wbar_2), i.e. no digit monomial x^rho Wbar^c with
x^rho not in j occurs in a symbol.
With `degree` (an integer mod p^2-1) only the part of that degree for the
Z/(p^2-1)-grading of the first LT2 factor is computed.
"""
import sys
import numpy as np
from prod_engine import Factor, tensor


def rref_mod_p(M, p, ncols_pivot=None):
    """Row-reduce M (int array) mod p in place, pivoting only in the first
    ncols_pivot columns.  Returns (M, pivot_rows)."""
    M %= p
    rows, cols = M.shape
    if ncols_pivot is None:
        ncols_pivot = cols
    r = 0
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    for c in range(ncols_pivot):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * inv[int(M[r, c])]) % p
        idx = np.nonzero(M[:, c])[0]
        idx = idx[idx != r]
        if len(idx):
            M[idx] = (M[idx] - np.outer(M[idx, c], M[r])) % p
        r += 1
    return M, r


def rank_mod_p(M, p):
    M = M.copy()
    _, r = rref_mod_p(M, p)
    return r


def main():
    p = int(sys.argv[1])
    k1, k2 = sys.argv[2], sys.argv[3]
    mmax = int(sys.argv[4]) if len(sys.argv) > 4 else 2 * p * p
    deg = int(sys.argv[5]) if len(sys.argv) > 5 else None
    F1, F2 = Factor(k1, p), Factor(k2, p)
    cut = mmax + 1
    assert cut <= F1.cut
    # monomials T1^(n1/Q1) T2^(n2/Q2) with v <= mmax
    N1 = [n for n in range(0, 40 * p * p * F1.Q) if F1.v(n) <= mmax]
    N2 = [n for n in range(0, 40 * p * p * F2.Q) if F2.v(n) <= mmax]
    # v is nondecreasing in n for both kinds, so these are initial segments
    assert N1 == list(range(len(N1))) and N2 == list(range(len(N2)))
    monos = []
    for n1 in N1:
        if deg is not None and (F1.degree(n1) + 0) % (p * p - 1) != deg % (p * p - 1):
            continue
        for n2 in N2:
            if F1.v(n1) + F2.v(n2) <= mmax:
                monos.append((n1, n2))
    exps = [tensor(F1.s(n1), F2.s(n2), cut, p) for n1, n2 in monos]
    keys = sorted({k for e in exps for k in e})
    kidx = {k: j for j, k in enumerate(keys)}
    print(f"p={p} G={k1}x{k2} mmax={mmax} degree={deg}: {len(monos)} monomials, {len(keys)} basis elements")
    # full matrix: rows monomials, cols basis keys (sorted by u-exponent first), then identity
    nm, nk = len(monos), len(keys)
    M = np.zeros((nm, nk), dtype=np.int16)
    for r, e in enumerate(exps):
        for k, c in e.items():
            M[r, kidx[k]] = c
    # jbar: ideal j = (rbar_1^p, rbar_2^p); for LT2: x^(1/p) i.e. a >= p; for mu: 0
    def in_j(k):
        _, a1, b1, c1, a2, b2, c2 = k
        return (k1 == 'LT2' and a1 >= p) or (k2 == 'LT2' and a2 >= p)
    def in_j2(k):
        _, a1, b1, c1, a2, b2, c2 = k
        return (k1 == 'LT2' and a1 >= 1) or (k2 == 'LT2' and a2 >= 1)
    ustart = [0] * (cut + 1)
    for m in range(cut + 1):
        ustart[m] = sum(1 for k in keys if k[0] < m)
    M, _ = rref_mod_p(M, p, ncols_pivot=0)  # no-op, keeps M mod p
    # echelonize progressively: after eliminating columns with u-exponent < m,
    # the rows without pivot so far span Fil^m (within the monomial span).
    r = 0
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    for m in range(0, mmax + 1):
        # rows r.. are in Fil^m; their u^m-part is S_m
        lo, hi = ustart[m], ustart[m + 1]
        sub = M[r:, lo:hi].copy()
        dimS = rank_mod_p(sub, p)
        cols = keys[lo:hi]
        pure = [j for j, k in enumerate(cols) if k[2] == k[3] == k[5] == k[6] == 0]
        nonpure = [j for j in range(len(cols)) if j not in set(pure)]
        # S_m cap A: reduce with nonpure columns first; rows with no nonpure pivot
        S = sub[:, nonpure + pure].copy()
        S, rk = rref_mod_p(S, p, ncols_pivot=len(nonpure))
        rest = S[rk:, len(nonpure):]
        rest = rest[np.any(rest != 0, axis=1)]
        dimA = rank_mod_p(rest, p) if len(rest) else 0
        # part of S_m cap A outside j: project to pure columns not in j
        pj = [j for j, jj in enumerate(pure) if not in_j(cols[jj])]
        outj = rank_mod_p(rest[:, pj], p) if len(rest) and pj else 0
        pj2 = [j for j, jj in enumerate(pure) if not in_j2(cols[jj])]
        outj2 = rank_mod_p(rest[:, pj2], p) if len(rest) and pj2 else 0
        # (V): projection of S_m to digit monomials x^rho W^c (b1=b2=0), rho not in j
        vcols = [j for j, k in enumerate(cols) if k[2] == 0 and k[5] == 0 and not in_j(k)]
        dimV = rank_mod_p(sub[:, vcols], p) if vcols and len(sub) else 0
        if m >= 1:
            print(f"m={m:3d} dim S_m={dimS:5d}  dim(S_m cap A)={dimA:4d}  "
                  f"dim (S_m cap A)/(.. cap j)={outj:3d}  outside j_2: {outj2:3d}  "
                  f"dim V^*(S_m)={dimV:3d}")
            if outj:
                # print a basis of the pure symbols modulo j
                R = rest[:, pj].copy()
                R, rr = rref_mod_p(R, p)
                for row in R[:rr]:
                    print("     pure symbol mod j:", {cols[pure[pj[j]]][1::3]: int(x) for j, x in enumerate(row) if x})
        # eliminate columns lo..hi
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
