"""Explicit element realising a given excess (mu^g, one slot family), from the engine; saved for check_element.py.

    python scripts/symbols/p53/explicit.py p g m j out.pkl 'nu1,nu2:N1,N2[:coef]' ...
"""
import os
import sys
import pickle

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from excess_profile import profile  # noqa: E402


def parse_target(specs, p):
    target = {}
    for spec in specs:
        parts = spec.split(':')
        nu = tuple(map(int, parts[0].split(',')))
        N = tuple(map(int, parts[1].split(',')))
        target[(nu, N)] = (int(parts[2]) if len(parts) > 2 else 1) % p
    return target


if __name__ == '__main__':
    p, g, m, j = map(int, sys.argv[1:5])
    target = parse_target(sys.argv[6:], p)
    h = profile(p, g, m, j, target=target)
    if h is None:
        print('no element with this symbol and excess >=', j)
    else:
        for nu in sorted(h):
            print(f'h_{nu} =', ' + '.join(f'{v}*x^{M}' for M, v in sorted(h[nu].items())))
        with open(sys.argv[5], 'wb') as f:
            pickle.dump(dict(p=p, g=g, m=m, j=j, target=target, h=h), f)
