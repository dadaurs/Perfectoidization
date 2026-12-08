"""Radon (line-restriction) description of the mod p fibre for G = mu_{p^infty}^2.

V_N = F_p[x1,x2]/(x1^q, x2^q), q = p^N, x_i = Z_i^{1/q} - 1.
For a primitive a in (Z/q)^2 the restriction to the line Z_p a is
    iota_a^*: x_i -> (1+y)^{a_i} - 1  in F_p[y]/(y^q).
M_N     = {f : iota_a^* f in (y^{m+1}) for all a},  m = q - q/p      (Prop. 10.1)
Rad_N   = {f : iota_a^* f = 0 for all a}                              (mod p Radon kernel)

    python scripts/radon.py 3 2
"""
import sys
from itertools import product

import numpy as np


def rank_mod_p(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        if r == rows:
            break
        piv = np.flatnonzero(M[r:, c])
        if piv.size == 0:
            continue
        i = r + piv[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        nz = np.flatnonzero(M[:, c])
        nz = nz[nz != r]
        if nz.size:
            M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % p
        r += 1
    return r


def lines(p, q):
    reps = [(1, b) for b in range(q)] + [(a, 1) for a in range(0, q, p)]
    return reps


def power_table(p, q, a):
    """Rows: ((1+y)^a - 1)^l mod (p, y^q), l = 0..q-1."""
    base = np.zeros(q, dtype=np.int64)
    c = 1
    for k in range(1, q):
        c = c * (a - k + 1) // k if a >= 0 else 0
        base[k] = c % p
    # binomial(a,k) mod p for 0 <= a < q
    from math import comb
    base = np.array([0] + [comb(a, k) % p for k in range(1, q)], dtype=np.int64)
    out = np.zeros((q, q), dtype=np.int64)
    out[0, 0] = 1
    for l in range(1, q):
        out[l] = np.convolve(out[l - 1], base)[:q] % p
    return out


def restriction_matrix(p, N, cutoff):
    """Rows (a, j<cutoff); columns (l1, l2)."""
    q = p ** N
    blocks = []
    for a1, a2 in lines(p, q):
        T1, T2 = power_table(p, q, a1), power_table(p, q, a2)
        blk = np.zeros((cutoff, q * q), dtype=np.int64)
        for l1 in range(q):
            for l2 in range(q):
                blk[:, l1 * q + l2] = np.convolve(T1[l1], T2[l2])[:cutoff] % p
        blocks.append(blk)
    return np.vstack(blocks)


def main():
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N
    m = q - q // p
    RM = restriction_matrix(p, N, m + 1)
    dimM = q * q - rank_mod_p(RM, p)
    RR = restriction_matrix(p, N, q)
    dimR = q * q - rank_mod_p(RR, p)
    mono_M = sum(1 for l in product(range(q), repeat=2) if sum(l) > m)
    mono_R = sum(1 for l in product(range(q), repeat=2) if sum(l) >= q)
    mono_I1 = sum(1 for l in product(range(q), repeat=2) if sum(x * p // q for x in l) >= p)
    print(f'p={p} N={N}: dim V={q*q} dim M={dimM} (monomials {mono_M}) '
          f'dim Rad={dimR} (monomials {mono_R}) dim I_1={mono_I1}')


if __name__ == '__main__':
    main()
