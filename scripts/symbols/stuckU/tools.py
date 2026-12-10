"""Valuation and leading forms of explicit elements, on top of dual.Engine."""
import numpy as np
from dual import Engine, mm, rref, rank_mod
from gam import *


class Val(Engine):
    def __init__(self, p, T):
        super().__init__(p, T)
        self.keys = self.weight_keys()
        self.vals = sorted(self.keys)
        self.mats = {}

    def mat(self, val):
        if val not in self.mats:
            self.mats[val] = np.array([self.col(n, o) for (n, o) in self.keys[val]], dtype=np.int64).T
        return self.mats[val]

    def vec(self, h):
        """h: dict {(j1,j2): c} -> vector over self.mons (monomials of tensor valuation >= T are dropped)."""
        v = np.zeros(len(self.mons), dtype=np.int64)
        for M, c in h.items():
            if M in self.monidx:
                v[self.monidx[M]] = c % self.p
        return v

    def val(self, v):
        """returns (level*(p-1), leading form dict) for a vector over mons, or (None, None) if v >= T."""
        p = self.p
        for val in self.vals:
            r = (v[None, :].astype(np.float64) @ self.mat(val).astype(np.float64))
            r = np.rint(r).astype(np.int64)[0] % p
            if r.any():
                return val, {self.keys[val][i][0]: int(r[i]) for i in np.nonzero(r)[0]}
        return None, None


def pmul(a, b, p):
    r = {}
    for (a1, a2), ca in a.items():
        for (b1, b2), cb in b.items():
            k = (a1 + b1, a2 + b2)
            r[k] = (r.get(k, 0) + ca * cb) % p
    return {k: v for k, v in r.items() if v}


def delta_op(h, k, p):
    """(1+x_k) d/dx_k."""
    r = {}
    for M, c in h.items():
        if M[k] == 0:
            continue
        N = list(M); N[k] -= 1
        for sh in (0, 1):
            K = list(N); K[k] += sh
            K = tuple(K)
            r[K] = (r.get(K, 0) + c * M[k]) % p
    return {k_: v for k_, v in r.items() if v}
