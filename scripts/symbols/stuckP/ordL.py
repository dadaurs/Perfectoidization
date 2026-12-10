"""For G = G1 x G2 (kinds LT2, mu) and m <= 2p^2: the least L-adic order
    eps_m = min{ ord_L(a) : 0 != a in Fil^m },   ord_L = least |floor(alpha)|
over the monomials T^alpha of a  (L = (T_1, T_2) = ker theta_0).
Lemma 4.1 of the note: Fil^{pj} subset L^{j+1} implies (V) at level pj.

usage: python ordL.py p kind1 kind2
"""
import sys
import numpy as np
from prod_engine import Factor, tensor


def main():
    p = int(sys.argv[1]); k1, k2 = sys.argv[2], sys.argv[3]
    mmax = 2 * p * p
    cut = mmax + 1
    F1, F2 = Factor(k1, p), Factor(k2, p)
    N1 = [n for n in range(0, 40 * p * p * F1.Q) if F1.v(n) <= mmax]
    N2 = [n for n in range(0, 40 * p * p * F2.Q) if F2.v(n) <= mmax]
    monos = [(n1, n2) for n1 in N1 for n2 in N2 if F1.v(n1) + F2.v(n2) <= mmax]
    ordL = np.array([n1 // F1.Q + n2 // F2.Q for n1, n2 in monos])
    exps = [tensor(F1.s(n1), F2.s(n2), cut, p) for n1, n2 in monos]
    keys = sorted({k for e in exps for k in e})
    kidx = {k: j for j, k in enumerate(keys)}
    nm, nk = len(monos), len(keys)
    M = np.zeros((nm, nk + nm), dtype=np.int16)
    for r, e in enumerate(exps):
        for k, c in e.items():
            M[r, kidx[k]] = c
        M[r, nk + r] = 1
    ustart = [sum(1 for k in keys if k[0] < m) for m in range(cut + 1)]
    r = 0
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    print(f"p={p} G={k1}x{k2}: {nm} monomials with v <= {mmax}")
    for m in range(0, mmax + 1):
        sub = M[r:, nk:]
        used = np.nonzero(np.any(sub != 0, axis=0))[0]
        eps = int(ordL[used].min())
        print(f"m={m:3d}  min ord_L on Fil^m = {eps:3d}   floor(m/p)+1 = {m // p + 1}"
              + ("" if eps >= m // p + 1 or m == 0 else "   <-- Fil^m not in L^(m/p+1)"))
        lo, hi = ustart[m], ustart[m + 1]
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
