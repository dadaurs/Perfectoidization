"""Check Theorem 3.3 (ord x^mu = L(mu) for p >= d) beyond u^{p^2}.

Expands x^mu modulo u^cut with cut > p^2 in the first-level model; a term
with v_j^p below the cut is reported (and the monomial skipped), since its
reduction is not part of the model.  For p > d also checks that the leading
coefficient is the pure normal form.
Usage: python check_theorem_a.py p d cut denominator_exponent max_exponent
"""
import sys
from itertools import product
from envelope import Envelope, naive_carry, VPowerError

p, d, cut, K, maxexp = map(int, sys.argv[1:6])
g = d - 1
env = Envelope(p, d, K)
Q = env.Q
step = Q // p ** (K - 1)
checked = skipped = bad = 0
vlead = 0
for mu in product(range(0, maxexp * Q, step), repeat=g):
    L, nf = naive_carry(p, d, mu, Q)
    if L >= cut:
        continue
    try:
        ex = env.monomial(mu, cut, strict=False)
    except VPowerError:
        skipped += 1
        continue
    checked += 1
    o = env.order(ex, cut)
    lead = {k: v for k, v in ex.items() if k[0] == o}
    pure = [k for k in lead if not any(k[3])]
    if o != L or len(pure) != 1 or pure[0][1:3] != nf:
        bad += 1
    if len(lead) > 1:
        vlead += 1
print("p=%d d=%d cut=%d: checked %d, skipped (v^p below cut) %d, violations %d, "
      "leading coefficients with v-terms %d" % (p, d, cut, checked, skipped, bad, vlead))
