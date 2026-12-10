"""The branch kernel elements j_c of Q3-proofs (Prop. 3.7) for G = mu^2:
    j = x1^{1/p} * prod_{b=0}^{p^K-1} ( (1+xi1)^b - 1 - xi2 ),  xi_i = x_i^{1/p^{K+c}},
checked at level N = K + c:  w_{e1}(F) > 1-1/p, j in the Radon kernel, strict symbol,
and the first diagonal stage containing j (criterion (10), scripts/verify_diagonal_tables.py).
    python scripts/branch_element_stage.py p K c
"""
import sys
from itertools import product
from math import comb
import numpy as np
from radon import power_table, lines
from verify_diagonal_tables import diagonal_columns, add_multiple


def poly_mul(A, B, p, q):
    C = np.zeros((q, q), dtype=np.int64)
    for (i, j) in zip(*np.nonzero(A)):
        C[i:, j:] = (C[i:, j:] + A[i, j] * B[:q - i, :q - j]) % p
    return C


def element(p, K, c):
    q = p ** (K + c)
    F = np.zeros((q, q), dtype=np.int64); F[0, 0] = 1
    for b in range(p ** K):
        L = np.zeros((q, q), dtype=np.int64)
        for k in range(1, min(b, q - 1) + 1):
            L[k, 0] = comb(b, k) % p
        L[0, 1] = (L[0, 1] - 1) % p
        F = poly_mul(F, L, p, q)
    j = np.zeros((q, q), dtype=np.int64)
    j[q // p:, :] = F[:q - q // p, :]
    return F, j


def restrict(V, p, q, a1, a2, D):
    T1, T2 = power_table(p, q, a1), power_table(p, q, a2)
    out = np.zeros(D, dtype=np.int64)
    for (l1, l2) in zip(*np.nonzero(V)):
        out = (out + V[l1, l2] * np.convolve(T1[l1], T2[l2])[:D]) % p
    return out


def main():
    p, K, c = map(int, sys.argv[1:4])
    N = K + c; q = p ** N; m = q - q // p
    F, j = element(p, K, c)
    wF = min(int(np.flatnonzero(restrict(F, p, q, 1, b, q))[0]) if restrict(F, p, q, 1, b, q).any() else q
             for b in range(q))
    print(f'p={p} K={K} c={c} N={N}: w_e1(F) = {wF}/{q} (need > {m}/{q}): {wF > m}')
    radon = all(not restrict(j, p, q, a1, a2, q).any() for a1, a2 in lines(p, q))
    print(f'  j in Radon kernel (w >= 1): {radon}')
    supp = [(int(a), int(b)) for a, b in zip(*np.nonzero(j))]
    deg = min(a + b for a, b in supp)
    print(f'  #supp = {len(supp)}, lowest degree = {deg}/{q}')
    coords = list(product(range(q), repeat=2))
    stage = diagonal_columns(p, N, q, coords)
    for n in range(1, N + 2):
        cols = stage(n)
        img = {}
        for (a, b) in supp:
            add_multiple(img, cols[a * q + b], int(j[a, b]), p)
        print(f'  j in I_{n}: {not img}')


if __name__ == '__main__':
    main()
