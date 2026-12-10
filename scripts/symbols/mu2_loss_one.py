"""im sigma_{n,1} for mu^2 versus the closed formula of Conjecture 5.6(d), one slot family.

Prediction (as a subspace of Sigma'_m, m = p^{n-1} - 1):

    M'(m, p)  =  M'(p-1, p)  (+)  (+)_{alpha=1}^{alpha(n)}  (+)_nu  y^nu  Delta^alpha Sym^{p-1-alpha}(wbar_1, wbar_2),

alpha(n) = min(p-1, (p^{n-2}-1)/2),  Delta = wbar_1 wbar_{2,1} - wbar_{1,1} wbar_2,  and M'(p-1, p) is the kernel
of the Bockstein character on (+)_nu y^nu Sym^{p-1} (the case n = 2, Theorem 2.4 of Q1-proofs).

    python scripts/symbols/mu2_loss_one.py p n
"""
import sys
from symbol_image import compute, as_dict_rows
from analyze_sigma import DigitAlg, span_dim


def main():
    p, n = int(sys.argv[1]), int(sys.argv[2])
    g = 2
    m = p ** (n - 1) - 1
    amax = min(p - 1, (p ** (n - 2) - 1) // 2)
    res = compute(p, g, m, 1)
    R = as_dict_rows(res)
    A = DigitAlg(p, g)
    wb = [{(1, 0): 1}, {(0, 1): 1}]
    W = [{(p, 0): 1}, {(0, p): 1}]
    D = A.mul(wb[0], W[1])
    for k, v in A.mul(W[0], wb[1]).items():
        D[k] = (D.get(k, 0) - v) % p
    pred = []
    for al in range(1, amax + 1):
        Da = {(0, 0): 1}
        for _ in range(al):
            Da = A.mul(Da, D)
        for c in range(p - al):
            e = A.mul(Da, {(c, p - 1 - al - c): 1})
            assert e
            pred += [{(nu, k): v for k, v in e.items()} for nu in res['nus']]
    r2 = as_dict_rows(compute(p, g, p - 1, 1))
    dp, dall = span_dim([pred, r2], p), span_dim([R, pred, r2], p)
    print(f'p={p} n={n} m={m} alpha(n)={amax}: dim M\'(m,p) = {len(R)}; prediction: {len(r2)} (n=2 part) + '
          f'{len(pred)} (Delta part), span {dp}; span of both = {dall}: '
          f'{"EQUAL" if len(R) == dp == dall else "DIFFERENT"}')


if __name__ == '__main__':
    main()
