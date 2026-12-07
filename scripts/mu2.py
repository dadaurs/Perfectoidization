"""mu_{p^infty}^2: ord_k of polynomials in A = k[x1^{1/p^oo},x2^{1/p^oo}]/(x1,x2), via the
explicit mod-p Breuil--Kisin envelope B = (+)_r y^r B_0, B_0 with basis prod wbar_j^{e_j}.
Elements of A: dict {(l1,l2): c} with l_i integers meaning exponent l_i/p^N, 0<=l_i<p^N."""
import sys, itertools, functools
from beta import setup, expand
p = int(sys.argv[1]); N = int(sys.argv[2]); J = N  # need M < p^N <= p^(J+1)
ws, basis = setup(p, J)

@functools.lru_cache(None)
def co(M):
    return expand({M: {0: 1}}, basis, p) if M else {0: {0: 1}}

def smul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            r[k1+k2] = (r.get(k1+k2, 0) + v1*v2) % p
    return r

def ordk(F, k):
    groups = {}
    for (l1, l2), c in F.items():
        m1, r1 = divmod(l1 * p**k, p**N); m2, r2 = divmod(l2 * p**k, p**N)
        groups.setdefault((r1, r2), []).append((m1, m2, c))
    best = 10**9
    for terms in groups.values():
        tot = {}
        for m1, m2, c in terms:
            for e, s1 in co(m1).items():
                for f, s2 in co(m2).items():
                    t = tot.setdefault((e, f), {})
                    for kk, vv in smul(s1, s2).items():
                        t[kk] = (t.get(kk, 0) + c*vv) % p
        for t in tot.values():
            nz = [kk for kk, vv in t.items() if vv]
            if nz: best = min(best, min(nz))
    return best

def inI(F, n):
    return ordk(F, n) >= p**n and ordk(F, n-1) >= p**(n-1) - n

if __name__ == '__main__':
    n = int(sys.argv[3])
    Q = p**N
    mono = {}
    for l1 in range(Q):
        for l2 in range(Q):
            mono[(l1, l2)] = inI({(l1, l2): 1}, n)
    gens = [l for l, v in mono.items() if v and not any(mono.get((l[0]-1, l[1])) or mono.get((l[0], l[1]-1)) for _ in [0])]
    print('monomial generators of I_%d (exponents *p^%d):' % (n, N), sorted(gens))
    # binomials x^l - c x^l' with both monomials outside I_n, shift (p-1) p^(N-k) in opposite directions
    found = []
    for (l1, l2), v in mono.items():
        if v: continue
        for k in range(1, n+1):
            s = (p-1) * p**(N-k)
            l2p = (l1 + s, l2 - s)
            if 0 <= l2p[0] < Q and 0 <= l2p[1] < Q and not mono[l2p]:
                for c in range(1, p):
                    if inI({(l1, l2): 1, l2p: c}, n):
                        found.append(((l1, l2), l2p, c))
    print('binomials in I_%d with both monomials outside:' % n, len(found), found[:12])
