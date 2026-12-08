"""Is beta(xbar) divisible by p in S/rho(R)?  (sufficient test for alternative (b) of Q3.3)

G = mu^2, xbar = x1^{(p-1)/p} * F with F in x2^{1/p} A (so that the lift
Phi_p(Z1^{1/p}) * Ftilde has rho = p * 1_{pZp}(t1) * Ftilde(t)).
xbar lifts to M(p^2) iff there is gbar in A with
  (alpha) ord iota_t^* gbar       > 1 - 1/p  on lines with t1 a unit,
  (beta)  ord iota_t^*(gbar + F)  > 1 - 1/p  on lines with t1 in pZp.
We test this at level N (gbar, F in V_N).  Feasible at level N => lifts to M(p^2).
    python scripts/bockstein_divisibility.py p N  [F given as list of (l1,l2) exponents in units 1/p^N]
"""
import sys
import numpy as np
from radon import rank_mod_p, lines, power_table


def blocks(p, N):
    q = p ** N
    m = q - q // p
    T, H = [], []
    for a1, a2 in lines(p, q):
        T1, T2 = power_table(p, q, a1), power_table(p, q, a2)
        blk = np.zeros((m + 1, q * q), dtype=np.int64)
        for l1 in range(q):
            for l2 in range(q):
                blk[:, l1 * q + l2] = np.convolve(T1[l1], T2[l2])[:m + 1] % p
        (H if a1 % p == 0 else T).append(blk)
    return np.vstack(T), np.vstack(H)


def feasible(p, N, F):
    q = p ** N
    RT, RH = blocks(p, N)
    f = np.zeros(q * q, dtype=np.int64)
    for (l1, l2), c in F.items():
        f[l1 * q + l2] = (f[l1 * q + l2] + c) % p
    Amat = np.vstack([RT, RH])
    b = np.concatenate([np.zeros(RT.shape[0], dtype=np.int64), (-RH @ f) % p])
    r1 = rank_mod_p(Amat, p)
    r2 = rank_mod_p(np.hstack([Amat, b[:, None]]), p)
    return r1 == r2


if __name__ == '__main__':
    p, N = int(sys.argv[1]), int(sys.argv[2])
    q = p ** N
    tests = {
        'x2^{1/p}  [x = x1^{(p-1)/p} x2^{1/p}]': {(0, q // p): 1},
    }
    if N >= 2:
        tests['x2^{1/p+1/p^2}  [x in m*I_1]'] = {(0, q // p + q // p ** 2): 1}
        tests['x1^{1/p^2} x2^{1/p}  [x in m*I_1]'] = {(q // p ** 2, q // p): 1}
    for name, F in tests.items():
        print(f'p={p} N={N}  F={name}: lifts to M(p^2) at level N: {feasible(p, N, F)}')
