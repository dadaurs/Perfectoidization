"""p=2 (Q3-proofs.md, section 7.1): for each target level k < N', dim F_A(R_{N'}) cap level k, and rank of its projection to
x-monomials of degree < 1, = 1."""
import sys, time, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from frobenius_image_gf2 import radon_rows, rref, nullspace

Np = int(sys.argv[1]); Q, r = 2**Np, 2**(Np-1)
t0 = time.time()
B = nullspace(radon_rows(Np))
g = np.arange(Q)
idx = (((g % r)[:, None]) * r + (g % r)[None, :]).ravel()
order = np.argsort(idx, kind="stable")
FB = (B[:, order].reshape(B.shape[0], r * r, 4).sum(axis=2) % 2).astype(np.uint8)
FB, _ = rref(FB)
print(f"N'={Np}: dim R={len(B)}, dim F(R)={len(FB)}  ({time.time()-t0:.0f}s)", flush=True)
gg = np.arange(r)
for k in range(1, Np):
    q = 2**k
    inside = ((gg % (r // q) == 0)[:, None] & (gg % (r // q) == 0)[None, :]).ravel()
    C = nullspace(FB[:, ~inside].T.copy())
    if len(C) == 0:
        print(f"  level {k}: 0"); continue
    W = (C.astype(np.int64) @ FB[:, inside].astype(np.int64)) % 2
    W, _ = rref(W.astype(np.uint8))
    kk = np.arange(q)
    S = ((kk[None, :] & ~kk[:, None]) == 0).astype(np.int64)
    X = W.reshape(len(W), q, q).astype(np.int64)
    X = np.einsum('nab,ac->ncb', X, S) % 2
    X = np.einsum('ncb,bd->ncd', X, S) % 2
    X = X.reshape(len(W), q*q).astype(np.uint8)
    deg = (kk[:, None] + kk[None, :]).ravel()
    lo = X[:, deg < q]; eq = X[:, deg == q]
    rl = len(rref(lo.copy())[1]) if lo.any() else 0
    re = len(rref(np.hstack([lo, eq]).copy())[1]) - rl if (lo.any() or eq.any()) else 0
    print(f"  level {k}: dim {len(W)}, rank on deg<1: {rl}, extra rank on deg=1: {re}", flush=True)
