"""Compute I_n cap V_N (n <= 2) for the Lubin-Tate dual of degree d.

V_N = span{x^lambda : lambda in p^{-N} Z^g, 0 <= lambda_j < 1}, g = d - 1.
Criterion (10):  x in I_n  iff  x^{p^n} = 0 in B/u^{p^n}  and
                 x^{p^{n-1}} = 0 in B/u^{p^{n-1}-n}.
Only n <= 2 is exact with the first-level model (cut <= p^2).

Usage: python diagonal_ideals.py p d N [n_max]
Prints, for each n: dim I_n cap V_N, number of monomials in it, the
dimension of I_n cap V_N modulo its monomial span, and checks the monomial
part against the cyclic carry prediction.
"""
import sys
from itertools import product
from envelope import Envelope, naive_carry


def kernel_basis(columns, p):
    """columns: list of sparse dicts. Returns a basis of the kernel as dicts
    {column index: coefficient}."""
    pivots = {}  # row key -> (vector, combination)
    kernel = []
    for idx, col in enumerate(columns):
        vec = dict(col)
        comb = {idx: 1}
        while vec:
            key = min(vec)
            if key not in pivots:
                pivots[key] = (vec, comb)
                break
            pv, pc = pivots[key]
            s = (-vec[key] * pow(pv[key], -1, p)) % p
            for k, v in pv.items():
                nv = (vec.get(k, 0) + s * v) % p
                if nv:
                    vec[k] = nv
                else:
                    vec.pop(k, None)
            for k, v in pc.items():
                nv = (comb.get(k, 0) + s * v) % p
                if nv:
                    comb[k] = nv
                else:
                    comb.pop(k, None)
        else:
            kernel.append(comb)
    return kernel


def rank_mod_monomials(kernel, monomial_idx, p):
    """Dimension of span(kernel) modulo span of the given coordinate vectors."""
    vecs = []
    for v in kernel:
        w = {k: c for k, c in v.items() if k not in monomial_idx}
        if w:
            vecs.append(w)
    # rank of vecs
    pivots = {}
    r = 0
    for vec in vecs:
        vec = dict(vec)
        while vec:
            key = min(vec)
            if key not in pivots:
                pivots[key] = vec
                r += 1
                break
            pv = pivots[key]
            s = (-vec[key] * pow(pv[key], -1, p)) % p
            for k, v in pv.items():
                nv = (vec.get(k, 0) + s * v) % p
                if nv:
                    vec[k] = nv
                else:
                    vec.pop(k, None)
    return r


def predicted_monomial(p, d, lam, n, Q):
    """Membership of x^lam in I_n by the cyclic carry orders (Theorem 3.3)."""
    mu_n = [l * p ** n for l in lam]
    mu_m = [l * p ** (n - 1) for l in lam]
    Ln, _ = naive_carry(p, d, mu_n, Q)
    Lm, _ = naive_carry(p, d, mu_m, Q)
    return Ln >= p ** n and Lm >= p ** (n - 1) - n


def main():
    p, d, N = map(int, sys.argv[1:4])
    nmax = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    g = d - 1
    K = N + 1
    env = Envelope(p, d, K)
    Q = env.Q
    unit = Q // p ** N
    grid = list(product(range(p ** N), repeat=g))
    lams = [tuple(a * unit for a in l) for l in grid]
    results = {}
    for n in range(1, nmax + 1):
        cut1, cut2 = p ** n, p ** (n - 1) - n
        assert cut1 <= p * p
        columns = []
        for lam in lams:
            col = {}
            e1 = env.monomial([l * p ** n for l in lam], cut1)
            for k, v in e1.items():
                col[(1,) + k] = v
            if cut2 > 0:
                e2 = env.monomial([l * p ** (n - 1) for l in lam], cut2)
                for k, v in e2.items():
                    col[(2,) + k] = v
            columns.append(col)
        ker = kernel_basis(columns, p)
        mono = {i for i, c in enumerate(columns) if not c}
        extra = rank_mod_monomials(ker, mono, p)
        pred = {i for i, lam in enumerate(lams) if predicted_monomial(p, d, lam, n, Q)}
        print("n=%d: dim I_n cap V_N = %d, monomials = %d, non-monomial excess = %d,"
              " carry prediction for monomials agrees: %s"
              % (n, len(ker), len(mono), extra, pred == mono))
        if pred != mono:
            print("   predicted-not-found:", sorted(grid[i] for i in pred - mono)[:10])
            print("   found-not-predicted:", sorted(grid[i] for i in mono - pred)[:10])
        results[n] = (ker, mono, columns)
    return results, grid


if __name__ == "__main__":
    main()
