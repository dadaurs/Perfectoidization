"""Compute u-adic orders in the mod-p one-variable prismatic envelope.

Use the digit basis b_d = prod_j wbar_j**e_j, where d = sum_j e_j*p**j.
Its top x coefficient is a Laurent polynomial with unit-times-power leading
term. Expand by triangular elimination with an absolute precision bound.
"""

import itertools
import sys

from mu_envelope import envelope, reduce_modp


def multiply_series(left, right, p, cutoff=None):
    """Multiply sparse Laurent coefficients, keeping exponents below cutoff."""
    product = {}
    for i, a in left.items():
        for j, b in right.items():
            power = i + j
            if cutoff is None or power < cutoff:
                product[power] = (product.get(power, 0) + a * b) % p
    return {power: value for power, value in product.items() if value}


def mul(a, b, p):
    product = {}
    for da, ca in a.items():
        for db, cb in b.items():
            coefficient = product.setdefault(da + db, {})
            for power, value in multiply_series(ca, cb, p).items():
                coefficient[power] = (coefficient.get(power, 0) + value) % p
    return {d: {k: v for k, v in c.items() if v}
            for d, c in product.items() if any(c.values())}


def setup(p, J):
    ws = [reduce_modp(N, D, p) for N, D in envelope(p, J)]
    basis = {}
    powers = [[{0: {0: 1}}] for _ in ws]
    for j, w in enumerate(ws):
        for e in range(1, p):
            powers[j].append(mul(powers[j][-1], w, p))
    for es in itertools.product(range(p), repeat=J + 1):
        b = {0: {0: 1}}
        for j, e in enumerate(es):
            b = mul(b, powers[j][e], p)
        d = sum(e * p**j for j, e in enumerate(es))
        assert max(b) == d
        basis[d] = (b, b[d])
    return ws, basis


def sdiv(numerator, denominator, p, cutoff):
    """Divide Laurent coefficients known modulo u**cutoff in the numerator."""
    shift = min(denominator)
    inverse = pow(denominator[shift], -1, p)
    unit = {k - shift: v for k, v in denominator.items()}
    remainder = {k: v for k, v in numerator.items() if v and k < cutoff}
    quotient = {}
    for k in range(min(remainder, default=cutoff), cutoff):
        value = remainder.get(k, 0) * inverse % p
        if value:
            quotient[k - shift] = value
            for offset, coefficient in unit.items():
                power = k + offset
                if power < cutoff:
                    remainder[power] = (remainder.get(power, 0) - value * coefficient) % p
    return quotient


def expand(F, basis, p, cutoff=None):
    """Return digit-basis coefficients of F modulo u**cutoff.

    By default the cutoff is one above the order of the top coordinate,
    enough to determine the minimum order and all its leading coefficients.
    """
    remainder = {d: {k: v % p for k, v in c.items() if v % p}
                 for d, c in F.items()}
    remainder = {d: c for d, c in remainder.items() if c}
    if not remainder:
        return {}
    degree = max(remainder)
    if cutoff is None:
        cutoff = min(remainder[degree]) - min(basis[degree][1]) + 1

    # For b_d with top coefficient of order s, division loses s digits of
    # absolute precision. Subtraction in lower x-degrees can lose at most
    # max(0, s - min_j ord_u(coefficient_j(b_d))). Work backwards from the
    # desired output precision to allow for both losses.
    required = cutoff
    precisions = []
    for d in range(degree + 1):
        polynomial, leading = basis[d]
        shift = min(leading)
        loss = shift - min(min(c) for c in polynomial.values())
        required = max(cutoff + shift, required + loss)
        precisions.append(required)

    result = {}
    for d in range(degree, -1, -1):
        if not remainder.get(d):
            continue
        polynomial, leading = basis[d]
        quotient = sdiv(remainder.pop(d), leading, p, precisions[d])
        coefficient = {k: v for k, v in quotient.items() if k < cutoff}
        if coefficient:
            result[d] = coefficient
        for lower_degree, series in polynomial.items():
            if lower_degree == d:
                continue
            target = remainder.setdefault(lower_degree, {})
            for power, value in multiply_series(quotient, series, p, precisions[d - 1]).items():
                target[power] = (target.get(power, 0) - value) % p
    return result


def ordF(F, basis, p):
    coefficients = expand(F, basis, p)
    return min((min(c) for c in coefficients.values()), default=float("inf"))


if __name__ == "__main__":
    p = int(sys.argv[1])
    J = int(sys.argv[2])
    ws, basis = setup(p, J)
    for i in range(len(ws)):
        for j in range(i, len(ws)):
            pr = mul(ws[i], ws[j], p)
            if max(pr) < p**(J + 1):
                print("ord(w%d*w%d) =" % (i, j), ordF(pr, basis, p))
    for j in range(len(ws) - 1):
        pr = {0: {0: 1}}
        for _ in range(p):
            pr = mul(pr, ws[j], p)
        print("ord(w%d^p) =" % j, ordF(pr, basis, p))
    betas = [ordF({M: {0: 1}}, basis, p) for M in range(p**(J + 1))]
    print("beta =", betas)
