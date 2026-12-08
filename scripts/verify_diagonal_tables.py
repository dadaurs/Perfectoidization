"""Reproduce the finite tables in section 5 of notes/katz-injectivity-check.md.

Run from a Perfectoidization checkout with Python 3.9+, NumPy and SymPy.

    python scripts/verify_diagonal_tables.py
    python scripts/verify_diagonal_tables.py --case 3 2

Each triple in the output is (dimension, monomials, normalized binomials).
For the last number count unordered pairs of distinct nonmember monomials
whose images in the quotient are proportional. Each such pair gives exactly
one binomial after normalizing the coefficient of its first monomial to 1.
"""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb

import numpy as np

from beta import expand, multiply_series, setup


# Keys 1, 2, ... denote diagonal stages. M denotes the geometric kernel.
EXPECTED = {
    (3, 2): {1: (27, 27, 0), 2: (56, 53, 4), 3: (58, 53, 4),
             'M': (58, 53, 4)},
    (3, 3): {1: (243, 243, 0), 2: (504, 477, 36), 3: (579, 539, 79),
             4: (591, 539, 86), 'M': (591, 539, 86)},
    (5, 2): {1: (250, 250, 0), 2: (435, 394, 36), 3: (462, 394, 36),
             'M': (462, 394, 36)},
}

# Exponents in units of 1/9. These are the five displayed representatives
# modulo the monomial subspace in section 5 of the note.
FIVE_CLASSES = [
    {(1, 5): 1, (5, 1): -1},
    {(3, 3): 1, (5, 1): -1},
    {(2, 4): 1, (4, 2): -1},
    {(1, 4): 1, (3, 2): -1, (4, 2): 1, (5, 1): -1},
    {(2, 3): 1, (4, 1): -1, (4, 2): -1, (5, 1): 1},
]


def add_multiple(target, source, scalar, p):
    """target += scalar * source for sparse vectors over F_p."""
    for key, value in source.items():
        coefficient = (target.get(key, 0) + scalar * value) % p
        if coefficient:
            target[key] = coefficient
        else:
            target.pop(key, None)


def kernel_statistics(columns, p):
    """Compute nullity, number of zero columns and proportional pairs."""
    pivots = {}
    projective_classes = Counter()
    monomials = 0
    for column in columns:
        vector = dict(column)
        if not vector:
            monomials += 1
            continue
        inverse = pow(vector[min(vector)], -1, p)
        normalized = tuple(sorted((k, v * inverse % p) for k, v in vector.items()))
        projective_classes[normalized] += 1
        while vector:
            key = min(vector)
            if key not in pivots:
                pivots[key] = vector
                break
            pivot = pivots[key]
            scalar = -vector[key] * pow(pivot[key], -1, p)
            add_multiple(vector, pivot, scalar, p)
    pairs = sum(comb(n, 2) for n in projective_classes.values())
    return len(columns) - len(pivots), monomials, pairs


def multiply_mod(left, right, cutoff, p):
    """Multiply coefficient arrays in F_p[u]/u^cutoff, for cutoff >= 1."""
    return np.convolve(left, right)[:cutoff] % p


def geometric_columns(p, q, coordinates):
    """Columns of all tests in Proposition 10.1 on the level-q subspace."""
    # Fix zeta of order q and h = zeta - 1. Its ramification degree is e.
    # Modulo h^(e+1), the maximal ideal (h) is killed by p. Its products and
    # F_p-linear combinations are computed in h F_p[h]/h^(e+1). The positive
    # monomials vanish at the origin. For constants we separately require the
    # value at the origin to be 0 mod p (the degree-zero column entry below).
    e = q - q // p
    representatives = []
    seen = set()
    units = [a for a in range(q) if a % p]
    for a, b in coordinates:
        if (a, b) not in seen:
            representatives.append((a, b))
            seen.update((s * a % q, s * b % q) for s in units)

    powers = {}
    for a in range(q):
        value = np.zeros(e + 1, dtype=int)
        for degree in range(1, min(a, e) + 1):
            value[degree] = comb(a, degree) % p
        power = np.zeros(e + 1, dtype=int)
        power[0] = 1
        for i in range(q):
            powers[a, i] = power
            power = multiply_mod(power, value, e + 1, p)

    columns = []
    for i, j in coordinates:
        column = {}
        for orbit, (a, b) in enumerate(representatives):
            value = multiply_mod(powers[a, i], powers[b, j], e + 1, p)
            for k in np.flatnonzero(value):
                column[orbit, int(k)] = int(value[k])
        columns.append(column)
    return columns


def diagonal_columns(p, level, q, coordinates):
    """Prepare the two divisibility tests of criterion (10) at each stage."""
    cutoff = p ** (level + 1)
    _, basis = setup(p, level)

    @lru_cache(None)
    def expansion(m):
        return expand({m: {0: 1}}, basis, p, cutoff=cutoff)

    @lru_cache(None)
    def order(m):
        return min((min(c) for c in expansion(m).values()), default=cutoff)

    @lru_cache(None)
    def test_column(i, j, k, threshold):
        # p^k times the exponent splits into its integer part and its slot.
        # Keep each coordinate of the product of digit-basis expansions below
        # u^threshold. Vanishing of this column combination tests divisibility.
        m1, r1 = divmod(i * p**k, q)
        m2, r2 = divmod(j * p**k, q)
        column = {}
        if threshold <= 0 or order(m1) + order(m2) >= threshold:
            return column
        for e, first in expansion(m1).items():
            for f, second in expansion(m2).items():
                for power, value in multiply_series(first, second, p, threshold).items():
                    column[k, r1, r2, e, f, power] = value
        return column

    def columns(n):
        result = []
        for i, j in coordinates:
            column = dict(test_column(i, j, n, p**n))
            column.update(test_column(i, j, n - 1, p**(n - 1) - n))
            result.append(column)
        return result
    return columns


def check_five(columns, expected, p):
    # The five classes have distinct pivots among their displayed exponent
    # pairs, all outside M's monomial subset. Also check this by elimination.
    flags = []
    for vector in FIVE_CLASSES:
        image = {}
        for (i, j), coefficient in vector.items():
            add_multiple(image, columns[9 * i + j], coefficient, p)
        flags.append(not image)
    assert flags == expected, flags
    return ''.join('Y' if flag else 'N' for flag in flags)


def run(p, level):
    q = p**level
    coordinates = list(product(range(q), repeat=2))
    geometric = geometric_columns(p, q, coordinates)
    stage_columns = diagonal_columns(p, level, q, coordinates)
    reference = EXPECTED[p, level]
    print(f'p={p}, N={level}')
    for stage in ['M', *range(1, level + 2)]:
        columns = geometric if stage == 'M' else stage_columns(stage)
        statistics = kernel_statistics(columns, p)
        assert statistics == reference[stage], (stage, statistics)
        flags = ''
        if (p, level) == (3, 2):
            expected = ([False] * 5 if stage == 1 else
                        [True] * 3 + [False] * 2 if stage == 2 else [True] * 5)
            flags = '  five classes ' + check_five(columns, expected, p)
        print(f'  {stage!s:>2}  {statistics}{flags}')
    # Equality of dimensions alone would not prove equality of kernels.
    # The kernel of the stacked tests is precisely M intersect I_(N+1).
    stacked = []
    for chart, geom in zip(columns, geometric):
        combined = {(0, k): v for k, v in chart.items()}
        combined.update(((1, k), v) for k, v in geom.items())
        stacked.append(combined)
    intersection = kernel_statistics(stacked, p)
    assert intersection == reference['M'] == reference[level + 1]
    print(f'  M intersect I_{level + 1}  {intersection}')
    if (p, level) == (3, 2):
        assert all(geometric[9 * i + j] for v in FIVE_CLASSES for i, j in v)
        normalized = [{k: c % p for k, c in vec.items()} for vec in FIVE_CLASSES]
        assert kernel_statistics(normalized, p)[0] == 0
        assert reference['M'][0] - reference['M'][1] == len(FIVE_CLASSES)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--case', nargs=2, type=int, metavar=('P', 'N'),
                        help='run one of (3,2), (3,3), (5,2); default: all')
    args = parser.parse_args()
    cases = [tuple(args.case)] if args.case is not None else list(EXPECTED)
    if any(case not in EXPECTED for case in cases):
        parser.error('supported cases are (3,2), (3,3) and (5,2)')
    for p, level in cases:
        run(p, level)


if __name__ == '__main__':
    main()
