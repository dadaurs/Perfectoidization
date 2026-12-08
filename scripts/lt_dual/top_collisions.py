"""Top collisions for d = 3: pairs lambda, lambda' with the same stage-n normal
form and L(p^n lambda) = L(p^n lambda') = p^n - 1.

For each (p, n) list a few pairs on the grid p^{-N} Z, check the second test
of (10) and whether the first monomial has a stage-(n-1) collision partner.
Usage: python top_collisions.py p n N
"""
import sys
from collections import defaultdict
from itertools import product
from envelope import naive_carry

p, n, N = map(int, sys.argv[1:4])
d, g = 3, 2
Q = p ** (N + n + 2)
unit = Q // p ** N
grid = list(product(range(p ** N), repeat=g))
cls = defaultdict(list)
cls_prev = defaultdict(list)
info = {}
for l in grid:
    lam = [a * unit for a in l]
    L, nf = naive_carry(p, d, [x * p ** n for x in lam], Q)
    Lm, nfm = naive_carry(p, d, [x * p ** (n - 1) for x in lam], Q)
    info[l] = (L, Lm)
    if L == p ** n - 1:
        cls[nf].append(l)
    if Lm < p ** (n - 1):
        cls_prev[(Lm, nfm)].append(l)
partner_prev = {}
for key, mem in cls_prev.items():
    for l in mem:
        partner_prev[l] = len(mem) > 1
pairs = []
for nf, mem in cls.items():
    if len(mem) > 1:
        mem = sorted(mem)
        for other in mem[1:]:
            pairs.append((mem[0], other))
pairs.sort(key=lambda t: (max(t[0]) , t))
print("p=%d n=%d N=%d: %d top-collision classes of size>1, %d pairs" % (p, n, N, sum(1 for m in cls.values() if len(m) > 1), len(pairs)))
good = 0
for a, b in pairs:
    sec = all(info[x][1] >= p ** (n - 1) - n for x in (a, b))
    lonely = (not partner_prev.get(a, False)) or (not partner_prev.get(b, False))
    if sec and lonely:
        good += 1
        if good <= 4:
            print("  pair", a, b, "(units 1/%d)  difference" % p ** N, tuple(x - y for x, y in zip(a, b)),
                  " second test ok, a monomial without stage-(n-1) partner")
print("  pairs with second test and a lonely monomial:", good)
