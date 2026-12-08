"""Compare the exact order of x^mu (mod u^{p^2}) with the naive cyclic carry.

mu ranges over (1/p^(K-1)) Z^g intersected with [0, p^2)^g, i.e. mu = p^2 lambda
for lambda with denominator p^(K+1) ... (only the grid matters here).
Usage: python explore_orders.py p d K [maxexp]
"""
import sys
from itertools import product
from envelope import Envelope, naive_carry

p, d, K = map(int, sys.argv[1:4])
maxexp = int(sys.argv[4]) if len(sys.argv) > 4 else p * p
g = d - 1
env = Envelope(p, d, K)
Q = env.Q
cut = p * p
bad = 0
total = 0
step = Q // p ** (K - 1)
for mu in product(range(0, maxexp * Q, step), repeat=g):
    L, nf = naive_carry(p, d, mu, Q)
    if L >= cut:
        continue
    ex = env.monomial(mu, cut)
    o = env.order(ex, cut)
    total += 1
    if o != L:
        bad += 1
        if bad <= 6:
            lead = {k: v for k, v in ex.items() if k[0] == o}
            print("mu =", [m / Q for m in mu], "naive L =", L, "exact =", o, "lead:", lead)
print("p=%d d=%d: %d monomials with L < p^2, %d with exact order != naive" % (p, d, total, bad))
