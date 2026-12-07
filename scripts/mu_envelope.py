"""Mod-p Breuil--Kisin prismatic envelope for mu_{p^infty}.

S = Z_p[[u]], E = u - p, phi(u) = u^p, Z rank one, x = Z - 1, phi(x) = (1+x)^p - 1.
w_0 = x/E, w_{j+1} = delta(w_j).  We compute N_j, D_j with w_j = N_j / D_j,
D_j = prod_i phi^i(E)^{e_i}, N_j in Z[u,x] (exact modulo p^(J+1-j)), then reduce mod p.
Output: wbar_j as polynomials in x with Laurent-polynomial coefficients in u over F_p.
"""
import sys
from sympy import symbols, Poly, ZZ
u, x = symbols('u x')

def phiP(P, p):
    return Poly(P.as_expr().subs({u: u**p, x: (1+x)**p - 1}, simultaneous=True), u, x, domain=ZZ)

def trunc(P, m):
    return Poly({k: (c % m) for k, c in P.as_dict().items()}, u, x, domain=ZZ) if P.as_dict() else P

def envelope(p, J):
    mod = p**(J+2)
    E = lambda i: Poly(u**(p**i) - p, u, x, domain=ZZ)
    N = Poly(x, u, x, domain=ZZ); D = {0: 1}
    out = []
    for j in range(J+1):
        out.append((N, dict(D)))
        if j == J: break
        Dp = Poly(1, u, x, domain=ZZ)
        for i, e in D.items(): Dp *= E(i)**(p*e)
        phiD = Poly(1, u, x, domain=ZZ)
        for i, e in D.items(): phiD *= E(i+1)**e
        num = trunc(phiP(N, p)*Dp - N**p*phiD, mod)
        d = num.as_dict()
        assert all(c % p == 0 for c in d.values()), "not divisible by p"
        N = Poly({k: c//p for k, c in d.items()}, u, x, domain=ZZ)
        mod //= p
        N = trunc(N, mod)
        newD = {}
        for i, e in D.items():
            newD[i+1] = newD.get(i+1, 0) + e
            newD[i] = newD.get(i, 0) + p*e
        D = newD
    return out

def reduce_modp(N, D, p):
    """return dict xdeg -> dict udeg -> coeff in F_p (Laurent, u-shift applied)."""
    shift = sum(e * p**i for i, e in D.items())
    res = {}
    for (a, b), c in N.as_dict().items():
        c %= p
        if c:
            res.setdefault(b, {})
            res[b][a - shift] = (res[b].get(a - shift, 0) + c) % p
    return res

if __name__ == '__main__':
    p = int(sys.argv[1]); J = int(sys.argv[2])
    for j, (N, D) in enumerate(envelope(p, J)):
        r = reduce_modp(N, D, p)
        print('w%d' % j, 'D=', D)
        for b in sorted(r):
            print('  x^%d :' % b, {k: v for k, v in sorted(r[b].items()) if v})
