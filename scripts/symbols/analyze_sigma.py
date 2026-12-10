"""Analysis of a symbol table produced by sigma_table.py (mu^g, twisted level 0).

For every m: dim Sigma_m; first-order part versus the monomials wbar^nu (nu != 0, |nu| = m mod p, |nu| <= m);
for g = 2 the part inside R = k[wbar_1, wbar_2, Delta], Delta = wbar_1 wbar_{2,1} - wbar_{1,1} wbar_2;
inclusions Sigma_m in Sigma_{m+p} and Sigma_m in Sigma_{m'} for m' = m (mod p), m' >= m.

    python scripts/symbols/analyze_sigma.py table.pkl [--show m1 m2 ...]
"""
import sys, pickle, itertools
import numpy as np
from mu_engine import rref_left, rank_mod


def digits(n, p):
    out = []
    while n:
        out.append(n % p); n //= p
    return out


class DigitAlg:
    """C/u at slot 0 for mu^g: truncated polynomial algebra on wbar_{i,j}; basis b_n, n in N^g."""
    def __init__(self, p, g):
        self.p, self.g = p, g

    def mulmono(self, n, m):
        p = self.p
        out = []
        for a, b in zip(n, m):
            da, db = digits(a, p), digits(b, p)
            L = max(len(da), len(db))
            da += [0] * (L - len(da)); db += [0] * (L - len(db))
            s = 0
            for j in range(L):
                if da[j] + db[j] >= p:
                    return None
                s += (da[j] + db[j]) * p ** j
            out.append(s)
        return tuple(out)

    def mul(self, x, y):
        p = self.p
        out = {}
        for n, a in x.items():
            for m, b in y.items():
                k = self.mulmono(n, m)
                if k is not None:
                    out[k] = (out.get(k, 0) + a * b) % p
        return {k: v for k, v in out.items() if v}

    def power(self, x, e):
        r = {tuple([0] * self.g): 1}
        for _ in range(e):
            r = self.mul(r, x)
        return r


def to_matrix(rows, index, p):
    Mx = np.zeros((len(rows), len(index)), dtype=np.int64)
    for r, d in enumerate(rows):
        for k, v in d.items():
            Mx[r, index[k]] = v % p
    return Mx


def span_dim(rowsets, p):
    keys = sorted({k for rows in rowsets for d in rows for k in d})
    index = {k: i for i, k in enumerate(keys)}
    rows = [d for rs in rowsets for d in rs]
    if not rows or not keys:
        return 0
    return rank_mod(to_matrix(rows, index, p), p)


def main():
    with open(sys.argv[1], 'rb') as f:
        dat = pickle.load(f)
    p, g, T, sig = dat['p'], dat['g'], dat['T'], dat['sigma']
    A = DigitAlg(p, g)
    one = {tuple([0] * g): 1}
    wb = [{tuple(1 if i == k else 0 for i in range(g)): 1} for k in range(g)]
    W = [{tuple(p if i == k else 0 for i in range(g)): 1} for k in range(g)]
    if g == 2:
        Delta = A.mul(wb[0], W[1])
        for k, v in A.mul(W[0], wb[1]).items():
            Delta[k] = (Delta.get(k, 0) - v) % p
    print(f'p={p} g={g} T={T}')
    bad_fo = []
    for m in range(T):
        rows = sig[m]
        d = len(rows)
        # first-order part
        fo_cand = [{nu: 1} for nu in itertools.product(range(p), repeat=g)
                   if sum(nu) % p == m % p and 0 < sum(nu) <= m] if m > 0 else [one]
        nonfo = [{k: v for k, v in r.items() if any(ki >= p for ki in k)} for r in rows]
        fo = d - span_dim([nonfo], p)
        fo_ok = (span_dim([rows, fo_cand], p) == d) and fo == len(fo_cand)
        if not fo_ok:
            bad_fo.append(m)
        line = f'm={m:3d} dim {d:3d}  first-order {fo:2d} (monomials {len(fo_cand):2d}){"" if fo_ok else " MISMATCH"}'
        if g == 2 and m > 0:
            R = []
            for a in range(p):
                Da = A.power(Delta, a)
                for nu in itertools.product(range(p), repeat=2):
                    if (a + sum(nu)) % p == m % p and (a, nu) != (0, (0, 0)):
                        e = A.mul(Da, {nu: 1})
                        if e:
                            R.append(e)
            dR = span_dim([R], p)
            inter = d + dR - span_dim([rows, R], p)
            line += f'  | cap k[wbar,Delta]: {inter:2d} of {dR:2d}'
        if m + p < T:
            inc = span_dim([rows, sig[m + p]], p) == len(sig[m + p])
            line += '  | in Sigma_{m+p}: ' + ('yes' if inc else 'NO')
        print(line)
    print('first-order mismatches at m =', bad_fo)
    # eventual inclusion: last m' = m mod p, m' > m, with Sigma_m not in Sigma_m'
    ev = {}
    for m in range(1, T):
        last = None
        for m2 in range(m + p, T, p):
            if span_dim([sig[m], sig[m2]], p) != len(sig[m2]):
                last = m2
        if last is not None:
            ev[m] = last
    print('Sigma_m not contained in Sigma_m\' (largest such m\' < T):', ev)
    if '--show' in sys.argv:
        for m in map(int, sys.argv[sys.argv.index('--show') + 1:]):
            print('m =', m)
            for r in sig[m]:
                print('   ', ' + '.join(f'{v}*b{k}' for k, v in sorted(r.items())))


if __name__ == '__main__':
    main()
