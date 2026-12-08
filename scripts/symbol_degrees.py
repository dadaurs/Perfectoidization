"""Monomial part of gr_n for mu^g: joint distribution of the symbol step i
(loss p^(n-1) - ord_(n-1)) and of the conjugate degree j of the symbol.
    python scripts/symbol_degrees.py p g N
"""
import sys
from collections import Counter
from itertools import product


def beta(M, p):
    return 0 if M == 0 else M + (M - 1) // (p - 1)


def main():
    p, g, N = map(int, sys.argv[1:4])
    q = p ** N
    for n in range(1, N + 2):
        if n > N:
            break
        dist = Counter()
        maxloss = 0
        for l in product(range(q), repeat=g):
            Mn = [x * p**n // q for x in l]
            Mp = [x * p**(n - 1) // q for x in l]
            on = sum(beta(M, p) for M in Mn)
            op = sum(beta(M, p) for M in Mp)
            if on < p**n or op >= p**(n - 1):
                continue
            i = p**(n - 1) - op
            j = sum(((M - 1) % (p - 1)) + 1 for M in Mp if M >= 1)
            dist[i, j] += 1
            maxloss = max(maxloss, i)
        rows = sorted(dist.items())
        print(f'p={p} g={g} N={N} n={n}: max loss {maxloss}; (i,j):count', rows)


if __name__ == '__main__':
    main()
