"""Symbol modules S_m of the Lubin-Tate dual of degree d (g = d-1) beyond u^{p^2}.

The engine scripts/lt_dual/envelope.py is exact modulo u^cut as long as no power v_j^p
occurs below the cut (it raises VPowerError otherwise); see Q5-proof-5.4ac.md, Remark 2.5.
Here cut = mmax+1 may go up to 2p^2-1.

For each m <= mmax, at twisted level K (exponents in p^{-K}Z), prints dim S_m, the
dimension of the first-order part S_m cap A[wbar], the prediction of Conjecture 5.4(a),
and whether each class x^rho wbar^nu of the prediction lies in S_m.  With --show it
lists the predicted first-order classes missing from S_m.

    python scripts/symbols/p54ac/lt_beyond.py p d K mmax [--show]
"""
import os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lt_dual'))
sys.path.insert(0, os.path.join(HERE, '..'))
from envelope import Envelope, VPowerError
from lt_symbols import reduce_vec, span_rank


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    show = '--show' in sys.argv
    p, d, K, mmax = map(int, args[:4])
    g = d - 1
    assert mmax + 1 <= 2 * p * p - 1
    Q = p ** K
    env = Envelope(p, d, K)
    pivots = {}
    n = 0
    for mu in itertools.product(range((mmax + 1) * Q), repeat=g):
        if sum(x // Q for x in mu) > mmax:
            continue
        try:
            vec = env.monomial(list(mu), mmax + 1, strict=False)
        except VPowerError as e:
            print('VPowerError', mu, e)
            return
        key = reduce_vec(vec, pivots, p)
        if key is not None:
            pivots[key] = vec
        n += 1
    S = {m: [] for m in range(mmax + 1)}
    for key, vec in pivots.items():
        S[key[0]].append({k[1:]: c for k, c in vec.items() if k[0] == key[0]})
    print(f'p={p} d={d} g={g} K={K}: {n} monomials, exact mod u^{mmax+1}')
    zero = tuple([0] * g)
    unit = Q // p
    for m in range(1, mmax + 1):
        rows = S[m]
        dim = len(rows)
        nonfo = [{k: c for k, c in r.items() if k[2] != zero} for r in rows]
        fo = dim - span_rank([r for r in nonfo if r], p)
        pred = []
        for nu in itertools.product(range(p), repeat=g):
            if nu != zero and sum(nu) % p == m % p and sum(nu) <= m:
                pred += [{(rho, nu, zero): 1} for rho in itertools.product(range(Q), repeat=g)]
        if m % p == 0:
            pred += [{(rho, zero, zero): 1} for rho in itertools.product(range(Q), repeat=g)
                     if rho[g - 1] >= unit]
        missing = [v for v in pred if span_rank(rows + [v], p) > dim]
        ok = (len(pred) == fo) and not missing
        print(f'm={m:2d}: dim {dim:5d}, first-order {fo:5d}, prediction {len(pred):5d}, '
              f'missing {len(missing):4d} {"OK" if ok else "MISMATCH"}', flush=True)
        if show and missing:
            for v in missing[:40]:
                print('    missing', list(v)[0])


if __name__ == '__main__':
    main()
