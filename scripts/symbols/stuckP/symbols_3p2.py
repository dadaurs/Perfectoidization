"""Symbol modules S_m for m <= 3p^2 (so up to p^p = 27 for p = 3) for a product
G1 x G2 of one-dimensional groups of kinds 'LT2', 'mu', computed exactly in
B = Delta/p modulo u^(3p^2+1).  Note Q5-stuck-P.md, Section 6.

Rules for one factor (elements u^i T^(a/Q) w^b w1^c w2^d):
  T = u w,     w^p = Y + u^p w1,
  w1^p = Z - sum_{j=1}^{p-1} (1/p) binom(p,j) Y^j u^(p(p-j)) w1^(p-j)
           + u^(p^2) w^(p(p-1)) w1 + u^(p^2) w2          (Proposition 5.4)
  LT2: Q = p^2, Y = -T^(1/p), Z = -T^(1/p^2)
  mu : Q = 1,   Y = -lambda(T), Z = -H(1+T) - T^(p(p-1)) lambda(T)
In s(A^flat) every w carries u, every w1 carries u^(2p), every w2 carries
u^(3p^2); so w2^p never occurs below u^(3p^2+1) and the rules are exact there.

usage: python symbols_3p2.py p kind1 kind2 [mmax]

Output for each m: dim S_m (within the family of monomials T1^(n1/Q1)
T2^(n2/Q2)); the rank of the pure part S_m cap A modulo j; the rank of the
projection of S_m to the digit monomials without wbar_1, wbar_2 and with
x^rho not in j (it is 0 iff S_m is contained in the ideal (wbar_1, wbar_2),
which implies Vbar(S_m) = 0 and pi_0(S_m) in j); and min v(V a) over Fil^m
(capped), V = F on an LT2 factor and id on a mu factor.
"""
import sys
from math import comb
import numpy as np


def pmul(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g):
                h[i + j] += x * y
    return h


def ppow(f, n):
    r = [1]
    for _ in range(n):
        r = pmul(r, f)
    return r


def padd(f, g, cg=1):
    n = max(len(f), len(g))
    return [(f[i] if i < len(f) else 0) + cg * (g[i] if i < len(g) else 0) for i in range(n)]


class Factor:
    def __init__(self, kind, p):
        self.kind, self.p = kind, p
        self.cut = 3 * p * p + 1
        if kind == 'LT2':
            self.Q = p * p
            self.Y = [(p, -1 % p)]
            self.Z = [(1, -1 % p)]
        elif kind == 'mu':
            self.Q = 1
            lam = [comb(p, i) // p if 0 < i < p else 0 for i in range(p)]
            # G(e) = -((e-1)^p - e^p + 1)/p, H(e) = (G(e^p) - G(e)^p)/p
            em1p = ppow([-1, 1], p)
            G = padd(padd(em1p, [0] * p + [1], -1), [1])
            assert all(c % p == 0 for c in G)
            G = [-c // p for c in G]
            Gp = [0] * (p * (len(G) - 1) + 1)
            for i, c in enumerate(G):
                Gp[p * i] = c
            Hn = padd(Gp, ppow(G, p), -1)
            assert all(c % p == 0 for c in Hn)
            H = [c // p for c in Hn]
            # substitute e = 1 + T
            H1 = [0]
            for i, c in enumerate(H):
                if c:
                    H1 = padd(H1, [c * x for x in ppow([1, 1], i)])
            Zp = padd([-c for c in H1], [0] * (p * (p - 1)) + lam, -1)
            self.Y = [(i, -c % p) for i, c in enumerate(lam) if c % p]
            self.Z = [(i, c % p) for i, c in enumerate(Zp) if c % p]
        else:
            raise ValueError(kind)
        # Y^j as lists of (exponent, coeff)
        self.Ypow = {0: [(0, 1)]}
        for j in range(1, p):
            d = {}
            for (e1, c1) in self.Ypow[j - 1]:
                for (e2, c2) in self.Y:
                    d[e1 + e2] = (d.get(e1 + e2, 0) + c1 * c2) % p
            self.Ypow[j] = [(e, c) for e, c in d.items() if c]
        self._cache = {}

    def normal_form(self, i, a, b, c, d=0):
        p, Q, cut = self.p, self.Q, self.cut
        work = {(i, a, b, c, d): 1}
        out = {}

        def push(key, co):
            if key[0] < cut:
                v = (work.get(key, 0) + co) % p
                if v:
                    work[key] = v
                else:
                    work.pop(key, None)

        while work:
            (i, a, b, c, d), co = work.popitem()
            co %= p
            if co == 0 or i >= cut:
                continue
            if a >= Q:
                n, a = divmod(a, Q)
                push((i + n, a, b + n, c, d), co)
                continue
            assert d < p
            if c >= p:
                for (e, z) in self.Z:
                    push((i, a + e, b, c - p, d), co * z)
                for j in range(1, p):
                    cj = (comb(p, j) // p) % p
                    for (e, y) in self.Ypow[j]:
                        push((i + p * (p - j), a + e, b, c - j, d), -co * cj * y)
                push((i + p * p, a, b + p * (p - 1), c - p + 1, d), co)
                push((i + p * p, a, b, c - p, d + 1), co)
                continue
            if b >= p:
                push((i + p, a, b - p, c + 1, d), co)
                for (e, y) in self.Y:
                    push((i, a + e, b - p, c, d), co * y)
                continue
            key = (i, a, b, c, d)
            v = (out.get(key, 0) + co) % p
            if v:
                out[key] = v
            else:
                out.pop(key, None)
        return out

    def s(self, n):
        if n not in self._cache:
            self._cache[n] = self.normal_form(0, n, 0, 0, 0)
        return self._cache[n]

    def v(self, n):
        e = self.s(n)
        return min(k[0] for k in e) if e else self.cut

    def expected_v(self, n):
        p = self.p
        if self.kind == 'LT2':
            J = n // p                       # J_e = floor(p e), e = n/p^2
            return 0 if J == 0 else (p * J - 1) // (p * p - 1)
        return 0 if n == 0 else n + (n - 1) // (p - 1)


def tensor(e1, e2, cut, p):
    out = {}
    for k1, x in e1.items():
        for k2, y in e2.items():
            i = k1[0] + k2[0]
            if i >= cut:
                continue
            key = (i,) + k1[1:] + k2[1:]
            v = (out.get(key, 0) + x * y) % p
            if v:
                out[key] = v
            else:
                out.pop(key, None)
    return out


def rank_mod_p(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    r = 0
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * inv[int(M[r, c])]) % p
        idx = np.nonzero(M[:, c])[0]
        idx = idx[idx != r]
        if len(idx):
            M[idx] = (M[idx] - np.outer(M[idx, c], M[r])) % p
        r += 1
    return r


def main():
    p = int(sys.argv[1])
    k1, k2 = sys.argv[2], sys.argv[3]
    mmax = int(sys.argv[4]) if len(sys.argv) > 4 else 3 * p * p
    F1, F2 = Factor(k1, p), Factor(k2, p)
    assert mmax < F1.cut
    cut = mmax + 1
    # sanity: valuations of monomials against the closed formulas
    bad = 0
    for F in (F1, F2):
        n = 0
        while F.expected_v(n) <= 3 * p * p:
            if F.v(n) != F.expected_v(n):
                bad += 1
            n += 1
        F.nmax = n
    print(f"valuation check of monomials up to v <= {3*p*p}: {bad} mismatches")
    N1 = [n for n in range(F1.nmax) if F1.v(n) <= mmax]
    N2 = [n for n in range(F2.nmax) if F2.v(n) <= mmax]
    monos = [(n1, n2) for n1 in N1 for n2 in N2 if F1.v(n1) + F2.v(n2) <= mmax]
    exps = [tensor(F1.s(n1), F2.s(n2), cut, p) for n1, n2 in monos]
    keys = sorted({k for e in exps for k in e})
    kidx = {k: j for j, k in enumerate(keys)}
    nm, nk = len(monos), len(keys)
    # second block: V(monomial) modulo u^cutV
    cutV = mmax // p + 2
    def Vm(n1, n2):
        return (n1 * p if k1 == 'LT2' else n1, n2 * p if k2 == 'LT2' else n2)
    vexps = [tensor(F1.s(Vm(n1, n2)[0]), F2.s(Vm(n1, n2)[1]), cutV, p) for n1, n2 in monos]
    vkeys = sorted({k for e in vexps for k in e})
    vidx = {k: j for j, k in enumerate(vkeys)}
    print(f"p={p} G={k1}x{k2} mmax={mmax}: {nm} monomials, {nk} basis elements")
    M = np.zeros((nm, nk + len(vkeys)), dtype=np.int16)
    for r, e in enumerate(exps):
        for k, c in e.items():
            M[r, kidx[k]] = c
    for r, e in enumerate(vexps):
        for k, c in e.items():
            M[r, nk + vidx[k]] = c

    def in_j(k):       # x^rho in j = (x_1^(1/p)) (LT2 factors only)
        return (k1 == 'LT2' and k[1] >= p) or (k2 == 'LT2' and k[5] >= p)

    ustart = [sum(1 for k in keys if k[0] < m) for m in range(cut + 1)]
    r = 0
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    for m in range(0, mmax + 1):
        lo, hi = ustart[m], ustart[m + 1]
        sub = M[r:, lo:hi]
        cols = keys[lo:hi]
        if m >= 1:
            dimS = rank_mod_p(sub, p)
            pure = [j for j, k in enumerate(cols) if k[2] == k[3] == k[4] == 0 and k[6] == k[7] == k[8] == 0]
            pset = set(pure)
            nonpure = [j for j in range(len(cols)) if j not in pset]
            # S_m cap A modulo j: kill the non-pure coordinates, then project to pure, not in j
            pj = [j for j in pure if not in_j(cols[j])]
            if pj and len(sub):
                both = np.concatenate([sub[:, nonpure], sub[:, pj]], axis=1)
                outj = rank_mod_p(both, p) - rank_mod_p(sub[:, nonpure], p) if nonpure else rank_mod_p(sub[:, pj], p)
            else:
                outj = 0
            vcols = [j for j, k in enumerate(cols) if k[2] == 0 and k[6] == 0 and not in_j(k)]
            dimV = rank_mod_p(sub[:, vcols], p) if vcols and len(sub) else 0
            vs = M[r:, nk:]
            nzc = np.nonzero(np.any(vs != 0, axis=0))[0]
            mu = min((vkeys[j][0] for j in nzc), default=cutV)
            flag = "" if p * mu > m else "   <-- (V) FAILS"
            print(f"m={m:3d} dim S_m={dimS:5d}  (S_m cap A) mod j: {outj:3d}  "
                  f"S_m mod (wbar): {dimV:3d}  min v(Va) on Fil^m: "
                  f"{mu if mu < cutV else '>=' + str(cutV)}{flag}", flush=True)
        for c in range(lo, hi):
            nz = np.nonzero(M[r:, c])[0]
            if len(nz) == 0:
                continue
            k = r + nz[0]
            if k != r:
                M[[r, k]] = M[[k, r]]
            M[r] = (M[r] * inv[int(M[r, c])]) % p
            idx = np.nonzero(M[r + 1:, c])[0] + r + 1
            if len(idx):
                M[idx] = (M[idx] - np.outer(M[idx, c], M[r])) % p
            r += 1


if __name__ == "__main__":
    main()
