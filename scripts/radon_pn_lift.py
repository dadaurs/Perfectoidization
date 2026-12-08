"""Does xbar = x1^{(p-1)/p} x2^{1/p} lift to the mod p^n Radon kernel R(p^n) at level N?

Solvability over Z/p^(n-1) of  L g = -L f0 / p,  L = level-N Radon transform (all line sums),
f0 = Phi_p(Z1^{1/p}) (Z2^{1/p} - 1).  Howell-type elimination over Z/p^m.
Usage: radon_pn_lift.py p N n
"""
import sys
import numpy as np

def val(x, p, m):
    v = np.full(x.shape, m, dtype=np.int64)
    y = x.copy()
    nz = y != 0
    v[nz] = 0
    for _ in range(m):
        d = nz & (y % p == 0)
        y[d] //= p
        v[d] += 1
        nz = d
    return v

def solvable(M, p, m):
    """M = [L | b] over Z/p^m; is L g = b solvable?"""
    mod = p ** m
    M = M % mod
    ncol = M.shape[1] - 1
    active = np.ones(M.shape[0], dtype=bool)
    extra = []
    for c in range(ncol):
        while True:
            idx = np.nonzero(active & (M[:, c] != 0))[0]
            if len(idx) == 0:
                break
            v = val(M[idx, c], p, m)
            k = int(np.argmin(v))
            r, vr = idx[k], int(v[k])
            unit = int(M[r, c]) // p ** vr
            M[r] = (M[r] * pow(unit, -1, mod)) % mod          # leading entry p^vr
            others = idx[idx != r]
            if len(others):
                fac = (M[others, c] // p ** vr) % mod
                M[others] = (M[others] - np.outer(fac, M[r])) % mod
            if vr == 0:
                active[r] = False
                break
            saved = M[r].copy()
            M[r] = (M[r] * p ** (m - vr)) % mod               # keeps the torsion relation
            extra.append(saved)
            break
    rest = M[active]
    return not np.any(rest[:, -1][~np.any(rest[:, :-1], axis=1)])

def main(p, N, n):
    q = p ** N
    lines = [(1, b) for b in range(q)] + [(p * a, 1) for a in range(q // p)]
    L = np.zeros((len(lines) * q, q * q + 1), dtype=np.int64)
    g1, g2 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    col = (g1 * q + g2).ravel()
    for k, (t1, t2) in enumerate(lines):
        rho = ((t1 * g1 + t2 * g2) % q).ravel()
        L[k * q + rho, col] = 1
        if t1 % p == 0:
            L[k * q + q // p, -1] -= 1
            L[k * q, -1] += 1
    print(f"p={p} N={N}: xbar lifts to R(p^{n})_N: {solvable(L, p, n - 1)}", flush=True)

if __name__ == "__main__":
    main(*map(int, sys.argv[1:4]))
