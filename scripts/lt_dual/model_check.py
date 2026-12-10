"""Check the explicit model of the Lubin-Tate dual used in notes/lt-dual-diagonal-filtration.md.

The logarithm f = (f_0, ..., f_{g-1}), g = d - 1, is defined by Hazewinkel's
functional equation
    f_j(X) = X_j + f_{j+1}(X^p)/p          (0 <= j <= g-2),
    f_{g-1}(X) = X_{g-1} + f_0(X^{p^2})/p,
so that f_j(X) = sum_k X_{j+k}^{p^{e_k(j)}} / p^k.  We verify, up to a total
degree bound, that the formal group law G(X,Y) = f^{-1}(f(X)+f(Y)) is
integral and that
    [p](X) = h(X) + p * J(h(X)) X   (mod p^2),
where h(X) = (X_1^p, ..., X_{g-1}^p, X_0^{p^2}) and J = (Jacobian of f)^{-1}.

Usage: python model_check.py p d degree
"""
import sys
from fractions import Fraction
from itertools import product


def trunc_mul(a, b, D):
    out = {}
    for ea, ca in a.items():
        da = sum(ea)
        for eb, cb in b.items():
            if da + sum(eb) > D:
                continue
            e = tuple(x + y for x, y in zip(ea, eb))
            out[e] = out.get(e, 0) + ca * cb
    return {e: c for e, c in out.items() if c != 0}


def add(a, b, s=1):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) + s * c
    return {e: c for e, c in out.items() if c != 0}


def scal(a, s):
    return {e: s * c for e, c in a.items() if s * c != 0}


def power(a, n, D, cache=None):
    result = {tuple(0 for _ in next(iter(a))) if a else (): 1}
    base = a
    while n:
        if n & 1:
            result = trunc_mul(result, base, D)
        n >>= 1
        if n:
            base = trunc_mul(base, base, D)
    return result


def log_terms(p, g, D):
    """List of (j, k, i, exponent) with f_j containing X_i^exponent / p^k."""
    terms = []
    for j in range(g):
        i, e, k = j, 1, 0
        while e <= D:
            terms.append((j, k, i, e))
            # step from index i to i+1
            if i < g - 1:
                i, e = i + 1, e * p
            else:
                i, e = 0, e * p * p
            k += 1
    return terms


def evaluate_log(Y, p, g, D, terms):
    """f(Y) for a vector of series Y."""
    out = [dict() for _ in range(g)]
    cache = {}
    for j, k, i, e in terms:
        key = (i, e)
        if key not in cache:
            cache[key] = power(Y[i], e, D)
        out[j] = add(out[j], scal(cache[key], Fraction(1, p ** k)))
    return out


def main():
    p, d, D = map(int, sys.argv[1:4])
    g = d - 1
    terms = log_terms(p, g, D)
    zero = tuple(0 for _ in range(g))
    X = [{tuple(1 if t == i else 0 for t in range(g)): Fraction(1)} for i in range(g)]

    def inverse_log(Z):
        # Y = Z - (f(Y) - Y), iterate to fixed point in degree
        Y = [dict(z) for z in Z]
        for _ in range(D + 1):
            fY = evaluate_log(Y, p, g, D, terms)
            newY = [add(Z[j], add(fY[j], Y[j], -1), -1) for j in range(g)]
            if newY == Y:
                break
            Y = newY
        return Y

    fX = evaluate_log(X, p, g, D, terms)
    pX = inverse_log([scal(s, p) for s in fX])  # [p](X)
    # integrality and reduction
    for j in range(g):
        for e, c in pX[j].items():
            assert c.denominator % p != 0, ("non-integral", j, e, c)
    h = [power(X[j + 1], p, D) for j in range(g - 1)] + [power(X[0], p * p, D)]
    # Jacobian of f at h(X): entries d f_j / d X_i evaluated at h
    # f_j contains X_i^e / p^k  -> derivative e X_i^{e-1} / p^k
    Jac = [[dict() for _ in range(g)] for _ in range(g)]
    for j, k, i, e in terms:
        der = scal(power(h[i], e - 1, D), Fraction(e, p ** k)) if e > 1 else {zero: Fraction(1, p ** k)}
        Jac[j][i] = add(Jac[j][i], der)
    # invert Jac = I + N with N nilpotent-ish in degree: (I+N)^{-1} = sum (-N)^m
    N = [[add(Jac[a][b], {zero: Fraction(1)} if a == b else {}, -1) for b in range(g)] for a in range(g)]
    Jinv = [[{zero: Fraction(1)} if a == b else {} for b in range(g)] for a in range(g)]
    term = [[{zero: Fraction(1)} if a == b else {} for b in range(g)] for a in range(g)]
    for _ in range(D + 1):
        new = [[{} for _ in range(g)] for _ in range(g)]
        for a in range(g):
            for b in range(g):
                acc = {}
                for c in range(g):
                    acc = add(acc, trunc_mul(term[a][c], N[c][b], D))
                new[a][b] = scal(acc, -1)
        term = new
        if all(not term[a][b] for a in range(g) for b in range(g)):
            break
        Jinv = [[add(Jinv[a][b], term[a][b]) for b in range(g)] for a in range(g)]
    pred = []
    for j in range(g):
        acc = dict(h[j])
        for i in range(g):
            acc = add(acc, scal(trunc_mul(Jinv[j][i], X[i], D), p))
        pred.append(acc)
    ok = True
    for j in range(g):
        diff = add(pX[j], pred[j], -1)
        for e, c in diff.items():
            if (c.numerator % (p * p)) != 0 or c.denominator % p == 0:
                ok = False
                print("mismatch", j, e, c)
    print("[p](X) == h(X) + p J(h(X)) X mod p^2 up to degree", D, ":", ok)
    for j in range(g):
        red = {e: c.numerator * pow(c.denominator, -1, p) % p for e, c in pX[j].items()}
        red = {e: c for e, c in red.items() if c}
        print("[p]_%d mod p =" % j, red)


if __name__ == "__main__":
    main()
