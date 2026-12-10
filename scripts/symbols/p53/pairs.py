"""Test Conjecture 5.3 for mu^g on all pairs of levels from a list, for all j <= J (not only j in pZ).

    python scripts/symbols/p53/pairs.py p g J m1 m2 m3 ...     (all m_k congruent mod p)

For each pair (m, m') and each j <= J it checks  M'(m,j) cap Sigma'_{m'} = M'(m',j) cap Sigma'_m  by comparing the
dimensions of both sides with dim M'(m,j) cap M'(m',j) (which is contained in both).  Prints one line per pair:
the common dimensions for j = 0..J, or the first j where the identity fails, with an explicit witness.
Profiles are cached in $P53_CACHE (default: no cache).
"""
import os
import sys
import pickle
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
from excess_profile import profile  # noqa: E402
from analyze_sigma import span_dim  # noqa: E402


def get_profile(p, g, m, J):
    cache = os.environ.get('P53_CACHE')
    if cache:
        os.makedirs(cache, exist_ok=True)
        for JJ in range(J, J + 4 * p):
            fn = os.path.join(cache, f'prof_{p}_{g}_{m}_{JJ}.pkl')
            if os.path.exists(fn):
                with open(fn, 'rb') as f:
                    r = pickle.load(f)
                r['prof'] = r['prof'][:J + 1]
                return r
    r = profile(p, g, m, J)
    if cache:
        with open(os.path.join(cache, f'prof_{p}_{g}_{m}_{J}.pkl'), 'wb') as f:
            pickle.dump(r, f)
    return r


def cap(U, V, p):
    return len(U) + len(V) - span_dim([U, V], p)


def compare(r1, r2, p, J):
    S1, S2 = r1['prof'][0], r2['prof'][0]
    dims, fails = [], []
    for j in range(J + 1):
        M1, M2 = r1['prof'][j], r2['prof'][j]
        a, b, c = cap(M1, S2, p), cap(M2, S1, p), cap(M1, M2, p)
        if not (a == b == c):
            fails.append((j, (a, b, c)))
            dims.append((a, b, c))
        else:
            dims.append(a)
    return not fails, fails, None, dims


def main():
    p, g, J = map(int, sys.argv[1:4])
    ms = list(map(int, sys.argv[4:]))
    assert len({m % p for m in ms}) == 1
    profs = {}
    for m in ms:
        t0 = time.time()
        profs[m] = get_profile(p, g, m, J)
        print(f'level {m}: dim M\'(m,j) =', [len(x) for x in profs[m]['prof']], f'({time.time() - t0:.1f}s)', flush=True)
    bad = 0
    for i, m in enumerate(ms):
        for m2 in ms[i + 1:]:
            ok, fails, _, dims = compare(profs[m], profs[m2], p, J)
            dS = dims[0]
            if ok:
                print(f'({m},{m2}): dim Sigma\' cap = {dS}; common dims j=0..{J}: {dims}  OK')
            else:
                bad += 1
                print(f'({m},{m2}): FAILS at j =', [f for f, _ in fails], '; dims (M(m) cap S(m\'), M(m\') cap S(m), M cap M):',
                      ', '.join(f'j={f}: {abc}' for f, abc in fails))
    print('failures:', bad)


if __name__ == '__main__':
    main()
