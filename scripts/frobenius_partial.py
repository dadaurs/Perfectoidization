"""p=2 (Q3-proofs.md, section 7.1): dim of F_1(R_{N'}) cap F_2[Gamma_2], F_1: Z^(g1,g2) -> Z^(2 g1, g2). Also list it in x-coords."""
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from frobenius_image_gf2 import radon_rows, rref, nullspace
from math import comb

def xpoly(v, q):
    """group-ring vector on Gamma_N (index g1*q+g2) -> dict of x-monomials (l1,l2) over F2"""
    out = {}
    for idx in np.nonzero(v)[0]:
        g1, g2 = divmod(int(idx), q)
        for l1 in range(g1+1):
            if comb(g1, l1) % 2 == 0: continue
            for l2 in range(g2+1):
                if comb(g2, l2) % 2 == 0: continue
                out[(l1, l2)] = out.get((l1, l2), 0) ^ 1
    return sorted([k for k, c in out.items() if c], key=lambda k: (k[0]+k[1], k))

def fmt(mons, q):
    return " + ".join(f"x1^{a}/{q} x2^{b}/{q}" for a, b in mons)


Np = int(sys.argv[1]); Q = 2**Np; r = Q//2
B = nullspace(radon_rows(Np))
# F_1 image lives on (Z/r) x (Z/Q): index (g1 % r)*Q + g2
g1, g2 = np.meshgrid(np.arange(Q), np.arange(Q), indexing='ij')
tgt = ((g1 % r) * Q + g2).ravel()
FB = np.zeros((B.shape[0], r*Q), dtype=np.uint8)
for col in range(Q*Q):
    FB[:, tgt[col]] ^= B[:, col]
FB, _ = rref(FB)
a = np.arange(r); b = np.arange(Q)
inside = (((a % (r//4)) == 0)[:, None] & ((b % (Q//4)) == 0)[None, :]).ravel()
C = nullspace(FB[:, ~inside].T.copy())
W = (C.astype(np.int64) @ FB[:, inside].astype(np.int64)) % 2
W, _ = rref(W.astype(np.uint8)) if W.size else (W, [])
print(f"N'={Np}: dim R = {len(B)}, dim F_1(R) = {len(FB)}, dim F_1(R) cap level 2 = {len(W)}")
for w in W: print("  ", fmt(xpoly(w, 4), 4))
