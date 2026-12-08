"""Check: u-exponents of w_k = delta^k(F/E) mod p are = 0 mod p (k>=1), for a non-mu chart.
w_k = N_k / D_k with D_k a product of phi^j(E); N_k in Z[u,t], t = T^{1/p^2}."""
import sys
from sympy import symbols, Poly, expand, ZZ, GF
p = int(sys.argv[1]); K = int(sys.argv[2])
u, t = symbols('u t')
E = u - p
def phi(P): return Poly(P.as_expr().subs({u: u**p, t: t**p}, simultaneous=True), u, t, domain=ZZ)
# F = T - p f, T = t^{p^2}, f = t^p + 2 t^{2p} + t^{p+1}   (u-free, arbitrary)
F = Poly(t**(p*p) - p*(t**p + 2*t**(2*p) + t**(p+1)), u, t, domain=ZZ)
N, D = F, Poly(E, u, t, domain=ZZ)
for k in range(1, K+1):
    # delta(N/D) = (phi(N) D^p - N^p phi(D)) / (p phi(D) D^p)
    num = phi(N) * D**p - N**p * phi(D)
    N = Poly(num.as_expr()/p, u, t, domain=ZZ)
    D = phi(D) * D**p
    Nb = Poly(N.as_expr(), u, t, modulus=p)
    Db = Poly(D.as_expr(), u, t, modulus=p)          # a power of u
    dd = Db.degree(u)
    exps = sorted({(m[0] - dd) % p for m in Nb.monoms()})
    print(f'p={p} k={k}: D = u^{dd} mod p; u-exponents of w_k mod p: {exps}; terms {len(Nb.monoms())}', flush=True)
