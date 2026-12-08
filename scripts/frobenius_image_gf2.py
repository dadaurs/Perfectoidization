"""p = 2 only, bit-packed: dim of F_A(R_{N'}) cap F_2[Gamma_N] (compare with dim R^+_N).
Usage: frobenius_image_gf2.py N N'
"""
import sys
import numpy as np

def radon_rows(N):
    q = 2 ** N
    lines = [(1, b) for b in range(q)] + [(2 * a, 1) for a in range(q // 2)]
    g1, g2 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    L = np.zeros((len(lines) * q, q * q), dtype=np.uint8)
    col = (g1 * q + g2).ravel()
    for k, (t1, t2) in enumerate(lines):
        L[k * q + ((t1 * g1 + t2 * g2) % q).ravel(), col] = 1
    return L

def rref(M):
    """Reduced row echelon form over GF(2) of a 0/1 uint8 matrix; returns (packed rows, pivots, ncols)."""
    n = M.shape[1]
    P = np.packbits(M, axis=1)
    piv, r = [], 0
    for c in range(n):
        byte, bit = c >> 3, 7 - (c & 7)
        colbits = (P[:, byte] >> bit) & 1
        nz = np.nonzero(colbits[r:])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            P[[r, i]] = P[[i, r]]
            colbits[[r, i]] = colbits[[i, r]]
        o = np.nonzero(colbits)[0]
        o = o[o != r]
        P[o] ^= P[r]
        piv.append(c)
        r += 1
        if r == P.shape[0]:
            break
    return np.unpackbits(P[:r], axis=1)[:, :n], piv

def nullspace(M):
    E, piv = rref(M)
    n = M.shape[1]
    free = np.setdiff1d(np.arange(n), piv)
    B = np.zeros((len(free), n), dtype=np.uint8)
    B[np.arange(len(free)), free] = 1
    B[:, piv] = E[:, free].T
    return B

if __name__ == "__main__":
    N, Np = int(sys.argv[1]), int(sys.argv[2])
    Q, q = 2 ** Np, 2 ** N
    B = nullspace(radon_rows(Np))
    r = Q // 2
    g = np.arange(Q)
    idx = (((g % r)[:, None]) * r + (g % r)[None, :]).ravel()
    FB = np.zeros((B.shape[0], r * r), dtype=np.uint8)
    for k in range(4):                              # each fibre of gamma -> 2 gamma has 4 points
        pass
    order = np.argsort(idx, kind="stable")
    FB = (B[:, order].reshape(B.shape[0], r * r, 4).sum(axis=2) % 2).astype(np.uint8)
    FB, _ = rref(FB)
    gg = np.arange(r)
    inside = ((gg % (r // q) == 0)[:, None] & (gg % (r // q) == 0)[None, :]).ravel()
    C = nullspace(FB[:, ~inside].T.copy())
    W = (C.astype(np.int64) @ FB[:, inside].astype(np.int64)) % 2
    Wr, _ = rref(W.astype(np.uint8)) if W.size else (W, [])
    print(f"p=2 N={N} N'={Np}: dim R_N' = {len(B)}, dim F(R_N') = {len(FB)}, "
          f"dim (F(R_N') cap level N) = {len(Wr)}", flush=True)
