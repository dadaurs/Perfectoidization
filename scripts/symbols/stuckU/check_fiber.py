"""Checks for Section 3 of notes/symbols/Q5-stuck-U.md (Proposition 3.3, Theorem 3.4: the Sen equation on the cosets b + p Z_p^2).

    python3 check_fiber.py p T [samples]

For every level m = p t' - 1 <= T - 2p - 2 and random h in Fil^m (F = f_h, R = (p-1) t'):
 (S4) ord_q c_{n'}(F_b) >= R + |n'| for all b in [0,p)^2;   g_b := sum_{n'} [q^{R+|n'|}] c_{n'}(F_b) gamma'_{n'};
 (S5) g_{zeta b} = g_b for zeta in F_p^*;
 (S6) g_b = Y(b) = sum_{|nu| = p-1} b^nu/nu! sigma_nu,  sigma_nu = sum_{n'} lambda_{nu + p n'}(h) gamma'_{n'};  sigma_{n0} part for n0 = 0 vanishes;
 (S3) ord_q c_{n'}(tau'^b F_b - F_b) >= R + |n'| + p - 1;
 (S7) sum_k b_k d'_k g_b = 0;
 (S9) kappa_{a-1;(b+1,c)} = kappa_{a;(b,c+1)} (1 <= a <= p-1), kappa_{p-1;(b+1,c)} = 0, kappa_{0;(b,c+1)} = 0.
The number of h with nonzero leading form is reported (the checks are empty for v(h) > m).
"""
import sys, itertools
import numpy as np
from math import comb, factorial
from dual import Engine


def main():
    p, T = int(sys.argv[1]), int(sys.argv[2])
    ns = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    rng = np.random.default_rng(1)
    E = Engine(p, T)
    E.sigma(keepfil=True)
    C1 = E.c1                    # [n, j, o]
    N, J1, O = C1.shape
    viol = {k: 0 for k in ['S4', 'S5', 'S6', 'S60', 'S3', 'S7', 'S9']}
    nonzero = 0
    tested = 0
    for m in range(p - 1, T - 2 * p - 1, p):
        tp = (m + 1) // p
        Rr = (p - 1) * tp
        V = E.fil[m]
        nmax = tp + 1            # |n'| <= nmax
        for _ in range(ns):
            coef = rng.integers(0, p, size=V.shape[0])
            hv = (coef @ V) % p
            H = np.zeros((J1, J1), dtype=np.int64)
            for (j1, j2), c in zip(E.mons, hv):
                H[j1, j2] = c
            A = np.einsum('njo,jk->nok', C1, H) % p                  # [n1, o1, j2]
            cache = {}
            def cn(n):
                """c_n(h) mod q^O"""
                if n not in cache:
                    a = A[n[0]]                    # [o1, j2]
                    b = C1[n[1]]                   # [j2, o2]
                    M = (a @ b) % p                # [o1, o2]
                    out = np.zeros(O, dtype=np.int64)
                    for o1 in range(O):
                        out[o1:] += M[o1, :O - o1]
                    cache[n] = out % p
                return cache[n]
            tested += 1
            n0s = list(itertools.product(range(p), repeat=2))
            nps = [(i, j) for i in range(nmax + 1) for j in range(nmax + 1 - i)]
            def fib(b, n1):
                out = np.zeros(O, dtype=np.int64)
                for n0 in n0s:
                    c = comb(b[0], n0[0]) * comb(b[1], n0[1]) % p
                    if c:
                        out += c * cn((n0[0] + p * n1[0], n0[1] + p * n1[1]))
                return out % p
            g = {}
            F = {}
            for b in n0s:
                for n1 in nps:
                    F[(b, n1)] = fib(b, n1)
                    o = Rr + sum(n1)
                    if F[(b, n1)][:o].any():
                        viol['S4'] += 1
                    g[(b, n1)] = int(F[(b, n1)][o])
            # sigma_nu and kappa
            lam = {}
            for n0 in n0s:
                for n1 in nps:
                    lam[(n0, n1)] = int(cn((n0[0] + p * n1[0], n0[1] + p * n1[1]))[Rr + sum(n1)]) if sum(n0) <= p - 1 else 0
            if any(lam[(n0, n1)] for n0 in n0s for n1 in nps if sum(n0) == p - 1):
                nonzero += 1
            if any(lam[((0, 0), n1)] for n1 in nps):
                viol['S60'] += 1
            for b in n0s:
                for z in range(1, p):
                    bz = (z * b[0] % p, z * b[1] % p)
                    if any(g[(b, n1)] != g[(bz, n1)] for n1 in nps):
                        viol['S5'] += 1
                for n1 in nps:
                    y = 0
                    for a in range(p):
                        nu = (a, p - 1 - a)
                        y += pow(b[0], nu[0], p) * pow(b[1], nu[1], p) * pow(factorial(nu[0]) * factorial(nu[1]), -1, p) * lam[(nu, n1)]
                    if y % p != g[(b, n1)]:
                        viol['S6'] += 1
                # S3 and S7 for |n'| <= nmax - 2 (so that all n' + i with |i| <= 2 are available; terms with |i| >= 3 have higher order)
                for n1 in nps:
                    if sum(n1) > nmax - 1:
                        continue
                    s7 = 0
                    if n1[0] + n1[1] + 1 <= nmax:
                        s7 = (b[0] * g[(b, (n1[0] + 1, n1[1]))] + b[1] * g[(b, (n1[0], n1[1] + 1))]) % p
                    if s7:
                        viol['S7'] += 1
                    # S3: full difference, using all i <= b with n'+i in range
                    if sum(n1) + sum(b) <= nmax:
                        dif = np.zeros(O, dtype=np.int64)
                        for i in itertools.product(range(b[0] + 1), range(b[1] + 1)):
                            if i == (0, 0):
                                continue
                            dif += comb(b[0], i[0]) * comb(b[1], i[1]) * F[(b, (n1[0] + i[0], n1[1] + i[1]))]
                        dif %= p
                        if dif[:min(O, Rr + sum(n1) + p - 1)].any():
                            viol['S3'] += 1
            # S9
            def kap(a, bb, c):
                return lam[((a, p - 1 - a), (bb, c))]
            for bb in range(nmax + 1):
                for c in range(nmax - bb):
                    for a in range(1, p):
                        if kap(a - 1, bb + 1, c) != kap(a, bb, c + 1):
                            viol['S9'] += 1
                    if kap(p - 1, bb + 1, c) or kap(0, bb, c + 1):
                        viol['S9'] += 1
    print('p=%d: levels m = -1 mod p up to %d, %d random h in Fil^m tested, %d with v(h) = m' % (p, T - 2 * p - 2, tested, nonzero))
    print('violations:', viol)


if __name__ == '__main__':
    main()
