"""p = 2.  When does a class c of level k lie in F_A(R_{N'}) ?  (Q3-proofs.md, section 7.1.)

Reduction.  Let b0 be the Frobenius root of c with all exponents < 1/2 (level k+1).  Then
c in F_A(R_{N'})  <=>  b0 + y1 f + y2 g in R_{N'} for some f, g        (y_i = Z_i^{1/2} - 1)
                  <=>  [t1 odd] t_* f' + [t2 odd] t_* g' = Theta_c(t)  for all primitive t,
with f' = F_A f, g' = F_A g of level M = N'-1 and Theta_c(t)(d/2^k) = (t_* b0)(d/2^{k+1}), 0 <= d < 2^k.
This system has 2*4^M unknowns, so level N' costs what level N'-1 costs for the Radon kernel.

Usage: frobenius_reduced.py k Nmax ["[[(l1,l2),...], ...]"]
Targets: every monomial x1^{l1/2^k} x2^{l2/2^k} with l1+l2 > 2^k, plus the optional extra classes.
Prints, for N' = k+2..Nmax, the targets that first lie in F_A(R_{N'}) (one elimination per N').
"""
import sys, time, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from frobenius_image_gf2 import rref
from math import comb

k, Nmax = int(sys.argv[1]), int(sys.argv[2]); h = 2**(k+1); qk = 2**k
targets = [[(a, b)] for a in range(qk) for b in range(qk) if a + b > qk]
extra = eval(sys.argv[3]) if len(sys.argv) > 3 else []
targets += extra
def theta_cols(M, lines):
    q = 2**M
    H1, H2 = np.meshgrid(np.arange(h), np.arange(h), indexing='ij')
    cols = np.zeros((len(lines)*q, len(targets)), dtype=np.uint8)
    for j, tgt in enumerate(targets):
        b0 = np.zeros((h, h), dtype=np.uint8)
        for l1, l2 in tgt:
            for k1 in range(l1+1):
                for k2 in range(l2+1):
                    if comb(l1,k1) % 2 and comb(l2,k2) % 2: b0[k1, k2] ^= 1
        for i, (t1, t2) in enumerate(lines):
            rad = np.zeros(h, dtype=np.uint8)
            for e, v in zip(((t1*H1 + t2*H2) % h).ravel(), b0.ravel()): rad[e] ^= v
            for d in range(h//2):
                cols[i*q + d*(q//(h//2)), j] ^= rad[d]
    return cols
first = {}
for Np in range(k+2, Nmax+1):
    M = Np - 1; q = 2**M
    lines = [(1, b) for b in range(q)] + [(2*a, 1) for a in range(q//2)]
    G1, G2 = np.meshgrid(np.arange(q), np.arange(q), indexing='ij')
    ncol = 2*q*q
    A = np.zeros((len(lines)*q, ncol), dtype=np.uint8)
    for i, (t1, t2) in enumerate(lines):
        eta = ((t1*G1 + t2*G2) % q).ravel(); c = np.arange(q*q)
        if t1 % 2: A[i*q + eta, c] ^= 1
        if t2 % 2: A[i*q + eta, q*q + c] ^= 1
    T = theta_cols(M, lines)
    t0 = time.time()
    E, piv = rref(np.hstack([A, T]))
    # target j lies in the column space of A iff its entries below the A-pivot rows vanish
    rA = sum(1 for p_ in piv if p_ < ncol)
    for j in range(len(targets)):
        if j not in first and not E[rA:, ncol + j].any(): first[j] = Np
    print(f"N'={Np}: rank A = {rA}, new: {[targets[j] for j in first if first[j]==Np]} ({time.time()-t0:.0f}s)", flush=True)
print("never (<= Nmax):", [targets[j] for j in range(len(targets)) if j not in first])
