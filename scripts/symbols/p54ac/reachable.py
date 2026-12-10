"""Levels 1+tp reached by the operators Pi and G of Q5-proof-5.4ac.md, Section 4.

A vector z=(z_1..z_g) in A^flat with s(z_l) = u^N (w_l + e_l), e_l in u^pi B, is recorded as
(t, pi) with N = 1+tp.  Start: T = (0, inf).
  Pi(z)_k  = sum_l gamma_kl z_l^p      : (t, pi>=1)                -> (1+pt, p-1)
  G(z^1..z^p)_k = sum_l gamma_kl prod_i z^i_l : (t_i, pi_i>=2), i=1..p  -> (1+sum t_i, min(p-1, pi_i-1))
(gamma as in (1.1): T_k = sum_l gamma_kl Y_l.)
Prints the t <= tmax not reached (for which wbar_k in S_{1+tp} is not obtained this way).

    python scripts/symbols/p54ac/reachable.py p tmax
"""
import sys

INF = 10 ** 9


def main():
    p, tmax = map(int, sys.argv[1:3])
    best = {0: INF}          # t -> best precision reached
    changed = True
    while changed:
        changed = False
        items = list(best.items())
        # Pi
        for t, pi in items:
            if pi >= 1 and 1 + p * t <= tmax:
                nt, npi = 1 + p * t, p - 1
                if best.get(nt, 0) < npi:
                    best[nt] = npi; changed = True
        # G: sums of p elements with precision >= 2; track best precision for each sum
        good = {t: pi for t, pi in best.items() if pi >= 2}
        # dynamic programming over number of factors: dp[s] = best min-precision for sum s
        dp = {0: INF}
        for _ in range(p):
            nd = {}
            for s, a in dp.items():
                for t, pi in good.items():
                    if s + t + 1 <= tmax:
                        v = min(a, pi)
                        if nd.get(s + t, -1) < v:
                            nd[s + t] = v
            dp = nd
        for s, a in dp.items():
            nt, npi = 1 + s, min(p - 1, a - 1)
            if npi >= 1 and best.get(nt, 0) < npi:
                best[nt] = npi; changed = True
    missing = [t for t in range(tmax + 1) if t not in best]
    print(f'p={p}: t <= {tmax} not reached: {missing[:60]}{" ..." if len(missing) > 60 else ""} ({len(missing)} in all)')


if __name__ == '__main__':
    main()
