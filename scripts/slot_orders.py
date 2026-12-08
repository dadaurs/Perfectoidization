"""u-adic orders in B(mu^2) of elements of the group algebra k[Z^{(1/q)Z^2}], truncated.

An element F = sum_mu c_mu W^mu (W_i = Z_i^{1/q}) is stored slotwise:
F = sum_rho Z^rho h_rho(1+x),  rho in ((1/q)Z/Z)^2,  h_rho in F_p[x1,x2] truncated
to the monomials x^M with beta(M1)+beta(M2) < T (the others lie in u^T C).
ord_B(F) = min_rho ord_C(h_rho), computed in the tensor basis W_n1 (x) W_n2 of C = B_0 (x) B_0
from the one-variable expansions x^M = sum_n c_{M,n}(u) W_n (scripts/beta.py), capped at T.

    python scripts/slot_orders.py p k T      # orders of the line products G_k^{1/p^i}, i = 0..k
"""
import sys
import numpy as np
from functools import lru_cache
from beta import setup, expand


def beta(M, p):
    return 0 if M <= 0 else M + (M - 1) // (p - 1)


class Engine:
    def __init__(self, p, T):
        self.p, self.T = p, T
        D = 0
        while beta(D + 1, p) < T:
            D += 1
        self.D = D                      # max exponent with beta < T
        J = 0
        while p ** (J + 1) <= D:
            J += 1
        _, basis = setup(p, J)
        Nn = D + 1
        # C1[M, n, i] = coefficient of u^i W_n in x^M  (mod u^T)
        C1 = np.zeros((D + 1, Nn, T), dtype=np.int64)
        for M in range(D + 1):
            e = expand({M: {0: 1}}, basis, p, cutoff=T)
            for n, ser in e.items():
                for i, v in ser.items():
                    assert i >= 0
                    if i < T:
                        C1[M, n, i] = v % p
        self.C1 = C1
        self.Nn = Nn
        # shifted Toeplitz: BigT[(M2,i),(n2,k)] = C1[M2,n2,k-i]
        BigT = np.zeros((D + 1, T, Nn, T), dtype=np.float64)
        for i in range(T):
            BigT[:, i, :, i:] = C1[:, :, :T - i]
        self.BigT = BigT.reshape((D + 1) * T, Nn * T)
        Mi = np.arange(D + 1)
        b = np.array([beta(m, p) for m in Mi])
        self.mask = (b[:, None] + b[None, :]) < T   # live monomials

    def orders(self, H):
        """H: array (..., D+1, D+1) of slot polynomials in x (mod p). Returns min u-order per slot."""
        p, T, D, Nn = self.p, self.T, self.D, self.Nn
        shp = H.shape[:-2]
        Hf = (H * self.mask).reshape(-1, D + 1, D + 1).astype(np.float64)
        S = Hf.shape[0]
        # tmp[s, n1, i, M2] = sum_M1 C1[M1,n1,i] H[s,M1,M2]
        C1f = self.C1.reshape(D + 1, Nn * T).astype(np.float64)       # (M1, (n1,i))
        out = np.full(S, T, dtype=np.int64)
        chunk = max(1, 4000 // Nn)
        for a in range(0, S, chunk):
            Hc = Hf[a:a + chunk]
            tmp = np.einsum('mk,smn->skn', C1f, Hc) % p             # (s,(n1,i),M2)
            tmp = tmp.reshape(-1, Nn, T, D + 1).transpose(0, 1, 3, 2)  # (s,n1,M2,i)
            tmp = tmp.reshape(-1, (D + 1) * T)
            co = (tmp @ self.BigT) % p                                 # (s*n1, (n2,k))
            co = co.reshape(-1, Nn, Nn, T)
            nz = (co != 0).any(axis=(1, 2))                            # (s, k)
            first = np.where(nz.any(axis=1), nz.argmax(axis=1), T)
            out[a:a + chunk] = first
        return out.reshape(shp)


def binom_row(n, D, p):
    """coefficients of (1+x)^n truncated to degree D, mod p (n >= 0)."""
    r = np.zeros(D + 1, dtype=np.int64); r[0] = 1
    from math import comb
    for j in range(1, min(n, D) + 1):
        r[j] = comb(n, j) % p
    return r


class SlotRing:
    """Elements of k[W1^{+-1},W2^{+-1}] (W = Z^{1/q}) stored as arrays [r1, r2, M1, M2]."""
    def __init__(self, p, q, D, mask):
        self.p, self.q, self.D, self.mask = p, q, D, mask

    def one(self):
        A = np.zeros((self.q, self.q, self.D + 1, self.D + 1), dtype=np.int64)
        A[0, 0, 0, 0] = 1
        return A

    def mulx(self, A, axis, n):
        """multiply by (1+x_axis)^n, n >= 0."""
        r = binom_row(n, self.D, self.p)
        if axis == 0:
            out = np.zeros_like(A)
            for j in np.nonzero(r)[0]:
                out[..., j:, :] += r[j] * A[..., :self.D + 1 - j, :]
        else:
            out = np.zeros_like(A)
            for j in np.nonzero(r)[0]:
                out[..., :, j:] += r[j] * A[..., :, :self.D + 1 - j]
        return (out % self.p) * self.mask

    def mulW(self, A, e1, e2):
        """multiply by W1^e1 W2^e2 (e >= 0)."""
        q = self.q
        out = A
        for axis, e in ((0, e1), (1, e2)):
            if e == 0:
                continue
            c, s = divmod(e, q)
            # slots r -> r+s; those with r+s >= q carry one extra Z
            rolled = np.roll(out, s, axis=axis)
            idx = [slice(None)] * 4
            idx[axis] = slice(0, s)
            carry = np.zeros_like(rolled)
            carry[tuple(idx)] = rolled[tuple(idx)]
            rolled[tuple(idx)] = 0
            out = rolled + self.mulx(carry, axis, 1)
            if c:
                out = self.mulx(out, axis, c)
            out %= self.p
        return out


def line_product(p, k, i, D, mask):
    """G_k^{1/p^i} = G_k(W-1) with W = Z^{1/p^i}."""
    q = p ** i
    R = SlotRing(p, q, D, mask)
    A = R.one()
    for b in range(p ** k):                      # [1:b] : W1^b - W2
        A = (R.mulW(A, b, 0) - R.mulW(A, 0, 1)) % p
    for a in range(0, p ** k, p):                # [a:1] : W1 - W2^a, a in p{0..}
        A = (R.mulW(A, 1, 0) - R.mulW(A, 0, a)) % p
    return A


def w_Gk(p, k):
    return 2 * p**k + (k - 1) * (p - 1) * p**(k - 1)


if __name__ == '__main__':
    p, k, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    E = Engine(p, T)
    for i in range(k + 1):
        A = line_product(p, k, i, E.D, E.mask)
        o = E.orders(A)
        w = w_Gk(p, k) / p**i
        print(f'p={p} k={k} i={i}: ord_B(G_k^(1/p^i)) = {o.min()} (cap {T}); '
              f'w = {w:.3f}, beta(floor w) = {beta(int(w), p)}', flush=True)


class FFTEngine(Engine):
    """Same orders as Engine.orders, with the u-convolution done by FFT (for large T)."""
    def __init__(self, p, T):
        self.p, self.T = p, T
        D = 0
        while beta(D + 1, p) < T:
            D += 1
        self.D = D
        J = 0
        while p ** (J + 1) <= D:
            J += 1
        _, basis = setup(p, J)
        Nn = D + 1
        C1 = np.zeros((D + 1, Nn, T), dtype=np.int64)
        for M in range(D + 1):
            for n, ser in expand({M: {0: 1}}, basis, p, cutoff=T).items():
                for i, v in ser.items():
                    if 0 <= i < T:
                        C1[M, n, i] = v % p
        self.C1, self.Nn = C1, Nn
        L = 1
        while L < 2 * T:
            L *= 2
        self.L = L
        self.C1hat = np.fft.rfft(C1.astype(np.float64), n=L, axis=2)      # (M, n, w)
        b = np.array([beta(m, p) for m in range(D + 1)])
        self.mask = (b[:, None] + b[None, :]) < T

    def orders(self, H):
        p, T, D, Nn, L = self.p, self.T, self.D, self.Nn, self.L
        shp = H.shape[:-2]
        Hf = (H * self.mask).reshape(-1, D + 1, D + 1).astype(np.float64)
        out = np.full(Hf.shape[0], T, dtype=np.int64)
        C1f = self.C1.astype(np.float64)
        Ch = self.C1hat.transpose(2, 0, 1)                                   # (w, M2, n2)
        for s in range(Hf.shape[0]):
            h = Hf[s]
            if not h.any():
                continue
            tmp = np.einsum('mni,mk->nki', C1f, h) % p                      # (n1, M2, i)
            th = np.fft.rfft(tmp, n=L, axis=2).transpose(2, 0, 1)           # (w, n1, M2)
            co = np.fft.irfft(th @ Ch, n=L, axis=0)[:T]                      # (k, n1, n2)
            co = np.rint(co).astype(np.int64) % p
            nz = co.reshape(T, -1).any(axis=1)
            out[s] = nz.argmax() if nz.any() else T
        return out.reshape(shp)
