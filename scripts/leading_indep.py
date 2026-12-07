"""Check that the leading terms (x^M / u^beta(M)) mod u, M < p^(J+1), are linearly independent
in B_0/u (coordinates = basis prod wbar_j^{e_j}), and that beta(M) = M + floor((M-1)/(p-1))."""
import sys
from beta import setup, expand
p = int(sys.argv[1]); J = int(sys.argv[2])
ws, basis = setup(p, J)
rows = []
for M in range(1, p**(J+1)):
    co = expand({M: {0: 1}}, basis, p)
    b = min(min(c) for c in co.values() if c)
    assert b == M + (M-1)//(p-1), (M, b)
    rows.append({d: c.get(b, 0) % p for d, c in co.items() if c.get(b, 0) % p})
# rank over F_p
import copy
piv = {}
rank = 0
for r in rows:
    r = dict(r)
    while r:
        d = max(r)
        if d in piv:
            pr = piv[d]; f = r[d] * pow(pr[d], p-2, p) % p
            for k, v in pr.items():
                r[k] = (r.get(k, 0) - f*v) % p
            r = {k: v for k, v in r.items() if v}
        else:
            piv[d] = r; rank += 1; break
print('p=%d: formula ok for M<%d; leading terms rank %d of %d' % (p, p**(J+1), rank, len(rows)))
