"""Compare the Frobenius stage K_{n,1} = {ord_n >= p^n} with the diagonal ideal I_n
on the level-N subspace V_N for G = mu_{p^infty}^2.  Also record, for each n, the
dimensions of the symbol steps I_n^{(i)} = {x in K_{n,1} : ord_{n-1}(x) >= p^(n-1) - i}.

    python scripts/stage_vs_diagonal.py 3 2
"""
import sys
from functools import lru_cache
from itertools import product

from beta import expand, multiply_series, setup
from verify_diagonal_tables import kernel_statistics


def tests(p, level, q):
    cutoff = p ** (level + 1)
    _, basis = setup(p, level)

    @lru_cache(None)
    def expansion(m):
        return expand({m: {0: 1}}, basis, p, cutoff=cutoff)

    @lru_cache(None)
    def order(m):
        return min((min(c) for c in expansion(m).values()), default=cutoff)

    @lru_cache(None)
    def column(i, j, k, threshold):
        m1, r1 = divmod(i * p**k, q)
        m2, r2 = divmod(j * p**k, q)
        col = {}
        if threshold <= 0 or order(m1) + order(m2) >= threshold:
            return col
        for e, a in expansion(m1).items():
            for f, b in expansion(m2).items():
                for power, v in multiply_series(a, b, p, threshold).items():
                    col[k, r1, r2, e, f, power] = v
        return col
    return column


def main():
    p, level = int(sys.argv[1]), int(sys.argv[2])
    q = p ** level
    coords = list(product(range(q), repeat=2))
    column = tests(p, level, q)
    for n in range(1, level + 2):
        top = [dict(column(i, j, n, p**n)) for i, j in coords]
        dimK = kernel_statistics(top, p)[0]
        dims = []
        for i_ in range(0, n + 2):
            thr = p**(n - 1) - i_
            cols = []
            for (i, j), t in zip(coords, top):
                c = dict(t)
                c.update(column(i, j, n - 1, thr))
                cols.append(c)
            dims.append(kernel_statistics(cols, p)[0])
        print(f'n={n}: dim K_n,1 = {dimK}; dim{{ord_(n-1) >= p^(n-1)-i}} for i=0..{n+1}: {dims}')


if __name__ == '__main__':
    main()
