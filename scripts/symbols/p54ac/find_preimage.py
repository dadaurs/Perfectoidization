"""Find an explicit element of A^flat (a combination of monomials x^{mu/Q}) whose symbol at
level m is a given first-order class x^{rho/Q} wbar^nu, for the Lubin-Tate dual of degree d.
Prints the monomials of the combination (exponents in units 1/Q) and the expansion of the
individual monomials at level m.

    python scripts/symbols/p54ac/find_preimage.py p d K m rho nu      (rho, nu comma-separated)
e.g.  python scripts/symbols/p54ac/find_preimage.py 3 4 1 10 0,0,0 1,0,0
"""
import os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lt_dual'))
from envelope import Envelope


def main():
    p, d, K, m = map(int, sys.argv[1:5])
    rho = tuple(int(x) for x in sys.argv[5].split(','))
    nu = tuple(int(x) for x in sys.argv[6].split(','))
    g = d - 1
    Q = p ** K
    env = Envelope(p, d, K)
    zero = tuple([0] * g)
    target = {(m, rho, nu, zero): 1}
    piv = {}   # key -> (vec, combo)
    mons = []
    for mu in itertools.product(range((m + 1) * Q), repeat=g):
        if sum(x // Q for x in mu) > m:
            continue
        vec = env.monomial(list(mu), m + 1, strict=False)
        combo = {len(mons): 1}
        mons.append(mu)
        while vec:
            key = min(vec)
            if key not in piv:
                piv[key] = (vec, combo)
                break
            pv, pc = piv[key]
            s = (-vec[key] * pow(pv[key], -1, p)) % p
            for k2, c in pv.items():
                nv = (vec.get(k2, 0) + s * c) % p
                if nv: vec[k2] = nv
                else: vec.pop(k2, None)
            for k2, c in pc.items():
                nc = (combo.get(k2, 0) + s * c) % p
                if nc: combo[k2] = nc
                else: combo.pop(k2, None)
    # reduce the target against pivots with key[0] == m: express target as combination of level-m symbols
    vec = dict(target)
    combo = {}
    while vec:
        key = min(vec)
        if key not in piv or piv[key][0] and min(piv[key][0])[0] != m:
            print('target not in S_m; obstruction key', key)
            return
        pv, pc = piv[key]
        s = (-vec[key] * pow(pv[key], -1, p)) % p
        for k2, c in pv.items():
            if k2[0] != m:
                continue
            nv = (vec.get(k2, 0) + s * c) % p
            if nv: vec[k2] = nv
            else: vec.pop(k2, None)
        for k2, c in pc.items():
            nc = (combo.get(k2, 0) - s * c) % p
            if nc: combo[k2] = nc
            else: combo.pop(k2, None)
    print(f'element with symbol x^{rho}/Q wbar^{nu} at level {m}: {len(combo)} monomials')
    for i, c in sorted(combo.items()):
        ex = env.monomial(list(mons[i]), m + 1, strict=False)
        low = min((k[0] for k in ex), default=m + 1)
        lead = {k[1:]: v for k, v in ex.items() if k[0] == low}
        print(f'  {c} * x^{mons[i]}  order {low}  lt {lead}')


if __name__ == '__main__':
    main()
