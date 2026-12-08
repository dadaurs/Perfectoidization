"""Check that the mod-p envelope generators w_j for mu_{p^oo} are homogeneous for the u-degree mod p (Q1-proofs, Lemma 5.2). Usage: python3 sen_grading.py p J"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mu_envelope import envelope, reduce_modp
p = int(sys.argv[1]); J = int(sys.argv[2])
for j, (N, D) in enumerate(envelope(p, J)):
    r = reduce_modp(N, D, p)
    degs = sorted({a % p for b in r for a, c in r[b].items() if c})
    print('w%d' % j, 'u-degrees mod p:', degs, ' #terms', sum(len(v) for v in r.values()))
