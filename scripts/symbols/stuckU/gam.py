"""Small helpers for the divided power algebra Gamma(t_1,t_2) over F_p; elements are dicts {(n1,n2): c}."""
from math import comb
import itertools
import numpy as np


def add(a, b, p, c=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = (r.get(k, 0) + c * v) % p
    return {k: v for k, v in r.items() if v}


def mul(a, b, p):
    r = {}
    for (a1, a2), ca in a.items():
        for (b1, b2), cb in b.items():
            c = ca * cb * comb(a1 + b1, a1) * comb(a2 + b2, a2) % p
            if c:
                k = (a1 + b1, a2 + b2)
                r[k] = (r.get(k, 0) + c) % p
    return {k: v for k, v in r.items() if v}


def power(a, e, p):
    r = {(0, 0): 1}
    for _ in range(e):
        r = mul(r, a, p)
    return r


def Dj(a, p, j=1):
    """D_j = sum_k t_k d_k^{p^j}:  gamma_n -> sum_k (n_k - p^j + 1) gamma_{n - (p^j - 1) e_k}."""
    q = p ** j
    r = {}
    for (n1, n2), c in a.items():
        if n1 >= q:
            k = (n1 - q + 1, n2); r[k] = (r.get(k, 0) + c * (n1 - q + 1)) % p
        if n2 >= q:
            k = (n1, n2 - q + 1); r[k] = (r.get(k, 0) + c * (n2 - q + 1)) % p
    return {k: v for k, v in r.items() if v}


def d(a, k, p, times=1):
    r = {}
    for n, c in a.items():
        if n[k] >= times:
            m = list(n); m[k] -= times
            r[tuple(m)] = (r.get(tuple(m), 0) + c) % p
    return {k_: v for k_, v in r.items() if v}


def lin(a, g, p):
    """action of the matrix g = ((g11,g12),(g21,g22)): t_1 -> g11 t_1 + g21 t_2, t_2 -> g12 t_1 + g22 t_2."""
    r = {}
    for (n1, n2), c in a.items():
        # gamma_{n1}(g11 t1 + g21 t2) = sum_{i} g11^i g21^{n1-i} gamma_i(t1) gamma_{n1-i}(t2)
        for i in range(n1 + 1):
            c1 = pow(g[0][0], i, p) * pow(g[1][0], n1 - i, p) % p if True else 0
            if not c1:
                continue
            for j in range(n2 + 1):
                c2 = pow(g[0][1], j, p) * pow(g[1][1], n2 - j, p) % p
                if not c2:
                    continue
                cc = c * c1 * c2 * comb(i + j, i) * comb(n1 - i + n2 - j, n1 - i) % p
                if cc:
                    k = (i + j, n1 - i + n2 - j)
                    r[k] = (r.get(k, 0) + cc) % p
    return {k: v for k, v in r.items() if v}


def t(k):
    return {(1, 0): 1} if k == 0 else {(0, 1): 1}


def gp(k, p, e=1):
    return {(p ** e, 0): 1} if k == 0 else {(0, p ** e): 1}


def Delta(p):
    return add(mul(t(0), gp(1, p), p), mul(gp(0, p), t(1), p), p, -1)


def vecs(elems, index):
    M = np.zeros((len(elems), len(index)), dtype=np.int64)
    pos = {n: i for i, n in enumerate(index)}
    for r, e in enumerate(elems):
        for n, c in e.items():
            M[r, pos[n]] = c
    return M


def rows_to_elems(R, index):
    return [{index[c]: int(row[c]) for c in np.nonzero(row)[0]} for row in R]
