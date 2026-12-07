"""beta(M) = ord_{B_0}(x^M) for mu_{p^infty}, via triangular expansion in the basis
prod_j wbar_j^{e_j}, 0 <= e_j < p (x-degree sum e_j p^j, monomial leading coefficient)."""
import sys, itertools, pickle, os
from mu_envelope import envelope, reduce_modp

def mul(a, b, p):
    r = {}
    for da, ca in a.items():
        for db, cb in b.items():
            t = r.setdefault(da+db, {})
            for ua, va in ca.items():
                for ub, vb in cb.items():
                    t[ua+ub] = (t.get(ua+ub, 0) + va*vb) % p
    return {d: {k: v for k, v in c.items() if v} for d, c in r.items() if any(c.values())}

def setup(p, J):
    ws = [reduce_modp(N, D, p) for N, D in envelope(p, J)]
    basis = {}
    powers = [[{0: {0: 1}}] for _ in ws]
    for j, w in enumerate(ws):
        for e in range(1, p):
            powers[j].append(mul(powers[j][-1], w, p))
    for es in itertools.product(range(p), repeat=J+1):
        b = {0: {0: 1}}
        for j, e in enumerate(es):
            b = mul(b, powers[j][e], p)
        d = sum(e * p**j for j, e in enumerate(es))
        assert max(b) == d
        basis[d] = (b, b[d])
    return ws, basis

PREC = 60
def sdiv(a, b, p):
    """a/b as Laurent series truncated: keep exponents <= (min exponent of result) + PREC."""
    s = min(b); c0inv = pow(b[s], p-2, p)
    bn = {k - s: v for k, v in b.items()}
    a = dict(a); r = {}
    lo = min(a)
    for k in range(lo, lo + PREC):
        v = a.get(k, 0) % p
        if v:
            q = v*c0inv % p
            r[k - s] = q
            for kb, vb in bn.items():
                a[k+kb] = (a.get(k+kb, 0) - q*vb) % p
    return r

def expand(F, basis, p):
    F = {d: dict(c) for d, c in F.items()}
    coeffs = {}
    while F:
        d = max(F)
        b, lc = basis[d]
        cf = sdiv(F[d], lc, p)
        coeffs[d] = cf
        for db, cb in b.items():
            t = F.setdefault(db, {})
            for k1, v1 in cb.items():
                for k2, v2 in cf.items():
                    t[k1+k2] = (t.get(k1+k2, 0) - v1*v2) % p
        F[d] = {}
        F = {dd: {k: v for k, v in c.items() if v} for dd, c in F.items()}
        F = {dd: c for dd, c in F.items() if c}
    return coeffs

def ordF(F, basis, p):
    co = expand(F, basis, p)
    return min(min(c) for c in co.values() if c)

if __name__ == '__main__':
    p = int(sys.argv[1]); J = int(sys.argv[2])
    ws, basis = setup(p, J)
    # sanity: closure under multiplication
    for i in range(len(ws)):
        for j in range(i, len(ws)):
            pr = mul(ws[i], ws[j], p)
            if max(pr) < p**(J+1):
                print('ord(w%d*w%d) =' % (i, j), ordF(pr, basis, p))
    for j in range(len(ws)-1):
        pr = {0:{0:1}}
        for _ in range(p): pr = mul(pr, ws[j], p)
        print('ord(w%d^p) =' % j, ordF(pr, basis, p))
    betas = [ordF({M: {0: 1}}, basis, p) for M in range(p**(J+1))]
    print('beta =', betas)
