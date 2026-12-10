"""Analyse the non-monomial part of I_2 cap V_N via collision classes.

For x^{p^2 lambda} with naive order L < p^2, group exponents by the pair
(L, normal form).  For each class report |C| and the dimension of the part of
I_2 cap V_N supported on C (modulo monomials).
Usage: python analyze_classes.py p d N
"""
import sys
from collections import defaultdict
from itertools import product
from envelope import Envelope, naive_carry
from diagonal_ideals import kernel_basis

p, d, N = map(int, sys.argv[1:4])
g = d - 1
K = N + 1
env = Envelope(p, d, K)
Q = env.Q
unit = Q // p ** N
grid = list(product(range(p ** N), repeat=g))
n = 2
classes = defaultdict(list)
first_only = 0
for idx, l in enumerate(grid):
    lam = [a * unit for a in l]
    L, nf = naive_carry(p, d, [x * p ** n for x in lam], Q)
    Lm, _ = naive_carry(p, d, [x * p ** (n - 1) for x in lam], Q)
    if L >= p ** n and Lm < p ** (n - 1) - n:
        first_only += 1
    if L < p ** n:
        classes[(L, nf)].append(idx)
print("monomials passing the first test but failing the second:", first_only)
stats = defaultdict(lambda: [0, 0, 0])
for key, members in classes.items():
    if len(members) < 2:
        continue
    cols = []
    for idx in members:
        lam = [a * unit for a in grid[idx]]
        col = {}
        for k, v in env.monomial([x * p ** n for x in lam], p ** n).items():
            col[(1,) + k] = v
        cut2 = p ** (n - 1) - n
        if cut2 > 0:
            for k, v in env.monomial([x * p ** (n - 1) for x in lam], cut2).items():
                col[(2,) + k] = v
        cols.append(col)
    ker = kernel_basis(cols, p)
    L = key[0]
    stats[L][0] += 1
    stats[L][1] += len(members)
    stats[L][2] += len(ker)
    if ker and stats[L][0] <= 2:
        ex = ker[0]
        print("  L=%d class size %d, kernel dim %d, e.g." % (L, len(members), len(ker)),
              {tuple(p ** N * 0 + a for a in grid[members[i]]): c for i, c in ex.items()},
              "(exponents in units of 1/%d)" % p ** N)
for L in sorted(stats):
    c, m, k = stats[L]
    print("L=%2d: %4d collision classes, %5d monomials, kernel dim %4d" % (L, c, m, k))
print("total kernel dim from collisions:", sum(s[2] for s in stats.values()))
