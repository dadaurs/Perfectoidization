"""Dependence of im sigma_{n,i} on n for mu^g (one slot family, all p^g slots, or --level0).

For m_n = p^{n-1} - i the spaces M'(m_n, pi) (see symbol_image.py) are compared as subspaces of
(+)_nu y^nu (C/u):
  (1) monotonicity   M'(m_n, pi)  subset  M'(m_{n+1}, pi);
  (2) intrinsic excess   M'(m_n, pi) = M'(m_{n+1}, pi) cap Sigma'_{m_n}   (Sigma'_m = (+)_nu y^nu Sigma_m).

    python scripts/symbols/n_dependence.py p g i n1 n2 [--level0]
"""
import sys, itertools, pickle
import numpy as np
from mu_engine import rank_mod
from symbol_image import compute, as_dict_rows
from sigma_table import sigma_table
from analyze_sigma import span_dim


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    p, g, i, n1, n2 = map(int, args[:5])
    level0 = '--level0' in sys.argv
    m1, m2 = p ** (n1 - 1) - i, p ** (n2 - 1) - i
    r1 = compute(p, g, m1, i, level0=level0)
    r2 = compute(p, g, m2, i, level0=level0)
    R1, R2 = as_dict_rows(r1), as_dict_rows(r2)
    d1, d2 = len(R1), len(R2)
    dsum = span_dim([R1, R2], p)
    print(f'i={i}: dim M\'({m1},{p*i}) = {d1}, dim M\'({m2},{p*i}) = {d2}, dim of the sum = {dsum}: '
          f'monotone: {"yes" if dsum == d2 else "NO"}')
    sig = sigma_table(p, g, m1 + 1)[m1]
    Sig1 = [{(nu, k): v for k, v in row.items()} for nu in r1['nus'] for row in sig]
    inter = d2 + len(Sig1) - span_dim([R2, Sig1], p)
    print(f'      dim Sigma\'_{m1} = {len(Sig1)}, dim (M\'({m2},{p*i}) cap Sigma\'_{m1}) = {inter}: '
          f'intrinsic excess: {"yes" if inter == d1 and dsum == d2 else "NO"}')


if __name__ == '__main__':
    main()
