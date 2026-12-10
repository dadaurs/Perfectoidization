"""Exact expansions in B = Delta/p modulo u^(2p^2+1) for a product of
one-dimensional groups, each factor being

  'LT2' : Lubin-Tate of height 2, [p](X) = pX + X^(p^2):
          T = u w,  w^p = -T^(1/p) + u^p w1,  w1^p = -T^(1/p^2)  (mod u)
  'mu'  : mu_{p^infty}, multiplicative chart:
          T = u w,  w^p = -lambda(T) + u^p w1, w1^p = 0          (mod u)
          lambda(T) = ((1+T)^p - 1 - T^p)/p

(notes/symbols/Q5-stuck-P.md, Section 6).  In s(A^flat) every w comes with a
factor u and every w1 with a factor u^(2p), so w1^p only occurs with u^(2p^2)
and its value modulo u suffices: the engine is exact modulo u^(2p^2+1).

One factor: element = dict {(i, a, b, c): coeff mod p} standing for
u^i T^(a/Q) w^b w1^c, 0 <= a < Q, 0 <= b, c < p.
"""
from math import comb


class Factor:
    def __init__(self, kind, p):
        self.kind, self.p = kind, p
        self.cut = 2 * p * p + 1          # work modulo u^cut
        if kind == 'LT2':
            self.Q = p * p
        elif kind == 'mu':
            self.Q = 1
            self.lam = [(comb(p, i) // p) % p for i in range(p)]  # lam[i] T^i
        else:
            raise ValueError(kind)
        self._cache = {}

    def normal_form(self, i, a, b, c):
        """u^i T^(a/Q) w^b w1^c modulo u^cut, a, b, c >= 0 arbitrary."""
        p, Q, cut = self.p, self.Q, self.cut
        work = {(i, a, b, c): 1}
        out = {}
        while work:
            (i, a, b, c), co = work.popitem()
            co %= p
            if co == 0 or i >= cut:
                continue
            if a >= Q:
                n, a = divmod(a, Q)
                i += n
                b += n
                if i >= cut:
                    continue
            if c >= p:
                # w1^p = cbar_1 + O(u); legitimate only at i = cut-1
                assert i == cut - 1, (i, a, b, c)
                if self.kind == 'LT2':
                    key = (i, a + 1, b, c - p)
                    work[key] = (work.get(key, 0) - co) % p
                continue
            if b >= p:
                key = (i + p, a, b - p, c + 1)
                work[key] = (work.get(key, 0) + co) % p
                if self.kind == 'LT2':
                    key = (i, a + p, b - p, c)
                    work[key] = (work.get(key, 0) - co) % p
                else:
                    for j in range(1, p):
                        key = (i, a + j, b - p, c)
                        work[key] = (work.get(key, 0) - co * self.lam[j]) % p
                continue
            key = (i, a, b, c)
            v = (out.get(key, 0) + co) % p
            if v:
                out[key] = v
            else:
                out.pop(key, None)
        return out

    def s(self, n):
        """s(T^(n/Q)) modulo u^cut."""
        if n not in self._cache:
            self._cache[n] = self.normal_form(0, n, 0, 0)
        return self._cache[n]

    def v(self, n):
        e = self.s(n)
        return min(k[0] for k in e) if e else self.cut

    def degree(self, n):
        """Z/(p^2-1)-grading of LT2 (T^e has degree e, 1/p = p); 0 for mu."""
        if self.kind == 'LT2':
            return n % (self.p ** 2 - 1)     # n/p^2 = n mod p^2-1
        return 0


def tensor(e1, e2, cut, p):
    out = {}
    for (i1, a1, b1, c1), x in e1.items():
        for (i2, a2, b2, c2), y in e2.items():
            i = i1 + i2
            if i >= cut:
                continue
            key = (i, a1, b1, c1, a2, b2, c2)
            v = (out.get(key, 0) + x * y) % p
            if v:
                out[key] = v
            else:
                out.pop(key, None)
    return out
