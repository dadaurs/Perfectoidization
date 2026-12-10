"""Mahler (character) engine for the symbol valuation of mu^g (Q5-proof-5.4bd.md, Theorem A).

For h in P = F_p[[x_1..x_g]] put H(Z) = h(Z - 1) = sum_i H_i Z^i and, with [i] = [i]_eps = sum_s C(i,s+1) e^s,
    S_n(h) = sum_i H_i prod_k [i_k]^{n_k}  in F_p[[e]]   (e = eps - 1, v(e) = p/(p-1)).
Theorem A:  v(h) = min_n ( |n| + p*ord_e S_n(h)/(p-1) ),  and
            lt(h) = (-1)^{v(h)} * sum_{n minimal} (leading e-coefficient of S_n) * gamma_{n_1}(t_1)...gamma_{n_g}(t_g)
in the divided power algebra Gamma(t_1..t_g) = C/u (w_{k,0} -> -t_k, w_{k,1} -> -(t_k + gamma_p(t_k))).

Polynomials are dicts {exponent tuple: coefficient mod p} in the variables x_k (use to_x() for X_k = ell(x_k)).
"""
import itertools
from math import comb
import numpy as np


class Engine:
    def __init__(self, p, g, T):
        """valuations are computed exactly when v(h) < T."""
        self.p, self.g, self.T = p, g, T
        self.prec = T  # e-adic precision: ord_e S_n <= (T-|n|)(p-1)/p < T
        self._br = {}

    def bracket_pow(self, i, n):
        """[i]^n mod e^prec as int array."""
        key = (i, n)
        if key in self._br:
            return self._br[key]
        p, N = self.p, self.prec
        if n == 0:
            r = np.zeros(N, dtype=np.int64); r[0] = 1
        else:
            b = self.bracket_pow(i, 1) if n > 1 else None
            if n == 1:
                r = np.array([comb(i, s + 1) % p for s in range(N)], dtype=np.int64)
            else:
                r = np.convolve(self.bracket_pow(i, n - 1), b)[:N] % p
        self._br[key] = r
        return r

    def H_of(self, h):
        """coefficients of H(Z) = h(Z-1)."""
        p = self.p
        H = {}
        for M, c in h.items():
            for i in itertools.product(*[range(m + 1) for m in M]):
                cc = c
                for m, ii in zip(M, i):
                    cc *= comb(m, ii) * (-1) ** (m - ii)
                cc %= p
                if cc:
                    H[i] = (H.get(i, 0) + cc) % p
        return {i: c for i, c in H.items() if c}

    def S(self, H, n):
        p, N = self.p, self.prec
        tot = np.zeros(N, dtype=np.int64)
        for i, c in H.items():
            t = np.zeros(N, dtype=np.int64); t[0] = c
            for ik, nk in zip(i, n):
                t = np.convolve(t, self.bracket_pow(ik, nk))[:N] % p
            tot = (tot + t) % p
        return tot

    def val(self, h, nmax=None):
        """returns (v, lt) with lt = {n: coefficient} (coefficient of gamma_n), or (None, None) if v >= T."""
        p, g, T = self.p, self.g, self.T
        H = self.H_of(h)
        if not H:
            return None, None
        best, lt = None, {}
        for n in itertools.product(range(T), repeat=g):
            if sum(n) >= T:
                continue
            s = self.S(H, n)
            nz = np.nonzero(s)[0]
            if nz.size == 0:
                continue
            o = int(nz[0])
            num = (p - 1) * sum(n) + p * o          # (p-1) * value
            if num >= (p - 1) * T:
                continue
            if best is None or num < best:
                best, lt = num, {n: int(s[o])}
            elif num == best:
                lt[n] = int(s[o])
        if best is None:
            return None, None
        assert best % (p - 1) == 0, ('non-integral valuation', best)
        v = best // (p - 1)
        sign = (-1) ** v
        return v, {n: (sign * c) % p for n, c in lt.items()}


def ell_poly(p):
    """ell(x) = sum_{i<p} (-1)^{i-1} x^i / i  as {i: coeff}."""
    return {i: (pow(i, -1, p) * (-1) ** (i - 1)) % p for i in range(1, p)}


def poly_mul(a, b, p, g):
    r = {}
    for ka, ca in a.items():
        for kb, cb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            r[k] = (r.get(k, 0) + ca * cb) % p
    return {k: c for k, c in r.items() if c}


def poly_add(a, b, p, c=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = (r.get(k, 0) + c * v) % p
    return {k: v for k, v in r.items() if v}


def to_x(hX, p, g, deg_cap=None):
    """substitute X_k = ell(x_k) into a polynomial in X (dict); returns polynomial in x."""
    ell = ell_poly(p)
    # powers of ell
    cache = {}
    def ellpow(e):
        if e not in cache:
            if e == 0:
                cache[e] = {0: 1}
            else:
                prev = ellpow(e - 1)
                r = {}
                for a, ca in prev.items():
                    for b, cb in ell.items():
                        if deg_cap is not None and a + b > deg_cap:
                            continue
                        r[a + b] = (r.get(a + b, 0) + ca * cb) % p
                cache[e] = {k: v for k, v in r.items() if v}
        return cache[e]
    out = {}
    for M, c in hX.items():
        term = {tuple([0] * g): c}
        for k, e in enumerate(M):
            pk = ellpow(e)
            term = poly_mul(term, {tuple(d if j == k else 0 for j in range(g)): v for d, v in pk.items()}, p, g)
        out = poly_add(out, term, p)
    return out


def functionals(E, hs):
    """For a list of polynomials hs (in x), return dict (n, o) -> vector over the list:
    the e^o-coefficient of S_n(h_r), for all (n, o) of value |n| + p o/(p-1) < T."""
    p, g, T = E.p, E.g, E.T
    Hs = [E.H_of(h) for h in hs]
    out = {}
    for n in itertools.product(range(T), repeat=g):
        if sum(n) >= T:
            continue
        omax = ((T - sum(n)) * (p - 1) + p - 1) // p
        if omax <= 0:
            continue
        cols = [E.S(H, n)[:omax] for H in Hs]
        for o in range(omax):
            vec = np.array([c[o] for c in cols], dtype=np.int64) % p
            if vec.any():
                out[(n, o)] = vec
    return out


def value(p, n, o):
    """(p-1) * (|n| + p o/(p-1))"""
    return (p - 1) * sum(n) + p * o


def filtration(E, hs):
    """Return {m: (coefficient matrix of elements of exact valuation m with independent lts, lt matrix, lt index)}
    for the span of hs (m < T)."""
    from mu_engine_shim import rref_left, mm
    p, T = E.p, E.T
    F = functionals(E, hs)
    keys = sorted(F, key=lambda k: value(p, *k))
    V = np.eye(len(hs), dtype=np.int64)
    levels = {}
    for m in range(T):
        # functionals of value (p-1)m exactly; those of value < (p-1)m must already vanish on V
        cur = [k for k in keys if value(p, *k) == (p - 1) * m]
        frac = [k for k in keys if (p - 1) * (m - 1) < value(p, *k) < (p - 1) * m]
        # fractional-valued functionals must vanish identically (integrality); impose them
        if frac:
            Mf = np.array([F[k] for k in frac], dtype=np.int64)
            B = mm(V, Mf.T, p)
            P_, N_, _ = rref_left(B, p)
            V = mm(N_, V, p)
        if not cur or V.shape[0] == 0:
            continue
        Mc = np.array([F[k] for k in cur], dtype=np.int64)
        B = mm(V, Mc.T, p)   # rows: elements, cols: lt coordinates
        P_, N_, R = rref_left(B, p)
        if P_.shape[0]:
            levels[m] = (mm(P_, V, p), R, cur)
        V = mm(N_, V, p)
    return levels
