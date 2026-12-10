"""The Nygaard image Nbar_j in B/u for mu_{p^infty} (g = 1), one slot family, by brute force.

Slot family: C' = (+)_{0<=nu<p} y^nu C, y = x^{1/p}, C = B_0;  C'/u has basis y^nu b_n (b_n digit monomials,
conjugate degree n).  Frobenius F(y^nu b_n) = x^nu b_n^p in C.  With a = ceil(j/p),

    Nbar_j = { ybar_0 : exists y_1..y_{a-1} with  sum_t u^{pt} F(y_t) = 0 mod u^j }.

Checks, for conjugate degree <= cmax:
 (5.1) F(C') subset P + u^p C  (P = k[x]):  the coefficient of u^s in F(y^nu b_n), s < p, is a multiple of wbar^s;
       prints Psi(y^nu b_n) in k[y]/(y^p).
 (5.2) codim of Nbar_j cap Fil_c in Fil_c  equals  #{(nu, n<=c) : nu + p n < j}  (Hodge = divided-power filtration).

    python scripts/symbols/nygaard_image.py p cmax jmax
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from beta import setup, expand
from mu_engine import rref_left, rank_mod


def main():
    p, cmax, jmax = map(int, sys.argv[1:4])
    J = 0
    while p ** (J + 1) <= p * cmax + p - 1:
        J += 1
    ws, basis = setup(p, J)
    a = -(-jmax // p)
    prec = jmax
    N = p * cmax + p            # digit indices in the target
    rows = [(nu, n) for n in range(cmax + 1) for nu in range(p)]
    Fm = np.zeros((len(rows), prec, N), dtype=np.int64)     # [row, k, n']
    for r, (nu, n) in enumerate(rows):
        poly = basis[n][0]                                   # b_n as {xdeg: {udeg: c}}
        Fp = {p * d + nu: {p * k: c for k, c in ser.items()} for d, ser in poly.items()}
        for n2, ser in expand(Fp, basis, p, cutoff=prec).items():
            for k, v in ser.items():
                assert 0 <= k < prec
                Fm[r, k, n2] = v % p
    # (5.1)
    ok = True
    for r, (nu, n) in enumerate(rows):
        for k in range(min(p, prec)):
            nz = np.nonzero(Fm[r, k])[0]
            if any(n2 != k for n2 in nz):
                ok = False
    print(f'p={p}, conjugate degree <= {cmax}: F(C\') subset P + u^p C : {ok}')
    names = {1: 'wbar_0', p: 'wbar_1', p * p: 'wbar_2'}
    for n, name in names.items():
        if n <= cmax:
            r = rows.index((0, n))
            print(f'   Psi({name}) = ' + ' + '.join(f'{int(Fm[r, s, s])} y^{s}' for s in range(1, min(p, prec)) if Fm[r, s, s]))
    # (5.2)
    for j in range(1, jmax + 1):
        aj = -(-j // p)
        res = []
        for c in range(cmax + 1):
            nr0 = p * (c + 1)
            # unknowns: d_0 (rows with n <= c), d_1..d_{aj-1} (all rows); equations mod u^j
            blocks = []
            for t in range(aj):
                nr = nr0 if t == 0 else len(rows)
                Bt = np.zeros((nr, j, N), dtype=np.int64)
                if j - p * t > 0:
                    Bt[:, p * t:j, :] = Fm[:nr, :j - p * t, :]
                blocks.append(Bt.reshape(nr, -1))
            Mx = np.vstack(blocks)
            _, Nl, _ = rref_left(Mx, p)
            dim = rank_mod(Nl[:, :nr0], p) if Nl.shape[0] else 0
            codim = nr0 - dim
            pred = sum(1 for (nu, n) in rows if n <= c and nu + p * n < j)
            res.append((c, codim, pred))
        bad = [x for x in res if x[1] != x[2]]
        print(f'j={j:2d}: codim of Nbar_j cap Fil_c, c=0..{cmax}: {[x[1] for x in res]}  '
              f'{"= prediction" if not bad else "MISMATCH " + str(bad)}')


if __name__ == '__main__':
    main()
