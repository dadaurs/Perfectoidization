"""Check of Proposition 4.3 of notes/symbols/Q5-proof-5.2.md in crystalline coordinates.

Delta/u = D is the p-completed divided-power envelope of (t_1..t_g) in W(k)<t^{1/p^oo}>, with
phi(t^a) = t^{pa}, and w_k = f_k - t_k^p/p (Proposition 1.2).  For an arbitrary f_k in Z[t^{1/p^N}]
we compute w_{k,l} = delta^l(w_k) exactly in Q[t^{1/p^oo}] (delta(h) = (phi(h) - h^p)/p, k = F_p),
rewrite it in the basis t^alpha gamma_n(t) (alpha in [0,1)^g, n in N^g), check p-integrality,
reduce mod p and verify

    wbar_{k,l} = gamma_{p^{l+1}}(t_k)  modulo  P_{p^l - 1}   (PD degree sum_i floor(n_i/p)),

i.e. among the terms of PD degree >= p^l there is exactly one, gamma_{p^{l+1}}(t_k), with coefficient 1.

    python scripts/symbols/p52/crystalline_leading_terms.py p g L [seed]
"""
import random
import sys
from fractions import Fraction
from math import factorial, floor


def vp(x, p):
    x = Fraction(x)
    if x == 0:
        return 10 ** 9
    v, a, b = 0, x.numerator, x.denominator
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def add(a, b, s=1):
    r = dict(a)
    for e, c in b.items():
        r[e] = r.get(e, 0) + s * c
        if r[e] == 0:
            del r[e]
    return r


def mul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            r[e] = r.get(e, 0) + c1 * c2
    return {e: c for e, c in r.items() if c != 0}


def power(a, n):
    r = {tuple(Fraction(0) for _ in next(iter(a))): Fraction(1)} if a else {}
    for _ in range(n):
        r = mul(r, a)
    return r


def phi(a, p):
    return {tuple(p * x for x in e): c for e, c in a.items()}


def delta(a, p):
    d = add(phi(a, p), power(a, p), -1)
    return {e: c / p for e, c in d.items()}


def reduce_pd(a, p):
    """Coefficients mod p in the basis t^alpha gamma_n."""
    out = {}
    for e, c in a.items():
        n = tuple(floor(x) for x in e)
        alpha = tuple(x - m for x, m in zip(e, n))
        cc = c
        for m in n:
            cc *= factorial(m)
        assert vp(cc, p) >= 0, ('not p-integral', e, c)
        r = (cc.numerator * pow(cc.denominator, -1, p)) % p
        if r:
            out[(alpha, n)] = r
    return out


def main():
    p, g, L = map(int, sys.argv[1:4])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    rng = random.Random(seed)
    zero = tuple(Fraction(0) for _ in range(g))
    ok = True
    for k in range(g):
        # a random f_k: a few terms c t^e with exponents in (1/p^2) Z, 0 <= e_i < 2
        f = {}
        for _ in range(3):
            e = tuple(Fraction(rng.randrange(0, 2 * p * p), p * p) for _ in range(g))
            f[e] = f.get(e, 0) + Fraction(rng.randrange(1, p * p))
        f[zero] = f.get(zero, 0) + Fraction(rng.randrange(0, p))
        tk = tuple(Fraction(p if i == k else 0) for i in range(g))
        w = add(f, {tk: Fraction(1, p)}, -1)                     # w_k = f_k - t_k^p / p
        for l in range(L + 1):
            red = reduce_pd(w, p)
            top = {key: c for key, c in red.items() if sum(m // p for m in key[1]) >= p ** l}
            target = ((zero), tuple(p ** (l + 1) if i == k else 0 for i in range(g)))
            good = top == {target: 1}
            ok &= good
            print(f'p={p} g={g} k={k} l={l}: {len(w)} terms, PD degree >= p^l part = '
                  f'{ {(tuple(str(x) for x in a), n): c for (a, n), c in top.items()} }  '
                  f'{"= gamma_{p^(l+1)}(t_k)" if good else "MISMATCH"}')
            if l < L:
                w = delta(w, p)
    print('all checks passed' if ok else 'FAILURE')


if __name__ == '__main__':
    main()
