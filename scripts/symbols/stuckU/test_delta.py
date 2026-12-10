"""Does delta_k = (1+x_k) d/dx_k map Fil^m into Fil^{m-p}?  And is lt(delta_k h) = +- d_k^p lt(h)?"""
import sys
import numpy as np
from tools import *
p, T, T0 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
E = Val(p, T)
S = E.sigma(keepfil=True)
worst = {}
for m in range(1, T0):
    V = E.fil[m]
    # take elements of exact valuation m: all of Fil^m basis rows
    for row in V[:200]:
        h = {E.mons[i]: int(row[i]) for i in np.nonzero(row)[0]}
        v0, lt0 = E.val(row)
        if v0 is None or v0 != m * (p - 1):
            continue
        for k in (0, 1):
            dh = delta_op(h, k, p)
            v1, lt1 = E.val(E.vec(dh))
            if v1 is None:
                continue
            drop = m - v1 / (p - 1)
            worst[m % p] = max(worst.get(m % p, -99), drop)
            if drop > p:
                print('drop > p at m', m, drop)
print('max drop by residue of m:', worst)
