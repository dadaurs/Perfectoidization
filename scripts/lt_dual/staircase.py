"""Monomial part S_n = {lambda : L(p^n lambda) >= p^n} of I_n for g = 2 (d = 3).

Prints, for each lambda_0 on the grid p^{-N} Z, the least lambda_1 with
x^lambda in S_n, together with the linear bound lambda.xi >= 1.
Usage: python staircase.py p N n
"""
import sys
from fractions import Fraction as Fr
from envelope import naive_carry

p, N, n = map(int, sys.argv[1:4])
d = 3
Q = p ** (N + n + 1)
unit = Q // p ** N
q = p ** d
xi = [Fr(q + p, q - 1), Fr(q + p * p, q - 1)]
print("xi =", xi)
rows = []
for a in range(p ** N):
    best = None
    for b in range(p ** N):
        lam = (a * unit, b * unit)
        L, _ = naive_carry(p, d, [l * p ** n for l in lam], Q)
        if L >= p ** n:
            best = b
            break
    lin = (1 - xi[0] * Fr(a, p ** N)) / xi[1]
    rows.append((a, best, lin))
    print("lambda0 = %3d/%d : min lambda1 = %s/%d   (linear bound %.4f*%d)"
          % (a, p ** N, best, p ** N, float(lin), p ** N))
# minimal generators
gens = []
prev = None
for a, b, _ in rows:
    if b is not None and (prev is None or b < prev):
        gens.append((a, b))
        prev = b
print("minimal generators (units 1/%d):" % p ** N, gens)
