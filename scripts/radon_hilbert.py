"""Hilbert functions of V_N/M_N and V_N/Rad_N for mu^2 with respect to total degree.
    python scripts/radon_hilbert.py 3 2
"""
import sys
import numpy as np
from radon import restriction_matrix, rank_mod_p


def hilbert(Mat, p, q, top):
    deg = np.add.outer(np.arange(q), np.arange(q)).ravel()
    dims = []
    for d in range(0, top + 2):
        cols = np.flatnonzero(deg >= d)
        dims.append(len(cols) - rank_mod_p(Mat[:, cols], p) if len(cols) else 0)
    # h_d = #monomials of degree d - dim gr_d(kernel)
    h = []
    for d in range(0, top + 1):
        nmon = int(np.sum(deg == d))
        h.append(nmon - (dims[d] - dims[d + 1]))
    return h


def main():
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N
    m = q - q // p
    hM = hilbert(restriction_matrix(p, N, m + 1), p, q, m)
    hR = hilbert(restriction_matrix(p, N, q), p, q, q - 1)
    print(f'p={p} N={N} m={m}')
    print(' V/M   h_d:', hM, 'sum', sum(hM))
    print(' V/Rad h_d:', hR, 'sum', sum(hR))


if __name__ == '__main__':
    main()
