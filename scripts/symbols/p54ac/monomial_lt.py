"""Valuation and leading term of a monomial T^alpha for the Lubin-Tate dual of degree d.

Used in Q5-proof-5.4ac.md, Remark 4.3, to compare the two constructions of a class wbar_0
at level 1+tp: the G-construction (for p = 3, t = 3: -T_1 T_2^{2p}, level 10) and the
iterated Q-construction (for p = 3: -T_1^{p-1} T_2^{p-1} T_3^p, level 10), whose leading
term is not pure.
Exponents are integers in units 1/Q, Q = p^K (K >= 1).  Exact below 2p^2 (the engine raises
VPowerError otherwise).

    python scripts/symbols/p54ac/monomial_lt.py p d K a_0,a_1,...,a_{g-1} [cut]
e.g.  python scripts/symbols/p54ac/monomial_lt.py 3 5 1 0,3,18,0
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lt_dual'))
from envelope import Envelope


def main():
    p, d, K = map(int, sys.argv[1:4])
    mu = [int(x) for x in sys.argv[4].split(',')]
    g = d - 1
    assert len(mu) == g
    cut = int(sys.argv[5]) if len(sys.argv) > 5 else 2 * p * p - 1
    env = Envelope(p, d, K)
    vec = env.monomial(mu, cut, strict=False)
    v = Envelope.order(vec, cut)
    print(f'p={p} d={d} K={K} T^({",".join(str(x) + "/" + str(p**K) for x in mu)}): v = {v}')
    for k, c in sorted(vec.items()):
        if k[0] == v:
            rho, e, f = k[1:]
            print(f'   {c} * x^{rho}/{p**K} * w^{e} * v^{f}')


if __name__ == '__main__':
    main()
