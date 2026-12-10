"""p=2 (Q3-proofs.md, section 7.1): write m1 = x1^{1/4}x2^{3/4} + x1^{1/2}x2^{1/2} as m1 = e + tail with e in F_A(R_7) cap level 3 and tail in span{level-3 monomials of degree > 1}."""
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from frobenius_image_gf2 import radon_rows, rref, nullspace
Np, k = 7, 3; Q, r = 2**Np, 2**(Np-1); q = 2**k
B = nullspace(radon_rows(Np))
g = np.arange(Q)
idx = (((g % r)[:, None]) * r + (g % r)[None, :]).ravel()
order = np.argsort(idx, kind="stable")
FB = (B[:, order].reshape(B.shape[0], r * r, 4).sum(axis=2) % 2).astype(np.uint8)
FB, _ = rref(FB)
gg = np.arange(r)
inside = ((gg % (r // q) == 0)[:, None] & (gg % (r // q) == 0)[None, :]).ravel()
C = nullspace(FB[:, ~inside].T.copy())
W = (C.astype(np.int64) @ FB[:, inside].astype(np.int64)) % 2
W, _ = rref(W.astype(np.uint8))
kk = np.arange(q)
S = ((kk[None, :] & ~kk[:, None]) == 0).astype(np.int64)
X = W.reshape(len(W), q, q).astype(np.int64)
X = np.einsum('nab,ac->ncb', X, S) % 2
X = np.einsum('ncb,bd->ncd', X, S) % 2
X = X.reshape(len(W), q*q).astype(np.uint8)          # rows: F_A(R_7) cap level 3, x-coords
deg = (kk[:, None] + kk[None, :]).ravel()
m1 = np.zeros(q*q, dtype=np.uint8); m1[2*q+6] = 1; m1[4*q+4] = 1
# solve: m1 = c.X + tail, tail supported on deg > q  <=>  (m1 - c.X) vanishes on deg <= q
low = deg <= q
M = np.vstack([X[:, low], m1[low][None, :]]).T.copy()
ns = nullspace(M)
sols = [v for v in ns if v[-1] == 1]
print("solutions:", len(sols))
c = sols[0][:-1]
e = (c.astype(np.int64) @ X.astype(np.int64)) % 2
tail = (e + m1) % 2
print("tail monomials (a,b)/8:", [(i // q, i % q) for i in np.nonzero(tail)[0]])
# (4,6),(6,6),(6,7),(7,7) lie in F_A(R_5) and (3,7) in F_A(R_8) (frobenius_reduced.py 3 8), so for N' >= 8:
# m1 in F_A(R_N')  <=>  x1^{2/8} x2^{7/8} in F_A(R_N').
