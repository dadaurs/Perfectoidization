"""Dual (functional) engine for the symbol valuation of mu^2 (notes/symbols/Q5-stuck-U.md, section 1).

For h in P = F_p[[x_1,x_2]] the Mahler coefficients of a |-> h((1+q)^a - 1) are
    c_n(h) = <h, Phi_n>,   Phi_n(y; q) = prod_k ((1+q)^{y_k} - 1)^{n_k} = sum_o phi_{n,o}(y) q^o,
and v(h) >= m iff <h, phi_{n,o}> = 0 for all (n,o) of weight wt(n,o) = (p o - |n|)/(p-1) < m (Theorem A of
Q5-proof-5.4bd).  The leading form of h at level m is sum_n <h, phi_{n,o_m(n)}> gamma_n, o_m(n) = ((p-1)m+|n|)/p.

    Engine(p, T)            : tables for all levels < T
    E.sigma()               : {m: basis of Sigma_m as rows over the index list E.lead[m] (multi-indices n)}
"""
import itertools, sys
import numpy as np
from math import comb


def beta(M, p):
    return 0 if M <= 0 else M + (M - 1) // (p - 1)


def rref(Mat, p):
    """reduced row echelon form over F_p; returns (R, pivots, Tm) with Tm @ Mat = [R; 0]."""
    Mat = np.array(Mat, dtype=np.int64) % p
    r, c = Mat.shape
    Tm = np.eye(r, dtype=np.int64)
    rank, piv = 0, []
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
        f = Mat[:, col].copy(); f[rank] = 0
        rows = np.nonzero(f)[0]
        if rows.size:
            Mat[rows] = (Mat[rows] - f[rows, None] * Mat[rank][None, :]) % p
            Tm[rows] = (Tm[rows] - f[rows, None] * Tm[rank][None, :]) % p
        piv.append(col)
        rank += 1
    return Mat[:rank], piv, Tm, rank


def mm(A, B, p):
    if A.shape[0] == 0 or B.shape[1] == 0 or A.shape[1] == 0:
        return np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    return np.rint(A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) % p


def rank_mod(M, p):
    M = np.array(M, dtype=np.int64)
    if M.size == 0:
        return 0
    return rref(M, p)[3]


class Engine:
    def __init__(self, p, T, verbose=False):
        self.p, self.T = p, T
        J = 0
        while beta(J + 1, p) < T:
            J += 1
        self.J = J
        O = T + 1
        self.O = O
        # pw[i, j, :] = ((1+q)^i - 1)^j mod q^O
        N = T
        base = np.zeros((N + 1, O), dtype=np.int64)
        for i in range(N + 1):
            for s in range(1, O):
                base[i, s] = comb(i, s) % p
        pw = np.zeros((N + 1, J + 1, O), dtype=np.int64)
        pw[:, 0, 0] = 1
        for j in range(1, J + 1):
            for i in range(N + 1):
                pw[i, j] = np.convolve(pw[i, j - 1], base[i])[:O] % p
        # c1[n, j, :] = sum_i C(n,i)(-1)^{n-i} pw[i, j]
        c1 = np.zeros((N + 1, J + 1, O), dtype=np.int64)
        cur = pw.copy()
        for n in range(N + 1):
            c1[n] = cur[0]
            cur = (cur[1:] - cur[:-1]) % p
        self.c1 = c1
        self.mons = [(j1, j2) for j1 in range(J + 1) for j2 in range(J + 1) if beta(j1, p) + beta(j2, p) < T]
        self.monidx = {M: i for i, M in enumerate(self.mons)}
        self._cache = {}

    def col(self, n, o):
        """vector over self.mons of <x^j, phi_{n,o}> = [q^o] c_{n1}(x^{j1}) c_{n2}(x^{j2})."""
        key = (n, o)
        if key in self._cache:
            return self._cache[key]
        p = self.p
        A = self.c1[n[0]][:, :o + 1]            # (J+1, o+1)
        B = self.c1[n[1]][:, :o + 1][:, ::-1]   # reversed
        M = (A @ B.T) % p                        # M[j1, j2] = sum_{o1} A[j1,o1] B[j2, o-o1]
        v = np.array([M[j1, j2] for (j1, j2) in self.mons], dtype=np.int64)
        return v

    def weight_keys(self):
        """dict: value (p-1)*wt -> list of (n, o)."""
        p, T = self.p, self.T
        out = {}
        for n1 in range(T):
            for n2 in range(T - n1):
                s = n1 + n2
                o = s
                while p * o - s < (p - 1) * T:
                    out.setdefault(p * o - s, []).append(((n1, n2), o))
                    o += 1
        return out

    def sigma(self, verbose=False, keepfil=False):
        p, T = self.p, self.T
        keys = self.weight_keys()
        V = np.eye(len(self.mons), dtype=np.int64)
        res, lead, fil = {}, {}, {}
        for val in sorted(keys):
            ks = keys[val]
            Mc = np.array([self.col(n, o) for (n, o) in ks], dtype=np.int64).T   # mons x keys
            B = mm(V, Mc, p)
            if val % (p - 1) == 0:
                m = val // (p - 1)
                if keepfil:
                    fil[m] = V.copy()
            if not B.any():
                if val % (p - 1) == 0:
                    res[val // (p - 1)] = np.zeros((0, len(ks)), dtype=np.int64); lead[val // (p - 1)] = [n for n, o in ks]
                continue
            # kernel of B (left): rows of V combos with zero functionals
            R, piv, Tm, rank = rref(B, p)
            if val % (p - 1) != 0:
                assert rank == 0, ('non-integral level', val)
            else:
                m = val // (p - 1)
                res[m] = R
                lead[m] = [n for n, o in ks]
                if verbose:
                    print(m, rank, flush=True)
            V = mm(Tm[rank:], V, p)
        self.lead = lead
        self.fil = fil
        return res


if __name__ == '__main__':
    p, T = int(sys.argv[1]), int(sys.argv[2])
    E = Engine(p, T)
    S = E.sigma()
    print([S[m].shape[0] if m in S else 0 for m in range(T)])
