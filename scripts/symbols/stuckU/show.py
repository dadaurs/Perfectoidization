import sys
from dual import Engine
from gam import *
p, T = int(sys.argv[1]), int(sys.argv[2])
ms = [int(a) for a in sys.argv[3:]]
E = Engine(p, T)
S = E.sigma()
for m in ms:
    els = rows_to_elems(S[m], E.lead[m])
    print('m =', m, 'dim', len(els), ' support:', sorted({n for e in els for n in e}, key=lambda n: (sum(n), n)))
    for e in els:
        print('   ', ' + '.join(f'{c}*g{n}' for n, c in sorted(e.items(), key=lambda kv: (sum(kv[0]), kv[0]))))
