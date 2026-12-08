"""Scan monomials and selected binomials in I_n for mu_{p^infty}^2.

Run as mu2.py p N n. An input polynomial is a dict {(a,b): c} over F_p
with exponents (a,b)/p**N. The scan tests elementary shifts along the
anti-diagonal. Use verify_diagonal_tables.py for the full binomial counts
in the three tabulated cases.
"""

from functools import lru_cache
import sys

from beta import expand, multiply_series, setup


def diagonal_test(p, N, n):
    grid = p**N
    _, basis = setup(p, max(N, n - 1))

    @lru_cache(None)
    def coordinates(integer_part, threshold):
        return expand({integer_part: {0: 1}}, basis, p, cutoff=threshold)

    def is_divisible(F, k, threshold):
        if threshold <= 0:
            return True
        coefficients = {}
        for (a, b), c in F.items():
            m1, r1 = divmod(a * p**k, grid)
            m2, r2 = divmod(b * p**k, grid)
            for e, first in coordinates(m1, threshold).items():
                for f, second in coordinates(m2, threshold).items():
                    series = multiply_series(first, second, p, threshold)
                    for power, value in series.items():
                        key = r1, r2, e, f, power
                        coefficients[key] = (coefficients.get(key, 0) + c * value) % p
        return not any(coefficients.values())

    def in_diagonal(F):
        return is_divisible(F, n, p**n) and is_divisible(F, n - 1, p**(n - 1) - n)

    return in_diagonal


def main():
    p, N, n = map(int, sys.argv[1:])
    grid = p**N
    in_diagonal = diagonal_test(p, N, n)
    monomials = {(a, b) for a in range(grid) for b in range(grid)
                 if in_diagonal({(a, b): 1})}
    generators = sorted((a, b) for a, b in monomials
                        if (a - 1, b) not in monomials and (a, b - 1) not in monomials)
    print(f"Generators of the monomial subideal of I_{n} (exponents *p^{N}):", generators)

    # At denominator p**N, only shifts with k <= N belong to the grid.
    shifts = [(p - 1) * p**(N - k) for k in range(1, min(n, N) + 1)]
    found = []
    for a in range(grid):
        for b in range(grid):
            if (a, b) in monomials:
                continue
            for shift in shifts:
                other = a + shift, b - shift
                if other[0] < grid and other[1] >= 0 and other not in monomials:
                    for c in range(1, p):
                        if in_diagonal({(a, b): 1, other: c}):
                            found.append(((a, b), other, c))
    print(f"Selected-shift binomials in I_{n} with both monomials outside:",
          len(found), found[:12])


if __name__ == "__main__":
    main()
