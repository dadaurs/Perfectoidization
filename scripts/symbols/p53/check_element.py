"""Exact re-check of an explicit element a = sum_nu T^{nu/p} h_nu(T) of A^flat for mu^2 (one slot family, tau = 0),
independent of the FFT engine of mu_engine.py (only the generators wbar_j from scripts/mu_envelope.py are used).

Computes v(h_nu), lt_m(h_nu) in the digit basis, and v(H), H = sum_nu x^nu h_nu(x^p), i.e. the excess v(Fa) - pm.
Series are numpy arrays with exactly tracked absolute precision.

    python scripts/symbols/p53/check_element.py element.pkl         (written by explicit.py)
    python scripts/symbols/p53/check_element.py scripts/symbols/p53/certificates.json   (the elements of Theorem 2.1)
"""
import os
import sys
import pickle
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify_exact import digit_basis  # noqa: E402


class Ser:
    """truncated Laurent series sum_{i} a[i] u^{lo+i} + O(u^prec), prec = lo + len(a)."""
    __slots__ = ('lo', 'a')

    def __init__(self, lo, a):
        self.lo, self.a = lo, a

    @property
    def prec(self):
        return self.lo + len(self.a)

    def order(self):
        nz = np.nonzero(self.a)[0]
        return self.lo + nz[0] if nz.size else self.prec


def s_from_dict(d, prec):
    lo = min(d) if d else prec
    a = np.zeros(max(prec - lo, 0), dtype=np.int64)
    for e, c in d.items():
        if e < prec:
            a[e - lo] = c
    return Ser(lo, a)


def s_add(x, y, p):
    prec = min(x.prec, y.prec)
    lo = min(x.lo, y.lo)
    a = np.zeros(max(prec - lo, 0), dtype=np.int64)
    for s in (x, y):
        n = max(min(len(s.a), prec - s.lo), 0)
        a[s.lo - lo:s.lo - lo + n] += s.a[:n]
    return Ser(lo, a % p)


def s_scale(x, c, p):
    return Ser(x.lo, (x.a * c) % p)


def s_mul(x, y, p):
    ox, oy = x.order(), y.order()
    prec = min(x.prec + oy, y.prec + ox)
    lo = x.lo + y.lo
    if prec <= lo:
        return Ser(prec, np.zeros(0, dtype=np.int64))
    n = prec - lo
    a = np.convolve(x.a[:n], y.a[:n])[:n] % p
    if len(a) < n:
        a = np.concatenate([a, np.zeros(n - len(a), dtype=np.int64)])
    return Ser(lo, a)


def s_inv_poly(d, p, rel):
    s = min(d)
    top = max(d)
    unit = np.zeros(top - s + 1, dtype=np.int64)
    for e, c in d.items():
        unit[e - s] = c
    inv = np.zeros(rel, dtype=np.int64)
    i0 = pow(int(unit[0]), -1, p)
    for k in range(rel):
        acc = 1 if k == 0 else 0
        lim = min(k, len(unit) - 1)
        if lim >= 1:
            acc -= int(np.dot(unit[1:lim + 1], inv[k - 1::-1][:lim]))
        inv[k] = (acc * i0) % p
    return Ser(-s, inv)


def expansions(p, D, rel):
    basis = digit_basis(p, D)
    BIG = 10 ** 6
    c = []
    for k in range(D + 1):
        bk = basis[k]
        inv = s_inv_poly(bk[k], p, rel)
        acc = {k: s_from_dict({0: 1}, BIG // 2)}
        for i in range(k):
            if i in bk:
                coef = s_from_dict(bk[i], BIG // 2)
                for n, ser in c[i].items():
                    t = s_scale(s_mul(coef, ser, p), p - 1, p)
                    acc[n] = s_add(acc[n], t, p) if n in acc else t
        c.append({n: s_mul(ser, inv, p) for n, ser in acc.items()})
    return c


def expand_poly2(poly, cx, p):
    """poly: dict (K1, K2) -> coef.  Returns dict (n1, n2) -> Ser."""
    by1 = {}
    for (K1, K2), v in poly.items():
        by1.setdefault(K1, {})[K2] = v
    out = {}
    for K1, inner in by1.items():
        G = {}
        for K2, v in inner.items():
            for n2, s in cx[K2].items():
                t = s_scale(s, v, p)
                G[n2] = s_add(G[n2], t, p) if n2 in G else t
        for n1, s1 in cx[K1].items():
            for n2, s2 in G.items():
                t = s_mul(s1, s2, p)
                out[(n1, n2)] = s_add(out[(n1, n2)], t, p) if (n1, n2) in out else t
    return out


def valuation(exp):
    v = min(s.order() for s in exp.values())
    prec = min(s.prec for s in exp.values())
    return v, prec


def load(path):
    if path.endswith('.json'):
        import json
        out = []
        for d in json.load(open(path)):
            h = {tuple(map(int, nu.split(','))): {tuple(M): c for M, c in poly} for nu, poly in d['h'].items()}
            tgt = {(tuple(nu), tuple(N)): c for nu, N, c in d['target']}
            out.append(dict(p=d['p'], g=d['g'], m=d['m'], j=d['j'], h=h, target=tgt))
        return out
    with open(path, 'rb') as f:
        return [pickle.load(f)]


def main():
    for dat in load(sys.argv[1]):
        check(dat)


def check(dat):
    p, m, j, h = dat['p'], dat['m'], dat['j'], dat['h']
    assert dat['g'] == 2
    H = {}
    for nu, poly in h.items():
        for M, v in poly.items():
            K = (p * M[0] + nu[0], p * M[1] + nu[1])
            H[K] = (H.get(K, 0) + v) % p
    D = max(max(K) for K in H)
    rel = 4 * (p * m + j) + 200
    cx = expansions(p, D, rel)
    print(f'p={p} m={m}: element with {sum(len(x) for x in h.values())} monomials in {len(h)} slots; target {dat["target"]}')
    for nu in sorted(h):
        e = expand_poly2(h[nu], cx, p)
        v, prec = valuation(e)
        lt = {n: int(s.a[v - s.lo]) for n, s in e.items() if s.lo <= v < s.prec and s.a[v - s.lo]}
        print(f'   slot {nu}: v(h_nu) = {v if v < prec else ">=%d" % prec}, leading term lt_v = {lt}')
    eH = expand_poly2(H, cx, p)
    v, prec = valuation(eH)
    print(f'   v(H) = {v if v < prec else ">=%d" % prec} (precision {prec}); excess v(Fa) - pm = '
          f'{(v - p * m) if v < prec else ">=%d" % (prec - p * m)}')


if __name__ == '__main__':
    main()
