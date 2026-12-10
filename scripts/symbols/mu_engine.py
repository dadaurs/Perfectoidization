"""Exact engine for the filtered ring (P, v) of G = mu_{p^infty}^g.

P = k[[x_1..x_g]] = A^flat at twisted level 0 (functions on G_k), C = B_0^{(x)g} the slot-0 part
of B = Delta/p, v(h) = ord_u(h) in C.  B = (+)_rho T^rho C, so for a = sum_rho T^rho h_rho(x) in
A^flat:  v(a) = min_rho v(h_rho),  and  F(a) = sum_tau T^tau sum_nu x^nu h_{(tau+nu)/p}(x^p).

Vectors: an element of C mod u^T is stored by its coefficients in the digit basis
b_n = prod_i prod_j wbar_{i,j}^{e_ij},  n_i = sum_j e_ij p^j  (conjugate degree |n|, Sen weight -sum_i (n_i mod p)).

Main routine `filt(V, X, p)`: valuation-adapted elimination.  Given a coefficient matrix V (rows = elements
of span{x^M}), returns for every k the rows of exact order k with linearly independent leading terms.
"""
import os
import sys
import itertools
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from beta import setup, expand  # noqa: E402


def beta(M, p):
    return 0 if M <= 0 else M + (M - 1) // (p - 1)


def bsum(M, p):
    return sum(beta(m, p) for m in M)


class OneVar:
    """C1[M, n, k] = coefficient of u^k b_n in x^M (one variable), for M <= D, k < T."""

    def __init__(self, p, D, T):
        self.p, self.D, self.T = p, D, T
        J = 0
        while p ** (J + 1) <= D:
            J += 1
        _, basis = setup(p, J)
        C1 = np.zeros((D + 1, D + 1, T), dtype=np.int64)
        for M in range(D + 1):
            if beta(M, p) >= T:
                continue
            for n, ser in expand({M: {0: 1}}, basis, p, cutoff=T).items():
                for k, v in ser.items():
                    assert k >= 0
                    if k < T:
                        C1[M, n, k] = v % p
        self.C1 = C1
        L = 1
        while L < 2 * T:
            L *= 2
        self.L = L
        self.hat = np.fft.rfft(C1.astype(np.float64), n=L, axis=2)


class Mu:
    def __init__(self, p, g, D, T):
        self.p, self.g, self.D, self.T = p, g, D, T
        self.ov = OneVar(p, D, T)
        self.N1 = D + 1
        self.cols = list(itertools.product(range(D + 1), repeat=g))
        self.colidx = {n: i for i, n in enumerate(self.cols)}
        self.colweight = np.array([sum(ni % p for ni in n) % p for n in self.cols])
        self.coldeg = np.array([sum(n) for n in self.cols])
        self.first = np.array([all(ni < p for ni in n) for n in self.cols])

    def vec(self, M):
        """digit expansion of x^M mod u^T: array (ncols, T)."""
        ov, T, L = self.ov, self.T, self.ov.L
        cur = ov.hat[M[0]]                       # (N1, F)
        for i in range(1, self.g):
            nxt = ov.hat[M[i]]
            cur = (cur[:, None, :] * nxt[None, :, :]).reshape(-1, cur.shape[-1])
            # reduce mod p after each product to keep precision
            t = np.rint(np.fft.irfft(cur, n=L, axis=1)[:, :T]).astype(np.int64) % self.p
            if i < self.g - 1:
                cur = np.fft.rfft(t.astype(np.float64), n=L, axis=1)
            else:
                return t.astype(np.int8)
        t = np.rint(np.fft.irfft(cur, n=L, axis=1)[:, :T]).astype(np.int64) % self.p
        return t.astype(np.int8)

    def table(self, mons):
        """X[k, row, col] for the monomials in mons."""
        X = np.zeros((self.T, len(mons), len(self.cols)), dtype=np.int8)
        for r, M in enumerate(mons):
            if bsum(M, self.p) >= self.T:
                continue
            X[:, r, :] = self.vec(M).T
        return X


def rref_left(Mat, p):
    """Row reduce Mat (r x c) over F_p.  Returns (P, N, R): P (rank x r) with P@Mat = R of full row rank
    (reduced echelon), N ((r-rank) x r) a basis of the left kernel."""
    Mat = np.array(Mat, dtype=np.int64) % p
    r, c = Mat.shape
    Tm = np.eye(r, dtype=np.int64)
    rank = 0
    piv_rows = []
    for col in range(c):
        if rank == r:
            break
        nz = np.nonzero(Mat[rank:, col])[0]
        if nz.size == 0:
            continue
        j = rank + nz[0]
        if j != rank:
            Mat[[rank, j]] = Mat[[j, rank]]
            Tm[[rank, j]] = Tm[[j, rank]]
        inv = pow(int(Mat[rank, col]), -1, p)
        Mat[rank] = (Mat[rank] * inv) % p
        Tm[rank] = (Tm[rank] * inv) % p
        f = Mat[:, col].copy()
        f[rank] = 0
        rows = np.nonzero(f)[0]
        if rows.size:
            Mat[rows] = (Mat[rows] - f[rows, None] * Mat[rank][None, :]) % p
            Tm[rows] = (Tm[rows] - f[rows, None] * Tm[rank][None, :]) % p
        piv_rows.append(rank)
        rank += 1
    return Tm[:rank], Tm[rank:], Mat[:rank]


def mm(A, B, p):
    """(A @ B) mod p for small integer matrices, via float BLAS."""
    if A.shape[0] == 0 or B.shape[1] == 0 or A.shape[1] == 0:
        return np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    return np.rint(A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) % p


def rank_mod(Mat, p):
    if Mat.size == 0:
        return 0
    return rref_left(Mat, p)[2].shape[0]


def filt(V, X, p, kmax=None, kstart=0, ignore=None, weights=None):
    """Valuation-adapted elimination.

    V: (r x rows) coefficient matrix; X: table (T, rows, cols).
    For k = kstart..kmax-1: B_k = V @ X[k]; rows whose combination kills B_k go on.
    `ignore(k)` may return a boolean column mask of columns to be disregarded at step k
    (membership modulo a given subspace spanned by basis vectors).
    Returns (levels, V_rest) with levels[k] = (Hk, Sk): Hk coefficient rows of order exactly k,
    Sk = their leading terms (independent rows over the columns).
    """
    T = X.shape[0]
    if kmax is None:
        kmax = T
    V = np.array(V, dtype=np.int64) % p
    levels = {}
    for k in range(kstart, kmax):
        if V.shape[0] == 0:
            break
        Xk = X[k]
        if weights is not None:
            sel = np.nonzero(weights == (k % p))[0]
            Bk = np.zeros((V.shape[0], Xk.shape[1]), dtype=np.int64)
            Bk[:, sel] = mm(V, Xk[:, sel], p)
        else:
            Bk = mm(V, Xk, p)
        Bred = Bk
        if ignore is not None:
            mask = ignore(k)
            if mask is not None:
                Bred = Bk.copy()
                Bred[:, mask] = 0
        nzcols = np.nonzero(Bred.any(axis=0))[0]
        if nzcols.size == 0:
            continue
        Pm, Nm, _ = rref_left(Bred[:, nzcols], p)
        if Pm.shape[0]:
            levels[k] = (mm(Pm, V, p), mm(Pm, Bk, p))
        V = mm(Nm, V, p)
    return levels, V


def monomials(p, g, bound):
    """all M in N^g with sum beta(M_i) < bound."""
    out = []
    maxM = 0
    while beta(maxM + 1, p) < bound:
        maxM += 1
    for M in itertools.product(range(maxM + 1), repeat=g):
        if bsum(M, p) < bound:
            out.append(M)
    return out
