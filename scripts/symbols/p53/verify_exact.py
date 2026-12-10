"""Independent check of excesses for mu^g (g = 2), without the FFT engine of mu_engine.py.

Only the envelope generators wbar_j in F_p[u, 1/u][x] are taken from scripts/mu_envelope.py.  The digit basis
b_n = prod_j wbar_j^{e_j} of the one-variable envelope C_1 is triangular in the x-degree; the coefficients
c_{k,n} of x^k = sum_n c_{k,n} b_n are computed here by back substitution with truncated Laurent series whose
absolute precision is tracked exactly.  For g = 2, x_1^{k_1} x_2^{k_2} has coefficient c_{k_1 n_1} c_{k_2 n_2} on
b_{n_1}(x_1) b_{n_2}(x_2).

Test (one slot family, slots nu in [0,p)^2, tau = 0): is there h = (h_nu), h_nu in span{x^M : beta(M_1)+beta(M_2) < m + c},
with  v(h_nu) >= m,  lt_m(h_nu) = target_nu,  v( sum_nu x^nu h_nu(x^p) ) >= p m + j ?
This is an affine linear system over F_p (unknowns: the coefficients of the h_nu), solved by Gaussian elimination.
If it is solvable an explicit solution is printed and re-checked by a direct valuation computation.

    python scripts/symbols/p53/verify_exact.py p m j  'nu1,nu2:N1,N2[:coef]' ...
e.g.  python scripts/symbols/p53/verify_exact.py 3 4 15 2,2:2,2       (target y^(2,2) wbar_1^2 wbar_2^2)
"""
import os
import sys
import itertools

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from mu_envelope import envelope, reduce_modp  # noqa: E402


# ---------- truncated Laurent series over F_p: (dict exp -> coef, prec) meaning sum + O(u^prec) ----------
def ls_trim(d, prec, p):
    return {e: c % p for e, c in d.items() if c % p and e < prec}


def ls_add(a, b, p):
    (da, pa), (db, pb) = a, b
    prec = min(pa, pb)
    out = dict(da)
    for e, c in db.items():
        out[e] = (out.get(e, 0) + c) % p
    return ls_trim(out, prec, p), prec


def ls_scale(a, s, p):
    return {e: (c * s) % p for e, c in a[0].items() if (c * s) % p}, a[1]


def ls_mul(a, b, p):
    (da, pa), (db, pb) = a, b
    oa = min(da) if da else pa
    ob = min(db) if db else pb
    prec = min(pa + ob, pb + oa)
    out = {}
    for e1, c1 in da.items():
        for e2, c2 in db.items():
            e = e1 + e2
            if e < prec:
                out[e] = (out.get(e, 0) + c1 * c2) % p
    return ls_trim(out, prec, p), prec


def ls_inv_laurent_poly(d, p, rel):
    """inverse of an exact Laurent polynomial d (dict), to relative precision rel."""
    s = min(d)
    unit = {e - s: c for e, c in d.items()}
    inv0 = pow(unit[0], -1, p)
    inv = {}
    # power series inverse of unit, mod u^rel
    for k in range(rel):
        acc = 1 if k == 0 else 0
        for i in range(1, k + 1):
            if i in unit and (k - i) in inv:
                acc -= unit[i] * inv[k - i]
        val = (acc * inv0) % p
        if val:
            inv[k] = val
    return {e - s: c for e, c in inv.items()}, rel - s


# ---------- the one-variable digit basis ----------
def laurent_poly_mul(a, b, p):
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            out[e1 + e2] = (out.get(e1 + e2, 0) + c1 * c2) % p
    return {e: c for e, c in out.items() if c}


def poly_mul(A, B, p):
    """A, B: dict xdeg -> Laurent poly (dict)."""
    out = {}
    for i, a in A.items():
        for j, b in B.items():
            t = laurent_poly_mul(a, b, p)
            cur = out.setdefault(i + j, {})
            for e, c in t.items():
                cur[e] = (cur.get(e, 0) + c) % p
    return {k: {e: c for e, c in v.items() if c} for k, v in out.items() if any(c for c in v.values())}


def digit_basis(p, D):
    J = 0
    while p ** (J + 1) <= D:
        J += 1
    ws = [reduce_modp(N, Dn, p) for N, Dn in envelope(p, J)]
    pw = []
    for w in ws:
        lst = [{0: {0: 1}}]
        for _ in range(p - 1):
            lst.append(poly_mul(lst[-1], w, p))
        pw.append(lst)
    basis = []
    for n in range(D + 1):
        digs, t = [], n
        for _ in range(J + 1):
            digs.append(t % p)
            t //= p
        b = {0: {0: 1}}
        for j, e in enumerate(digs):
            b = poly_mul(b, pw[j][e], p)
        assert max(b) == n
        basis.append(b)
    return basis


def expansions(p, D, rel=600):
    """c[k][n] = coefficient of b_n in x^k, as truncated Laurent series (dict, prec)."""
    basis = digit_basis(p, D)
    c = []
    for k in range(D + 1):
        bk = basis[k]
        inv = ls_inv_laurent_poly(bk[k], p, rel)
        # x^k = (b_k - sum_{i<k} beta_{k,i} x^i) / beta_{k,k}
        acc = {k: ({0: 1}, 10 ** 9)}
        for i in range(k):
            if i in bk:
                coef = (bk[i], 10 ** 9)
                for n, ser in c[i].items():
                    term = ls_scale(ls_mul(coef, ser, p), -1, p)
                    acc[n] = ls_add(acc[n], term, p) if n in acc else term
        row = {}
        for n, ser in acc.items():
            r = ls_mul(ser, inv, p)
            if r[0] or True:
                row[n] = r
        c.append(row)
    return c


def beta(M, p):
    return 0 if M <= 0 else M + (M - 1) // (p - 1)


# ---------- linear algebra over F_p ----------
def solve_affine(rows, rhs, p, nvars):
    """rows: list of dict var->coef; rhs: list of ints.  Returns a solution dict or None."""
    piv = {}  # pivot var -> (row dict, rhs)
    order = []
    for r, b in zip(rows, rhs):
        r = {k: v % p for k, v in r.items() if v % p}
        b %= p
        for pv in order:
            if pv in r:
                f = r[pv]
                pr, pb = piv[pv]
                for k, v in pr.items():
                    r[k] = (r.get(k, 0) - f * v) % p
                r = {k: v for k, v in r.items() if v}
                b = (b - f * pb) % p
        if not r:
            if b:
                return None
            continue
        pv = min(r)
        inv = pow(r[pv], -1, p)
        r = {k: (v * inv) % p for k, v in r.items()}
        b = (b * inv) % p
        # back-reduce existing pivots
        for q in order:
            qr, qb = piv[q]
            if pv in qr:
                f = qr[pv]
                for k, v in r.items():
                    qr[k] = (qr.get(k, 0) - f * v) % p
                piv[q] = ({k: v for k, v in qr.items() if v}, (qb - f * b) % p)
        piv[pv] = (r, b)
        order.append(pv)
    sol = {}
    for pv in order:
        r, b = piv[pv]
        sol[pv] = b  # free variables set to 0 (pivot rows are fully reduced)
    return sol


def main():
    p, m, j = map(int, sys.argv[1:4])
    target = {}
    for spec in sys.argv[4:]:
        parts = spec.split(':')
        nu = tuple(map(int, parts[0].split(',')))
        N = tuple(map(int, parts[1].split(',')))
        coef = int(parts[2]) if len(parts) > 2 else 1
        target[(nu, N)] = coef % p
    c = -(-j // p)
    bound = m + c
    Mmax = 0
    while beta(Mmax + 1, p) < bound:
        Mmax += 1
    mons = [M for M in itertools.product(range(Mmax + 1), repeat=2) if beta(M[0], p) + beta(M[1], p) < bound]
    nus = list(itertools.product(range(p), repeat=2))
    D = p * Mmax + p - 1
    cx = expansions(p, D)
    N = p * m + j

    def two_var(k1, k2):
        """coefficients of x1^k1 x2^k2 on b_{n1} b_{n2}: dict (n1,n2) -> series"""
        out = {}
        for n1, s1 in cx[k1].items():
            for n2, s2 in cx[k2].items():
                out[(n1, n2)] = ls_mul(s1, s2, p)
        return out

    var = {}
    for nu in nus:
        for M in mons:
            var[(nu, M)] = len(var)
    rows, rhs = [], []
    # conditions on h_nu: coefficient of u^k b_n vanishes for k < m, equals target for k = m
    for nu in nus:
        eqs = {}
        for M in mons:
            for n, ser in two_var(*M).items():
                assert ser[1] > m, 'precision'
                for e, cf in ser[0].items():
                    if e <= m:
                        eqs.setdefault((n, e), {})[var[(nu, M)]] = cf
        keys = set(eqs) | {(n, m) for (nn, n) in target if nn == nu}
        for key in keys:
            n, e = key
            rows.append(eqs.get(key, {}))
            rhs.append(target.get((nu, n), 0) if e == m else 0)
    # condition on H = sum_nu x^nu h_nu(x^p): coefficient of u^k b_n vanishes for k < N
    eqs = {}
    for nu in nus:
        for M in mons:
            K = (p * M[0] + nu[0], p * M[1] + nu[1])
            for n, ser in two_var(*K).items():
                assert ser[1] >= N, 'precision'
                for e, cf in ser[0].items():
                    if e < N:
                        d = eqs.setdefault((n, e), {})
                        d[var[(nu, M)]] = (d.get(var[(nu, M)], 0) + cf) % p
    for key, r in eqs.items():
        rows.append(r)
        rhs.append(0)
    sol = solve_affine(rows, rhs, p, len(var))
    print(f'p={p} m={m} j={j}: target {target}; unknowns {len(var)}, equations {len(rows)}:',
          'SOLVABLE' if sol is not None else 'NOT solvable')
    if sol is not None:
        inv = {i: k for k, i in var.items()}
        h = {}
        for i, val in sol.items():
            if val:
                nu, M = inv[i]
                h.setdefault(nu, {})[M] = val
        for nu in sorted(h):
            print(f'   h_{nu} =', ' + '.join(f'{v}*x^{M}' for M, v in sorted(h[nu].items())))
        # direct re-check of v(H) and of the symbols
        Hs = {}
        for nu, poly in h.items():
            for M, val in poly.items():
                K = (p * M[0] + nu[0], p * M[1] + nu[1])
                for n, ser in two_var(*K).items():
                    t = ls_scale(ser, val, p)
                    Hs[n] = ls_add(Hs[n], t, p) if n in Hs else t
        vH = min((min(s[0]) if s[0] else s[1]) for s in Hs.values())
        print(f'   re-check: v(H) >= {vH}  (needed {N}); excess >= {vH - p * m}')


if __name__ == '__main__':
    main()
