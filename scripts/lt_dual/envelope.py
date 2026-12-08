"""Expansions in B = Delta/p for the Lubin-Tate dual, modulo u^cut with cut <= p^2.

Model (notes/lt-dual-diagonal-filtration.md, Section 2): g = d-1 coordinates,
    x_j = u w_j,
    w_j^p = -u w_{j-1} + u^p v_j      (1 <= j <= g-1),
    w_0^p = -x_{g-1}^{1/p} + u^p v_0,
where v_j is the class of delta(w_j). Modulo u^{p^2} the elements
    u^a x^rho w^e v^f,   rho in [0,1)^g, 0 <= e_j, f_j < p,
form a basis (the v_j^p only occur multiplied by u^{p^2}).
An element is a dict {(a, rho, e, f): coefficient mod p}; rho is a tuple of
integers in units of 1/Q.
"""
from functools import lru_cache


class VPowerError(Exception):
    """A power v_j^p occurred below the cut."""


class Envelope:
    def __init__(self, p, d, K):
        self.p, self.d, self.g = p, d, d - 1
        self.Q = p ** K  # exponent unit 1/Q

    def normal_form(self, a, mu, E, F, cut, strict=True):
        """Expand u^a x^{mu/Q} w^E v^F modulo u^cut. Returns dict.

        With strict=False, cut may exceed p^2; a term containing some v_j^p
        below the cut raises VPowerError (its reduction needs the second
        Witt component of the generators, which this model does not use)."""
        p, g, Q = self.p, self.g, self.Q
        if strict:
            assert cut <= p * p
        work = {(a, tuple(mu), tuple(E), tuple(F)): 1}
        out = {}
        while work:
            (a, mu, E, F), c = work.popitem()
            c %= p
            if c == 0 or a >= cut:
                continue
            mu, E, F = list(mu), list(E), list(F)
            # rule 1: integral parts of x-exponents
            changed = False
            for j in range(g):
                if mu[j] >= Q:
                    q, r = divmod(mu[j], Q)
                    mu[j] = r
                    E[j] += q
                    a += q
                    changed = True
            if a >= cut:
                continue
            if max(F) >= p:
                raise VPowerError((a, tuple(mu), tuple(E), tuple(F)))
            # rule 2/3: a w-exponent >= p
            j = next((j for j in range(g) if E[j] >= p), None)
            if j is None:
                key = (a, tuple(mu), tuple(E), tuple(F))
                out[key] = (out.get(key, 0) + c) % p
                if out[key] == 0:
                    del out[key]
                continue
            E[j] -= p
            # error term u^p v_j
            F2 = list(F)
            F2[j] += 1
            key = (a + p, tuple(mu), tuple(E), tuple(F2))
            work[key] = (work.get(key, 0) + c) % p
            if j >= 1:
                E2 = list(E)
                E2[j - 1] += 1
                key = (a + 1, tuple(mu), tuple(E2), tuple(F))
            else:
                mu2 = list(mu)
                mu2[g - 1] += Q // p
                key = (a, tuple(mu2), tuple(E), tuple(F))
            work[key] = (work.get(key, 0) - c) % p
        return out

    def monomial(self, mu, cut, strict=True):
        """x^{mu/Q} modulo u^cut."""
        g = self.g
        return self.normal_form(0, mu, [0] * g, [0] * g, cut, strict)

    @staticmethod
    def order(expansion, cut):
        return min((k[0] for k in expansion), default=cut)


def naive_carry(p, d, mu, Q):
    """Cyclic carry: returns (L, normal-form key) ignoring the u^p v errors."""
    g = d - 1
    mu = list(mu)
    E = [0] * g
    a = 0
    while True:
        for j in range(g):
            if mu[j] >= Q:
                q, r = divmod(mu[j], Q)
                mu[j] = r
                E[j] += q
                a += q
        j = next((j for j in range(g) if E[j] >= p), None)
        if j is None:
            return a, (tuple(mu), tuple(E))
        E[j] -= p
        if j >= 1:
            E[j - 1] += 1
            a += 1
        else:
            mu[g - 1] += Q // p
