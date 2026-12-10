"""Stage pairs for mu^g (Conjecture 5.5): m_n = p^{n-1} - i, j = p i, one slot family (all p^g slots).

    python scripts/symbols/p53/stage_pairs.py p g n n' i1 i2 ...

For each i prints dim M'(m_n, pi), dim M'(m_{n'}, pi), and
  (a) monotone:   M'(m_n, pi) subset M'(m_{n'}, pi)
  (b) equality:   M'(m_n, pi) = M'(m_{n'}, pi) cap Sigma'_{m_n}
  (s) Sigma'_{m_n} subset Sigma'_{m_{n'}}   (Conjecture 5.4(b) at this pair)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
from pairs import get_profile, cap  # noqa: E402


def main():
    p, g, n1, n2 = map(int, sys.argv[1:5])
    for i in map(int, sys.argv[5:]):
        m1, m2 = p ** (n1 - 1) - i, p ** (n2 - 1) - i
        J = p * i
        r1, r2 = get_profile(p, g, m1, J), get_profile(p, g, m2, J)
        S1, S2 = r1['prof'][0], r2['prof'][0]
        M1, M2 = r1['prof'][J], r2['prof'][J]
        mono = cap(M1, M2, p) == len(M1)
        eq = mono and cap(M2, S1, p) == len(M1)
        sinc = cap(S1, S2, p) == len(S1)
        print(f'i={i}: m=({m1},{m2}) j={J}: dim M\' = {len(M1)}, {len(M2)}; dim M\'({m2}) cap Sigma\'_{m1} = {cap(M2, S1, p)}; '
              f'(a) monotone: {"yes" if mono else "NO"}; (b) equality: {"yes" if eq else "NO"}; '
              f'(s) Sigma\'_{m1} in Sigma\'_{m2}: {"yes" if sinc else "NO"}', flush=True)


if __name__ == '__main__':
    main()
