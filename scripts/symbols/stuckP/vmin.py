"""For G = G1 x G2 (kinds LT2, mu) and each m <= 2p^2 compute
    mu_m = min{ v(V a) : a in Fil^m },   capped at 2p+1,
where V is the tilt of the Verschiebung: V = F on an LT2 factor, V = id on a
mu factor.  Property (V) of the note says mu_m > m/p for m >= 1.

usage: python vmin.py p kind1 kind2
"""
import sys
import numpy as np
from prod_engine import Factor, tensor
from symbols_prod import rref_mod_p


def main():
    p = int(sys.argv[1]); k1, k2 = sys.argv[2], sys.argv[3]
    mmax = 2 * p * p
    cut = mmax + 1
    F1, F2 = Factor(k1, p), Factor(k2, p)
    N1 = [n for n in range(0, 40 * p * p * F1.Q) if F1.v(n) <= mmax]
    N2 = [n for n in range(0, 40 * p * p * F2.Q) if F2.v(n) <= mmax]
    monos = [(n1, n2) for n1 in N1 for n2 in N2 if F1.v(n1) + F2.v(n2) <= mmax]
    exps = [tensor(F1.s(n1), F2.s(n2), cut, p) for n1, n2 in monos]
    keys = sorted({k for e in exps for k in e})
    kidx = {k: j for j, k in enumerate(keys)}
    nm, nk = len(monos), len(keys)
    # second block: expansion of V(monomial) modulo u^(2p+1)
    cutV = 2 * p + 1
    def Vm(n1, n2):
        return (n1 * p if k1 == 'LT2' else n1, n2 * p if k2 == 'LT2' else n2)
    vexps = []
    for n1, n2 in monos:
        m1, m2 = Vm(n1, n2)
        vexps.append(tensor(F1.s(m1), F2.s(m2), cutV, p))
    vkeys = sorted({k for e in vexps for k in e})
    vidx = {k: j for j, k in enumerate(vkeys)}
    M = np.zeros((nm, nk + len(vkeys)), dtype=np.int16)
    for r, e in enumerate(exps):
        for k, c in e.items():
            M[r, kidx[k]] = c
    for r, e in enumerate(vexps):
        for k, c in e.items():
            M[r, nk + vidx[k]] = c
    ustart = [sum(1 for k in keys if k[0] < m) for m in range(cut + 1)]
    r = 0
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    print(f"p={p} G={k1}x{k2}: {nm} monomials")
    for m in range(0, mmax + 1):
        # rows r.. span Fil^m / Fil^(2p^2+1) within the monomial span
        sub = M[r:, nk:]
        nzc = np.nonzero(np.any(sub != 0, axis=0))[0]
        mu = min((vkeys[j][0] for j in nzc), default=cutV)
        flag = "" if (m == 0 or p * mu > m) else "   <-- (V) FAILS"
        print(f"m={m:3d}  min v(V a) on Fil^m = {mu if mu < cutV else '>=' + str(cutV)}   m/p = {m / p:.2f}{flag}")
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
