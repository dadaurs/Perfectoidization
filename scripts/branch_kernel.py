"""Lower bound for Jbar = J/pJ (G = mu^2) coming from the branches {a.t unit}:
    L_N = sum over a in P^1(F_p) of  ybar_a * {F in V_N : w_a(F) > 1 - 1/p},
where ybar_a = (1+x1^{1/p})^{a1}(1+x2^{1/p})^{a2} - 1 and w_a is the minimal order
along the lines Z_p t with a.t a unit.  Compare with Rad_N and with degree.
    python scripts/branch_kernel.py 3 2
"""
import sys
from itertools import product
import numpy as np
from radon import power_table, rank_mod_p, lines, restriction_matrix


def nullspace_mod_p(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        if r == rows:
            break
        nz = np.flatnonzero(M[r:, c])
        if nz.size == 0:
            continue
        i = r + nz[0]
        M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        others = np.flatnonzero(M[:, c]); others = others[others != r]
        M[others] = (M[others] - np.outer(M[others, c], M[r])) % p
        piv.append(c); r += 1
    free = [c for c in range(cols) if c not in set(piv)]
    basis = np.zeros((len(free), cols), dtype=np.int64)
    for k, f in enumerate(free):
        basis[k, f] = 1
        for row, c in enumerate(piv):
            basis[k, c] = (-M[row, f]) % p
    return basis


def mult_matrix(p, q, poly):
    """Matrix of multiplication by poly (dict (i,j)->c) on V_N in the monomial basis."""
    Mx = np.zeros((q * q, q * q), dtype=np.int64)
    for (i, j), c in poly.items():
        for l1 in range(q - i):
            for l2 in range(q - j):
                Mx[(l1 + i) * q + l2 + j, l1 * q + l2] += c
    return Mx % p


def main():
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N
    m = q - q // p
    step = q // p
    gens = []
    for a1, a2 in [(1, b) for b in range(p)] + [(0, 1)]:
        # lines t with a.t unit mod p
        rows = []
        for t1, t2 in lines(p, q):
            if (a1 * t1 + a2 * t2) % p == 0:
                continue
            T1, T2 = power_table(p, q, t1), power_table(p, q, t2)
            blk = np.zeros((m + 1, q * q), dtype=np.int64)
            for l1 in range(q):
                for l2 in range(q):
                    blk[:, l1 * q + l2] = np.convolve(T1[l1], T2[l2])[:m + 1] % p
            rows.append(blk)
        Ma = nullspace_mod_p(np.vstack(rows), p)          # {w_a > 1-1/p}
        # ybar_a = (1+x1^step)^a1 (1+x2^step)^a2 - 1
        from math import comb
        poly = {}
        for i in range(a1 + 1):
            for j in range(a2 + 1):
                if i or j:
                    poly[i * step, j * step] = comb(a1, i) * comb(a2, j) % p
        Y = mult_matrix(p, q, poly)
        gens.append((Ma @ Y.T) % p)
    L = np.vstack(gens)
    dimL = rank_mod_p(L, p)
    RR = restriction_matrix(p, N, q)
    inRad = not np.any((RR @ L.T) % p)
    dimRad = q * q - rank_mod_p(RR, p)
    deg = np.add.outer(np.arange(q), np.arange(q)).ravel()
    gt1 = int(np.sum(deg > q)); eq1 = int(np.sum(deg == q))
    # which degree-one monomials lie in L ?
    hits = 0
    for idx in np.flatnonzero(deg == q):
        e = np.zeros((1, q * q), dtype=np.int64); e[0, idx] = 1
        if rank_mod_p(np.vstack([L, e]), p) == dimL:
            hits += 1
    print(f'p={p} N={N}: dim L_N={dimL}, L_N in Rad_N: {inRad}, dim Rad_N={dimRad}, '
          f'#monomials deg>1: {gt1}, deg=1: {eq1}, deg-1 monomials in L_N: {hits}')


if __name__ == '__main__':
    main()
