"""Witnesses for a failure of  M'(m,j) cap Sigma'_{m'} = M'(m',j) cap Sigma'_m  (mu^g, one slot family).

    python scripts/symbols/p53/witness.py p g J m m'

Prints a basis of (M'(m',j) cap Sigma'_m) modulo M'(m,j) and of (M'(m,j) cap Sigma'_{m'}) modulo M'(m',j) for every
j <= J where the identity fails, and for each witness its excess at both levels (computed up to J).
Notation: y^nu b(N1,N2,...) is the class x^{nu/p} * prod_k b_{N_k}(x_k) of C/u in the slot nu.
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
from pairs import get_profile  # noqa: E402
from analyze_sigma import span_dim, to_matrix  # noqa: E402
from mu_engine import rref_left  # noqa: E402


def in_span(vec, rows, p):
    return span_dim([rows], p) == span_dim([rows, [vec]], p)


def complement_witnesses(X, Y, p):
    """basis of X cap Y modulo Z where Z = X cap Y' ... here: vectors of X cap Y; returned as dicts."""
    keys = sorted({k for rs in (X, Y) for d in rs for k in d})
    index = {k: i for i, k in enumerate(keys)}
    MX, MY = to_matrix(X, index, p), to_matrix(Y, index, p)
    # intersection via left kernel of [MX; -MY]
    stack = np.vstack([MX, (-MY) % p]) if len(Y) else MX
    _, N, _ = rref_left(stack, p)
    out = []
    for row in N:
        v = (row[:len(X)] @ MX) % p
        if v.any():
            out.append({keys[i]: int(v[i]) for i in np.nonzero(v)[0]})
    return out


def excess(vec, r, p):
    e = -1
    for j, rows in enumerate(r['prof']):
        if in_span(vec, rows, p):
            e = j
        else:
            break
    return e


def fmt(d):
    return ' + '.join(f'{v}*y^{nu}b{N}' for (nu, N), v in sorted(d.items()))


def main():
    p, g, J, m1, m2 = map(int, sys.argv[1:6])
    r1, r2 = get_profile(p, g, m1, J), get_profile(p, g, m2, J)
    S1, S2 = r1['prof'][0], r2['prof'][0]
    for j in range(J + 1):
        M1, M2 = r1['prof'][j], r2['prof'][j]
        for (Ma, Sb, Mb, ra, rb, la, lb) in ((M2, S1, M1, r2, r1, m2, m1), (M1, S2, M2, r1, r2, m1, m2)):
            cand = complement_witnesses(Ma, Sb, p)
            wit = []
            for v in cand:
                if not in_span(v, Mb + wit, p):
                    wit.append(v)
            if wit:
                print(f'j={j}: {len(wit)} class(es) in M\'({la},{j}) cap Sigma\'_{lb} outside M\'({lb},{j}):')
                for v in wit:
                    print(f'   e_{la} = {excess(v, ra, p)}, e_{lb} = {excess(v, rb, p)}:  {fmt(v)}')
        if any(not in_span(v, M1, p) for v in complement_witnesses(M2, S1, p)) or \
           any(not in_span(v, M2, p) for v in complement_witnesses(M1, S2, p)):
            break


if __name__ == '__main__':
    main()
