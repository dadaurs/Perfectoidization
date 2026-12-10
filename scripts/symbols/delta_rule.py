"""Test of the appearance rule for the classes Delta^alpha wbar^nu in Sigma_m (mu^g, twisted level 0).

Delta_{kl} = wbar_k wbar_{l,1} - wbar_{k,1} wbar_l  (k < l).   Rule (Conjecture 5.4(iv)):
    Delta^alpha wbar^nu in Sigma_m   iff   t := m - (2p+1)|alpha| - |nu|  is a non-negative multiple of p,
                                            and  t != p  when nu = 0.
The script compares, for every m < T,  Sigma_m cap R  (R = span of all Delta^alpha wbar^nu of Sen weight -m)
with the span of the classes allowed by the rule.

    python scripts/symbols/delta_rule.py table.pkl
"""
import sys, pickle, itertools
from analyze_sigma import DigitAlg, span_dim


def main():
    with open(sys.argv[1], 'rb') as f:
        dat = pickle.load(f)
    p, g, T, sig = dat['p'], dat['g'], dat['T'], dat['sigma']
    A = DigitAlg(p, g)
    wb = [{tuple(1 if i == k else 0 for i in range(g)): 1} for k in range(g)]
    W = [{tuple(p if i == k else 0 for i in range(g)): 1} for k in range(g)]
    pairs = list(itertools.combinations(range(g), 2))
    Delta = []
    for k, l in pairs:
        D = A.mul(wb[k], W[l])
        for key, v in A.mul(W[k], wb[l]).items():
            D[key] = (D.get(key, 0) - v) % p
        Delta.append(D)
    one = {tuple([0] * g): 1}
    amax = (T // (2 * p + 1)) + 1
    elems = []          # (|alpha|, nu, element)
    for alpha in itertools.product(range(min(amax, p * len(pairs)) + 1), repeat=len(pairs)):
        if sum(alpha) > amax:
            continue
        Da = one
        for D, e in zip(Delta, alpha):
            for _ in range(e):
                Da = A.mul(Da, D)
        if not Da:
            continue
        for nu in itertools.product(range(p), repeat=g):
            if sum(alpha) == 0 and sum(nu) == 0:
                continue
            e = A.mul(Da, {nu: 1})
            if e:
                elems.append((sum(alpha), nu, e))
    bad = []
    for m in range(1, T):
        Rall = [e for a, nu, e in elems if (a + sum(nu)) % p == m % p]
        pred = []
        for a, nu, e in elems:
            t = m - (2 * p + 1) * a - sum(nu)
            if t >= 0 and t % p == 0 and not (sum(nu) == 0 and t == p):
                pred.append(e)
        rows = sig[m]
        dR, dP = span_dim([Rall], p), span_dim([pred], p)
        inter = len(rows) + dR - span_dim([rows, Rall], p)
        ok = (inter == dP) and span_dim([rows, pred], p) == len(rows)
        if not ok:
            bad.append((m, len(rows), inter, dP))
    print(f'p={p} g={g} T={T}: rule fails at (m, dim Sigma_m, dim Sigma_m cap R, predicted):', bad if bad else 'nowhere')


if __name__ == '__main__':
    main()
