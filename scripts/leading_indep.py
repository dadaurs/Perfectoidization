"""Check the rank-one order formula and compute the rank of the leading terms."""

import sys

from beta import expand, setup


def leading_rank(p, J):
    _, basis = setup(p, J)
    pivots = {}
    for M in range(1, p**(J + 1)):
        coefficients = expand({M: {0: 1}}, basis, p)
        order = min(min(c) for c in coefficients.values())
        assert order == M + (M - 1) // (p - 1), (M, order)
        row = {d: c[order] for d, c in coefficients.items() if order in c}
        while row:
            d = max(row)
            if d not in pivots:
                pivots[d] = row
                break
            pivot = pivots[d]
            factor = row[d] * pow(pivot[d], -1, p)
            for k, value in pivot.items():
                coefficient = (row.get(k, 0) - factor * value) % p
                if coefficient:
                    row[k] = coefficient
                else:
                    row.pop(k, None)
    return len(pivots)


if __name__ == "__main__":
    p, J = map(int, sys.argv[1:])
    count = p**(J + 1)
    rank = leading_rank(p, J)
    print(f"p={p}: formula ok for M<{count}; leading terms rank {rank} of {count - 1}")
