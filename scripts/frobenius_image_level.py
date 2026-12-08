"""dim of F_A(R_{N'}) cap F_p[Gamma_N] and of its intersection with R^+_N, and whether it contains
the socle monomial prod_i x_i^{1-1/p^N}.  Usage: frobenius_image_level.py p N N'
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from radon_snf import radon
from radon_stable import nullspace_mod_p
from frobenius_image import push, rank

p, N, Np = map(int, sys.argv[1:4])
Q, q = p ** Np, p ** N
B = nullspace_mod_p(radon(p, Np), p)
FB = push(B, p, Q)                       # rows: F_A of a basis of R_{N'}, at level N'-1
FB = nullspace_mod_p(nullspace_mod_p(FB, p), p)      # basis of the image
r = Q // p
g = np.arange(r)
inside = ((g % (r // q) == 0)[:, None] & (g % (r // q) == 0)[None, :]).ravel()
# vectors of the image supported on Gamma_N: kill the coordinates outside
C = nullspace_mod_p(FB[:, ~inside].T, p)             # combinations vanishing outside Gamma_N
W = (C @ FB)[:, inside] % p
dW = rank(W.T, p)
# socle of level N in group-ring coordinates: (X1-1)^(q-1) (X2-1)^(q-1), all coefficients +-1 pattern
from math import comb
c1 = np.array([comb(q - 1, k) * (-1) ** (q - 1 - k) for k in range(q)]) % p
soc = np.outer(c1, c1).ravel() % p
has = rank(np.vstack([W, soc]).T, p) == dW
print(f"p={p} N={N} N'={Np}: dim F(R_N') = {len(FB)}, dim (F(R_N') cap level N) = {dW}, "
      f"contains socle of level N: {has}", flush=True)
