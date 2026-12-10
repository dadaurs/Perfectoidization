"""Check the explicit top-collision family for d = 3 at stage n = 2:
   lambda  = (1/p, (p-2)/p + (p-1)/p^3),
   lambda' = ((2p+1)/p^2, (p-2)/p - (p^2-p+2)/p^3).
"""
from fractions import Fraction as Fr
from envelope import naive_carry

d = 3
for p in [3, 5, 7, 11, 13, 17, 19]:
    lam = (Fr(1, p), Fr(p - 2, p) + Fr(p - 1, p ** 3))
    lam2 = (Fr(2 * p + 1, p * p), Fr(p - 2, p) - Fr(p * p - p + 2, p ** 3))
    Q = p ** 6
    res = []
    for l in (lam, lam2):
        mu2 = [int(x * p * p * Q) for x in l]
        mu1 = [int(x * p * Q) for x in l]
        L2, nf2 = naive_carry(p, d, mu2, Q)
        L1, _ = naive_carry(p, d, mu1, Q)
        res.append((L2, nf2, L1))
    ok = (res[0][0] == res[1][0] == p * p - 1 and res[0][1] == res[1][1]
          and all(r[2] >= p - 2 for r in res))
    print("p=%2d: L = %s, same normal form %s, stage-1 orders %s (need >= %d): %s"
          % (p, (res[0][0], res[1][0]), res[0][1] == res[1][1], (res[0][2], res[1][2]), p - 2, ok))
