"""Frobenius images of the mod p Radon kernel:  dim F_A^k(R_{N'})  inside F_p[Gamma_{N'-k}],
compared with dim R_{N'-k} and dim R^+_{N'-k} (linear strict symbol).
F_A = reduction of [p]^* : Z^gamma -> Z^{p gamma}.  Usage: frobenius_image.py p N'
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from radon_snf import radon
from radon_stable import nullspace_mod_p

def rank(M, p):
    return M.shape[1] - len(nullspace_mod_p(M, p)) if M.size else 0

def push(B, p, q):
    """[p]^* on rows of B (level q) -> level q/p."""
    r = q // p
    g = np.arange(q)
    idx = (((g % r)[:, None]) * r + (g % r)[None, :]).ravel()
    out = np.zeros((B.shape[0], r * r), dtype=np.int64)
    np.add.at(out.T, idx, B.T)
    return out % p

def rplus_dim(p, N):
    q = p ** N
    B = nullspace_mod_p(radon(p, N), p)
    g = np.arange(q)
    G1, G2 = np.meshgrid(g, g, indexing="ij")
    ts = [(a, b) for a in range(p * q) for b in range(p * q) if (a % p or b % p)]
    Lam = np.array([((a * G1 + b * G2) // q).ravel() % p for a, b in ts], dtype=np.int64)
    return len(B), len(B) - rank((Lam @ B.T) % p, p)

if __name__ == "__main__":
    p, Np = int(sys.argv[1]), int(sys.argv[2])
    B = nullspace_mod_p(radon(p, Np), p)
    q = p ** Np
    for k in range(1, Np):
        B = push(B, p, q)
        q //= p
        keep = nullspace_mod_p(nullspace_mod_p(B, p), p) if B.size else B   # row space basis
        dR, dRp = rplus_dim(p, Np - k)
        print(f"p={p}: dim F^{k}(R_{Np}) = {len(keep)}   [level {Np-k}: dim R = {dR}, dim R^+ = {dRp}]",
              flush=True)
        B = keep
