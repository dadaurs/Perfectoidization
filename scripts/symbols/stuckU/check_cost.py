"""Checks for Section 1 and Proposition 2.2 of notes/symbols/Q5-stuck-U.md (Pochhammer basis, cost function d, exception t = p).

    python3 check_cost.py p T

(A) Lemma 1.2, one variable, exact in F_p[[q]] mod q^O:  c_n(pi_j) = A_j h_{n-j}(theta_1..theta_j), theta_l = (1+q)^l - 1,
    A_j = (1+q)^{C(j,2)} prod_{l<=j} theta_l, ord_q A_j = omega(j), (p omega(j) - j)/(p-1) = d(j).
(B) Corollary 1.4, two variables, all levels m < T (engine dual.py):
    (i)   every h in Fil^m has c_i(h) = 0 for d(i) < m;
    (ii)  Sigma_m is supported on {n : d(n) <= m, d(n) = m mod p};
    (iii) lambda_n(h) = u_n c_n(h) for h in Fil^m and d(n) = m.
(C) Proposition 2.2: lambda_{(alpha, p alpha)} vanishes on Fil^m for m = (2p+1) alpha + p  (when m < T).
"""
import sys
import numpy as np
from math import comb
from dual import Engine, mm


def cost1(n, p):
    s, q = 0, 1
    while q <= n:
        s += q * (n // q)
        q *= p
    return s


def cost(n, p):
    return cost1(n[0], p) + cost1(n[1], p)


def vp(l, p):
    e = 0
    while l % p == 0:
        l //= p; e += 1
    return e


def unit1(j, p):
    u = 1
    for l in range(1, j + 1):
        u = u * (l // p ** vp(l, p)) % p
    return u


def partA(p, J, O):
    def mulq(a, b):
        return np.convolve(a, b)[:O] % p
    theta = []
    for l in range(J + 1):
        v = np.zeros(O, dtype=np.int64)
        for s in range(1, O):
            v[s] = comb(l, s) % p
        theta.append(v)
    one = np.zeros(O, dtype=np.int64); one[0] = 1
    qq = one.copy(); qq[1] = 1          # 1 + q
    bad = 0
    # pi_j as polynomial in Z with coefficients in F_p[[q]]/q^O
    pi = [one.copy()]
    for j in range(J + 1):
        if j > 0:
            ql = (theta[j - 1] + one) % p       # (1+q)^{j-1}
            new = [np.zeros(O, dtype=np.int64) for _ in range(len(pi) + 1)]
            for s, cf in enumerate(pi):
                new[s + 1] = (new[s + 1] + cf) % p
                new[s] = (new[s] - mulq(cf, ql)) % p
            pi = new
        # c_n(pi_j) = sum_s pi[s] theta_s^n
        A = one.copy()
        for l in range(1, j + 1):
            A = mulq(A, theta[l])
        for _ in range(comb(j, 2)):
            A = mulq(A, qq)
        om = sum(p ** vp(l, p) for l in range(1, j + 1))
        nz = np.nonzero(A)[0]
        if om < O:
            assert nz.size and nz[0] == om and A[om] == unit1(j, p), ('ord A_j', j)
        assert (p * om - j) % (p - 1) == 0 and (p * om - j) // (p - 1) == cost1(j, p), ('d(j)', j)
        # complete homogeneous h_r(theta_1..theta_j), r = 0..J
        h = [one.copy()] + [np.zeros(O, dtype=np.int64) for _ in range(J)]
        for l in range(1, j + 1):
            for r in range(1, J + 1):
                h[r] = (h[r] + mulq(theta[l], h[r - 1])) % p
        if j == 0:
            h = [one.copy()] + [np.zeros(O, dtype=np.int64) for _ in range(J)]
        pw = [one.copy() for _ in range(len(pi))]
        for n in range(J + 1):
            c = np.zeros(O, dtype=np.int64)
            for s, cf in enumerate(pi):
                c = (c + mulq(cf, pw[s])) % p
            want = mulq(A, h[n - j]) if n >= j else np.zeros(O, dtype=np.int64)
            if not np.array_equal(c, want):
                bad += 1
            pw = [mulq(pw[s], theta[s]) for s in range(len(pi))]
    return bad


def main():
    p, T = int(sys.argv[1]), int(sys.argv[2])
    J = 2 * p * p + 2 if p <= 5 else p * p + p + 2
    O = 3 * p * p * p if p <= 5 else 3 * p * p
    print('(A) c_n(pi_j) = A_j h_{n-j}(theta), ord A_j = omega(j), d(j) = (p omega(j) - j)/(p-1), j,n <= %d, mod q^%d:' % (J, O),
          'violations', partA(p, J, O))
    E = Engine(p, T)
    S = E.sigma(keepfil=True)
    keys = E.weight_keys()
    dm = np.array([cost(M, p) for M in E.mons])
    bi = bii = biii = 0
    nz3 = 0
    nlev = 0
    for m in range(1, T):
        if m not in E.fil:
            continue
        V = E.fil[m]
        nlev += 1
        # (i)
        if V[:, dm < m].any():
            bi += 1
        ks = keys[(p - 1) * m]
        # (ii)
        R = S[m]
        for c, (n, o) in enumerate(ks):
            if R.shape[0] and R[:, c].any() and not (cost(n, p) <= m and (m - cost(n, p)) % p == 0):
                bii += 1
        # (iii)
        for (n, o) in ks:
            if cost(n, p) == m:
                lam = mm(V, E.col(n, o).reshape(-1, 1), p)[:, 0]
                cn = V[:, E.monidx[n]] if n in E.monidx else np.zeros(V.shape[0], dtype=np.int64)
                u = unit1(n[0], p) * unit1(n[1], p) % p
                if not np.array_equal(lam, u * cn % p):
                    biii += 1
                if lam.any():
                    nz3 += 1
    print('(B) levels checked: %d;  (i) violations %d;  (ii) violations %d;  (iii) violations %d (nonzero cases: %d)' % (nlev, bi, bii, biii, nz3))
    for al in range(1, p):
        m = (2 * p + 1) * al + p
        if m >= T or m not in E.fil:
            continue
        n = (al, p * al)
        o = 2 * p * al + p - 1
        lam = mm(E.fil[m], E.col(n, o).reshape(-1, 1), p)
        lam0 = mm(E.fil[m - p], E.col(n, o - (p - 1)).reshape(-1, 1), p)
        print('(C) alpha=%d, m=%d: lambda_(%d,%d) on Fil^m %s;  on Fil^(m-p) (level m-p) %s' % (
            al, m, n[0], n[1], 'vanishes' if not lam.any() else 'DOES NOT VANISH', 'nonzero' if lam0.any() else 'zero'))


if __name__ == '__main__':
    main()
