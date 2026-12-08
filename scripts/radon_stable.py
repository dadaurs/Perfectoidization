"""Which classes of the mod p Radon kernel R_N lift to the mod p^n Radon kernel at level N' >= N?

W(n,N') = Im( R(p^n)_{N'} -> R ) cap F_p[Gamma_N].  Prints dim W, dim R_N, dim R^+_N and
dim (W cap R^+_N), where R^+_N = {f in R_N : sum_gamma f_gamma floor(t.gamma~) = 0 mod p for all t}
(the classes with linear strict symbol).  Usage: radon_stable.py p N N' n
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from radon_snf import radon

def nullspace_mod_p(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    piv, r = [], 0
    for c in range(cols):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        o = np.nonzero(M[:, c])[0]
        o = o[o != r]
        M[o] = (M[o] - np.outer(M[o, c], M[r])) % p
        piv.append(c)
        r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in set(piv)]
    B = np.zeros((len(free), cols), dtype=np.int64)
    for k, f in enumerate(free):
        B[k, f] = 1
        for i, c in enumerate(piv):
            B[k, c] = (-M[i, f]) % p
    return B

def relations(M, ncol, p, m):
    """Howell elimination of the first ncol columns of M over Z/p^m; rows left with zero there."""
    mod = p ** m
    M = M % mod
    active = np.ones(M.shape[0], dtype=bool)
    for c in range(ncol):
        idx = np.nonzero(active & (M[:, c] != 0))[0]
        if len(idx) == 0:
            continue
        col = M[idx, c]
        v = np.zeros(len(idx), dtype=np.int64)
        for e in range(1, m):
            v += (col % p ** e == 0)
        k = int(np.argmin(v))
        r, vr = idx[k], int(v[k])
        M[r] = (M[r] * pow(int(M[r, c]) // p ** vr, -1, mod)) % mod
        others = idx[idx != r]
        if len(others):
            M[others] = (M[others] - np.outer((M[others, c] // p ** vr) % mod, M[r])) % mod
        if vr == 0:
            active[r] = False
        else:
            M[r] = (M[r] * p ** (m - vr)) % mod
    return M[active][:, ncol:]

def solutions_mod_p(K, p, m):
    """Reduction mod p of {c in (Z/p^m)^k : K c = 0}; returns a spanning set (rows)."""
    mod = p ** m
    K = K % mod
    k = K.shape[1]
    V = np.eye(k, dtype=np.int64)
    dead = np.zeros(k, dtype=bool)
    for v in range(m):
        pv = p ** v
        while True:
            nz = np.argwhere((K // pv) % p != 0)
            if len(nz) == 0:
                break
            r, c = nz[0]
            u = pow(int(K[r, c]) // pv, -1, mod)
            fac = ((K[r] // pv) * u) % mod
            fac[c] = 0
            K = (K - np.outer(K[:, c], fac)) % mod
            V = (V - np.outer(V[:, c], fac)) % mod
            K[:, c] = 0
            dead[c] = True
    return (V[:, ~dead].T) % p

def rank_mod_p(M, p):
    return M.shape[1] - len(nullspace_mod_p(M, p)) if M.size else 0

def main(p, N, Np, n):
    q, Q = p ** N, p ** Np
    B = nullspace_mod_p(radon(p, N), p)                 # basis of R_N (rows, group-ring coords)
    k = len(B)
    g = np.arange(q)
    idx = ((g[:, None] * (Q // q)) * Q + g[None, :] * (Q // q)).ravel()
    lift = np.zeros((k, Q * Q), dtype=np.int64)
    lift[:, idx] = B
    L = radon(p, Np)
    rhs = (L @ lift.T)
    assert not np.any(rhs % p)
    K = relations(np.concatenate([L, rhs // p], axis=1), Q * Q, p, n - 1)
    W = solutions_mod_p(K, p, n - 1) if len(K) else np.eye(k, dtype=np.int64)
    # strict-symbol functionals on R_N
    G1, G2 = np.meshgrid(g, g, indexing="ij")
    ts = [(a, b) for a in range(p * q) for b in range(p * q) if (a % p or b % p)]
    Lam = np.array([((a * G1 + b * G2) // q).ravel() % p for a, b in ts], dtype=np.int64)
    S = (Lam @ B.T) % p                                 # symbol of each basis vector
    Rplus = nullspace_mod_p(S, p)                       # coefficient vectors c with zero symbol
    dW = rank_mod_p(W.T, p)
    dWp = dW - rank_mod_p((S @ W.T) % p, p)
    print(f"p={p} N={N} N'={Np} n={n}: dim R_N={k}, dim R^+_N={len(Rplus)}, "
          f"dim W={dW}, dim(W cap R^+_N)={dWp}", flush=True)

if __name__ == "__main__":
    main(*map(int, sys.argv[1:5]))
