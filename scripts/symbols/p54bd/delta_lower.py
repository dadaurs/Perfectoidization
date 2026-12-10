"""Exact valuations of K'^alpha * R_1 * ... * R_j (Q5-proof-5.4bd.md, Section 4).

K' = X_1^p X_2 - X_1 X_2^p,  X_k = ell(x_k),  A_k = X_k^{p-1},  R given by coefficients r_0..r_t of
sum_a r_a A_1^a A_2^{t-a}.  For each alpha and each product of the given R's, print v and whether
v = (2p+1) alpha + p * (total degree) and lt = (-1)^{total degree} lt(K'^alpha).

    python delta_lower.py p alpha_max R1 [R2 ...]       e.g.  python delta_lower.py 3 2 1,-1,1 1,1,1,1
Products of up to two factors (with repetition) are tested.  Exact by Theorem A (v < T is computed exactly).
"""
import sys, itertools
from mahler import Engine, to_x, poly_mul


def Rpoly(r, p):
    t = len(r) - 1
    return {(a * (p - 1), (t - a) * (p - 1)): c % p for a, c in enumerate(r) if c % p}, t


def main():
    p, amax = int(sys.argv[1]), int(sys.argv[2])
    Rs = [Rpoly([int(c) for c in s.split(',')], p) for s in sys.argv[3:]]
    Kp = {(p, 1): 1, (1, p): p - 1}
    prods = [((), {(0, 0): 1}, 0)]
    for i in range(len(Rs)):
        prods.append(((i,), Rs[i][0], Rs[i][1]))
        for j in range(i, len(Rs)):
            prods.append(((i, j), poly_mul(Rs[i][0], Rs[j][0], p, 2), Rs[i][1] + Rs[j][1]))
    for alpha in range(1, amax + 1):
        KX = {(0, 0): 1}
        for _ in range(alpha):
            KX = poly_mul(KX, Kp, p, 2)
        base = None
        for idx, RX, t in prods:
            m = (2 * p + 1) * alpha + p * t
            E = Engine(p, 2, m + 2)
            v, lt = E.val(to_x(poly_mul(KX, RX, p, 2), p, 2))
            if not idx:
                base = lt
                print('p=%d alpha=%d: v(K^alpha)=%s lt=%s' % (p, alpha, v, lt))
                continue
            want = {n: (c * (-1) ** t) % p for n, c in base.items()}
            ok = (v == m and lt == want)
            print('  R-product %s (shift %d p): v=%s expected %d, lt %s  -> %s'
                  % (idx, t, v, m, lt, 'OK' if ok else 'FAIL'))


if __name__ == '__main__':
    main()
