"""Brute-force check of Theorem 4.1/4.4 of notes/symbols/Q5-proof-5.2.md for G = mu_{p^oo}^2 (one slot family).

Extends scripts/symbols/nygaard_image.py (g = 1) to g = 2.  Slot family C' = (+)_{nu in [0,p)^2} y^nu C,
y_k = x_k^{1/p}, C = C_1 (x) C_2 (completed);  C'/u has basis y^nu b_{n1} (x) b_{n2} (digit monomials, conjugate
degree n1 + n2), and F(y^nu b) = x^nu b^p lies in C, expanded as a product of the one-variable expansions.
With unknown lifts y_0 + u y_1 + u^2 y_2 + ... (y^p = sum_t u^{pt} F(y_t)) we compute

    Nbar_j cap Fil_c = { ybar_0 in Fil_c : exists y_1.. with sum_t u^{pt} F(y_t) = 0 mod u^j }

(lifts y_t, t >= 1, restricted to n1, n2 <= cmax) and compare its codimension in Fil_c with the count

    #{ (nu, n1, n2) : n1 + n2 <= c,  |nu| + p (n1 + n2) < j }

predicted by Theorem 4.4 (basis y^nu varpi^e of weight |nu| + p deg(e)).

    python scripts/symbols/p52/mu2_nygaard_count.py p cmax jmax
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..'))
from beta import setup, expand                      # noqa: E402
from mu_engine import rref_left, rank_mod           # noqa: E402


def one_var(p, cmax, prec):
    J = 0
    while p ** (J + 1) <= p * cmax + p - 1:
        J += 1
    _, basis = setup(p, J)
    N = p * cmax + p
    rows = [(nu, n) for n in range(cmax + 1) for nu in range(p)]
    Fm = np.zeros((len(rows), prec, N), dtype=np.int64)
    for r, (nu, n) in enumerate(rows):
        poly = basis[n][0]
        Fp = {p * d + nu: {p * k: c for k, c in ser.items()} for d, ser in poly.items()}
        for n2, ser in expand(Fp, basis, p, cutoff=prec).items():
            for k, v in ser.items():
                assert 0 <= k < prec
                Fm[r, k, n2] = v % p
    return rows, Fm, N


def main():
    p, cmax, jmax = map(int, sys.argv[1:4])
    prec = jmax
    rows1, F1, N = one_var(p, cmax, prec)
    R1 = len(rows1)
    # two-variable rows (r1, r2) and their Frobenius images F2[row, k, n1', n2']
    rows = [(a, b) for a in range(R1) for b in range(R1)]
    deg = np.array([rows1[a][1] + rows1[b][1] for a, b in rows])
    wnu = np.array([rows1[a][0] + rows1[b][0] for a, b in rows])
    F2 = np.zeros((len(rows), prec, N, N), dtype=np.int64)
    for k1 in range(prec):
        for k2 in range(prec - k1):
            F2[:, k1 + k2] += np.einsum('ai,bj->abij', F1[:, k1, :], F1[:, k2, :]).reshape(len(rows), N, N)
    F2 %= p
    F2 = F2.reshape(len(rows), prec, N * N)
    allok = True
    for j in range(1, jmax + 1):
        a = -(-j // p)
        res = []
        for c in range(cmax + 1):
            sel0 = np.nonzero(deg <= c)[0]
            blocks = []
            for t in range(a):
                idx = sel0 if t == 0 else np.arange(len(rows))
                Bt = np.zeros((len(idx), j, N * N), dtype=np.int64)
                if j - p * t > 0:
                    Bt[:, p * t:j, :] = F2[idx, :j - p * t, :]
                blocks.append(Bt.reshape(len(idx), -1))
            Mx = np.vstack(blocks)
            _, Nl, _ = rref_left(Mx, p)
            nr0 = len(sel0)
            dim = rank_mod(Nl[:, :nr0], p) if Nl.shape[0] else 0
            codim = nr0 - dim
            pred = int(np.sum((deg <= c) & (wnu + p * deg < j)))
            res.append((c, codim, pred))
        bad = [x for x in res if x[1] != x[2]]
        allok &= not bad
        print(f'j={j:2d}: codim of Nbar_j cap Fil_c, c=0..{cmax}: {[x[1] for x in res]}  '
              f'{"= prediction" if not bad else "MISMATCH " + str(bad)}', flush=True)
    print('all counts agree with Theorem 4.4' if allok else 'FAILURE')


if __name__ == '__main__':
    main()
