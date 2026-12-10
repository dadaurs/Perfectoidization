"""Check of Theorem B (periodicity by R(A_1,A_2), A_k = X_k^{p-1}, X_k = ell(x_k)) on all symbol classes of mu^2.

For every level m < T0 and every representative h of a basis of Sigma_m (from the Mahler filtration of all
monomials), compute v(R h) and lt(R h) for the given R and compare with m + kp and (-1)^k lt(h).

    python periodicity_check.py p T0 R
R is a comma-separated list of coefficients r_0..r_k of R = sum_a r_a A^a B^{k-a}, e.g. 1,-1,1 for A^2-AB+B^2.
"""
import sys, itertools
import numpy as np
from mahler import Engine, filtration, to_x, poly_mul, poly_add


def main():
    p, T0 = int(sys.argv[1]), int(sys.argv[2])
    r = [int(c) % p for c in sys.argv[3].split(',')]
    k = len(r) - 1
    g = 2
    T = T0 + k * p + 1
    beta = lambda M: 0 if M <= 0 else M + (M - 1) // (p - 1)
    mons = [M for M in itertools.product(range(T0 * 2), repeat=2) if beta(M[0]) + beta(M[1]) < T0]
    E0 = Engine(p, g, T0)
    lev = filtration(E0, [{M: 1} for M in mons])
    RX = {}
    for a in range(k + 1):
        if r[a]:
            RX[(a * (p - 1), (k - a) * (p - 1))] = r[a]
    Rx = to_x(RX, p, g)
    E = Engine(p, g, T)
    bad = 0
    tot = 0
    for m in sorted(lev):
        if m == 0:
            continue
        C, Rm, cur = lev[m]
        for row in range(C.shape[0]):
            h = {}
            for i in np.nonzero(C[row])[0]:
                h[mons[i]] = int(C[row, i])
            v0, lt0 = E.val(h)
            v1, lt1 = E.val(poly_mul(Rx, h, p, g))
            tot += 1
            want = {n: (c * (-1) ** k) % p for n, c in lt0.items()}
            if v1 != m + k * p or lt1 != want:
                bad += 1
                print('FAIL m=%d: v(h)=%s lt=%s ; v(Rh)=%s lt=%s' % (m, v0, lt0, v1, lt1))
    print('p=%d R=%s: %d classes checked (levels 1..%d), %d failures' % (p, r, tot, T0 - 1, bad))


if __name__ == '__main__':
    main()
