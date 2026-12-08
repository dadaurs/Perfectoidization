"""Check the key inequality of Theorem 4.4 for mu^2 on random polynomials:

    w(f) <= ord(f) + gamma(v_{L_2}(in f)),
    gamma(e) = (p-1) * sum_{k>=0} p^k floor(e/p^k),

and the multiplicity-tree bound used in its proof: for every t in F_p,
    min_{b = t mod p} ord_{(1,b)}(f) <= ord(f) + gamma(mult of [1:t] in in(f)).
w is computed on the lines through primitive vectors mod q = p^N (exact below q).
    python scripts/key_inequality.py
"""
import random
import numpy as np
from radon import power_table, lines


def gamma(e, p):
    s, pk = 0, 1
    while pk <= e:
        s += pk * (e // pk)
        pk *= p
    return (p - 1) * s


def ord_line(f, p, q, a1, a2):
    T1, T2 = power_table(p, q, a1), power_table(p, q, a2)
    acc = np.zeros(q, dtype=np.int64)
    for (i, j), c in f.items():
        acc = (acc + c * np.convolve(T1[i], T2[j])[:q]) % p
    nz = np.flatnonzero(acc)
    return int(nz[0]) if nz.size else q


def initial(f):
    d = min(i + j for i, j in f)
    return d, {(i, j): c for (i, j), c in f.items() if i + j == d}


def root_mult(F, d, t, p):
    """Multiplicity of X = t as a root of F(1, X) = sum c_{ij} X^j (j = exponent of x2)."""
    poly = [0] * (d + 1)
    for (i, j), c in F.items():
        poly[j] = c % p
    m = 0
    while any(poly):
        # synthetic division by (X - t)
        n = len(poly) - 1
        while n > 0 and poly[n] == 0:
            n -= 1
        val = sum(poly[k] * pow(t, k, p) for k in range(n + 1)) % p
        if val:
            break
        new = [0] * n
        acc = 0
        for k in range(n, 0, -1):
            acc = (acc * t + poly[k]) % p
            new[k - 1] = acc
        poly = new
        m += 1
    return m


def mult_infinity(F, d):
    """Exponent of x1 in F (multiplicity of the direction [0:1])."""
    return min(i for (i, j) in F)


def random_with_L2_power(p, e, extra_deg, nterms, maxdeg):
    """f = L_2^e * h + higher-order junk, plus random small perturbations."""
    L2 = {(1, p): 1, (p, 1): p - 1}
    def mul(A, B):
        C = {}
        for (i, j), a in A.items():
            for (k, l), b in B.items():
                C[(i + k, j + l)] = (C.get((i + k, j + l), 0) + a * b) % p
        return {k: v for k, v in C.items() if v}
    f = {(0, 0): 1}
    for _ in range(e):
        f = mul(f, L2)
    h = {}
    for i in range(extra_deg + 1):
        c = random.randrange(p)
        if c:
            h[(i, extra_deg - i)] = c
    if not h:
        h = {(extra_deg, 0): 1}
    f = mul(f, h)
    d = (p + 1) * e + extra_deg
    for _ in range(nterms):
        i = random.randrange(maxdeg); j = random.randrange(maxdeg)
        if i + j > d:
            f[(i, j)] = (f.get((i, j), 0) + random.randrange(1, p)) % p
    return {k: v for k, v in f.items() if v}


def main():
    random.seed(1)
    bad = 0
    for p, N in [(2, 4), (2, 5), (3, 3), (5, 2)]:
        q = p ** N
        L = lines(p, q)
        trials = 0
        for e in range(0, 4):
            for extra in range(0, 3):
                for _ in range(6):
                    f = random_with_L2_power(p, e, extra, 12, q // 2)
                    d, F = initial(f)
                    ords = {(a1, a2): ord_line(f, p, q, a1, a2) for a1, a2 in L}
                    w = min(ords.values())
                    mults = {t: root_mult(F, d, t, p) for t in range(p)}
                    mults['inf'] = mult_infinity(F, d)
                    ev = min(mults.values())
                    bound = d + gamma(ev, p)
                    if bound < q and w > bound:
                        bad += 1
                        print('KEY FAILS', p, N, f)
                    for t in range(p):
                        bt = d + gamma(mults[t], p)
                        loc = min(o for (a1, a2), o in ords.items() if a1 % p == 1 and a2 % p == t)
                        if bt < q and loc > bt:
                            bad += 1
                            print('LOCAL FAILS', p, N, t, f)
                    trials += 1
        print(f'p={p} N={N}: {trials} random f checked')
    print('failures:', bad)


if __name__ == '__main__':
    main()
