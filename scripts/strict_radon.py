"""R^+_N = image in V_N of {w > 1}:  f in Rad_N such that a -> [y^q] iota_a^* f
is the restriction of an F_p-linear form in a mod p.  Compare with L_N (branch bound).
    python scripts/strict_radon.py 3 2
"""
import sys
import numpy as np
from math import comb
from radon import rank_mod_p, lines


def table(p, q, a, D):
    base = np.array([0] + [comb(a, k) % p for k in range(1, D)], dtype=np.int64)
    out = np.zeros((q, D), dtype=np.int64); out[0, 0] = 1
    for l in range(1, q):
        out[l] = np.convolve(out[l - 1], base)[:D] % p
    return out


def main():
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N
    D = q + 1
    rows, top = [], []
    L = lines(p, q)
    for a1, a2 in L:
        T1, T2 = table(p, q, a1, D), table(p, q, a2, D)
        blk = np.zeros((D, q * q), dtype=np.int64)
        for l1 in range(q):
            for l2 in range(q):
                blk[:, l1 * q + l2] = np.convolve(T1[l1], T2[l2])[:D] % p
        rows.append(blk[:q]); top.append(blk[q])
    R = np.vstack(rows)
    dimRad = q * q - rank_mod_p(R, p)
    # add unknowns (g1,g2): require top_a(f) - a1*g1 - a2*g2 = 0
    T = np.vstack(top)
    lin = np.array([[-(a1 % p), -(a2 % p)] for a1, a2 in L], dtype=np.int64) % p
    big = np.block([[R, np.zeros((R.shape[0], 2), dtype=np.int64)], [T, lin]])
    dimplus = q * q + 2 - rank_mod_p(big, p) - (2 - rank_mod_p(lin, p))
    # subtract the kernel directions with f = 0 (none if lin has rank 2)
    print(f'p={p} N={N}: dim Rad_N={dimRad}, dim R^+_N={dimplus}')


if __name__ == '__main__':
    main()
