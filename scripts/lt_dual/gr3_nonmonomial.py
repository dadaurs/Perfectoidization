"""Non-monomial classes in gr_3 for p >= d (d = 3) from stage-3 top collisions.

A pair lambda, lambda' with the same stage-3 normal form and
L(p^3 lambda) = L(p^3 lambda') = p^3 - 1 gives h = x^lambda - eps x^lambda'
in K_{3,1} (Theorem 3.3 of the note; for p = d the leading terms are pure unless V* = 1).  If both pass the second test and x^lambda occurs in
no element of I_2 cap V_N (computed exactly), then the class of h in
I_3/I_2 lies outside the span of monomial classes.
Prints every certified pair with its stage-3 normal form (x-exponent in units
of 1/Q, w-exponents).
Usage: python gr3_nonmonomial.py p N
"""
import sys
from collections import defaultdict
from itertools import product
from envelope import Envelope, naive_carry
from diagonal_ideals import kernel_basis

p, N = map(int, sys.argv[1:3])
d, g = 3, 2
K = N + 4
env = Envelope(p, d, K)
Q = env.Q
unit = Q // p ** N
grid = list(product(range(p ** N), repeat=g))
lams = [tuple(a * unit for a in l) for l in grid]
# exact I_2 cap V_N
cols = []
for lam in lams:
    col = {}
    for k, v in env.monomial([x * p ** 2 for x in lam], p ** 2).items():
        col[(1,) + k] = v
    for k, v in env.monomial([x * p for x in lam], p - 2).items():
        col[(2,) + k] = v
    cols.append(col)
ker = kernel_basis(cols, p)
support = set()
for v in ker:
    if len(v) > 1 or cols[next(iter(v))]:
        support.update(v)
mono2 = {i for i, c in enumerate(cols) if not c}
print("I_2 cap V_N: dim %d, monomials %d, support of non-monomial vectors %d"
      % (len(ker), len(mono2), len(support - mono2)))
# stage-3 top collisions
cls = defaultdict(list)
for i, lam in enumerate(lams):
    L, nf = naive_carry(p, d, [x * p ** 3 for x in lam], Q)
    if L == p ** 3 - 1:
        Lm, _ = naive_carry(p, d, [x * p ** 2 for x in lam], Q)
        if Lm >= p ** 2 - 3:
            cls[nf].append(i)
found = 0
for nf, mem in cls.items():
    for a in mem:
        if a in support:
            continue
        for b in mem:
            if b != a:
                found += 1
                if True:
                    print("  h = x^%s - eps x^%s (units 1/%d), nf %s"
                          % (grid[a], grid[b], p ** N, nf))
                break
print("stage-3 top-collision classes: %d; certified non-monomial classes: %d" % (len(cls), found))
