"""Conjecture 5.1(c) for mu_{p^infty} (g = 1): the right-hand side  delta^l(f) mod (p, frak a^p).

Chart of Q1-proofs, Lemma 0.1, for mu:  F = [1+T] - 1,  f = (T - F)/p,  T rank one in
P_0 = Z_p<T^{1/p^infty}>.  delta^l(f) mod p needs f mod p^{l+1}, i.e. [1+T] mod p^{l+2},
and [1+T] = (1 + t)^{p^m} mod p^{m+1} with t = T^{1/p^m}; we take m = l+1.
(T) = (t^{p^m}) is a delta-ideal (T is rank one), so we compute in (Z/p^N)[t]/(t^{p^m}),
phi(t) = t^p.  The image in A = F_p[x^{1/p^infty}]/(x) is t^a -> x^{a/p^m}; for g = 1,
frak a^p = (x) = 0, so A/frak a^p = A.  Output: delta^l(f) mod p as a polynomial in
y = x^{1/p} (it only involves exponents in (1/p)Z, which is checked).

    python scripts/symbols/p51/delta_f.py p L
"""
import sys


def run(p, L):
    m = L + 1
    D = p ** m                      # truncation degree in t
    N = L + 3                       # p-adic precision of the start
    mod = p ** N

    def mul(a, b, mod):
        c = [0] * D
        for i, ai in enumerate(a):
            if ai:
                for j in range(D - i):
                    if b[j]:
                        c[i + j] = (c[i + j] + ai * b[j]) % mod
        return c

    def power(a, e, mod):
        r = [1] + [0] * (D - 1)
        b = a[:]
        while e:
            if e & 1:
                r = mul(r, b, mod)
            b = mul(b, b, mod)
            e >>= 1
        return r

    def phi(a):
        c = [0] * D
        for i, ai in enumerate(a):
            if ai and p * i < D:
                c[p * i] = ai
        return c

    def delta(a, mod):
        """delta(a) = (phi(a) - a^p)/p, input known mod `mod`, output mod mod/p."""
        num = [(x - y) % mod for x, y in zip(phi(a), power(a, p, mod))]
        assert all(x % p == 0 for x in num)
        return [x // p for x in num], mod // p

    # [1+T] mod p^{m+1} = (1+t)^{p^m}
    from math import comb
    one_plus = [comb(p ** m, i) % mod for i in range(D)]
    # F = [1+T] - 1 ; T = t^{p^m} = 0 in the truncation ; f = (T - F)/p = -(F)/p
    Fv = one_plus[:]
    Fv[0] = (Fv[0] - 1) % mod
    assert all(x % p == 0 for x in Fv)
    f = [(-x // p) % (mod // p) for x in Fv]
    cur, cmod = f, mod // p
    out = []
    for l in range(L + 1):
        red = [x % p for x in cur]
        assert all(red[i] == 0 for i in range(D) if i % p ** (m - 1)), "not in the slot of y"
        ycoef = {i // p ** (m - 1): red[i] for i in range(D) if red[i]}
        out.append(ycoef)
        if l < L:
            cur, cmod = delta(cur, cmod)
    return out


if __name__ == '__main__':
    p, L = int(sys.argv[1]), int(sys.argv[2])
    ell = {i: (-pow(i, -1, p) * (-1) ** (i - 1)) % p for i in range(1, p)}   # -l(y)
    for l, c in enumerate(run(p, L)):
        s = ' + '.join(f'{v} y^{k}' for k, v in sorted(c.items()))
        print(f'p={p}: delta^{l}(f) mod (p, a^p) = {s}   {"= -l(y)" if c == ell else "!= -l(y)"}')
