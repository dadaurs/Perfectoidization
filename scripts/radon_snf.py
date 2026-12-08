"""p-adic valuations of the elementary divisors of the level-N Radon transform L of mu^2.

L : Z[Gamma_N] -> prod_{t in P^1(Z/p^N)} Z[Z/p^N],  f -> all line sums.
If v_1 <= v_2 <= ... are the valuations, then
    dim Im( R(p^n)_N -> R_N ) = #{i : v_i >= n},     R(p^n) = mod p^n Radon kernel.
Usage: radon_snf.py p N [m]   (works modulo p^m, default m chosen so p^m < 2^30)
"""
import sys
from collections import Counter
import numpy as np

def radon(p, N):
    q = p ** N
    lines = [(1, b) for b in range(q)] + [(p * a, 1) for a in range(q // p)]
    L = np.zeros((len(lines) * q, q * q), dtype=np.int64)
    g1, g2 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    col = (g1 * q + g2).ravel()
    for k, (t1, t2) in enumerate(lines):
        L[k * q + ((t1 * g1 + t2 * g2) % q).ravel(), col] = 1
    return L

def valuations(M, p, m):
    mod = p ** m
    M = M % mod
    vals = []
    for v in range(m):
        pv = p ** v
        while True:
            nz = np.argwhere((M // pv) % p != 0)
            if len(nz) == 0:
                break
            r, c = nz[0]
            unit = (int(M[r, c]) // pv) % mod
            row = (M[r] * pow(unit, -1, mod)) % mod          # entry p^v at column c
            fac = (M[:, c] // pv) % mod
            M = (M - np.outer(fac, row)) % mod                # clears column c (and row r)
            M[:, c] = 0
            vals.append(v)
    return vals

if __name__ == "__main__":
    p, N = int(sys.argv[1]), int(sys.argv[2])
    m = int(sys.argv[3]) if len(sys.argv) > 3 else int(30 / np.log2(p))
    vals = valuations(radon(p, N), p, m)
    q = p ** N
    cnt = Counter(vals)
    print(f"p={p} N={N}: rank {len(vals)} of {q*q} (mod p^{m});",
          "valuations:", dict(sorted(cnt.items())), flush=True)
    tot = q * q
    acc = 0
    out = []
    for v in sorted(cnt):
        out.append(f"n={v}: {tot - acc}")
        acc += cnt[v]
    print("   dim Im(R(p^n)_N -> A_N/p):", ", ".join(out[1:]), f"; n>{max(cnt)}: {tot-acc}")
