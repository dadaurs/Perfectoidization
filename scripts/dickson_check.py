"""Check the Dickson-line conjecture for mu^2.

(1) w(G_k) = 2p^k + (k-1)(p-1)p^(k-1) and in(G_k) = +-L_2^(p^(k-1)), where
    G_k = prod over [a:b] in P^1(Z/p^k) of the line forms.
(2) Hilbert function  h_d(V_N/{w >= c}) = min(d+1, (p+1) E_c(d)),
    E_c(d) = min{E : d + gamma(E) >= c},  gamma(E) = (p-1) sum_k k e_k p^(k-1).
    python scripts/dickson_check.py
"""
import numpy as np
from math import comb
from radon import restriction_matrix, power_table, lines
from radon_hilbert import hilbert


def gamma(E, p):
    g, k = 0, 1
    while E:
        E, e = divmod(E, p)
        g += (p - 1) * k * e * p ** (k - 1)
        k += 1
    return g


def predicted(p, c, top):
    out = []
    for d in range(top + 1):
        E = 0
        while d + gamma(E, p) < c:
            E += 1
        out.append(min(d + 1, (p + 1) * E))
    return out


def polymul(A, B, p, D):
    C = np.zeros((D, D), dtype=np.int64)
    for i, j in zip(*np.nonzero(A)):
        C[i:, j:] += A[i, j] * B[:D - i, :D - j]
    return C % p


def G(p, k, D):
    """G_k truncated to exponents < D in each variable."""
    one = np.zeros((D, D), dtype=np.int64); one[0, 0] = 1
    def binpow(var, e):                      # (1+xi_var)^e
        P = np.zeros((D, D), dtype=np.int64)
        for i in range(min(e, D - 1) + 1):
            if var == 0: P[i, 0] = comb(e, i) % p
            else: P[0, i] = comb(e, i) % p
        return P
    out = one
    for b in range(p ** k):
        out = polymul(out, (binpow(0, b) - binpow(1, 1)) % p, p, D)
    for a in range(0, p ** k, p):
        out = polymul(out, (binpow(0, 1) - binpow(1, a)) % p, p, D)
    return out


def w_of(P, p, q):
    D = P.shape[0]
    best = None
    for t1, t2 in lines(p, q):
        T1, T2 = power_table(p, q, t1), power_table(p, q, t2)
        acc = np.zeros(q, dtype=np.int64)
        for i, j in zip(*np.nonzero(P)):
            acc = (acc + P[i, j] * np.convolve(T1[i], T2[j])[:q]) % p
        nz = np.flatnonzero(acc)
        o = int(nz[0]) if nz.size else q
        best = o if best is None else min(best, o)
    return best


def main():
    for p, k, N in [(3, 1, 2), (3, 2, 4), (2, 1, 2), (2, 2, 4), (2, 3, 6), (5, 1, 2)]:
        q = p ** N
        Gk = G(p, k, q)
        deg = p ** k + p ** (k - 1)
        low = min(i + j for i, j in zip(*np.nonzero(Gk)))
        lead = {(int(i), int(j)): int(Gk[i, j]) for i, j in zip(*np.nonzero(Gk)) if i + j == low}
        print(f'p={p} k={k}: lowest degree {low} (expect {deg}), leading form {lead}, '
              f'w={w_of(Gk, p, q)} (expect {2*p**k + (k-1)*(p-1)*p**(k-1)}, cap {q})')
    for p, N in [(3, 1), (3, 2), (5, 1), (5, 2), (7, 1), (2, 2), (2, 3), (2, 4), (2, 5)]:
        q = p ** N; m = q - q // p
        hM = hilbert(restriction_matrix(p, N, m + 1), p, q, m)
        hR = hilbert(restriction_matrix(p, N, q), p, q, q - 1)
        okM = hM == predicted(p, m + 1, m); okR = hR == predicted(p, q, q - 1)
        print(f'p={p} N={N}: M matches {okM} (codim {sum(hM)}), Rad matches {okR} (codim {sum(hR)})')


if __name__ == '__main__':
    main()
