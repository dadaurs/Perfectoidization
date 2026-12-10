"""Checks for Sections 2-4 of notes/symbols/Q5-stuck-U.md with the engine dual.py.

    python3 check_rule.py p T

For every level 1 <= m < T (mu^2 over F_p), in the divided power basis gamma_n of Gamma(t_1,t_2)
(E(w_k) = -t_k, E(W_k) = -t_k - gamma_p(t_k), E(Delta) = t_1 gamma_p(t_2) - gamma_p(t_1) t_2):
 (1) the nonzero Delta^a w^nu have pairwise disjoint supports and are cost-homogeneous of cost (2p+1)a + |nu|;
 (2) Sigma_m cap R is spanned by the Delta^a w^nu allowed by the Delta-rule  [Corollary 2.4: (U') and Theorem C of Q5-proof-5.4bd];
 (3) for m = p t' - 1:  Sigma_m = R_{t'}  [Theorem 4.1];
 (4) the solution space of the Koszul equations (K1)-(K3) of Theorem 3.4 is E(R^(-1)), of dimension p(p+1)/2.
"""
import sys, itertools
import numpy as np
from dual import Engine, rref, rank_mod
import gam
from check_cost import cost


def delta_elems(p):
    D = gam.add(gam.mul(gam.t(0), gam.gp(1, p), p), gam.mul(gam.gp(0, p), gam.t(1), p), p, c=-1)
    out = {}
    Dp = {(0, 0): 1}
    for a in range(p):
        for n1 in range(p):
            for n2 in range(p):
                mon = gam.mul(gam.power(gam.t(0), n1, p), gam.power(gam.t(1), n2, p), p)
                e = gam.mul(Dp, mon, p)
                if e:
                    out[(a, (n1, n2))] = e
        Dp = gam.mul(Dp, D, p)
    return out


def span_rank(vecs, p):
    return rank_mod(np.array(vecs, dtype=np.int64), p) if len(vecs) else 0


def main():
    p, T = int(sys.argv[1]), int(sys.argv[2])
    el = delta_elems(p)
    # (1)
    seen, bad1 = {}, 0
    for key, e in el.items():
        a, nu = key
        for n in e:
            if n in seen:
                bad1 += 1
            seen[n] = key
            if cost(n, p) != (2 * p + 1) * a + sum(nu):
                bad1 += 1
    print('(1) nonzero Delta^a w^nu: %d, disjoint supports and cost-homogeneous: violations %d' % (len(el), bad1))
    E = Engine(p, T)
    S = E.sigma()
    bad2 = bad3 = 0
    n3 = 0
    for m in range(1, T):
        idx = E.lead[m]
        pos = {n: i for i, n in enumerate(idx)}
        def vec(e):
            v = np.zeros(len(idx), dtype=np.int64)
            for n, c in e.items():
                if n not in pos:
                    return None
                v[pos[n]] = c % p
            return v
        R = S[m]
        allR = [(key, vec(e)) for key, e in el.items()]
        allR = [(k, v) for k, v in allR if v is not None]      # Sen weight / degree compatible ones
        rule = []
        for (a, nu), v in allR:
            t = m - (2 * p + 1) * a - sum(nu)
            if (a, nu) != (0, (0, 0)) and t >= 0 and t % p == 0 and not (nu == (0, 0) and t == p):
                rule.append(v)
        rS = R.shape[0]
        rRule = span_rank(rule, p)
        # rule elements lie in Sigma_m
        inS = span_rank(list(R) + rule, p) == rS
        # Sigma_m cap R = rule span:  dim(S cap R) = rS + rR - rank(S + R)
        rR = span_rank([v for k, v in allR], p)
        rSum = span_rank(list(R) + [v for k, v in allR], p)
        if not inS or rS + rR - rSum != rRule:
            bad2 += 1
            print('   (2) fails at m =', m, inS, rS, rR, rSum, rRule)
        if m % p == p - 1:
            n3 += 1
            if rS != rRule:
                bad3 += 1
                print('   (3) fails at m =', m, rS, rRule)
    print('(2) Sigma_m cap R = span of the rule, 1 <= m < %d: violations %d' % (T, bad2))
    print('(3) Sigma_{pt\'-1} = R_{t\'} for the %d levels m = -1 mod p below %d: violations %d' % (n3, T, bad3))
    # (4) Koszul system on kappa_{a;(b,c)}, 0 <= a < p, b + c <= B
    B = 2 * p + 1
    unk = [(a, b, c) for a in range(p) for b in range(B + 1) for c in range(B + 1 - b)]
    pos = {u: i for i, u in enumerate(unk)}
    rows = []
    for b in range(B + 1):
        for c in range(B - b):
            for a in range(1, p):
                r = np.zeros(len(unk), dtype=np.int64); r[pos[(a - 1, b + 1, c)]] = 1; r[pos[(a, b, c + 1)]] = p - 1; rows.append(r)
            r = np.zeros(len(unk), dtype=np.int64); r[pos[(p - 1, b + 1, c)]] = 1; rows.append(r)
            r = np.zeros(len(unk), dtype=np.int64); r[pos[(0, b, c + 1)]] = 1; rows.append(r)
    rk = span_rank(rows, p)
    sol = len(unk) - rk
    # E(R^(-1)) satisfies the equations
    ok = True
    cnt = 0
    for (a, nu), e in el.items():
        if a + sum(nu) != p - 1:
            continue
        cnt += 1
        v = np.zeros(len(unk), dtype=np.int64)
        for (n1, n2), cf in e.items():
            a0, b0 = n1 % p, n1 // p
            c0 = n2 // p
            assert n2 % p == p - 1 - a0
            v[pos[(a0, b0, c0)]] = cf
        if (np.array(rows) @ v % p).any():
            ok = False
    print('(4) Koszul equations (b + c <= %d): solution space of dimension %d; p(p+1)/2 = %d; the %d elements Delta^a w^nu, a + |nu| = p-1, are solutions: %s'
          % (B, sol, p * (p + 1) // 2, cnt, ok))


if __name__ == '__main__':
    main()
