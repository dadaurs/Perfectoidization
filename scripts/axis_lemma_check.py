"""Numerical check of the axis lemma (Q3-proofs, Lemma 3.6) for G = mu^2:
if x in I_n (subset of K_{n,1}) then every monomial x^lambda in supp(x) with lambda_2 < p^{-n}
has lambda_1 >= c_n = 1 - 1/p + 1/p^n.  We compute a basis of I_n cap V_N and test all supports.
    python scripts/axis_lemma_check.py p N
"""
import sys
from itertools import product
import numpy as np
from verify_diagonal_tables import diagonal_columns
from branch_kernel import nullspace_mod_p


def main():
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N
    coords = list(product(range(q), repeat=2))
    stage = diagonal_columns(p, N, q, coords)
    for n in range(1, N + 2):
        cols = stage(n)
        keys = sorted({k for c in cols for k in c})
        index = {k: i for i, k in enumerate(keys)}
        Mx = np.zeros((len(keys), q * q), dtype=np.int64)
        for j, c in enumerate(cols):
            for k, v in c.items():
                Mx[index[k], j] = v % p
        basis = nullspace_mod_p(Mx, p) if keys else np.eye(q * q, dtype=np.int64)
        bad = 0
        for v in basis:
            for idx in np.flatnonzero(v):
                l1, l2 = divmod(int(idx), q)
                for (a, b) in ((l1, l2), (l2, l1)):
                    if p ** n * b < q and a * p ** n < q * (p ** n - p ** (n - 1) + 1):
                        bad += 1
        print(f'p={p} N={N} n={n}: dim I_n cap V_N = {len(basis)}, axis-lemma violations: {bad}')


if __name__ == '__main__':
    main()
