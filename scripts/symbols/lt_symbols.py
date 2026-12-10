"""Symbol modules S_m = lt_m(Fil^m A^flat), m < p^2, for the Lubin-Tate dual of degree d
(g = d-1; d = 2 is the one-dimensional group of height 2; d = 3 is a non-product group with g = 2),
at twisted level K (exponents in p^{-K} Z), with the exact engine scripts/lt_dual/envelope.py (cut <= p^2).

Bocksteins: rbar_0 = -x_{g-1}^{1/p^2}, rbar_j = -x_{j-1}^{1/p} (j >= 1); F(pp)A = (rbar_k^p) = (x_{g-1}^{1/p}).

For each m prints dim S_m (level K), the first-order part (no v's) and compares it with
    (+)_{nu != 0, nu_k < p, |nu| = m mod p, |nu| <= m} A wbar^nu   (+)   [p | m, m >= p]  x_{g-1}^{1/p} A,
and tests S_m subset S_{m+p}, S_m subset S_{m+2p}.  At m = 2p it also tests Conjecture 5.4(d):
    S_{2p} = (first-order part)  (+)  sum_{k<l} A (rbar_k^p vbar_l - rbar_l^p vbar_k).

    python scripts/symbols/lt_symbols.py p d K [mmax]
"""
import os, sys, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lt_dual'))
from envelope import Envelope


def reduce_vec(vec, pivots, p):
    while vec:
        key = min(vec)
        if key not in pivots:
            return key
        pv = pivots[key]
        s = (-vec[key] * pow(pv[key], -1, p)) % p
        for k, v in pv.items():
            nv = (vec.get(k, 0) + s * v) % p
            if nv:
                vec[k] = nv
            else:
                vec.pop(k, None)
    return None


def span_rank(vecs, p):
    piv = {}
    r = 0
    for v in vecs:
        v = dict(v)
        key = reduce_vec(v, piv, p)
        if key is not None:
            piv[key] = v
            r += 1
    return r


def main():
    p, d, K = map(int, sys.argv[1:4])
    g = d - 1
    cut = p * p
    mmax = int(sys.argv[4]) if len(sys.argv) > 4 else cut - 1
    Q = p ** K
    env = Envelope(p, d, K)
    # monomials T^{mu/Q} with |floor| <= mmax
    rng = range((mmax + 1) * Q)
    pivots = {}
    n = 0
    for mu in itertools.product(rng, repeat=g):
        if sum(x // Q for x in mu) > mmax:
            continue
        vec = env.monomial(list(mu), mmax + 1)
        key = reduce_vec(vec, pivots, p)
        if key is not None:
            pivots[key] = vec
        n += 1
    S = {m: [] for m in range(mmax + 1)}
    for key, vec in pivots.items():
        m = key[0]
        S[m].append({k[1:]: c for k, c in vec.items() if k[0] == m})
    print(f'p={p} d={d} (g={g}) level K={K}: {n} monomials, symbols up to m={mmax}')
    zero = tuple([0] * g)
    unit = Q // p
    for m in range(mmax + 1):
        rows = S[m]
        dim = len(rows)
        nonfo = [{k: c for k, c in r.items() if k[2] != zero} for r in rows]
        fo = dim - span_rank([r for r in nonfo if r], p)
        pred = []
        for nu in itertools.product(range(p), repeat=g):
            if nu != zero and sum(nu) % p == m % p and sum(nu) <= m:
                pred += [{(rho, nu, zero): 1} for rho in itertools.product(range(Q), repeat=g)]
        if m == 0:
            pred = [{(rho, zero, zero): 1} for rho in itertools.product(range(Q), repeat=g)]
        elif m % p == 0:
            pred += [{(rho, zero, zero): 1} for rho in itertools.product(range(Q), repeat=g) if rho[g - 1] >= unit]
        ok = (len(pred) == fo) and span_rank(rows + pred, p) == dim
        line = f'm={m:2d}: dim {dim:5d}, first-order part {fo:5d}, prediction {len(pred):5d} {"OK" if ok else "MISMATCH"}'
        for sh in (p, 2 * p):
            if m >= 1 and m + sh <= mmax:
                inc = span_rank(S[m + sh] + rows, p) == len(S[m + sh])
                line += f' | in S_(m+{sh}): {"yes" if inc else "NO"}'
        if m == 2 * p:
            # Koszul-Bockstein classes: rbar_k^p vbar_l - rbar_l^p vbar_k = -x_{g-1}^{1/p} vbar_l for k = 0 < l
            kb = []
            for l in range(1, g):
                fl = tuple(1 if j == l else 0 for j in range(g))
                kb += [{(rho, zero, fl): 1} for rho in itertools.product(range(Q), repeat=g) if rho[g - 1] >= unit]
            full = pred + kb
            okk = (len(full) == dim) and span_rank(rows + full, p) == dim
            line += f' | S_2p = first order + Koszul-Bockstein ({len(kb)}): {"OK" if okk else "MISMATCH"}'
        print(line, flush=True)


if __name__ == '__main__':
    main()
