"""For mu^2 at level N: smallest c such that {w >= c/q} cap V_N lies in K_{n,1},
compared with the necessary threshold q*c_n = m + q/p^n and with the bound
predicted by  ord_n >= beta(floor(p^n w)) - 3.
    python scripts/sandwich.py 3 2
"""
import sys
from itertools import product
import numpy as np
from radon import restriction_matrix
from branch_kernel import nullspace_mod_p
from stage_vs_diagonal import tests
from verify_diagonal_tables import kernel_statistics, add_multiple


def beta(M, p):
    return 0 if M <= 0 else M + (M - 1) // (p - 1)


def main():
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N; m = q - q // p
    coords = list(product(range(q), repeat=2))
    column = tests(p, N, q)
    RM = restriction_matrix(p, N, q)   # orders capped at q (w >= 1 is the Radon kernel)
    for n in range(1, N + 2):
        top = [dict(column(i, j, n, p**n)) for i, j in coords]
        dimK = kernel_statistics(top, p)[0]
        found = None
        nlines = RM.shape[0] // q
        for c in range(m, q + 1):
            rows = np.vstack([RM[k * q: k * q + c] for k in range(nlines)])
            W = nullspace_mod_p(rows, p)
            imgs = []
            for v in W:
                img = {}
                for idx in np.flatnonzero(v):
                    add_multiple(img, top[idx], int(v[idx]), p)
                imgs.append(img)
            if kernel_statistics(imgs, p)[0] == len(W):
                found = (c, len(W)); break
        pred = next(c for c in range(1, 3 * q) if beta(c * p**n // q, p) - 3 >= p**n)
        nec = next(c for c in range(1, 3 * q) if beta(c * p**n // q, p) >= p**n)
        print(f'p={p} N={N} n={n}: dim K_n,1={dimK}; least c with {{w>=c/q}} in K_n,1: {found}; '
              f'necessary c>={nec}; predicted sufficient c={pred}')


if __name__ == '__main__':
    main()
