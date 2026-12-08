"""Complete check of the second test of criterion (10) on monomials.

By Theorem 3.3 (p >= d), ord(x^mu) = L(mu), the cyclic carry order.  L(p^n lambda)
depends only on lambda rounded down to the grid
    G_n = (p^-n Z)^(g-1) x p^-(n+1) Z      (the last coordinate is x_{g-1}),
and L(p^(n-1) lambda) only on the coarser grid G_{n-1}.  Enumerating G_n inside
[0,1)^g therefore decides, for given (p, d, n), whether
    L(p^n lambda) >= p^n  implies  L(p^(n-1) lambda) >= p^(n-1) - n.

Usage: python second_test.py p d n
Prints the number of grid cells of S_n^(1) = {L(p^n lambda) >= p^n} and of
those failing the second test, with examples.
"""
import random
import sys
from itertools import product

from envelope import naive_carry


def carry_order(p, d, a, s):
    """L(mu) for mu = a / p^s (a a tuple of g nonnegative integers)."""
    g = d - 1
    P = p ** s
    floors = [x // P for x in a]
    n = [0] * d
    n[0] = floors[0]
    n[1] = (a[g - 1] % P) // (P // p)
    for i in range(2, d):
        n[i] = floors[d - i]
    V = sum(n[i] * p ** i for i in range(d))
    if V == 0:
        return sum(floors)
    m = (V - 1) // (p ** d - 1)
    total, partial = 0, m
    for i in range(d):
        partial += n[i] * p ** i
        if i >= 1:
            total += partial // p ** (i + 1)
    return sum(floors) + total


def self_test(p, d, trials=2000):
    g = d - 1
    s = 3
    Q = p ** s
    for _ in range(trials):
        a = tuple(random.randrange(0, 4 * p * p * Q) for _ in range(g))
        assert carry_order(p, d, a, s) == naive_carry(p, d, list(a), Q)[0], a


def main(p, d, n):
    g = d - 1
    self_test(p, d)
    s = n + 1  # lambda in units of p^-(n+1)
    ranges = [range(0, p ** s, p)] * (g - 1) + [range(p ** s)]
    members = failures = 0
    examples = []
    for lam in product(*ranges):
        L1 = carry_order(p, d, tuple(x * p ** n for x in lam), s)
        if L1 < p ** n:
            continue
        members += 1
        L2 = carry_order(p, d, tuple(x * p ** (n - 1) for x in lam), s)
        if L2 < p ** (n - 1) - n:
            failures += 1
            if len(examples) < 3:
                examples.append((lam, L1, L2))
    print("p=%d d=%d n=%d: cells with L(p^n lam) >= p^n: %d; second test fails on %d %s"
          % (p, d, n, members, failures,
             "(lambda in units 1/%d, L_n, L_{n-1}): %s" % (p ** s, examples) if examples else ""))


if __name__ == "__main__":
    main(*map(int, sys.argv[1:4]))
