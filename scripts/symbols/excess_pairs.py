"""Intrinsic excess for general pairs (m1, m2), m1 = m2 mod p, for mu^g (Conjecture 5.3(c)).

For ybar in S_m the excess is  e_m(ybar) = max { v(Fa) - pm : a in Fil^m, lt_m(a) = ybar },  so that
M(m, j) = { ybar in S_m : e_m(ybar) >= j }.  The conjecture says that e_m(ybar) does not depend on m:

    M(m1, j) cap S_{m2}  =  M(m2, j) cap S_{m1}      (as subspaces of B/u).

Tested in one slot family (all p^g slots, or --level0) with j = p*i:  the two sides are equal iff both have the
dimension of  M'(m1, j) cap M'(m2, j).

    python scripts/symbols/excess_pairs.py p g i m1 m2 [--level0]
"""
import sys
from symbol_image import compute, as_dict_rows
from sigma_table import sigma_table
from analyze_sigma import span_dim


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    p, g, i, m1, m2 = map(int, args[:5])
    level0 = '--level0' in sys.argv
    assert (m1 - m2) % p == 0
    r1 = compute(p, g, m1, i, level0=level0)
    r2 = compute(p, g, m2, i, level0=level0)
    R1, R2 = as_dict_rows(r1), as_dict_rows(r2)
    tab = sigma_table(p, g, max(m1, m2) + 1)
    S1 = [{(nu, k): v for k, v in row.items()} for nu in r1['nus'] for row in tab[m1]]
    S2 = [{(nu, k): v for k, v in row.items()} for nu in r2['nus'] for row in tab[m2]]

    def cap(U, V):
        return len(U) + len(V) - span_dim([U, V], p)

    a, b, c = cap(R1, S2), cap(R2, S1), cap(R1, R2)
    print(f'j={p*i}: dim M\'({m1}) = {len(R1)}, dim M\'({m2}) = {len(R2)}, dim Sigma\' = {len(S1)}, {len(S2)}, '
          f'dim (Sigma\'_{m1} cap Sigma\'_{m2}) = {cap(S1, S2)}')
    print(f'      dim M\'({m1}) cap Sigma\'_{m2} = {a},  dim M\'({m2}) cap Sigma\'_{m1} = {b},  '
          f'dim M\'({m1}) cap M\'({m2}) = {c}:  intrinsic excess: {"yes" if a == b == c else "NO"}')


if __name__ == '__main__':
    main()
