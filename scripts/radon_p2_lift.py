"""Does xbar = x1^{(p-1)/p} x2^{1/p} lift to the mod p^2 Radon kernel R(p^2) at level N?

f0 = Phi_p(Z1^{1/p}) (Z2^{1/p}-1) has line restrictions p*h_t with h_t = Z^{1/p}-1 for
t=(pa,1) and 0 for t=(1,b).  f0+p*g has all line sums = 0 mod p^2 iff the F_p-linear system
   sum_{t.gamma = rho} g_gamma = -(h_t)_rho      (t in P^1(Z/p^N), rho in Z/p^N)
is solvable for g in F_p[Gamma_N].  Usage: radon_p2_lift.py p N
"""
import sys
import numpy as np

def solve_mod_p(M, b, p):
    M = np.concatenate([M % p, (b % p)[:, None]], axis=1).astype(np.int64)
    rows, cols = M.shape
    r = 0
    for c in range(cols - 1):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0:
            continue
        i = r + piv[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), -1, p)) % p
        nz = np.nonzero(M[:, c])[0]
        nz = nz[nz != r]
        M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % p
        r += 1
        if r == rows:
            break
    return not np.any(M[r:, -1]), r

def main(p, N):
    q = p ** N
    lines = [(1, b) for b in range(q)] + [(p * a, 1) for a in range(q // p)]
    M = np.zeros((len(lines) * q, q * q), dtype=np.int8)
    rhs = np.zeros(len(lines) * q, dtype=np.int64)
    g1, g2 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    col = (g1 * q + g2).ravel()
    for k, (t1, t2) in enumerate(lines):
        rho = ((t1 * g1 + t2 * g2) % q).ravel()
        M[k * q + rho, col] = 1
        if t1 % p == 0:
            rhs[k * q + q // p] -= 1
            rhs[k * q + 0] += 1
    ok, rank = solve_mod_p(M, rhs, p)
    print(f"p={p} N={N}: rank={rank} of {q*q} unknowns; xbar lifts to R(p^2)_N: {ok}")

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
