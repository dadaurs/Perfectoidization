"""Check of the formula for w_1^p (note Q5-stuck-P.md, Proposition 5.4) for mu:

  w_1^p = Z - sum_{j=1}^{p-1} (1/p) binom(p,j) Y^j u^{p(p-j)} w_1^{p-j}
            + u^{p^2} w^{p(p-1)} w_1 + u^{p^2} w_2      in B = Delta/p,

with w_l = delta^l(F/E) mod p, F = eps - 1, eps = [1+T] (delta(eps) = 0),
E = u - p, Y = -lambda(T), Z = -H(1+T) - T^{p(p-1)} lambda(T),
lambda(T) = ((1+T)^p - 1 - T^p)/p, G(e) = -((e-1)^p - e^p + 1)/p,
H(e) = (G(e^p) - G(e)^p)/p.

We verify that E_2 * (lhs - rhs), E_2 = E^{p^2} phi(E)^p phi^2(E), computed in
Q(eps, u) with the delta-structure phi(eps) = eps^p, phi(u) = u^p, is a
polynomial in Z[eps, u] divisible by p.  Since u is regular on B this proves
the identity in B.

usage: python check_w1p.py p
"""
import sys
from sympy import symbols, Poly, cancel, binomial, together, fraction, expand

p = int(sys.argv[1])
e, u = symbols('e u')


def phi(x):
    return x.subs({e: e**p, u: u**p}, simultaneous=True)


def delta(x):
    return cancel((phi(x) - x**p) / p)


E = u - p
z0 = (e - 1) / E
z1 = delta(z0)
z2 = delta(z1)
T = e - 1
lam = expand(((1 + T)**p - 1 - T**p) / p)
G = expand(-((e - 1)**p - e**p + 1) / p)
H = expand((G.subs(e, e**p) - G**p) / p)
Y = -lam
Z = -H - T**(p * (p - 1)) * lam
rhs = Z - sum(binomial(p, j) / p * Y**j * u**(p * (p - j)) * z1**(p - j) for j in range(1, p)) \
    + u**(p * p) * z0**(p * (p - 1)) * z1 + u**(p * p) * z2
E2 = E**(p * p) * phi(E)**p * phi(phi(E))
D = cancel(E2 * (z1**p - rhs))
num, den = fraction(together(D))
assert den == 1, den
P = Poly(num, e, u)
bad = [c for c in P.coeffs() if c % p != 0]
print(f"p={p}: E_2*(w_1^p - rhs) is a polynomial with {len(P.coeffs())} terms; "
      f"coefficients not divisible by p: {len(bad)}")
print("PASS" if not bad else "FAIL")
