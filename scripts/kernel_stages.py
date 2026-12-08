"""Stage-by-stage position of the branch ideal L_N (a lower bound for Jbar) for mu^2:
dim(L_N cap I_n) for n = 1..N+1, compared with dim(I_n cap V_N).
    python scripts/kernel_stages.py 3 2
"""
import sys
from itertools import product
import numpy as np
from verify_diagonal_tables import diagonal_columns, kernel_statistics, add_multiple
import branch_kernel as bk
from radon import power_table, lines, rank_mod_p
from math import comb


def branch_basis(p, N):
    q = p ** N; m = q - q // p; step = q // p
    gens = []
    for a1, a2 in [(1, b) for b in range(p)] + [(0, 1)]:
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
        Ma = bk.nullspace_mod_p(np.vstack(rows), p)
        poly = {(i * step, j * step): comb(a1, i) * comb(a2, j) % p
                for i in range(a1 + 1) for j in range(a2 + 1) if i or j}
        gens.append((Ma @ bk.mult_matrix(p, q, poly).T) % p)
    L = np.vstack(gens)
    # row-reduce to a basis
    M = L.copy(); basis = []
    for row in M:
        r = row % p
        for b, piv in basis:
            if r[piv]:
                r = (r - r[piv] * b) % p
        nz = np.flatnonzero(r)
        if nz.size:
            r = (r * pow(int(r[nz[0]]), -1, p)) % p
            basis.append((r, int(nz[0])))
    return [b for b, _ in basis]


def main():
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N
    coords = list(product(range(q), repeat=2))
    stage = diagonal_columns(p, N, q, coords)
    basis = branch_basis(p, N)
    print(f'p={p} N={N}: dim L_N = {len(basis)}')
    for n in range(1, N + 2):
        cols = stage(n)
        dimI = kernel_statistics(cols, p)[0]
        images = []
        for v in basis:
            img = {}
            for idx in np.flatnonzero(v):
                add_multiple(img, cols[idx], int(v[idx]), p)
            images.append(img)
        dimLI = kernel_statistics(images, p)[0]
        print(f'  n={n}: dim I_n cap V_N = {dimI}, dim L_N cap I_n = {dimLI}')


if __name__ == '__main__':
    main()
