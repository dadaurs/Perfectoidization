"""Summary over all pairs of levels (mu^g, one slot family): Conjecture 5.3 and the monotone Conjecture 4.1.

    python scripts/symbols/p53/monotone.py p g J m1 m2 ...      (all m_k congruent mod p; uses $P53_CACHE)

For each pair m < m' prints
  * the first j <= J with  M'(m,j) cap Sigma'_{m'} != M'(m',j) cap Sigma'_m   (Conjecture 5.3), or '-';
  * whether  M'(m,j) cap Sigma'_{m'}  is contained in  M'(m',j)  for all j <= J   (excess does not drop from m to m'),
    and whether the reverse inclusion holds (excess does not drop from m' to m).
Conjecture 4.1 predicts the first inclusion whenever m' >= m + 2p.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pairs import get_profile, cap  # noqa: E402


def main():
    p, g, J = map(int, sys.argv[1:4])
    ms = sorted(map(int, sys.argv[4:]))
    prof = {m: get_profile(p, g, m, J)['prof'] for m in ms}
    viol41 = 0
    for i, m in enumerate(ms):
        for m2 in ms[i + 1:]:
            S1, S2 = prof[m][0], prof[m2][0]
            first = None
            up = down = True
            for j in range(J + 1):
                M1, M2 = prof[m][j], prof[m2][j]
                a, b, c = cap(M1, S2, p), cap(M2, S1, p), cap(M1, M2, p)
                if not (a == b == c) and first is None:
                    first = j
                if a != c:
                    up = False
                if b != c:
                    down = False
            tag = ''
            if m2 >= m + 2 * p and not up:
                viol41 += 1
                tag = '   <-- violates Conjecture 4.1'
            print(f'({m:2d},{m2:2d}) step {m2 - m:2d}: first failure of 5.3 at j = {first if first is not None else "-"}; '
                  f'excess non-decreasing m->m\': {"yes" if up else "NO"}; m\'->m: {"yes" if down else "NO"}{tag}', flush=True)
    print('violations of Conjecture 4.1:', viol41)


if __name__ == '__main__':
    main()
