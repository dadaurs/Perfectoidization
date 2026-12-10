"""Psi(wbar_l) for mu_{p^infty} (g = 1) from the exact mod-p envelope (scripts/beta.py).

Psi(wbar_l) is read off from wbar_l^p modulo u^p: by Theorem A of notes/symbols/Q5-proof-5.1.md,
    w_l^p = sum_{s<p} c_s u^s w_0^s = sum_s c_s x^s   (mod u^p B),
i.e. no other digit monomial occurs below u^p, and then Psi(wbar_l) = sum_s c_s y^s, y = x^{1/p}.
Compare with  python scripts/symbols/p51/delta_f.py p L  (the right-hand side delta^l(f)).

    python scripts/symbols/p51/psi_engine.py p L
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import itertools  # noqa: E402
from beta import expand, mul  # noqa: E402
from mu_envelope import envelope, reduce_modp  # noqa: E402


def setup_upto(p, J, dmax):
    """As beta.setup, but only the digit monomials of conjugate degree <= dmax."""
    ws = [reduce_modp(N, D, p) for N, D in envelope(p, J)]
    powers = [[{0: {0: 1}}] for _ in ws]
    for j, w in enumerate(ws):
        for e in range(1, p):
            powers[j].append(mul(powers[j][-1], w, p))
    basis = {}
    for es in itertools.product(range(p), repeat=J + 1):
        d = sum(e * p**j for j, e in enumerate(es))
        if d > dmax:
            continue
        b = {0: {0: 1}}
        for j, e in enumerate(es):
            b = mul(b, powers[j][e], p)
        assert max(b) == d
        basis[d] = (b, b[d])
    return ws, basis


def main():
    p, L = int(sys.argv[1]), int(sys.argv[2])
    ws, basis = setup_upto(p, L + 1, p ** (L + 1))
    for l in range(L + 1):
        poly = basis[p ** l][0]                       # wbar_l as {xdeg: {udeg: c}}
        Fp = {p * d: {p * k: c for k, c in ser.items()} for d, ser in poly.items()}
        coeffs = expand(Fp, basis, p, cutoff=p)       # digit -> {udeg: c}, udeg < p
        clean = all(set(ser) <= {n} for n, ser in coeffs.items())
        psi = {n: ser[n] for n, ser in coeffs.items() if n in ser}
        s = ' + '.join(f'{v} y^{n}' for n, v in sorted(psi.items()))
        print(f'p={p}: w_{l}^p mod u^p in k[x]: {clean};  Psi(wbar_{l}) = {s}', flush=True)


if __name__ == '__main__':
    main()
